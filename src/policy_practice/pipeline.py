"""End-to-end pipeline for one site: crawl -> map trackers -> classify policy -> claims -> match -> report.

    pipe = Pipeline()                      # loads the models and the Tracker Radar index once
    result = pipe.run_site("https://www.bbc.co.uk")
    # -> results/sites/bbc.co.uk.json: verdicts with quoted sentences and tracker evidence

A saved crawl (data/crawls/<site>.json) is reused unless recrawl=True, so verdicts can be
recomputed without visiting the site again. Status values:
    ok          verdicts computed
    blocked     bot protection served a challenge page: the crawl is not the real site
    no_policy   no privacy policy was found or saved: verdicts would all be meaningless
    error       something failed; see "error"
"""
import json
import time
import traceback
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import yaml

from policy_practice.claims.segment import html_to_paragraphs
from policy_practice.crawler.domains import registrable_domain
from policy_practice.crawler.policy_fetch import looks_blocked
from policy_practice.matching.verdicts import match
from policy_practice.trackers.tracker_radar import TrackerRadar, observed_trackers

ROOT = Path(__file__).resolve().parents[2]
MIN_POLICY_PARAGRAPHS = 8   # fewer suggests the policy page did not render or was not the policy
MIN_POLICY_WORDS = 100      # fewer: the page is an error page or never rendered; treated as no policy


