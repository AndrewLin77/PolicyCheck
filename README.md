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
  data/                  OPP-115 loading, datasets, by-policy splits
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

## Data prep

Download OPP-115 from usableprivacy.org and unzip it into `data/raw/opp115/` (so that
`data/raw/opp115/OPP-115/sanitized_policies/` exists), then:

```
python scripts/prepare_opp115.py
```

This writes `category.jsonl`, `polarity.jsonl`, `purpose.jsonl` and `splits.json` to
`data/processed/opp115/`. `splits.json` (65/10/40 by policy, seed 42) is created once and
reused. Commit it so both teammates train and test on the same policies.

## Crawler (Track B)

```
python scripts/crawl.py https://www.bbc.co.uk
python scripts/crawl.py --sites data/labels/sites.csv     # needs a `url` column; optional `policy_url`
```

For each site, a fresh headless Chromium loads the homepage and up to 3 internal pages
(one per site section, skipping login, legal and download links). The crawler waits for
the network to settle, scrolls once, and waits `dwell_ms` more. It never clicks, so only
the pre-consent state is observed. It writes:

- `data/crawls/<site>.json`: every third-party request (eTLD+1 differs from the site's) with
  the page it came from, every cookie (no values) flagged first/third party, and the
  detected policy URL, homepage status and errors.
- `data/policies/<site>.html`: the rendered policy page, fetched in a separate browser
  context so it does not add to the observed traffic.

`<site>` is the registrable domain of the URL you gave, even if the site redirects
(bbc.co.uk → bbc.com; both count as first party). Same-owner domains such as bbci.co.uk
still show up as third party; Tracker Radar's owner field separates them later.

If bot protection serves a challenge page (e.g. nytimes.com → DataDome), the crawl is
marked `"blocked": true` and the script exits non-zero. Don't use these crawls: they show
the bot wall, not the site. Pick another site. If the policy link isn't found, give it
with `--policy-url` or a `policy_url` column.
