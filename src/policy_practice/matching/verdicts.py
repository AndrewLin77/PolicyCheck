"""Assign a verdict per (claim, observed tracker category).

Only a Does Not + definite claim can produce a contradiction; "may share" never does by itself.

One verdict per purpose group observed in the crawl (advertising, analytics: see
matching/categories.py). Claims "cover" a purpose when their purposes include it. A Does Not
claim that names no purpose covers every purpose only if it is a real blanket denial: the
negation governs a sharing verb ("We do not share your information with third parties",
"... will not be sold or disclosed") and it is about data in general, not a narrow kind
("personal information of known minors", "text messaging opt-in data", "payment details").
Other purpose-less Does Not sentences ("we are not responsible for third parties' practices",
"this policy does not apply to...", "we do not honor Do Not Track") are not denials of sharing.
A purpose-specific denial limited to narrow data counts as weakened. Claims without sharing /
collection wording (Claim.mentions_sharing == False) are ignored.

Rules, in order:
1. CONTRADICTION          a definite Does Not claim covers the purpose, without an exception,
                          and no specific Does claim discloses the purpose elsewhere.
2. LIKELY_CONTRADICTION   either a definite denial while the policy also discloses the purpose
                          elsewhere (the policy contradicts itself), or a weakened denial and no
                          disclosure of the purpose anywhere. Weakened = an exception or narrow
                          scope ("except", "unless", "personally identifiable"), a hedge
                          ("generally do not"), or a denial of *selling* only ("we do not sell
                          your personal information" says nothing about sharing with ad networks).
3. CONSISTENT             a Does claim discloses the purpose (definite or hedged: "may share
                          with advertisers" permits it). A weakened denial next to a disclosure
                          is the usual "we do not share, except as described below" pattern, so
                          it is consistent too (the denial is listed under other_claims).
4. UNVERIFIABLE           only vague claims cover the purpose: vague Does / Does Not claims, or
                          generic "we share information with third parties" claims with no purpose.
5. UNDISCLOSED            the purpose is observed and no claim mentions it.
"""
import re
from dataclasses import asdict, is_dataclass
from enum import Enum

from policy_practice.trackers import evidence


class Verdict(str, Enum):
    CONTRADICTION = "contradiction"          # Does Not + definite, matching tracker observed
    LIKELY_CONTRADICTION = "likely_contradiction"  # same, but exception / narrow scope
    CONSISTENT = "consistent"                # Does or hedged claim permits the category
    UNVERIFIABLE = "unverifiable"            # only vague claims cover the category
    UNDISCLOSED = "undisclosed"              # category observed, no claim mentions it


SEVERITY = [Verdict.CONTRADICTION, Verdict.LIKELY_CONTRADICTION, Verdict.UNDISCLOSED,
            Verdict.UNVERIFIABLE, Verdict.CONSISTENT]
MAX_CLAIMS = 5     # claims quoted per verdict
MAX_TRACKERS = 5   # trackers listed per verdict (all are counted)

_SALE = re.compile(r"\b(sell|sells|sold|sale|rent|rents|rented|trade|trades|traded)\b", re.I)
_SHARING_VERBS = re.compile(r"\b(shar\w*|disclos\w*|transfer\w*|provid\w*|giv\w*|allow\w*|permit\w*|"
                            r"collect\w*|track\w*|access\w*|exchang\w*|use|uses|used|make available)\b", re.I)


_DENY_VERBS = r"(sell|share|disclose|rent|trade|provide|transfer|give|release|make available)"
_BE_VERBS = r"(sold|shared|disclosed|rented|traded|provided|transferred|given|released|made available)"
_DENIES_SHARING = re.compile(
    rf"\b(?:(?:do|does|did|will|shall|would|may|can|could)\s*(?:not|n't)|never|neither|nor)\s+"
    rf"(?:\w+\s+){{0,2}}?{_DENY_VERBS}\w*\b"
    rf"|\bnot\s+(?:be\s+|been\s+)?{_BE_VERBS}\b"
    rf"|\bno\s+(?:personal\s+)?(?:information|data)\s+(?:is|will be)\s+{_BE_VERBS}\b", re.I)
_NARROW_DATA = re.compile(
    r"\b(minors?|child(ren)?|kids|under (the age of )?1[3-8]|text messag\w*|sms|mobile (phone )?numbers?|"
    r"phone numbers?|opt-in data|payment|credit card|financial|health|medical|biometric|precise (geo)?location|"
    r"sensitive|social security|driver'?s licen[cs]e|passwords?|contacts? list)\b", re.I)


def _blanket_denial(sentence: str) -> bool:
    """A purpose-less denial that really says "we do not share/sell your data", about data in general."""
    return bool(_DENIES_SHARING.search(sentence)) and not _NARROW_DATA.search(sentence)


def match(claims, trackers) -> list[dict]:
    """One verdict per observed purpose, most severe first.

    claims:   Claim objects or their dicts (build_claims).
    trackers: a TrackerSummary, or its by_purpose() dict: purpose -> observed trackers.
    """
    by_purpose = trackers.by_purpose() if hasattr(trackers, "by_purpose") else trackers
    claims = [_as_dict(c) for c in claims]
    out = [_decide(purpose, claims, [_as_dict(t) for t in observed])
           for purpose, observed in by_purpose.items() if observed]
    return sorted(out, key=lambda v: (SEVERITY.index(v["verdict"]), v["purpose"]))


