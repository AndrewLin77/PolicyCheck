"""Rule-based certainty (OPP-115 has no certainty labels): definite / hedged / vague.
Also flags exceptions / narrow scope, used for the "likely contradiction" verdict."""

HEDGE_WORDS = ["may", "might", "could", "can", "from time to time", "occasionally"]
VAGUE_RECIPIENTS = ["trusted partners", "selected partners", "third parties", "affiliates"]
EXCEPTION_PATTERNS = ["except", "unless", "other than", "as described below", "personally identifiable"]


def certainty(sentence: str) -> str:
    """Return 'definite', 'hedged', or 'vague'."""
    raise NotImplementedError


def has_exception(sentence: str) -> bool:
    raise NotImplementedError
