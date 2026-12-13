"""Figures from results/metrics/ (written by scripts/evaluate.py). Reads results only; rerun freely.

    python scripts/plot_metrics.py   # -> results/figures/test_macro_f1.png
"""
import csv
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
METRICS, FIG = ROOT / "results/metrics", ROOT / "results/figures"

# Same model identity as notebook 03's figures: one hue per model; few-shot = diamond marker.
SYSTEMS = ["privbert", "qwen2.5-7b-4bit-fewshot", "qwen2.5-7b-4bit", "qwen2.5-1.5b-fewshot", "qwen2.5-1.5b"]
NAMES = {"privbert": "PrivBERT (fine-tuned)", "qwen2.5-7b-4bit-fewshot": "Qwen2.5-7B few-shot",
         "qwen2.5-7b-4bit": "Qwen2.5-7B zero-shot", "qwen2.5-1.5b-fewshot": "Qwen2.5-1.5B few-shot",
         "qwen2.5-1.5b": "Qwen2.5-1.5B zero-shot"}
COLORS = {"privbert": "#257de0", "qwen2.5-7b-4bit-fewshot": "#f47230", "qwen2.5-7b-4bit": "#f47230",
          "qwen2.5-1.5b-fewshot": "#00b894", "qwen2.5-1.5b": "#00b894"}
MARKERS = {s: ("D" if s.endswith("fewshot") else "o") for s in SYSTEMS}
TASKS = [("category", "Category (10 labels)", (0.30, 0.70)),
         ("polarity", "Polarity (Does / Does Not)", (0.55, 0.95)),
         ("purpose", "Sharing purpose (5 labels)", (0.30, 0.70))]   # equal 0.4 spans: same scale
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"


def main():
    rows = list(csv.DictReader(open(METRICS / "test_scores.csv", encoding="utf-8")))
    score = {(r["system"], r["task"]): r for r in rows}
    speed = {r["system"]: float(r["seconds_per_policy"])
             for r in csv.DictReader(open(METRICS / "test_speed.csv", encoding="utf-8"))}

    plt.rcParams.update({"font.size": 10, "axes.edgecolor": AXIS, "axes.labelcolor": INK2,
                         "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
                         "axes.spines.right": False, "savefig.dpi": 200, "savefig.bbox": "tight"})
    fig, axes = plt.subplots(1, 3, figsize=(12.5, 3.9), sharey=True)
    ys = list(range(len(SYSTEMS)))[::-1]
    for ax, (task, title, xlim) in zip(axes, TASKS):
        ref = float(score[("privbert", task)]["macro_f1"])
        ax.axvline(ref, color=AXIS, lw=1, ls=(0, (3, 3)), zorder=0)
        for y, s in zip(ys, SYSTEMS):
            r = score[(s, task)]
            m, lo, hi = float(r["macro_f1"]), float(r["ci_low"]), float(r["ci_high"])
            ax.plot([lo, hi], [y, y], color=COLORS[s], lw=2, solid_capstyle="round", zorder=2)
            ax.scatter([m], [y], s=64 if MARKERS[s] == "o" else 54, marker=MARKERS[s], color=COLORS[s],
                       edgecolor="white", linewidth=1.5, zorder=3)
            ax.text(hi + 0.008, y, f"{m:.2f}", va="center", ha="left", fontsize=9, color=INK)
        ax.set_xlim(*xlim)
        ax.set_title(title, loc="left", fontsize=10.5, color=INK, pad=8)
        ax.grid(axis="x", color=GRID, lw=0.8)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        ax.set_xlabel("macro F1")
    axes[0].set_yticks(ys)
    axes[0].set_yticklabels([f"{NAMES[s]}\n{speed[s]:.2g} s / policy" for s in SYSTEMS], color=INK)
    fig.suptitle("Fine-tuned PrivBERT matches or beats every LLM baseline on the OPP-115 test set, "
                 "at a fraction of the time", x=0.005, ha="left", fontsize=12.5, color=INK, y=1.04)
    fig.text(0.005, 0.965, "Macro F1 on 40 held-out policies; bars are 95% intervals from resampling policies. "
             "Dashed line: PrivBERT. All thresholds tuned on validation only. Diamonds = few-shot.",
             ha="left", fontsize=9, color=INK2)
    FIG.mkdir(parents=True, exist_ok=True)
    out = FIG / "test_macro_f1.png"
    fig.savefig(out)
    print(f"saved {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
