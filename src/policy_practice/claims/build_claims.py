"""Category classifier -> keep Third Party Sharing paragraphs -> sentences ->
polarity + purpose + certainty -> Claim records.

    builder = ClaimBuilder("models")            # loads the three PrivBERT models once
    analysis = builder.analyze(policy_html)     # paragraphs, their categories, and claims
    analysis.claims                             # list[Claim]

build_claims(policy_html) does the same with a builder shared by all calls.

Every sentence of a Third Party Sharing paragraph becomes a Claim, with the models' outputs and
the certainty rules attached. Claim.purposes == [] means the sentence names no purpose; for a
"Does Not" claim that is a blanket denial ("We do not share your data with third parties"),
which the verdict rules should apply to every observed purpose. mentions_sharing flags
sentences that use sharing / collection wording at all, so verdicts can skip sentences such as
"Please read this section carefully." that happen to sit in a sharing paragraph.
"""
import re
from dataclasses import asdict, dataclass, field
from functools import lru_cache
from pathlib import Path

from policy_practice.claims.certainty import analyze
from policy_practice.claims.segment import html_to_paragraphs, paragraph_to_sentences

SHARING_CATEGORY = "Third Party Sharing/Collection"
MIN_SENTENCE_WORDS = 4
_SHARING_WORDS = re.compile(
    r"\b(shar|sell|sold|sale|disclos|transfer|provid|rent|trade|exchang|giv|mak\w* available|"
    r"third[- ]part|partner|advertis|analytic|vendor|service provider|affiliat|sponsor|collect|"
    r"track|cookie|pixel|beacon|sdk|measure|market)", re.I)


@dataclass
class Claim:
    sentence: str
    polarity: str        # "Does" | "Does Not"
    purposes: list[str]  # purpose groups, e.g. ["advertising"]; [] = none stated
    certainty: str       # "definite" | "hedged" | "vague"
    has_exception: bool
    paragraph_idx: int
    sentence_idx: int = 0                    # position within the paragraph
    polarity_prob: float = 0.0               # P(Does Not) from the polarity model
    purpose_probs: dict[str, float] = field(default_factory=dict)
    cues: dict[str, list[str]] = field(default_factory=dict)  # words behind certainty / exception
    mentions_sharing: bool = True            # uses sharing / collection wording

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class PolicyAnalysis:
    paragraphs: list[str]
    categories: list[list[str]]              # category labels per paragraph
    sharing_paragraphs: list[int]            # indices of Third Party Sharing paragraphs
    claims: list[Claim]

    def to_dict(self) -> dict:
        return {"paragraphs": self.paragraphs, "categories": self.categories,
                "sharing_paragraphs": self.sharing_paragraphs, "claims": [c.to_dict() for c in self.claims]}


def claim_sentences(paragraph: str) -> list[str]:
    """Sentences worth classifying: drops headings and fragments that sit on their own line."""
    out = []
    for s in paragraph_to_sentences(paragraph):
        words = s.split()
        if len(words) < MIN_SENTENCE_WORDS:
            continue
        if len(words) <= 12 and not re.search(r"[.!?:;]$", s) and not s[0].islower():
            continue  # a heading line such as "Sharing with advertising partners"
        out.append(s)
    return out


class ClaimBuilder:
    def __init__(self, models_dir: str = "models", device: str | None = None,
                 category=None, polarity=None, purpose=None):
        """Loads models/<task> checkpoints. Pass category / polarity / purpose (anything with a
        Classifier-like predict()) to use other models, e.g. stubs in tests."""
        if None in (category, polarity, purpose):
            from policy_practice.models.predict import Classifier  # needs torch; not needed with stubs
        root = Path(models_dir)
        self.category = category or Classifier(root / "category", device)
        self.polarity = polarity or Classifier(root / "polarity", device)
        self.purpose = purpose or Classifier(root / "purpose", device)

    def analyze(self, policy_html: str) -> PolicyAnalysis:
        return self.analyze_paragraphs(html_to_paragraphs(policy_html))

    def analyze_paragraphs(self, paragraphs: list[str]) -> PolicyAnalysis:
        cats = [r["labels"] for r in self.category.predict(paragraphs)] if paragraphs else []
        sharing = [i for i, labels in enumerate(cats) if SHARING_CATEGORY in labels]

        rows = [(i, k, s) for i in sharing for k, s in enumerate(claim_sentences(paragraphs[i]))]
        texts = [s for _, _, s in rows]
        pol = self.polarity.predict(texts) if texts else []
        pur = self.purpose.predict(texts) if texts else []

        claims = []
        for (i, k, s), p, q in zip(rows, pol, pur):
            c = analyze(s)
            claims.append(Claim(
                sentence=s, polarity=p["label"], purposes=q["labels"], certainty=c.certainty,
                has_exception=c.has_exception, paragraph_idx=i, sentence_idx=k,
                polarity_prob=p["probs"].get("Does Not", 0.0), purpose_probs=q["probs"], cues=c.cues,
                mentions_sharing=bool(_SHARING_WORDS.search(s))))
        return PolicyAnalysis(paragraphs=paragraphs, categories=cats, sharing_paragraphs=sharing, claims=claims)


@lru_cache(maxsize=1)
def _default_builder() -> ClaimBuilder:
    return ClaimBuilder()


def build_claims(policy_html: str) -> list[Claim]:
    return _default_builder().analyze(policy_html).claims
