"""Run the full pipeline on one site. Usage: python scripts/run_site.py https://example.com

    python scripts/run_site.py https://www.bbc.co.uk               # reuses data/crawls/bbc.co.uk.json
    python scripts/run_site.py bbc.co.uk --recrawl                 # visit the site again
    python scripts/run_site.py example.com --policy-url https://example.com/legal/privacy

Writes results/sites/<site>.json (verdicts, quoted claims, tracker evidence) and prints a summary.
Exits non-zero if any site ends blocked, without a policy, or with an error.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from policy_practice.pipeline import Pipeline, describe  # noqa: E402


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to cp1252
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--recrawl", action="store_true", help="crawl again even if a saved crawl exists")
    ap.add_argument("--policy-url", help="policy URL to use instead of detecting it (one site only)")
    ap.add_argument("--config", default="configs/pipeline.yaml")
    args = ap.parse_args()
    if args.policy_url and len(args.urls) > 1:
        ap.error("--policy-url only works with a single site")

    pipe = Pipeline(args.config)
    bad = 0
    for url in args.urls:
        result = pipe.run_site(url, recrawl=args.recrawl or bool(args.policy_url), policy_url=args.policy_url)
        print(describe(result))
        print(f"    saved {pipe.out_dir / (result['site'] + '.json')}\n")
        bad += result["status"] != "ok"
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
