"""Compute all metrics (models, baseline, certainty rules, full pipeline). Test sets used once.

    python scripts/evaluate.py            # first and only test run; refuses if results exist
    python scripts/evaluate.py --flags    # flag precision + kappa only (no test set; rerun freely)
    python scripts/evaluate.py --again    # rerun the test evaluation anyway (say so in the report)

Test evaluation (OPP-115 test split, 40 policies), for PrivBERT and every LLM baseline in
results/baseline/. Every decision threshold was tuned on validation: PrivBERT's in
models/<task>/meta.json (notebook 02), the LLMs' in results/baseline/<system>/meta.json
(notebook 03). Nothing here is tuned. The LLM test scores were computed by notebook 03 and are
only read here; PrivBERT runs on the test texts now.

Writes results/metrics/:
  test_scores.csv      system x task: macro F1 with a 95% interval (policies resampled)
  test_per_label.csv   per-label F1 and support
  test_vs_privbert.csv paired bootstrap: each LLM minus PrivBERT, per task
  test_speed.csv       seconds per test policy
  test_run.json        when the test set was used, and with what
  flags.json           flag precision per annotator and Cohen's kappa (when annotated)
"""
import argparse
import csv
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from policy_practice.evaluation.metrics import (bootstrap_ci, cohen_kappa, flag_precision,  # noqa: E402
                                                macro_f1, paired_bootstrap, per_label_f1)

DATA = ROOT / "data/processed/opp115"
BASELINE = ROOT / "results/baseline"
OUT = ROOT / "results/metrics"
TASKS = ["category", "polarity", "purpose"]
N_BOOT = 1000


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_split(task, split):
    keep = set(json.loads((DATA / "splits.json").read_text(encoding="utf-8"))[split])
    return [r for r in read_jsonl(DATA / f"{task}.jsonl") if r["policy_id"] in keep]


def targets(task, records, cols):
    if task == "polarity":
        return np.array([[r["label"] == "Does Not"] for r in records], dtype=int)
    return np.array([[c in r["labels"] for c in cols] for r in records], dtype=int)


def privbert_test(task, texts, cols):
    """(P matrix in `cols` order, thresholds, seconds) for the fine-tuned model on the test texts."""
    import torch
    from policy_practice.models.predict import Classifier
    clf = Classifier(ROOT / "models" / task)
    clf.predict_proba(texts[:32])  # warm-up, so CUDA start-up is not timed (as in notebook 03)
    if clf.device.type == "cuda":
        torch.cuda.synchronize()
    t0 = time.time()
    probs = clf.predict_proba(texts)
    if clf.device.type == "cuda":
        torch.cuda.synchronize()
    seconds = time.time() - t0
    if task == "polarity":  # argmax over Does / Does Not == P(Does Not) >= 0.5
        return probs[:, [clf.labels.index("Does Not")]], np.array([0.5]), seconds
    order = [clf.labels.index(c) for c in cols]
    return probs[:, order], np.array(clf.thresholds)[order], seconds


