"""Process raw OPP-115 into datasets + a fixed by-policy split under data/processed/opp115/.

Usage:
    python scripts/prepare_opp115.py
    python scripts/prepare_opp115.py --resplit     # only if you really mean to change the test set

Outputs: category.jsonl, polarity.jsonl, purpose.jsonl, splits.json
"""
import argparse
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from policy_practice.data import opp115  # noqa: E402
from policy_practice.data.splits import (  # noqa: E402
    SPLITS, filter_split, load_splits, save_splits, split_by_policy,
)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="data/raw/opp115/OPP-115")
    ap.add_argument("--out", default="data/processed/opp115")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--min-annotators", type=int, default=2,
                    help="annotators needed for a paragraph category label (2 = majority)")
    ap.add_argument("--resplit", action="store_true",
                    help="overwrite an existing splits.json")
    args = ap.parse_args()
    out = Path(args.out)

    policies = opp115.load_raw(args.raw)
    print(f"loaded {len(policies)} policies, "
          f"{sum(len(p.segments) for p in policies)} segments, "
          f"{sum(len(p.annotations) for p in policies)} annotations")

    splits_path = out / "splits.json"
    if splits_path.exists() and not args.resplit:
        splits = load_splits(splits_path)
        print(f"using existing {splits_path}")
    else:
        splits = split_by_policy([p.policy_id for p in policies], seed=args.seed)
        save_splits(splits, splits_path, args.seed)
        print(f"wrote {splits_path}")

    datasets = {
        "category": opp115.build_category_dataset(policies, args.min_annotators),
        "polarity": opp115.build_polarity_dataset(policies),
        "purpose": opp115.build_purpose_dataset(policies),
    }
    for name, records in datasets.items():
        opp115.write_jsonl(records, out / f"{name}.jsonl")
        print(f"\n{name}: {len(records)} records -> {out / (name + '.jsonl')}")
        for split in SPLITS:
            part = filter_split(records, splits, split)
            if name == "polarity":
                counts = Counter(r["label"] for r in part)
            else:
                counts = Counter(l for r in part for l in r["labels"])
                counts["<none>"] = sum(1 for r in part if not r["labels"])
            print(f"  {split:5s} n={len(part):5d}  " +
                  ", ".join(f"{k}={v}" for k, v in counts.most_common()))


if __name__ == "__main__":
    main()
