"""Claim building with stub models, so the test needs no checkpoints or GPU."""
from policy_practice.claims.build_claims import SHARING_CATEGORY, ClaimBuilder, claim_sentences


class Stub:
    """Classifier-like stub: a function from text to a predict() row."""
    def __init__(self, fn):
        self.fn = fn
        self.seen = []

    def predict(self, texts):
        self.seen += texts
        return [self.fn(t) for t in texts]


def test_claims_come_only_from_sharing_paragraphs():
    category = Stub(lambda t: {"labels": [SHARING_CATEGORY] if "share" in t else ["First Party Collection/Use"],
                               "probs": {}})
    polarity = Stub(lambda t: {"label": "Does Not" if " not " in t else "Does",
                               "probs": {"Does": 0.1, "Does Not": 0.9} if " not " in t else {"Does": 0.9, "Does Not": 0.1}})
    purpose = Stub(lambda t: {"labels": ["advertising"] if "advertis" in t else [], "probs": {"advertising": 0.8}})
    builder = ClaimBuilder(category=category, polarity=polarity, purpose=purpose)

    a = builder.analyze_paragraphs([
        "We collect your email address when you register.",
        "Sharing with partners\nWe do not share your data with advertisers except as described below. "
        "We may share usage data with analytics providers.",
    ])

    assert a.sharing_paragraphs == [1]
    assert polarity.seen == [  # the heading line is not classified
        "We do not share your data with advertisers except as described below.",
        "We may share usage data with analytics providers."]
    first, second = a.claims
    assert (first.polarity, first.purposes, first.certainty, first.has_exception) == ("Does Not", ["advertising"], "definite", True)
    assert first.polarity_prob == 0.9 and first.paragraph_idx == 1 and first.sentence_idx == 0
    assert (second.polarity, second.purposes, second.certainty) == ("Does", [], "hedged")
    assert first.mentions_sharing and second.mentions_sharing


def test_claim_sentences_drops_headings_and_fragments():
    p = "Advertising Partners\nSee below.\nWe share device identifiers with ad networks."
    assert claim_sentences(p) == ["We share device identifiers with ad networks."]