def evaluate_models():
    systems = sorted(p.name for p in BASELINE.iterdir() if (p / "meta.json").exists())
    metas = {s: json.loads((BASELINE / s / "meta.json").read_text(encoding="utf-8")) for s in systems}
    n_policies = len(json.loads((DATA / "splits.json").read_text(encoding="utf-8"))["test"])
    scores, per_label, versus, speed = [], [], [], {"privbert": 0.0}

    for task in TASKS:
        cols = list(metas[systems[0]]["questions"][task]) if task != "polarity" else ["Does Not"]
        records = load_split(task, "test")
        y = targets(task, records, cols)
        groups = [r["policy_id"] for r in records]
        print(f"{task}: {len(records)} test examples from {len(set(groups))} policies")

        preds = {}
        probs, thr, seconds = privbert_test(task, [r["text"] for r in records], cols)
        preds["privbert"] = (probs >= thr[None, :]).astype(int)
        speed["privbert"] += seconds
        for s in systems:
            z = np.load(BASELINE / s / f"{task}_test.npz")
            if z["probs"].shape[0] != len(records):
                sys.exit(f"{s}/{task}_test.npz has {z['probs'].shape[0]} rows, expected {len(records)}")
            t = metas[s]["thresholds"][task]
            assert list(t) == (cols if task != "polarity" else ["Does Not"]), f"{s}: column order differs"
            preds[s] = (z["probs"] >= np.array(list(t.values()))[None, :]).astype(int)

        for s, pred in preds.items():
            low, high = bootstrap_ci(task, y, pred, groups, n=N_BOOT)
            scores.append({"system": s, "task": task, "macro_f1": round(macro_f1(task, y, pred), 4),
                           "ci_low": round(low, 4), "ci_high": round(high, 4), "n": len(records)})
            if task == "polarity":
                labels = {"Does": per_label_f1(1 - y, 1 - pred, ["Does"])["Does"],
                          "Does Not": per_label_f1(y, pred, ["Does Not"])["Does Not"]}
                support = {"Does": int((1 - y).sum()), "Does Not": int(y.sum())}
            else:
                labels = per_label_f1(y, pred, cols)
                support = dict(zip(cols, y.sum(axis=0).astype(int).tolist()))
            per_label += [{"system": s, "task": task, "label": l, "f1": round(f, 4), "support": support[l]}
                          for l, f in labels.items()]
            if s != "privbert":
                d = paired_bootstrap(task, y, pred, preds["privbert"], groups, n=N_BOOT)
                versus.append({"system": s, "task": task, **{k: round(v, 4) for k, v in d.items()}})

    for s in systems:
        speed[s] = metas[s]["test_seconds"]
    speed_rows = [{"system": s, "seconds_total": round(v, 1), "seconds_per_policy": round(v / n_policies, 2)}
                  for s, v in speed.items()]
    return systems, scores, per_label, versus, speed_rows


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def evaluate_flags():
    path = ROOT / "data/labels/flag_verification.csv"
    if not path.exists():
        print("flags: no data/labels/flag_verification.csv yet (run scripts/run_all_sites.py)")
        return
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    out = {"n_flags": len(rows), "by_verdict": {}}
    for col in ("annotator_a", "annotator_b"):
        out[col] = flag_precision(rows, col)
    for verdict in sorted({r["verdict"] for r in rows}):
        sub = [r for r in rows if r["verdict"] == verdict]
        out["by_verdict"][verdict] = {c: flag_precision(sub, c) for c in ("annotator_a", "annotator_b")}
    both = [r for r in rows if r["annotator_a"].strip() and r["annotator_b"].strip()]
    out["n_both_annotated"] = len(both)
    if both:
        a = [r["annotator_a"].strip().lower() for r in both]
        b = [r["annotator_b"].strip().lower() for r in both]
        out["agreement"] = sum(x == y for x, y in zip(a, b)) / len(both)
        out["cohen_kappa"] = cohen_kappa(a, b)
        agreed = [x for x, y in zip(a, b) if x == y and x in ("correct", "incorrect")]
        out["precision_where_annotators_agree"] = (agreed.count("correct") / len(agreed)) if agreed else None
    (OUT / "flags.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    if not both:
        print(f"flags: {len(rows)} flags, none annotated by both annotators yet -> results/metrics/flags.json")
    else:
        k = out["cohen_kappa"]
        print(f"flags: {len(both)}/{len(rows)} annotated by both; agreement {out['agreement']:.0%}, "
              f"kappa {'undefined' if k is None else f'{k:.2f}'}; precision A {out['annotator_a']['precision']}, "
              f"B {out['annotator_b']['precision']}")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("--flags", action="store_true", help="only flag precision and kappa")
    ap.add_argument("--again", action="store_true", help="rerun the test evaluation even if it was done")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    if not args.flags:
        marker = OUT / "test_run.json"
        if marker.exists() and not args.again:
            sys.exit(f"The test set was already evaluated ({json.loads(marker.read_text())['when']}). "
                     "Results are in results/metrics/. Use --again only if you must, and report it.")
        systems, scores, per_label, versus, speed = evaluate_models()
        write_csv(OUT / "test_scores.csv", scores)
        write_csv(OUT / "test_per_label.csv", per_label)
        write_csv(OUT / "test_vs_privbert.csv", versus)
        write_csv(OUT / "test_speed.csv", speed)
        runs = json.loads(marker.read_text())["runs"] if marker.exists() else []
        when = datetime.now(timezone.utc).isoformat(timespec="seconds")
        marker.write_text(json.dumps({"when": when, "runs": runs + [when], "systems": ["privbert", *systems],
                                      "bootstrap_resamples": N_BOOT}, indent=2), encoding="utf-8")
        print("\nTest macro F1 (95% interval, policies resampled):")
        for task in TASKS:
            print(f"  {task}")
            for r in sorted((r for r in scores if r["task"] == task), key=lambda r: -r["macro_f1"]):
                print(f"    {r['system']:26s} {r['macro_f1']:.3f}  [{r['ci_low']:.3f}, {r['ci_high']:.3f}]")
    evaluate_flags()


if __name__ == "__main__":
    main()
