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
notebooks/               01_data_prep, 02_train_models, 03_llm_baseline
src/policy_practice/
  models/                predict.py: load trained models for the pipeline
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

## Data prep and training (notebooks)

1. Download OPP-115 from usableprivacy.org and unzip it into `data/raw/opp115/` (so that
   `data/raw/opp115/OPP-115/sanitized_policies/` exists).
2. Run `notebooks/01_data_prep.ipynb`. It writes `category.jsonl`, `polarity.jsonl`,
   `purpose.jsonl`, `labels.json` and `splits.json` to `data/processed/opp115/`.
   `splits.json` (65/10/40 by policy, seed 42) is created once and committed, so both
   teammates train and test on the same policies.
3. Run `notebooks/02_train_models.ipynb`. It trains the category, polarity and purpose
   models (settings in `configs/train.yaml`) and saves each best checkpoint plus
   `meta.json` to `models/<task>/`. Training never reads the test split.

4. Run `notebooks/03_llm_baseline.ipynb`. It scores the same tasks zero-shot with free local
   LLMs (Qwen2.5-7B-Instruct in 4-bit and Qwen2.5-1.5B-Instruct) by asking a Yes/No question
   per label, tunes thresholds on validation, and saves validation and test probabilities to
   `results/baseline/`. It needs a GPU with about 7 GB free and downloads about 18 GB of
   weights the first time; the full run takes about 20 minutes.

The pipeline loads a trained model with
`policy_practice.models.predict.Classifier("models/<task>")`.
