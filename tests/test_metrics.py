"""Metric definitions on tiny hand-checked examples."""
import numpy as np
import pytest

from policy_practice.evaluation.metrics import (bootstrap_ci, cohen_kappa, flag_precision, macro_f1,
                                                paired_bootstrap)


def test_macro_f1_skips_absent_labels_and_polarity_averages_both_classes():
    y = np.array([[1, 0], [0, 0], [1, 0]])
    pred = np.array([[1, 1], [0, 0], [0, 0]])
    assert macro_f1("category", y, pred) == pytest.approx(2 / 3)  # label 2 never occurs: ignored
    yp, pp = np.array([[1], [0], [0], [0]]), np.array([[1], [1], [0], [0]])
    # Does Not: P=1/2 R=1 -> 2/3; Does: P=1 R=2/3 -> 4/5
    assert macro_f1("polarity", yp, pp) == pytest.approx((2 / 3 + 4 / 5) / 2)


def test_bootstrap_is_degenerate_for_perfect_predictions():
    y = np.array([[1, 0], [0, 1], [1, 1], [0, 1]])
    assert bootstrap_ci("category", y, y, ["a", "a", "b", "b"], n=50) == (1.0, 1.0)
    d = paired_bootstrap("category", y, y, 1 - y, ["a", "a", "b", "b"], n=50)
    assert d["diff"] == 1.0 and d["p_not_better"] == 0.0


def test_cohen_kappa():
    assert cohen_kappa(["c", "i", "c", "i"], ["c", "i", "c", "i"]) == 1.0
    assert cohen_kappa(["c", "c", "i", "i"], ["c", "i", "c", "i"]) == 0.0
    assert cohen_kappa(["c", "c"], ["c", "c"]) is None  # chance agreement is 1: undefined


def test_flag_precision_ignores_unsure_and_blank():
    rows = [{"a": "correct"}, {"a": "Incorrect"}, {"a": "unsure"}, {"a": ""}, {"a": "correct"}]
    p = flag_precision(rows, "a")
    assert p["precision"] == pytest.approx(2 / 3) and p["unsure"] == 1 and p["n_missing"] == 1
