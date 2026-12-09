"""Assign a verdict per (claim, observed tracker category).

Only a Does Not + definite claim can produce a contradiction; "may share" never does by itself.
"""
from enum import Enum


class Verdict(str, Enum):
    CONTRADICTION = "contradiction"          # Does Not + definite, matching tracker observed
    LIKELY_CONTRADICTION = "likely_contradiction"  # same, but exception / narrow scope
    CONSISTENT = "consistent"                # Does or hedged claim permits the category
    UNVERIFIABLE = "unverifiable"            # only vague claims cover the category
    UNDISCLOSED = "undisclosed"              # category observed, no claim mentions it


def match(claims, trackers) -> list[dict]:
    raise NotImplementedError
