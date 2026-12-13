"""DuckDuckGo Tracker Radar lookup: domain -> owner + categories
(e.g., doubleclick.net -> Google, advertising). Unclassified domains are left out of verdicts.

Reads the compact index written by scripts/build_tracker_index.py
(data/processed/tracker_radar/index_US.json), not the 12 GB tracker-radar repo itself.

Typical use on a saved crawl:

    radar = TrackerRadar("data/processed/tracker_radar/index_US.json")
    summary = observed_trackers(CrawlResult.load("data/crawls/bbc.co.uk.json"), radar)
    summary.by_purpose()   # {"advertising": [ObservedTracker(...)], "analytics": [...]}
"""
import json
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from functools import lru_cache
from pathlib import Path

from policy_practice.crawler.domains import hostname, registrable_domain
from policy_practice.trackers import evidence
from policy_practice.matching.categories import RADAR_TO_PURPOSE

DEFAULT_INDEX = "index_US.json"


@dataclass
class TrackerInfo:
    domain: str                # Tracker Radar entry that matched (a registrable domain or a listed subdomain)
    owner: str | None          # display name, e.g. "Google"
    categories: list[str]      # Tracker Radar categories, e.g. ["Ad Motivated Tracking", "Advertising"]
    owner_id: str | None = None  # legal entity, e.g. "Google LLC": the key for same-owner checks
    prevalence: float = 0.0    # share of sites in Tracker Radar's crawl that load this domain
    fingerprinting: int = 0    # 0 (none) to 3 (excessive), Tracker Radar's score

    @property
    def purposes(self) -> list[str]:
        """Purpose groups (as predicted by the purpose model) these categories map to; [] if none."""
        return sorted({RADAR_TO_PURPOSE[c] for c in self.categories if c in RADAR_TO_PURPOSE})


class TrackerRadar:
    def __init__(self, radar_dir: str):
        """radar_dir: the index JSON file, or a directory that contains index_US.json."""
        path = Path(radar_dir)
        if path.is_dir():
            path = path / DEFAULT_INDEX
        if not path.exists():
            raise FileNotFoundError(f"{path} not found: run scripts/build_tracker_index.py first")
        index = json.loads(path.read_text(encoding="utf-8"))
        self.source: dict = index.get("source", {})
        self._domains: dict[str, dict] = index["domains"]
        self._display = {name: e["display_name"] for name, e in index["entities"].items()}
        self._entity_of = {d: name for name, e in index["entities"].items() for d in e["domains"]}
        self.lookup = lru_cache(maxsize=65536)(self._lookup)

    def _lookup(self, domain: str) -> TrackerInfo | None:
        """Tracker Radar entry for a host, URL or domain; None if Tracker Radar does not list it.

        Tries the full host first, then each parent domain down to the registrable domain, so
        "stats.g.doubleclick.net" finds the doubleclick.net entry.
        """
        for candidate in _candidates(domain):
            entry = self._domains.get(candidate)
            if entry is not None:
                owner_id = entry["owner"] or self._entity_of.get(candidate)
                return TrackerInfo(domain=candidate, owner=self._display.get(owner_id, owner_id),
                                   categories=list(entry["categories"]), owner_id=owner_id,
                                   prevalence=entry["prevalence"], fingerprinting=entry["fingerprinting"])
        return None

    def owner_of(self, domain: str) -> str | None:
        """Legal entity owning a domain (also for sites, e.g. bbc.co.uk -> "BBC"), or None."""
        info = self.lookup(domain)
        if info is not None and info.owner_id:
            return info.owner_id
        for candidate in _candidates(domain):
            if candidate in self._entity_of:
                return self._entity_of[candidate]
        return None

    def display_name(self, owner_id: str | None) -> str | None:
        return self._display.get(owner_id, owner_id)

    def same_owner(self, a: str, b: str) -> bool:
        """True if Tracker Radar attributes both domains to the same company."""
        owner_a = self.owner_of(a)
        return owner_a is not None and owner_a == self.owner_of(b)


def _candidates(domain: str) -> list[str]:
    """"https://a.b.example.co.uk/x" -> ["a.b.example.co.uk", "b.example.co.uk", "example.co.uk"]."""
    host = hostname(domain) if "/" in domain else domain.lower().strip(".")
    base = registrable_domain(host)
    out = [host]
    while out[-1] != base and "." in out[-1]:
        out.append(out[-1].split(".", 1)[1])
    return out if out[-1] == base else [host, base]


