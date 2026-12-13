"""Sample policy sentences for hand-labeling polarity and certainty (one annotator).

    python scripts/make_label_sheet.py          # refuses to overwrite a sheet that exists

Sentences come from the claims in results/sites/*.json (Third Party Sharing sentences of the
crawled policies, deduplicated). Plain random sampling would give ~7 vague and ~6 "Does Not"
sentences out of 120, so the sample is stratified on what the system predicted: 6 cells
(rule certainty x model polarity), 25 sentences each (all of a cell if it has fewer), at most
3 per site. Each sentence carries a weight = cell size / sentences sampled from the cell, so
scripts/evaluate.py --certainty can estimate accuracy over all sentences, not just the sample.

Writes data/labels/:
  certainty_labels.csv
      what the annotator fills in: polarity, certainty, notes.
  certainty_key.csv
      the system's answers and the sampling weights. The annotator must not open it until done.
See data/labels/LABELING.md for the label definitions.
"""
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABELS = ROOT / "data/labels"
SEED, PER_CELL, PER_SITE = 354, 25, 3
SHEET_COLUMNS = ["id", "site", "sentence", "context", "polarity", "certainty", "notes"]


def main():
    out = {k: LABELS / f"certainty_{k}.csv" for k in ("labels", "key")}
    if any(p.exists() for p in out.values()):
        sys.exit("The label sheet already exists; it may hold annotations. Delete it by hand to resample.")

    pool, seen = defaultdict(list), set()
    for f in sorted((ROOT / "results/sites").glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        if r["status"] != "ok":
            continue
        paragraphs = {p["idx"]: p["text"] for p in r.get("policy", {}).get("sharing_paragraphs", [])}
        for c in r.get("claims", []):
            key = " ".join(c["sentence"].lower().split())
            if key in seen:
                continue
            seen.add(key)
            pool[(c["certainty"], c["polarity"])].append({
                "site": r["site"], "sentence": c["sentence"],
                "context": " ".join(paragraphs.get(c["paragraph_idx"], "").split())[:700],
                "rule_certainty": c["certainty"], "rule_cues": json.dumps(c.get("cues", {})),
                "has_exception": c["has_exception"], "model_polarity": c["polarity"],
                "p_does_not": c.get("polarity_prob")})

    rng = random.Random(SEED)
    sample = []
    for cell in sorted(pool):
        items = pool[cell][:]
        rng.shuffle(items)
        per_site, picked = defaultdict(int), []
        for it in items:
            if len(picked) == PER_CELL:
                break
            if per_site[it["site"]] < PER_SITE:
                per_site[it["site"]] += 1
                picked.append(it)
        for it in picked:
            it.update(stratum=f"{cell[0]}/{cell[1]}", weight=round(len(pool[cell]) / len(picked), 4))
        sample += picked
        print(f"  {cell[0]:9s} {cell[1]:8s} {len(picked):3d} sampled of {len(pool[cell]):5d}")

    rng.shuffle(sample)
    for i, it in enumerate(sample, 1):
        it["id"] = f"s{i:03d}"
    with open(out["labels"], "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=SHEET_COLUMNS)
        w.writeheader()
        w.writerows({k: it.get(k, "") if k in ("id", "site", "sentence", "context") else "" for k in SHEET_COLUMNS}
                    for it in sample)
    key_cols = ["id", "stratum", "weight", "site", "sentence", "rule_certainty", "rule_cues",
                "has_exception", "model_polarity", "p_does_not"]
    with open(out["key"], "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=key_cols)
        w.writeheader()
        w.writerows({k: it[k] for k in key_cols if k in it} for it in sample)

    print(f"{len(sample)} sentences to label")
    for p in out.values():
        print(f"  wrote {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
