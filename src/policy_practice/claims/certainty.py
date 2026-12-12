"""Rule-based certainty (OPP-115 has no certainty labels): definite / hedged / vague.
Also flags exceptions / narrow scope, used for the "likely contradiction" verdict.

- vague:    the claim hinges on wording that no observation can check: unnamed "trusted" or
            "selected" partners, "certain information", "various purposes", ...
            Generic recipients ("third parties", "advertisers") are NOT vague: "We do not share
            your data with third parties" is exactly the definite denial a contradiction needs.
- hedged:   a hedge softens the practice: "may", "might", "could", "can", "from time to time",
            "in some cases", ... Negation is checked first: a negated modal ("cannot",
            "may not", "will not") is a definite statement, not a hedge, and a modal whose
            subject is the user ("you may opt out") describes the user's choice, not the
            company's practice.
- definite: everything else.

Vague takes precedence over hedged: both make a claim uncheckable, vague more so.

has_exception() flags carve-outs and narrow scope that weaken a denial: "except", "unless",
"other than", "without your consent", "as described below", or a denial limited to personally
identifiable information (which leaves cookie IDs and other pseudonymous data open).
"""
import re
from dataclasses import dataclass, field

HEDGE_WORDS = ["may", "might", "could", "can"]
HEDGE_PHRASES = ["from time to time", "occasionally", "in some cases", "in certain cases",
                 "in certain circumstances", "sometimes", "where appropriate", "where necessary",
                 "if necessary", "as needed", "possibly", "potentially", "generally", "typically",
                 "usually", "periodically", "at times"]
VAGUE_RECIPIENTS = ["trusted partners", "trusted third parties", "selected partners", "select partners",
                    "selected third parties", "carefully selected", "reputable", "certain third parties",
                    "certain partners", "some third parties", "other companies we work with",
                    "business partners", "our partners"]
VAGUE_SCOPE = ["certain information", "certain personal information", "certain data", "some information",
               "some of your information", "various purposes", "other purposes", "similar purposes",
               "business purposes", "legitimate business purposes", "related purposes",
               "among other things", "and others"]
EXCEPTION_PATTERNS = ["except", "unless", "other than", "apart from", "with the exception of",
                      "without your consent", "without your permission", "without your prior",
                      "without first", "with your consent", "with your permission",
                      "as described below", "as described above", "as described in", "as set out",
                      "as otherwise", "as outlined", "as explained", "as stated", "as provided",
                      "subject to", "personally identifiable", "personally identifying",
                      "identifies you", "identify you", "personally identify"]
NEGATIONS = {"not", "never", "no", "cannot", "neither", "nor", "n't"}
_USER_SUBJECTS = {"you", "users", "user", "visitors", "customers"}


@dataclass
class CertaintyResult:
    certainty: str                 # "definite" | "hedged" | "vague"
    has_exception: bool
    cues: dict[str, list[str]] = field(default_factory=dict)  # matched words, for reports and audits


def _tokens(sentence: str) -> list[str]:
    s = sentence.lower().replace("’", "'")
    s = re.sub(r"\b(can|won|don|doesn|didn|isn|aren|wasn|weren|shouldn|wouldn|couldn|mustn)'t\b", r"\1 n't", s)
    return re.findall(r"n't|[a-z]+", s)


def _phrases(sentence: str, phrases: list[str]) -> list[str]:
    s = " " + " ".join(_tokens(sentence)) + " "
    return [p for p in phrases if f" {' '.join(_tokens(p))} " in s]


def _hedges(tokens: list[str]) -> list[str]:
    found = []
    for i, t in enumerate(tokens):
        if t not in HEDGE_WORDS:
            continue
        nxt = tokens[i + 1: i + 3]
        if nxt and (nxt[0] in NEGATIONS or (nxt[0] in {"also", "only"} and nxt[1:2] and nxt[1] in NEGATIONS)):
            continue  # "may not", "can't", "cannot" (tokenized "can" "n't"): a negation, not a hedge
        if i and tokens[i - 1] in _USER_SUBJECTS:
            continue  # "you may opt out": the user's choice, not the company's practice
        found.append(t)
    return found


def analyze(sentence: str) -> CertaintyResult:
    tokens = _tokens(sentence)
    cues = {
        "negation": sorted({t for t in tokens if t in NEGATIONS}),
        "vague": _phrases(sentence, VAGUE_RECIPIENTS + VAGUE_SCOPE),
        "hedge": _hedges(tokens) + _phrases(sentence, HEDGE_PHRASES),
        "exception": _phrases(sentence, EXCEPTION_PATTERNS),
    }
    level = "vague" if cues["vague"] else "hedged" if cues["hedge"] else "definite"
    return CertaintyResult(level, bool(cues["exception"]), {k: v for k, v in cues.items() if v})


def certainty(sentence: str) -> str:
    """Return 'definite', 'hedged', or 'vague'."""
    return analyze(sentence).certainty


def has_exception(sentence: str) -> bool:
    return analyze(sentence).has_exception