def _decide(purpose: str, claims: list[dict], observed: list[dict]) -> dict:
    relevant = [c for c in claims if c.get("mentions_sharing", True)]
    denials = [c for c in relevant if c["polarity"] == "Does Not"
               and (purpose in c["purposes"] or (not c["purposes"] and _blanket_denial(c["sentence"])))]
    disclosures = [c for c in relevant if c["polarity"] == "Does" and purpose in c["purposes"]]
    specific = [c for c in disclosures if c["certainty"] != "vague"]
    generic = [c for c in relevant if c["polarity"] == "Does" and not c["purposes"]]

    strong = [c for c in denials if c["certainty"] == "definite" and not c["has_exception"]
              and not _sale_only(c["sentence"]) and not _NARROW_DATA.search(c["sentence"])]
    weakened = [c for c in denials if c["certainty"] != "vague" and c not in strong]
    vague = [c for c in disclosures + denials if c["certainty"] == "vague"]

    if strong and not specific:
        verdict, deciding, others = Verdict.CONTRADICTION, strong, []
        reason = (f"The policy denies sharing for {purpose} ({_n(strong, 'definite denial')}), "
                  f"but {_n(observed, f'{purpose} tracker')} {_was(observed)} observed.")
    elif strong or (weakened and not specific):
        # A definite denial next to a disclosure: the policy contradicts itself. A weakened denial
        # with no disclosure: nothing in the policy explains the observed trackers.
        verdict = Verdict.LIKELY_CONTRADICTION
        deciding, others = (strong, specific) if strong else (weakened, [])
        why = sorted({"disclosed elsewhere"} if strong else {w for c in weakened for w in _weaknesses(c)})
        reason = (f"The policy denies sharing for {purpose}, but the denial is weakened "
                  f"({'; '.join(_WHY[w] for w in why)}), and {_n(observed, f'{purpose} tracker')} "
                  f"{_was(observed)} observed.")
    elif specific:
        # A weakened denial plus a disclosure is the usual "we do not share, except as described
        # below" followed by the description: consistent. The denial is kept as context.
        verdict, deciding, others = Verdict.CONSISTENT, specific, weakened
        reason = f"The policy discloses sharing for {purpose} ({_n(specific, 'claim')}), matching the observed trackers."
    elif vague or generic:
        verdict, deciding, others = Verdict.UNVERIFIABLE, vague + generic, []
        reason = (f"Only vague or generic claims cover {purpose} ({_n(vague + generic, 'claim')}); "
                  f"they cannot be checked against the {_n(observed, 'observed tracker')}.")
    else:
        verdict, deciding, others = Verdict.UNDISCLOSED, [], []
        reason = (f"{_n(observed, f'{purpose} tracker')} {_was(observed)} observed, "
                  f"but no sentence in the policy's sharing sections mentions {purpose}.")

    ranked = sorted(observed, key=lambda t: -t.get("n_requests", 0))
    return {
        "purpose": purpose,
        "verdict": verdict,
        "reason": reason,
        "claims": [_quote(c) for c in deciding[:MAX_CLAIMS]],
        "n_claims": len(deciding),
        "other_claims": [_quote(c) for c in others[:MAX_CLAIMS]],   # e.g. disclosures that weaken a denial
        "trackers": [_evidence(t) for t in ranked[:MAX_TRACKERS]],
        "n_trackers": len(observed),
        "n_requests": sum(t.get("n_requests", 0) for t in observed),
        # How strongly the crawl shows data reaching these trackers (does not change the verdict).
        "evidence": evidence.summarize(observed),
    }


_WHY = {"exception": "it has an exception or narrow scope", "hedged": "it is hedged",
        "sale only": "it only denies selling, not sharing",
        "disclosed elsewhere": f"the policy discloses this purpose elsewhere"}


def _weaknesses(c: dict) -> list[str]:
    out = []
    if c["has_exception"] or _NARROW_DATA.search(c["sentence"]):
        out.append("exception")
    if c["certainty"] == "hedged":
        out.append("hedged")
    if _sale_only(c["sentence"]):
        out.append("sale only")
    return out


def _sale_only(sentence: str) -> bool:
    """"We do not sell your personal information" denies selling, not sharing."""
    return bool(_SALE.search(sentence)) and not _SHARING_VERBS.search(sentence)


def _quote(c: dict) -> dict:
    keys = ["sentence", "polarity", "purposes", "certainty", "has_exception", "paragraph_idx", "cues"]
    return {k: c[k] for k in keys if k in c}


def _evidence(t: dict) -> dict:
    keys = ["domain", "owner", "categories", "n_requests", "pages", "example_urls", "cookies", "prevalence",
            "evidence", "id_params", "n_sync_requests", "persistent_cookies", "sends_page_url"]
    out = {k: t[k] for k in keys if k in t}
    for k in ("pages", "example_urls", "cookies", "id_params", "persistent_cookies"):
        if k in out:
            out[k] = out[k][:3]
    return out


def _as_dict(x) -> dict:
    return asdict(x) if is_dataclass(x) else dict(x)


def _n(items, noun: str) -> str:
    return f"{len(items)} {noun}{'' if len(items) == 1 else 's'}"


def _was(items) -> str:
    return "was" if len(items) == 1 else "were"
