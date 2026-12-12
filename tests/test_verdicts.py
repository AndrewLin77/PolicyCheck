"""One test per verdict, plus the guards, on hand-written claims (no models needed)."""
from policy_practice.claims.build_claims import Claim
from policy_practice.matching.verdicts import Verdict, match
from policy_practice.trackers.tracker_radar import ObservedTracker


def claim(sentence, polarity="Does", purposes=(), certainty="definite", exception=False, sharing=True):
    return Claim(sentence=sentence, polarity=polarity, purposes=list(purposes), certainty=certainty,
                 has_exception=exception, paragraph_idx=0, mentions_sharing=sharing)


def tracker(domain, purposes=("advertising",), n=10):
    return ObservedTracker(domain=domain, owner="Google", owner_id="Google LLC", categories=["Advertising"],
                           purposes=list(purposes), prevalence=0.4, fingerprinting=3, n_requests=n,
                           pages=["https://example.com/"], example_urls=["https://doubleclick.net/x"])


ADS = {"advertising": [tracker("doubleclick.net", n=30), tracker("criteo.com", n=5)]}


def verdict_for(claims, observed=ADS, purpose="advertising"):
    return next(v for v in match(claims, observed) if v["purpose"] == purpose)


def test_does_not_definite_with_ad_tracker_is_contradiction():
    v = verdict_for([claim("We do not share your information with third-party advertisers.",
                           "Does Not", ["advertising"])])
    assert v["verdict"] == Verdict.CONTRADICTION
    assert v["n_trackers"] == 2 and v["n_requests"] == 35
    assert v["trackers"][0]["domain"] == "doubleclick.net"  # most requests first
    assert v["claims"][0]["sentence"].startswith("We do not share")


def test_blanket_denial_covers_every_purpose():
    observed = {**ADS, "analytics": [tracker("google-analytics.com", ["analytics"])]}
    out = match([claim("We do not share your personal information with third parties.", "Does Not")], observed)
    assert [v["verdict"] for v in out] == [Verdict.CONTRADICTION, Verdict.CONTRADICTION]


def test_denial_with_exception_is_likely_contradiction():
    v = verdict_for([claim("We do not share your data with advertisers except as described below.",
                           "Does Not", ["advertising"], exception=True)])
    assert v["verdict"] == Verdict.LIKELY_CONTRADICTION
    assert "exception" in v["reason"]


def test_hedged_denial_is_likely_contradiction():
    v = verdict_for([claim("We generally do not share data with advertisers.", "Does Not", ["advertising"], "hedged")])
    assert v["verdict"] == Verdict.LIKELY_CONTRADICTION


def test_sale_only_denial_is_not_a_contradiction():
    v = verdict_for([claim("We do not sell your personal information.", "Does Not")])
    assert v["verdict"] == Verdict.LIKELY_CONTRADICTION
    assert "only denies selling" in v["reason"]


def test_denial_contradicted_by_own_disclosure_is_downgraded():
    v = verdict_for([claim("We do not share your data with advertisers.", "Does Not", ["advertising"]),
                     claim("We share device IDs with our advertising partners.", "Does", ["advertising"])])
    assert v["verdict"] == Verdict.LIKELY_CONTRADICTION
    assert v["other_claims"][0]["sentence"].startswith("We share device IDs")


def test_denial_with_exception_plus_disclosure_is_consistent():
    v = verdict_for([claim("We do not share your data except as described below.", "Does Not", exception=True),
                     claim("We share device IDs with our advertising partners.", "Does", ["advertising"])])
    assert v["verdict"] == Verdict.CONSISTENT
    assert v["other_claims"][0]["sentence"].startswith("We do not share")


def test_may_share_is_consistent_never_contradiction():
    v = verdict_for([claim("We may share information with advertising networks.", "Does", ["advertising"], "hedged")])
    assert v["verdict"] == Verdict.CONSISTENT


def test_only_vague_claims_is_unverifiable():
    v = verdict_for([claim("We may share certain information with trusted partners.", "Does", ["advertising"], "vague")])
    assert v["verdict"] == Verdict.UNVERIFIABLE


def test_generic_sharing_claim_is_unverifiable():
    v = verdict_for([claim("We share information with third parties.", "Does")])
    assert v["verdict"] == Verdict.UNVERIFIABLE


def test_no_claim_is_undisclosed():
    v = verdict_for([claim("We use cookies to keep you signed in.", "Does", ["service"])])
    assert v["verdict"] == Verdict.UNDISCLOSED and v["claims"] == []


def test_sentences_without_sharing_wording_are_ignored():
    v = verdict_for([claim("We do not guarantee the accuracy of this page.", "Does Not", sharing=False)])
    assert v["verdict"] == Verdict.UNDISCLOSED


def test_only_observed_purposes_get_verdicts_most_severe_first():
    observed = {**ADS, "analytics": [tracker("hotjar.com", ["analytics"])], "legal": []}
    out = match([claim("We do not share data with advertisers.", "Does Not", ["advertising"]),
                 claim("We use analytics providers to measure traffic.", "Does", ["analytics"])], observed)
    assert [(v["purpose"], v["verdict"]) for v in out] == [
        ("advertising", Verdict.CONTRADICTION), ("analytics", Verdict.CONSISTENT)]


import pytest  # noqa: E402


@pytest.mark.parametrize("sentence", [  # purpose-less Does Not sentences seen in real policies
    "We are not responsible for any Third Party Payment Service's use of information collected through that Service.",
    "This Privacy Policy does not apply to any third parties you may interact with through our Services.",
    "We do not honor “Do Not Track” signals.",
    "We do not control these third parties, nor their privacy practices and policies.",
    "We do not “sell” or “share” the personal information of known minors under 16 years of age.",
    "This text messaging opt-in data will not be shared with any third parties.",
])
def test_purposeless_non_denials_are_not_blanket_denials(sentence):
    v = verdict_for([claim(sentence, "Does Not")])
    assert v["verdict"] == Verdict.UNDISCLOSED


def test_narrow_data_denial_for_a_purpose_is_weakened():
    v = verdict_for([claim("We do not share health information with advertisers.", "Does Not", ["advertising"])])
    assert v["verdict"] == Verdict.LIKELY_CONTRADICTION
