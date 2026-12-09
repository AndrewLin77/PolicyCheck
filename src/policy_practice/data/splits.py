"""Split OPP-115 by policy (not paragraph) to avoid leakage: 65 train / 10 val / 40 test."""

N_TRAIN, N_VAL, N_TEST = 65, 10, 40


def split_by_policy(policy_ids: list[str], seed: int = 42) -> dict[str, list[str]]:
    raise NotImplementedError
