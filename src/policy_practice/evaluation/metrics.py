"""Per-label + macro F1, bootstrap confidence intervals, flag precision, inter-annotator agreement (Cohen's kappa).

Label matrices are 0/1 arrays [n_examples, n_labels]. Polarity is one column: 1 = "Does Not".
"""
import numpy as np
from sklearn.metrics import f1_score


def macro_f1(task: str, y, pred) -> float:
    """Same definition as notebooks/03: polarity is macro F1 over Does / Does Not; multi-label tasks
    average per-label F1 over labels that occur in y (an absent label has no defined F1)."""
    y, pred = np.asarray(y), np.asarray(pred)
    if task == "polarity":
        return float(f1_score(y[:, 0], pred[:, 0], average="macro", zero_division=0))
    present = np.where(y.sum(axis=0) > 0)[0]
    return float(f1_score(y[:, present], pred[:, present], average="macro", zero_division=0))


def per_label_f1(y_true, y_pred, labels) -> dict[str, float]:
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    return {l: float(f1_score(y_true[:, j], y_pred[:, j], zero_division=0)) for j, l in enumerate(labels)}


def bootstrap_ci(task: str, y, pred, groups, n: int = 1000, seed: int = 0, alpha: float = 0.05):
    """(low, high) of macro F1 when whole policies are resampled with replacement.

    Resampling policies, not sentences, because sentences of one policy are not independent:
    the interval then reflects how much the score depends on which policies were in the test set."""
    y, pred, groups = np.asarray(y), np.asarray(pred), np.asarray(groups)
    ids = np.unique(groups)
    rows = {g: np.where(groups == g)[0] for g in ids}
    rng = np.random.default_rng(seed)
    scores = []
    for _ in range(n):
        idx = np.concatenate([rows[g] for g in rng.choice(ids, size=len(ids), replace=True)])
        scores.append(macro_f1(task, y[idx], pred[idx]))
    return float(np.quantile(scores, alpha / 2)), float(np.quantile(scores, 1 - alpha / 2))


def paired_bootstrap(task: str, y, pred_a, pred_b, groups, n: int = 1000, seed: int = 0) -> dict:
    """Macro F1 difference a - b on the same resampled policies: mean, 95% interval, and the share
    of resamples where a does not beat b (a one-sided p-value for "a is better")."""
    y, pred_a, pred_b, groups = map(np.asarray, (y, pred_a, pred_b, groups))
    ids = np.unique(groups)
    rows = {g: np.where(groups == g)[0] for g in ids}
    rng = np.random.default_rng(seed)
    diffs = []
    for _ in range(n):
        idx = np.concatenate([rows[g] for g in rng.choice(ids, size=len(ids), replace=True)])
        diffs.append(macro_f1(task, y[idx], pred_a[idx]) - macro_f1(task, y[idx], pred_b[idx]))
    diffs = np.array(diffs)
    return {"diff": float(macro_f1(task, y, pred_a) - macro_f1(task, y, pred_b)),
            "low": float(np.quantile(diffs, 0.025)), "high": float(np.quantile(diffs, 0.975)),
            "p_not_better": float((diffs <= 0).mean())}


def weighted_report(gold, pred, weights, classes) -> dict:
    """Accuracy and per-class precision / recall / F1 from a weighted confusion matrix.

    With a stratified sample, weight = (stratum size / sentences sampled from it); the result then
    estimates the scores over the whole population, not the over-sampled rare classes."""
    idx = {c: i for i, c in enumerate(classes)}
    m = np.zeros((len(classes), len(classes)))
    for g, p, w in zip(gold, pred, weights):
        m[idx[g], idx[p]] += w
    out = {"accuracy": float(np.trace(m) / m.sum()) if m.sum() else None, "per_class": {}}
    for c, i in idx.items():
        tp, col, row = m[i, i], m[:, i].sum(), m[i, :].sum()
        p = tp / col if col else None
        r = tp / row if row else None
        f = 2 * p * r / (p + r) if p and r else (0.0 if p is not None and r is not None else None)
        out["per_class"][c] = {"precision": p, "recall": r, "f1": f}
    return out


VERIFY_VALUES = {"correct", "incorrect", "unsure"}


def flag_precision(verified_flags, column: str) -> dict:
    """Precision of contradiction flags from one annotator's column: correct / (correct + incorrect).
    "unsure" rows are counted separately and left out of the ratio."""
    vals = [(r.get(column) or "").strip().lower() for r in verified_flags]
    n = {v: vals.count(v) for v in VERIFY_VALUES}
    judged = n["correct"] + n["incorrect"]
    return {"precision": n["correct"] / judged if judged else None, "n_judged": judged, **n,
            "n_missing": sum(v not in VERIFY_VALUES for v in vals)}


def cohen_kappa(a, b) -> float | None:
    """Cohen's kappa between two annotators' labels for the same items (None if undefined)."""
    a, b = list(a), list(b)
    if not a or len(a) != len(b):
        raise ValueError("kappa needs two equally long, non-empty label lists")
    cats = sorted(set(a) | set(b))
    p_o = sum(x == y for x, y in zip(a, b)) / len(a)
    p_e = sum((a.count(c) / len(a)) * (b.count(c) / len(b)) for c in cats)
    return None if p_e == 1 else (p_o - p_e) / (1 - p_e)
