"""Run the pipeline on every site in data/labels/sites.csv (reports: scripts/write_reports.py).

    python scripts/run_all_sites.py                  # reuses saved crawls, crawls the rest
    python scripts/run_all_sites.py --recrawl        # visit every site again

sites.csv needs a `url` column; an optional `policy_url` column overrides link detection.
Writes:
- results/sites/<site>.json        full result per site (see policy_practice.pipeline)
- results/summary.csv              one row per site: status, tracker counts, verdict per purpose
- data/labels/flag_verification.csv
    one row per contradiction / likely contradiction, for the two annotators to verify
    independently (columns annotator_a / annotator_b: "correct", "incorrect" or "unsure").
    New flags are appended; rows already there, and their annotations, are never changed.
"""
import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from policy_practice.pipeline import ROOT, Pipeline, describe  # noqa: E402

FLAG_VERDICTS = {"contradiction", "likely_contradiction"}
FLAG_COLUMNS = ["flag_id", "site", "purpose", "verdict", "reason", "claim_sentences", "top_trackers",
                "policy_url", "annotator_a", "annotator_b", "notes"]


def flag_rows(result: dict) -> list[dict]:
    rows = []
    for v in result.get("verdicts", []):
        if v["verdict"] not in FLAG_VERDICTS:
            continue
        rows.append({
            "flag_id": f"{result['site']}:{v['purpose']}",
            "site": result["site"], "purpose": v["purpose"], "verdict": v["verdict"], "reason": v["reason"],
            "claim_sentences": " || ".join(c["sentence"] for c in v["claims"]),
            "top_trackers": ", ".join(f"{t['domain']} ({t.get('owner') or '?'})" for t in v["trackers"]),
            "policy_url": result.get("policy_url") or "",
            "annotator_a": "", "annotator_b": "", "notes": "",
        })
    return rows


def append_flags(path: Path, rows: list[dict]) -> int:
    existing = set()
    if path.exists():
        with open(path, newline="", encoding="utf-8") as f:
            existing = {r["flag_id"] for r in csv.DictReader(f)}
    new = [r for r in rows if r["flag_id"] not in existing]
    if new:
        write_header = not path.exists()
        with open(path, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FLAG_COLUMNS)
            if write_header:
                w.writeheader()
            w.writerows(new)
    return len(new)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to cp1252
    ap = argparse.ArgumentParser()
    ap.add_argument("--sites", default="data/labels/sites.csv")
    ap.add_argument("--recrawl", action="store_true")
    ap.add_argument("--config", default="configs/pipeline.yaml")
    args = ap.parse_args()

    sites_csv = ROOT / args.sites
    if not sites_csv.exists():
        sys.exit(f"{sites_csv} not found: it needs a `url` column (and optionally `policy_url`)")
    with open(sites_csv, newline="", encoding="utf-8") as f:
        jobs = [(r["url"].strip(), (r.get("policy_url") or "").strip() or None) for r in csv.DictReader(f) if r.get("url")]

    pipe = Pipeline(args.config)
    results = []
    for i, (url, policy_url) in enumerate(jobs, 1):
        print(f"[{i}/{len(jobs)}] {url}")
        result = pipe.run_site(url, recrawl=args.recrawl, policy_url=policy_url)
        print(describe(result) + "\n")
        results.append(result)

    purposes = sorted({v["purpose"] for r in results for v in r.get("verdicts", [])})
    summary = ROOT / pipe.cfg["paths"]["results"] / "summary.csv"
    with open(summary, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["site", "status", "n_trackers", "n_claims", *purposes, "warnings"])
        for r in results:
            verdict = {v["purpose"]: v["verdict"] for v in r.get("verdicts", [])}
            w.writerow([r["site"], r["status"], len(r.get("trackers", {}).get("trackers", [])),
                        len(r.get("claims", [])), *[verdict.get(p, "") for p in purposes], " | ".join(r["warnings"])])

    flags = [row for r in results for row in flag_rows(r)]
    n_new = append_flags(ROOT / "data/labels/flag_verification.csv", flags)
    status = {s: sum(r["status"] == s for r in results) for s in ("ok", "blocked", "no_policy", "error")}
    print(f"{len(results)} sites: " + ", ".join(f"{n} {s}" for s, n in status.items() if n))
    print(f"{len(flags)} flags ({n_new} new) -> data/labels/flag_verification.csv; summary -> {summary.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