@dataclass
class ObservedTracker:
    """One Tracker Radar entry seen in a crawl, with the evidence for it."""
    domain: str
    owner: str | None
    owner_id: str | None
    categories: list[str]
    purposes: list[str]
    prevalence: float
    fingerprinting: int
    n_requests: int = 0
    hosts: list[str] = field(default_factory=list)
    pages: list[str] = field(default_factory=list)          # pages it was loaded on
    resource_types: list[str] = field(default_factory=list)
    example_urls: list[str] = field(default_factory=list)   # up to 3, query strings dropped
    cookies: list[str] = field(default_factory=list)        # names of third-party cookies it set
    # Evidence that data about the visitor reached it (see trackers/evidence.py)
    id_params: list[str] = field(default_factory=list)      # names of user-ID query parameters sent
    n_sync_requests: int = 0                                # requests to cookie-sync endpoints
    persistent_cookies: list[str] = field(default_factory=list)  # cookies living >= 30 days
    sends_page_url: bool = False                            # a request carried the page's URL
    evidence: str = "loaded"                                # strongest of evidence.LEVELS

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class TrackerSummary:
    site: str
    site_owner: str | None
    trackers: list[ObservedTracker]      # third-party trackers, most requests first
    same_owner: list[ObservedTracker]    # Tracker Radar entries owned by the site's own company
    unclassified: dict[str, int]         # third-party registrable domain -> requests, not in Tracker Radar
    radar_source: dict = field(default_factory=dict)

    def by_purpose(self) -> dict[str, list[ObservedTracker]]:
        """Purpose group -> trackers observed for it (the input the verdict rules need)."""
        out = defaultdict(list)
        for t in self.trackers:
            for p in t.purposes:
                out[p].append(t)
        return dict(out)

    def to_dict(self) -> dict:
        return {"site": self.site, "site_owner": self.site_owner,
                "trackers": [t.to_dict() for t in self.trackers],
                "same_owner": [t.to_dict() for t in self.same_owner],
                "unclassified": self.unclassified, "radar_source": self.radar_source,
                "by_purpose": {p: [t.domain for t in ts] for p, ts in self.by_purpose().items()}}


def observed_trackers(crawl, radar: TrackerRadar) -> TrackerSummary:
    """Group a crawl's third-party requests and cookies by Tracker Radar entry.

    crawl: a CrawlResult or its JSON dict. Requests to domains owned by the site's own company
    (bbc.co.uk loading bbci.co.uk) go to `same_owner`, not `trackers`: they are not third parties.
    """
    c = crawl if isinstance(crawl, dict) else asdict(crawl)
    if c.get("blocked"):
        raise ValueError(f"{c['site']}: crawl hit bot protection; its traffic is not the real site's")
    site_owners = {radar.owner_of(d) for d in [c["site"], *c.get("first_party_domains", [])]} - {None}
    site_owner = next(iter(sorted(site_owners)), None)

    first_party = {c["site"], *c.get("first_party_domains", [])}
    found: dict[str, ObservedTracker] = {}
    unclassified: dict[str, int] = defaultdict(int)
    for r in c.get("third_party_requests", []):
        info = radar.lookup(r["host"] or r["domain"])
        if info is None:
            owner = radar.owner_of(r["domain"])
            if owner is None or owner not in site_owners:
                unclassified[r["domain"]] += 1
                continue
            # Not a tracker entry, but the site's own company owns it (bbc.co.uk loading bbci.co.uk).
            info = TrackerInfo(domain=r["domain"], owner=radar.display_name(owner), categories=[], owner_id=owner)
        t = found.get(info.domain)
        if t is None:
            t = found[info.domain] = ObservedTracker(
                domain=info.domain, owner=info.owner, owner_id=info.owner_id, categories=info.categories,
                purposes=info.purposes, prevalence=info.prevalence, fingerprinting=info.fingerprinting)
        t.n_requests += 1
        _add(t.hosts, r["host"])
        _add(t.pages, r["page"])
        _add(t.resource_types, r["resource_type"])
        if len(t.example_urls) < 3:
            _add(t.example_urls, r["url"].split("?", 1)[0])
        sig = evidence.request_signals(r["url"], first_party)
        for name in sig["id_params"]:
            _add(t.id_params, name)
        t.n_sync_requests += sig["sync"]
        t.sends_page_url |= sig["page_url"]

    for ck in c.get("cookies", []):
        if not ck.get("third_party"):
            continue
        info = radar.lookup(ck["domain"].lstrip("."))
        if info is not None and info.domain in found:
            _add(found[info.domain].cookies, ck["name"])
            if evidence.is_persistent(ck, c.get("started_at")):
                _add(found[info.domain].persistent_cookies, ck["name"])
    for t in found.values():
        t.evidence = evidence.level(t.id_params, t.n_sync_requests, t.persistent_cookies, t.sends_page_url)

    ranked = sorted(found.values(), key=lambda t: (-t.n_requests, t.domain))
    same = [t for t in ranked if t.owner_id and t.owner_id in site_owners]
    return TrackerSummary(
        site=c["site"], site_owner=radar.display_name(site_owner),
        trackers=[t for t in ranked if t not in same], same_owner=same,
        unclassified=dict(sorted(unclassified.items(), key=lambda kv: (-kv[1], kv[0]))),
        radar_source=radar.source)


def _add(items: list, value) -> None:
    if value and value not in items:
        items.append(value)
