"""DuckDuckGo Tracker Radar lookup: domain -> owner + categories
(e.g., doubleclick.net -> Google, advertising). Unclassified domains are left out of verdicts."""
from dataclasses import dataclass


@dataclass
class TrackerInfo:
    domain: str
    owner: str | None
    categories: list[str]


class TrackerRadar:
    def __init__(self, radar_dir: str):
        raise NotImplementedError

    def lookup(self, domain: str) -> TrackerInfo | None:
        raise NotImplementedError
