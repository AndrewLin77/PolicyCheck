"""Write a Markdown report per site from results/sites/<site>.json into results/reports/<site>.md.

    python scripts/write_reports.py                 # every site result
    python scripts/write_reports.py bbc.co.uk       # some sites
    python scripts/write_reports.py --no-llm        # rule-based wording only, no LLM

The LLM (report.provider / report.llm_model in configs/pipeline.yaml) only writes the
explanations; verdicts, quotes and tracker tables come from the result file. The default is free
and local: Ollama with qwen2.5:7b (`ollama pull qwen2.5:7b`; the Ollama app must be running).
If the LLM is unavailable, each report falls back to the rules' own wording and says so.
"""
import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from policy_practice.report.generate import write_report  # noqa: E402


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to cp1252
    ap = argparse.ArgumentParser()
    ap.add_argument("sites", nargs="*", help="site names (default: every results/sites/*.json)")
    ap.add_argument("--no-llm", action="store_true")
    ap.add_argument("--config", default="configs/pipeline.yaml")
    args = ap.parse_args()

    cfg = yaml.safe_load((ROOT / args.config).read_text())
    results_dir = ROOT / cfg["paths"]["results"]
    files = [results_dir / "sites" / f"{s}.json" for s in args.sites] or sorted((results_dir / "sites").glob("*.json"))
    out_dir = results_dir / "reports"
    out_dir.mkdir(parents=True, exist_ok=True)

    rcfg = cfg["report"]
    if not args.no_llm:
        print(f"explanations by {rcfg.get('provider', 'ollama')}:{rcfg['llm_model']}")
    for path in files:
        result = json.loads(path.read_text(encoding="utf-8"))
        md = write_report(result, use_llm=not args.no_llm, provider=rcfg.get("provider", "ollama"),
                          model=rcfg["llm_model"])
        out = out_dir / f"{result['site']}.md"
        out.write_text(md, encoding="utf-8")
        fell_back = "LLM explanations unavailable" in md
        print(f"{result['site']:24s} {result['status']:10s} -> {out.relative_to(ROOT)}"
              + ("   (rule-based wording: LLM call failed)" if fell_back and not args.no_llm else ""))


if __name__ == "__main__":
    main()