class Pipeline:
    def __init__(self, config: str | dict = "configs/pipeline.yaml", builder=None, radar=None, root: Path = ROOT):
        """builder / radar: pass preloaded ones (or stubs in tests); otherwise they are loaded
        from the config's paths. Relative paths are resolved against the repository root."""
        self.root = Path(root)
        self.cfg = config if isinstance(config, dict) else yaml.safe_load(self._path(config).read_text())
        paths = self.cfg["paths"]
        self.crawls, self.policies = self._path(paths["crawls"]), self._path(paths["policies"])
        self.out_dir = self._path(paths["results"]) / "sites"
        self.radar = radar or TrackerRadar(str(self._path(paths["tracker_radar"])))
        if builder is None:
            from policy_practice.claims.build_claims import ClaimBuilder  # loads torch + the models
            builder = ClaimBuilder(str(self._path(paths["models"])))
        self.builder = builder

    def _path(self, p) -> Path:
        p = Path(p)
        return p if p.is_absolute() else self.root / p

    # -----------------------------------------------------------------------------------------
    def run_site(self, url: str, recrawl: bool = False, policy_url: str | None = None, save: bool = True) -> dict:
        url = url if "://" in url else f"https://{url}"
        site = registrable_domain(url)
        t0 = time.time()
        result = {"site": site, "url": url, "status": "ok", "warnings": [],
                  "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        try:
            crawl = self._crawl(url, site, recrawl, policy_url)
            result["policy_url"] = crawl.policy_url
            result["crawl"] = {"started_at": crawl.started_at, "final_url": crawl.final_url,
                               "pages_visited": crawl.pages_visited, "n_requests_total": crawl.n_requests_total,
                               "n_third_party_requests": len(crawl.third_party_requests),
                               "n_cookies": len(crawl.cookies), "errors": crawl.errors}
            if crawl.blocked:
                result["status"] = "blocked"
                return self._finish(result, t0, save)

            summary = observed_trackers(crawl, self.radar)
            result["trackers"] = summary.to_dict()

            policy = self.policies / f"{site}.html"
            if not policy.exists():
                result["status"] = "no_policy"
                result["warnings"].append("no privacy policy saved for this site; give one with --policy-url")
                return self._finish(result, t0, save)

            html = policy.read_text(encoding="utf-8")
            if looks_blocked(html):
                result["status"] = "no_policy"
                result["warnings"].append("the saved policy page is a bot-protection or error page; "
                                          "refetch it (scripts/crawl.py --policy-only) or give one with --policy-url")
                return self._finish(result, t0, save)
            n_words = sum(len(p.split()) for p in html_to_paragraphs(html))
            if n_words < MIN_POLICY_WORDS:
                result["status"] = "no_policy"
                result["warnings"].append(f"the saved policy page has only {n_words} words of text; "
                                          "it did not render or is not the policy: give one with --policy-url")
                return self._finish(result, t0, save)
            analysis = self.builder.analyze(html)
            if len(analysis.paragraphs) < MIN_POLICY_PARAGRAPHS:
                result["warnings"].append(f"policy text has only {len(analysis.paragraphs)} paragraphs: "
                                          "check that the saved page is the full policy")
            if not analysis.sharing_paragraphs:
                result["warnings"].append("no Third Party Sharing paragraphs found in the policy")
            result["policy"] = {
                "path": str(policy.relative_to(self.root)) if policy.is_relative_to(self.root) else str(policy),
                "n_paragraphs": len(analysis.paragraphs),
                "sharing_paragraphs": [{"idx": i, "text": analysis.paragraphs[i]} for i in analysis.sharing_paragraphs],
            }
            result["claims"] = [c.to_dict() for c in analysis.claims]
            result["verdicts"] = match(analysis.claims, summary)
            result["counts"] = dict(Counter(v["verdict"].value for v in result["verdicts"]))
            result["versions"] = {"tracker_radar": self.radar.source, "models": self._model_versions()}
        except Exception as e:  # one bad site must not stop a batch run
            result["status"] = "error"
            result["error"] = f"{type(e).__name__}: {e}"
            result["traceback"] = traceback.format_exc()
        return self._finish(result, t0, save)

    def _crawl(self, url: str, site: str, recrawl: bool, policy_url: str | None):
        from policy_practice.crawler.crawl import CrawlResult
        path = self.crawls / f"{site}.json"
        if path.exists() and not recrawl:
            crawl = CrawlResult.load(str(path))
            if not crawl.blocked:
                return crawl
        from policy_practice.crawler.crawl import crawl_site  # needs Playwright
        c = self.cfg["crawler"]
        crawl = crawl_site(url, n_internal=c["internal_pages"], headless=c["headless"],
                           timeout_ms=c["timeout_ms"], dwell_ms=c.get("dwell_ms", 3000),
                           policy_dir=str(self.policies), policy_url=policy_url,
                           channel=c.get("browser_channel", "chrome"))
        crawl.save(str(self.crawls))
        return crawl

    def _model_versions(self) -> dict:
        out = {}
        for task in ("category", "polarity", "purpose"):
            meta = self._path(self.cfg["paths"]["models"]) / task / "meta.json"
            if meta.exists():
                m = json.loads(meta.read_text(encoding="utf-8"))
                out[task] = {"base_model": m.get("base_model"), "best": m.get("best")}
        return out

    def _finish(self, result: dict, t0: float, save: bool) -> dict:
        result["seconds"] = round(time.time() - t0, 1)
        if save:
            self.out_dir.mkdir(parents=True, exist_ok=True)
            (self.out_dir / f"{result['site']}.json").write_text(
                json.dumps(result, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
        return result


def describe(result: dict) -> str:
    """A few lines summarizing one site's result, for the command line."""
    head = f"{result['site']}: {result['status'].upper()}  ({result.get('seconds', 0)} s)"
    if result["status"] == "error":
        return f"{head}\n    {result['error']}"
    lines = [head]
    if "trackers" in result:
        t = result["trackers"]
        lines.append(f"    trackers: {len(t['trackers'])} third-party ({', '.join(f'{p} {len(d)}' for p, d in t['by_purpose'].items()) or 'none mapped'}), "
                     f"{len(t['same_owner'])} same-owner, {len(t['unclassified'])} unclassified domains")
    if "policy" in result:
        lines.append(f"    policy: {result['policy']['n_paragraphs']} paragraphs, "
                     f"{len(result['policy']['sharing_paragraphs'])} on sharing, {len(result['claims'])} claims")
    for v in result.get("verdicts", []):
        lines.append(f"    {v['purpose']:12s} {v['verdict'].upper() if isinstance(v['verdict'], str) else v['verdict']}")
        lines.append(f"        {v['reason']}")
        for c in v["claims"][:2]:
            lines.append(f"        \"{c['sentence'][:150]}{'...' if len(c['sentence']) > 150 else ''}\"")
    lines += [f"    warning: {w}" for w in result.get("warnings", [])]
    return "\n".join(lines)


_PIPELINE: Pipeline | None = None


def run_site(url: str, config_path: str = "configs/pipeline.yaml") -> dict:
    """One-off convenience: builds a Pipeline on first use and reuses it."""
    global _PIPELINE
    if _PIPELINE is None:
        _PIPELINE = Pipeline(config_path)
    return _PIPELINE.run_site(url)
