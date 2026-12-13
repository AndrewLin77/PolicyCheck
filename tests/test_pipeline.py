"""End-to-end pipeline on a saved crawl, a saved policy, a tiny radar index and stub models:
no browser, network, checkpoints or GPU."""
import csv
import importlib.util
import json
from pathlib import Path

import pytest

from policy_practice.claims.build_claims import SHARING_CATEGORY, ClaimBuilder
from policy_practice.crawler.crawl import CrawlResult
from policy_practice.pipeline import Pipeline, describe
from policy_practice.trackers.tracker_radar import TrackerRadar

ROOT = Path(__file__).resolve().parents[1]


class Stub:
    def __init__(self, fn):
        self.fn = fn

    def predict(self, texts):
        return [self.fn(t) for t in texts]


def stub_builder():
    category = Stub(lambda t: {"labels": [SHARING_CATEGORY] if "share" in t.lower() else ["Other"], "probs": {}})
    polarity = Stub(lambda t: {"label": "Does Not" if " not " in t else "Does",
                               "probs": {"Does": 0.05, "Does Not": 0.95} if " not " in t else {"Does": 0.95, "Does Not": 0.05}})
    purpose = Stub(lambda t: {"labels": [p for p, w in (("advertising", "advertis"), ("analytics", "analytic")) if w in t.lower()],
                              "probs": {}})
    return ClaimBuilder(category=category, polarity=polarity, purpose=purpose)


POLICY = "<html><body><main><h1>Privacy Policy</h1>" + "".join(
    f"<p>Section {i} explains how we look after the information you give us on this website.</p>" for i in range(8)
) + "<h2>Sharing</h2><p>We do not share your personal information with advertisers.</p>" \
    "<p>We share usage statistics with analytics providers to improve the site.</p></main></body></html>"


@pytest.fixture
def pipe(tmp_path):
    index = {"source": {"region": "US"},
             "domains": {"doubleclick.net": {"owner": "Google LLC", "categories": ["Advertising"], "prevalence": 0.4,
                                             "sites": 1, "fingerprinting": 0, "cookies": 0.0},
                         "google-analytics.com": {"owner": "Google LLC", "categories": ["Analytics"], "prevalence": 0.3,
                                                  "sites": 1, "fingerprinting": 0, "cookies": 0.0}},
             "entities": {"Google LLC": {"display_name": "Google",
                                         "domains": ["doubleclick.net", "google-analytics.com"]}}}
    (tmp_path / "index_US.json").write_text(json.dumps(index), encoding="utf-8")

    def req(url, domain):
        return {"url": url, "domain": domain, "host": url.split("/")[2], "page": "https://example.com/",
                "resource_type": "script", "method": "GET"}
    CrawlResult(site="example.com", url="https://example.com", final_url="https://example.com/",
                pages_visited=["https://example.com/"], policy_url="https://example.com/privacy",
                third_party_requests=[req("https://ad.doubleclick.net/x", "doubleclick.net"),
                                      req("https://www.google-analytics.com/collect", "google-analytics.com")],
                n_requests_total=10).save(str(tmp_path / "crawls"))
    CrawlResult(site="walled.com", url="https://walled.com", blocked=True).save(str(tmp_path / "crawls"))
    CrawlResult(site="nopolicy.com", url="https://nopolicy.com").save(str(tmp_path / "crawls"))
    (tmp_path / "policies").mkdir()
    (tmp_path / "policies" / "example.com.html").write_text(POLICY, encoding="utf-8")

    cfg = {"paths": {"tracker_radar": "index_US.json", "crawls": "crawls", "policies": "policies",
                     "models": "models", "results": "results"},
           "crawler": {"internal_pages": 0, "headless": True, "timeout_ms": 1000}}
    return Pipeline(cfg, builder=stub_builder(), radar=TrackerRadar(str(tmp_path / "index_US.json")), root=tmp_path)


def test_end_to_end_verdicts(pipe):
    r = pipe.run_site("example.com")
    assert r["status"] == "ok", r.get("traceback")
    verdicts = {v["purpose"]: v["verdict"] for v in r["verdicts"]}
    assert verdicts == {"advertising": "contradiction", "analytics": "consistent"}
    ad = next(v for v in r["verdicts"] if v["purpose"] == "advertising")
    assert ad["claims"][0]["sentence"] == "We do not share your personal information with advertisers."
    assert ad["trackers"][0]["domain"] == "doubleclick.net"
    assert r["warnings"] == []

    saved = json.loads((pipe.out_dir / "example.com.json").read_text(encoding="utf-8"))
    assert saved["verdicts"][0]["verdict"] in {"contradiction", "consistent"}  # enum written as its value
    assert "CONTRADICTION" in describe(r)


def test_blocked_crawl_gives_no_verdicts(pipe, monkeypatch):
    import policy_practice.crawler.crawl as crawl_mod
    # a blocked saved crawl is retried; make the retry blocked too instead of opening a browser
    monkeypatch.setattr(crawl_mod, "crawl_site", lambda url, **kw: CrawlResult(site="walled.com", url=url, blocked=True))
    r = pipe.run_site("https://walled.com")
    assert r["status"] == "blocked" and "verdicts" not in r


def test_missing_policy_is_reported(pipe):
    r = pipe.run_site("nopolicy.com")
    assert r["status"] == "no_policy" and "verdicts" not in r


def test_blocked_or_empty_policy_page_is_no_policy(pipe):
    pages = {"challenge": "<html><head><title>Just a moment...</title></head><body>Performing security "
                          "verification. This website uses a security service.</body></html>",
             "empty": "<html><body><main><p>skip to main content</p></main></body></html>"}
    for kind, html in pages.items():
        (pipe.policies / "example.com.html").write_text(html, encoding="utf-8")
        r = pipe.run_site("example.com")
        assert r["status"] == "no_policy" and "verdicts" not in r, kind


def test_errors_are_caught(pipe):
    pipe.builder = None  # analyze() on None raises
    r = pipe.run_site("example.com")
    assert r["status"] == "error" and "AttributeError" in r["error"]


def test_flags_are_appended_without_touching_annotations(tmp_path):
    spec = importlib.util.spec_from_file_location("run_all_sites", ROOT / "scripts" / "run_all_sites.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    result = {"site": "example.com", "policy_url": "u", "verdicts": [
        {"purpose": "advertising", "verdict": "contradiction", "reason": "r",
         "claims": [{"sentence": "We do not share."}], "trackers": [{"domain": "doubleclick.net", "owner": "Google"}]},
        {"purpose": "analytics", "verdict": "consistent", "reason": "r", "claims": [], "trackers": []}]}
    path = tmp_path / "flags.csv"
    assert mod.append_flags(path, mod.flag_rows(result)) == 1

    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    rows[0]["check"] = "correct"
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=mod.FLAG_COLUMNS)
        w.writeheader()
        w.writerows(rows)

    assert mod.append_flags(path, mod.flag_rows(result)) == 0
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    assert len(rows) == 1 and rows[0]["check"] == "correct"
