"""Category classifier -> keep Third Party Sharing paragraphs -> sentences ->
polarity + purpose + certainty -> Claim records."""
from dataclasses import dataclass


@dataclass
class Claim:
    sentence: str
    polarity: str        # "Does" | "Does Not"
    purposes: list[str]  # purpose groups, e.g. ["advertising"]; [] = none stated
    certainty: str       # "definite" | "hedged" | "vague"
    has_exception: bool
    paragraph_idx: int


def build_claims(policy_html: str) -> list[Claim]:
    raise NotImplementedError
