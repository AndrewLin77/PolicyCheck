"""Crawl sites (Track B only): log third-party requests and cookies, save the privacy policy.

Usage:
    python scripts/crawl.py https://www.nytimes.com
    python scripts/crawl.py --sites data/labels/sites.csv
    python scripts/crawl.py example.com --policy-url https://example.com/legal/privacy
    python scripts/crawl.py example.com --headed     # watch the browser
    python scripts/crawl.py --sites data/labels/sites.csv --policy-only   # refetch policies only

sites.csv needs a `url` column; an optional `policy_url` column overrides link detection.
Outputs: data/crawls/<site>.json and data/policies/<site>.html (paths from configs/pipeline.yaml).
Sites that already have a crawl file are skipped unless --force is given (blocked crawls are retried).
A site is BLOCKED when bot protection served a challenge page; its observations are unusable.
--policy-only re-saves the policy of sites already crawled (from the policy_url column or
--policy-url if given, else the link found during the crawl) and leaves the observations alone.
"""
import argparse
import csv
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from policy_practice.crawler.crawl import CrawlResult, crawl_site  # noqa: E402
from policy_practice.crawler.domains import registrable_domain  # noqa: E402
from policy_practice.crawler.policy_fetch import looks_blocked, save_policy  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--sites", help="CSV with a url column (and optional policy_url)")
    ap.add_argument("--policy-url", help="policy URL to use instead of detecting it (one site only)")
    ap.add_argument("--config", default="configs/pipeline.yaml")
    ap.add_argument("--headed", action="store_true")
    ap.add_argument("--force", action="store_true", help="re-crawl sites that already have output")
    ap.add_argument("--policy-only", action="store_true", help="only refetch the policy of crawled sites")
    args = ap.parse_args()

    cfg = yaml.safe_load(Path(args.config).read_text())
    ccfg, paths = cfg["crawler"], cfg["paths"]

    jobs = [(u, args.policy_url) for u in args.urls]
    if args.sites:
        with open(args.sites, newline="", encoding="utf-8") as f:
            jobs += [(row["url"], row.get("policy_url") or None) for row in csv.DictReader(f)]
    if not jobs:
        ap.error("give at least one URL or --sites")
    if args.policy_url and len(jobs) > 1:
        ap.error("--policy-url only works with a single site")

    if args.policy_only:
        sys.exit(refetch_policies(jobs, paths, ccfg))

    failed = []
    for i, (url, policy_url) in enumerate(jobs, 1):
        existing = Path(paths["crawls"]) / f"{registrable_domain(url if '://' in url else 'https://' + url)}.json"
        if existing.exists() and not args.force and not CrawlResult.load(existing).blocked:
            print(f"[{i}/{len(jobs)}] {url}: already crawled ({existing}), skipping")
            continue
        print(f"[{i}/{len(jobs)}] {url}")
        try:
            r = crawl_site(
                url,
                n_internal=ccfg["internal_pages"],
                headless=ccfg["headless"] and not args.headed,
                timeout_ms=ccfg["timeout_ms"],
                dwell_ms=ccfg.get("dwell_ms", 3000),
                policy_dir=paths["policies"],
                policy_url=policy_url,
                channel=ccfg.get("browser_channel", "chrome"),
            )
        except Exception as e:  # keep going through the site list
            print(f"    FAILED: {e}")
            failed.append(url)
            continue
        out = r.save(paths["crawls"])
        if r.blocked:
            failed.append(f"{url} (blocked)")
        domains = r.third_party_domains()
        n_tp_cookies = sum(c["third_party"] for c in r.cookies)
        print(f"    pages: {len(r.pages_visited)}   third-party requests: "
              f"{len(r.third_party_requests)} to {len(domains)} domains   "
              f"cookies: {len(r.cookies)} ({n_tp_cookies} third-party)")
        print(f"    top domains: {', '.join(list(domains)[:8]) or '-'}")
        print(f"    policy: {r.policy_url or 'NOT FOUND'}" + (f" -> {r.policy_path}" if r.policy_path else ""))
        for err in r.errors:
            print(f"    note: {err}")
        print(f"    saved {out}")

    if failed:
        print(f"\n{len(failed)} site(s) failed: {', '.join(failed)}")
        sys.exit(1)


def refetch_policies(jobs, paths, ccfg) -> int:
    """Re-save each crawled site's policy; update policy_url / policy_path in its crawl file."""
    from playwright.sync_api import sync_playwright

    from policy_practice.crawler.crawl import launch_browser
    bad = []
    with sync_playwright() as p:
        browser = launch_browser(p, headless=ccfg["headless"], channel=ccfg.get("browser_channel", "chrome"))
        for i, (url, policy_url) in enumerate(jobs, 1):
            site = registrable_domain(url if "://" in url else "https://" + url)
            crawl_path = Path(paths["crawls"]) / f"{site}.json"
            if not crawl_path.exists():
                print(f"[{i}/{len(jobs)}] {site}: not crawled yet, skipping")
                continue
            crawl = CrawlResult.load(crawl_path)
            policy_url = policy_url or crawl.policy_url
            if not policy_url:
                print(f"[{i}/{len(jobs)}] {site}: no policy URL known; add one to the policy_url column")
                bad.append(site)
                continue
            try:
                crawl.policy_path = save_policy(policy_url, paths["policies"], name=site, browser=browser,
                                                timeout_ms=ccfg["timeout_ms"])
            except Exception as e:
                print(f"[{i}/{len(jobs)}] {site}: FAILED {e}")
                bad.append(site)
                continue
            crawl.policy_url = policy_url
            crawl.save(paths["crawls"])
            blocked = looks_blocked(Path(crawl.policy_path).read_text(encoding="utf-8"))
            print(f"[{i}/{len(jobs)}] {site}: {policy_url}" + ("   BLOCKED (bot-protection page)" if blocked else ""))
            if blocked:
                bad.append(site)
        browser.close()
    if bad:
        print(f"\n{len(bad)} policy page(s) still unusable: {', '.join(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    main()
