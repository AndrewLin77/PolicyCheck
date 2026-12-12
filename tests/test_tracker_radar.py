"""Tracker Radar lookup on a tiny hand-made index (no download needed)."""
import json

import pytest

from policy_practice.trackers.tracker_radar import TrackerRadar, observed_trackers


@pytest.fixture
def radar(tmp_path):
    index = {
        "source": {"region": "US"},
        "domains": {
            "doubleclick.net": {"owner": "Google LLC", "categories": ["Ad Motivated Tracking", "Advertising"],
                                "prevalence": 0.4, "sites": 1, "fingerprinting": 3, "cookies": 0.3},
            "google-analytics.com": {"owner": "Google LLC", "categories": ["Analytics"],
                                     "prevalence": 0.3, "sites": 1, "fingerprinting": 1, "cookies": 0.1},
            "bbci.co.uk": {"owner": "BBC", "categories": ["CDN"], "prevalence": 0.0, "sites": 1,
                           "fingerprinting": 0, "cookies": 0.0},
            "cdn.example-cdn.com": {"owner": None, "categories": ["CDN"], "prevalence": 0.1, "sites": 1,
                                    "fingerprinting": 0, "cookies": 0.0},
        },
        "entities": {
            "Google LLC": {"display_name": "Google", "domains": ["doubleclick.net", "google-analytics.com"]},
            "BBC": {"display_name": "BBC", "domains": ["bbc.co.uk", "bbc.com", "bbci.co.uk"]},
        },
    }
    path = tmp_path / "index_US.json"
    path.write_text(json.dumps(index), encoding="utf-8")
    return TrackerRadar(str(tmp_path))  # a directory works as well as the file path


def test_lookup_walks_up_to_registrable_domain(radar):
    info = radar.lookup("https://stats.g.doubleclick.net/collect?v=1")
    assert info.domain == "doubleclick.net"
    assert info.owner == "Google" and info.owner_id == "Google LLC"
    assert info.purposes == ["advertising"]


def test_listed_subdomain_does_not_match_its_siblings(radar):
    assert radar.lookup("cdn.example-cdn.com").domain == "cdn.example-cdn.com"
    assert radar.lookup("www.example-cdn.com") is None


def test_unknown_domain_is_unclassified(radar):
    assert radar.lookup("example.org") is None


def test_unmapped_category_has_no_purpose(radar):
    assert radar.lookup("bbci.co.uk").purposes == []


def test_same_owner(radar):
    assert radar.same_owner("bbc.co.uk", "static.bbci.co.uk")
    assert not radar.same_owner("bbc.co.uk", "doubleclick.net")
    assert not radar.same_owner("example.org", "example.net")  # unknown owners never match


def _crawl(**kw):
    req = lambda url, host, domain, rtype="script": {"url": url, "host": host, "domain": domain,
                                                       "page": "https://www.bbc.co.uk/", "resource_type": rtype,
                                                       "method": "GET"}
    crawl = {
        "site": "bbc.co.uk", "first_party_domains": ["bbc.co.uk", "bbc.com"], "blocked": False,
        "third_party_requests": [
            req("https://securepubads.g.doubleclick.net/tag?x=1", "securepubads.g.doubleclick.net", "doubleclick.net"),
            req("https://stats.g.doubleclick.net/p", "stats.g.doubleclick.net", "doubleclick.net", "image"),
            req("https://www.google-analytics.com/g/collect", "www.google-analytics.com", "google-analytics.com"),
            req("https://static.bbci.co.uk/app.js", "static.bbci.co.uk", "bbci.co.uk"),
            req("https://unknown-vendor.io/px", "unknown-vendor.io", "unknown-vendor.io", "image"),
            req("https://www.bbc.com/data.json", "www.bbc.com", "bbc.com", "fetch"),  # owned, not a tracker entry
        ],
        "cookies": [{"name": "IDE", "domain": ".doubleclick.net", "third_party": True},
                    {"name": "session", "domain": ".bbc.co.uk", "third_party": False}],
    }
    crawl.update(kw)
    return crawl


def test_observed_trackers_groups_and_separates(radar):
    s = observed_trackers(_crawl(), radar)
    assert s.site_owner == "BBC"
    assert [t.domain for t in s.trackers] == ["doubleclick.net", "google-analytics.com"]
    dc = s.trackers[0]
    assert dc.n_requests == 2 and dc.cookies == ["IDE"] and set(dc.resource_types) == {"script", "image"}
    assert dc.example_urls[0] == "https://securepubads.g.doubleclick.net/tag"  # query string dropped
    assert [t.domain for t in s.same_owner] == ["bbc.com", "bbci.co.uk"]
    assert s.unclassified == {"unknown-vendor.io": 1}
    assert {p: [t.domain for t in ts] for p, ts in s.by_purpose().items()} == {
        "advertising": ["doubleclick.net"], "analytics": ["google-analytics.com"]}


def test_blocked_crawl_is_refused(radar):
    with pytest.raises(ValueError):
        observed_trackers(_crawl(blocked=True), radar)
