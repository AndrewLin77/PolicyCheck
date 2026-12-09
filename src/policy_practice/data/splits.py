"""Split OPP-115 by policy (not paragraph) to avoid leakage: 65 train / 10 val / 40 test.

The split is saved once to data/processed/opp115/splits.json and reused by every model and
the LLM baseline, so all comparisons use the same 40 test policies.
"""
import json
import random
from pathlib import Path

N_TRAIN, N_VAL, N_TEST = 65, 10, 40
SPLITS = ("train", "val", "test")


def split_by_policy(policy_ids: list[str], seed: int = 42) -> dict[str, list[str]]:
    ids = sorted(set(policy_ids), key=int)
    if len(ids) != N_TRAIN + N_VAL + N_TEST:
        raise ValueError(f"expected {N_TRAIN + N_VAL + N_TEST} policies, got {len(ids)}")
    random.Random(seed).shuffle(ids)
    return {
        "train": sorted(ids[:N_TRAIN], key=int),
        "val": sorted(ids[N_TRAIN: N_TRAIN + N_VAL], key=int),
        "test": sorted(ids[N_TRAIN + N_VAL:], key=int),
    }


def save_splits(splits: dict[str, list[str]], path: str | Path, seed: int) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"seed": seed, **splits}, indent=2), encoding="utf-8")


def load_splits(path: str | Path) -> dict[str, list[str]]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return {s: data[s] for s in SPLITS}


def filter_split(records: list[dict], splits: dict[str, list[str]], split: str) -> list[dict]:
    keep = set(splits[split])
    return [r for r in records if r["policy_id"] in keep]
