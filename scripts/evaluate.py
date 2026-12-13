"""Compute all metrics (models, baseline, certainty rules, full pipeline). Test sets used once.

    python scripts/evaluate.py            # first and only test run; refuses if results exist
    python scripts/evaluate.py --flags    # flag precision only (no test set; rerun freely)
    python scripts/evaluate.py --certainty  # certainty rules + polarity model vs. hand labels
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
  flags.json           flag precision (one annotator)
"""
import argparse
import csv
import json
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from policy_practice.evaluation.metrics import (bootstrap_ci, flag_precision, macro_f1,  # noqa: E402
                                                paired_bootstrap, per_label_f1,
                                                weighted_report)

DATA = ROOT / "data/processed/opp115"
BASELINE = ROOT / "results/baseline"
OUT = ROOT / "results/metrics"
TASKS = ["category", "polarity", "purpose"]
N_BOOT = 1000


def read_jsonl(path):
    with open(path, encoding="utf-8-sig") as f:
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
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def evaluate_flags():
    path = ROOT / "data/labels/flag_verification.csv"
    if not path.exists():
        print("flags: no data/labels/flag_verification.csv yet (run scripts/run_all_sites.py)")
        return
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    out = {"n_flags": len(rows), "annotators": 1, "overall": flag_precision(rows, "check"), "by_verdict": {}}
    for verdict in sorted({r["verdict"] for r in rows}):
        out["by_verdict"][verdict] = flag_precision([r for r in rows if r["verdict"] == verdict], "check")
    # Flags where the crawl saw data reach the trackers (a user ID or a cookie sync), not just a load.
    with_id = [r for r in rows if "received a user ID" in (r.get("evidence") or "")]
    out["with_identifier_evidence"] = {
        "flags": len(with_id),
        "correct_flags": sum((r.get("check") or "").strip().lower() == "correct" for r in with_id),
        "correct_flags_total": sum((r.get("check") or "").strip().lower() == "correct" for r in rows)}
    (OUT / "flags.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    e = out["with_identifier_evidence"]
    print(f"flags: {e['flags']}/{len(rows)} have a tracker seen receiving a user ID "
          f"({e['correct_flags']} of the {e['correct_flags_total']} checked-correct ones)")
    o = out["overall"]
    print(f"flags: {len(rows) - o['n_missing']}/{len(rows)} checked; precision {o['precision']} "
          f"({o['correct']} correct, {o['incorrect']} incorrect, {o['unsure']} unsure) -> results/metrics/flags.json")


CERTAINTY_CLASSES = ["definite", "hedged", "vague"]


def evaluate_certainty():
    """Certainty rules and the polarity model vs. the hand labels in data/labels/certainty_labels.csv."""
    labels = ROOT / "data/labels"
    key_path = labels / "certainty_key.csv"
    if not key_path.exists():
        print("certainty: no sheet yet (python scripts/make_label_sheet.py)")
        return
    key = {r["id"]: r for r in csv.DictReader(open(key_path, encoding="utf-8-sig"))}

    def read_sheet(path):
        out = {}
        for r in csv.DictReader(open(path, encoding="utf-8-sig")):
            pol, cert = (r["polarity"] or "").strip().lower(), (r["certainty"] or "").strip().lower()
            out[r["id"]] = {"polarity": pol, "certainty": "" if pol == "n/a" else cert}
        return out

    def done(lab) -> bool:  # a complete, valid label (typos count as not done, and are reported)
        return lab["polarity"] == "n/a" or (lab["polarity"] in ("does", "does not")
                                            and lab["certainty"] in CERTAINTY_CLASSES)

    sheet = read_sheet(labels / "certainty_labels.csv")
    bad = [i for i, l in sheet.items() if (l["polarity"] or l["certainty"]) and not done(l)]
    if bad:
        print(f"certainty: {len(bad)} rows have values outside the allowed labels, skipped: {', '.join(bad[:10])}")
    out = {"n_sample": len(key), "annotators": 1}

    # The sheet was drafted by an LLM and then reviewed: report how many labels the review changed.
    draft_path = labels / "certainty_labels_claude_draft.csv"
    if draft_path.exists():
        draft = read_sheet(draft_path)
        changed = sorted(i for i, d in draft.items() if sheet.get(i) != d)
        out["llm_draft"] = {"drafted": len(draft), "changed_in_review": len(changed), "changed_ids": changed}
        print(f"certainty: labels drafted by an LLM; the review changed {len(changed)} of {len(draft)} (report this)")

    gold = {i: l for i, l in sheet.items() if i in key and done(l)}
    out["n_gold"] = len(gold)
    if not gold:
        (OUT / "certainty.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
        print(f"certainty: no labels yet (0/{len(key)}) -> results/metrics/certainty.json")
        return

    # Sampling weights: each stratum stands for (weight x sentences sampled) sentences of the
    # population; spread that over the sentences labeled so far, so a partial sheet stays unbiased.
    sampled, labeled = Counter(r["stratum"] for r in key.values()), Counter(key[i]["stratum"] for i in gold)
    stratum_size = {s: float(next(r["weight"] for r in key.values() if r["stratum"] == s)) * n
                    for s, n in sampled.items()}
    weight = {i: stratum_size[key[i]["stratum"]] / labeled[key[i]["stratum"]] for i in gold}

    ids = sorted(gold)
    w = [weight[i] for i in ids]
    out["share_not_a_claim"] = sum(wi for i, wi in zip(ids, w) if gold[i]["polarity"] == "n/a") / sum(w)
    claims = [i for i in ids if gold[i]["polarity"] != "n/a"]
    cw = [weight[i] for i in claims]
    out["certainty_rules"] = weighted_report([gold[i]["certainty"] for i in claims],
                                             [key[i]["rule_certainty"] for i in claims], cw, CERTAINTY_CLASSES)
    out["polarity_model"] = weighted_report([gold[i]["polarity"] for i in claims],
                                            [key[i]["model_polarity"].lower() for i in claims], cw,
                                            ["does", "does not"])
    out["confusion_certainty_unweighted"] = {
        g: {p: sum(gold[i]["certainty"] == g and key[i]["rule_certainty"] == p for i in claims)
            for p in CERTAINTY_CLASSES} for g in CERTAINTY_CLASSES}
    (OUT / "certainty.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    def fmt(x):
        return "-" if x is None else f"{x:.2f}"
    cr, pm = out["certainty_rules"], out["polarity_model"]
    print(f"certainty: {len(gold)}/{len(key)} sentences labeled ({len(claims)} claims, "
          f"{out['share_not_a_claim']:.0%} of sentences not a data-practice claim, weighted)")
    print(f"  certainty rules: accuracy {fmt(cr['accuracy'])}; F1 "
          + ", ".join(f"{c} {fmt(v['f1'])}" for c, v in cr["per_class"].items()))
    print(f"  polarity model:  accuracy {fmt(pm['accuracy'])}; 'Does Not' precision "
          f"{fmt(pm['per_class']['does not']['precision'])}, recall {fmt(pm['per_class']['does not']['recall'])}")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("--flags", action="store_true", help="only flag precision")
    ap.add_argument("--certainty", action="store_true", help="only certainty rules / polarity vs. hand labels")
    ap.add_argument("--again", action="store_true", help="rerun the test evaluation even if it was done")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    if args.certainty:
        evaluate_certainty()
        return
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
