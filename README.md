# Policy vs. Practice

Detect contradictions between what a website's privacy policy claims about third-party
sharing and the trackers the site actually loads.

## Layout

```
configs/                 training + pipeline settings
data/
  raw/                   OPP-115, Tracker Radar (downloaded, gitignored)
  processed/             OPP-115 splits (65/10/40 by policy)
  crawls/ policies/      crawler output
  labels/                our hand labels (committed)
models/                  fine-tuned checkpoints (gitignored)
notebooks/               Colab training notebooks
src/policy_practice/
  data/                  OPP-115 loading + splits
  models/                PrivBERT fine-tuning, thresholds, inference
  claims/                Track A: segmentation, certainty rules, claim building
  crawler/               Track B: Playwright crawl, policy fetch
  trackers/              Tracker Radar lookup
  matching/              rule-based verdicts
  report/                LLM report writer
  baseline/              LLM baseline
  evaluation/            metrics
  pipeline.py            end-to-end for one site
scripts/                 CLI entry points
results/                 metrics, reports, figures
tests/
```

## Setup

```
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
pip install -e .
playwright install chromium
```
