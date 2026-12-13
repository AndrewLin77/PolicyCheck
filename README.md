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
playwright install chromium     # fallback only: the crawler uses installed Google Chrome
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

4. Run `notebooks/03_llm_baseline.ipynb`. It scores the same tasks with free local LLMs
   (Qwen2.5-7B-Instruct in 4-bit and Qwen2.5-1.5B-Instruct) by asking a Yes/No question per
   label, both zero-shot and few-shot (a fixed set of up to 12 annotated training examples per
   task, shown before every text). It tunes thresholds on validation, saves validation and test
   probabilities to `results/baseline/<model>/` and `results/baseline/<model>-fewshot/`, and
   draws comparison figures into `results/figures/`. It needs a GPU with about 7 GB free and
   downloads about 18 GB of weights the first time; the full run takes about an hour at full
   GPU power (a laptop in a power-saving mode can be 4x slower). `COOLDOWN_SECONDS` pauses
   between runs to limit heat.

The pipeline loads a trained model with
`policy_practice.models.predict.Classifier("models/<task>")`.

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

## Tracker Radar lookup

`data/processed/tracker_radar/index_US.json` (in git, 4.5 MB) is a compact index of DuckDuckGo
Tracker Radar's US domains and their owners. It records the tracker-radar commit it was built
from. With it, a saved crawl turns into classified trackers:

```python
from policy_practice.crawler.crawl import CrawlResult
from policy_practice.trackers.tracker_radar import TrackerRadar, observed_trackers

radar = TrackerRadar("data/processed/tracker_radar/index_US.json")
summary = observed_trackers(CrawlResult.load("data/crawls/bbc.co.uk.json"), radar)
summary.by_purpose()   # {"advertising": [doubleclick.net (Google), ...], "analytics": [...]}
```

- A host matches its own Tracker Radar entry or its nearest parent one
  (stats.g.doubleclick.net → doubleclick.net).
- Domains the site's own company owns (bbc.co.uk loading bbci.co.uk) go to `same_owner`,
  not `trackers`.
- Third-party domains Tracker Radar doesn't list go to `unclassified` and are left out of
  verdicts.
- Tracker Radar categories map to purpose groups in `matching/categories.py`. Infrastructure
  categories (CDN, Embedded Content, Online Payment, ...) map to nothing on purpose.

To rebuild the index from a newer Tracker Radar (needs Git 2.49+; downloads about 80 MB):

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/duckduckgo/tracker-radar.git data/raw/tracker_radar/tracker-radar
cd data/raw/tracker_radar/tracker-radar
git sparse-checkout set domains/US entities
git backfill --sparse
cd ../../../..
python scripts/build_tracker_index.py
```

On Windows, `git checkout` of the repo fails, because one file (`com3.edgekey.net.json`) uses a
reserved device name. The script reads the files from git objects instead, so no checkout is
needed.

## Policy → claims

```python
from policy_practice.claims.build_claims import ClaimBuilder

builder = ClaimBuilder("models")   # loads the three PrivBERT models once (~10 s)
analysis = builder.analyze(open("data/policies/bbc.co.uk.html", encoding="utf-8").read())
analysis.claims                    # list[Claim]: sentence, polarity, purposes, certainty, has_exception, ...
```

1. `segment.html_to_paragraphs` drops scripts, navigation, the page header and footer, and
   cookie banners. It reads `<main>`/`<article>` and builds paragraphs that look like OPP-115
   segments: headings join the text under them, and lists join the sentence that introduces them.
2. The category model keeps Third Party Sharing/Collection paragraphs. Each of their sentences
   gets polarity (Does / Does Not), purposes (advertising, analytics, service, legal, other)
   and the certainty rules.
3. `certainty.analyze` labels each sentence definite, hedged ("may", "from time to time") or
   vague ("trusted partners", "certain information", "various purposes"). It also flags
   exceptions ("except", "unless", "without your consent", or a denial limited to personally
   identifiable data). `Claim.cues` records the words behind each decision.
   - Generic recipients ("third parties") are not vague.
   - Negated modals ("cannot", "may not") and user choices ("you may opt out") are not hedges.

`Claim.purposes == []` means no purpose is stated. For a Does Not claim that is a blanket
denial, which applies to every observed purpose.

## Running the pipeline

```bash
python scripts/run_site.py https://www.bbc.co.uk        # one or more sites; reuses data/crawls/<site>.json
python scripts/run_site.py example.com --recrawl         # visit the site again
python scripts/run_site.py example.com --policy-url https://example.com/legal/privacy
python scripts/run_all_sites.py                          # every site in data/labels/sites.csv
```

Each site takes about 1 s once the models are loaded, as long as the crawl is already saved.
`results/sites/<site>.json` holds the crawl summary, observed trackers, Third Party Sharing
paragraphs, claims and one verdict per observed purpose. Each verdict carries the quoted claim
sentences and the trackers behind it. Status values:

| status | meaning |
|---|---|
| `ok` | verdicts computed (warnings flag a short policy page or no sharing paragraphs) |
| `blocked` | bot protection served a challenge page, so no verdicts |
| `no_policy` | no policy saved; rerun with `--policy-url` |
| `error` | an exception; the traceback is in the JSON, and a batch run continues |

Verdicts: a definite denial with no exception and no disclosure is a `contradiction`. A hedged
denial, or one with an exception, is a `likely_contradiction`. A specific disclosure makes the
site `consistent`. Only vague or generic statements make it `unverifiable`, and no claim at all
makes it `undisclosed`.

`run_all_sites.py` reads `data/labels/sites.csv` (a `url` column, plus an optional `policy_url`
column) and writes `results/summary.csv`. It appends every contradiction or likely
contradiction to `data/labels/flag_verification.csv`, where one annotator fills in `check`
(correct, incorrect or unsure).
Rerunning only adds new flags and never changes annotations already there.

## Site list and reports

`data/labels/sites.csv` lists the 68 evaluation sites. Columns: `url`, an optional `policy_url`,
`group` (ad_supported / commerce / privacy_focused), `sector` and `round`. The privacy-focused sites are
a control group: they should produce few trackers and no contradictions. `policy_url` is set
where the footer link leads to a landing page rather than the full policy: cnn, theguardian,
apple, weather.com and reddit.

Round 1 (36 sites) is a broad mix. Round 2 (32 sites) adds news, media and recipe sites
chosen to make flags likely, especially independent recipe blogs: they run heavy ad networks
but often use template policies with flat denials. Round 2 is therefore not a sample for
estimating how common contradictions are. Use it for flag precision, and report the rounds
separately. Round 2 crawl: 31 of 32 ok (thehill.com blocked at first; gamespot's policy page renders empty).

Results of the round 1 crawl (Playwright's bundled browser, Dec 11–12): 25 sites ok, 6 blocked
by bot protection (nytimes, quora, stackoverflow, zillow, etsy, accuweather), and 5 with no
usable policy (imdb, bestbuy, ebay, ikea, which loaded nothing, and target, whose policy page is
unavailable). Shopping sites block automated browsers most. The pipeline recrawls blocked sites,
and on Dec 13 the recrawl with installed Chrome got past 5 of the 7 blocks (round 1 and 2):
nytimes, etsy and accuweather are now ok, zillow and thehill load but their policy pages are
empty (no_policy), and quora and stackoverflow stay blocked. All 68 sites: 58 ok, 2 blocked,
8 no_policy. Those 5 sites were crawled with a different browser on a different day; say so
when reporting. The failed sites stay in the list so the block rate is reported.

```bash
python scripts/crawl.py --sites data/labels/sites.csv   # ~1 min per site; skips sites already crawled
python scripts/crawl.py --sites data/labels/sites.csv --policy-only   # refetch policies only
python scripts/run_all_sites.py                         # verdicts, summary.csv, flag_verification.csv
python scripts/write_reports.py                         # results/reports/<site>.md
python scripts/write_reports.py --no-llm                # same, without any LLM
```

The reports are free by default: they use a local model through Ollama (`report.provider: ollama`,
`llm_model: qwen2.5:7b`). Run `ollama pull qwen2.5:7b` once, and keep the Ollama app running.
To use Claude instead, set `provider: anthropic` and `llm_model: claude-sonnet-5-5`, then run
`ant auth login` or set `ANTHROPIC_API_KEY`. This is paid.
The LLM only writes the explanation paragraphs and the summary. The code writes the verdict
labels, quoted policy sentences and tracker tables from the result JSON. An explanation that
names a different verdict, covers a purpose with no verdict, or accuses the site ("violating",
"illegal", "deliberately", ...) is discarded and the rule's own
reason is used instead. If the LLM is unavailable, every report falls back to that wording and says so.

The crawler drives the installed Google Chrome (`crawler.browser_channel: chrome`). Windows Smart
App Control blocks Playwright's own unsigned `chrome-headless-shell.exe` ("spawn UNKNOWN"), and
the crawler falls back to that bundled browser only if Chrome is not installed.

Policy pages are rendered with the crawl's desktop browser identity. Playwright's default
"HeadlessChrome" user agent got policy pages blocked on sites whose homepage loaded fine. The
renderer also scrolls to the bottom and opens collapsed sections in the main content before
saving. A saved policy page that is a bot-protection page, or has under 100 words of text, gives
status `no_policy` instead of verdicts.

## Test-set evaluation (run once)

```bash
python scripts/evaluate.py          # OPP-115 test split; refuses to run a second time
python scripts/evaluate.py --flags  # flag precision only; rerun freely
python scripts/plot_metrics.py      # results/figures/test_macro_f1.png
```

The test split was evaluated once, on Dec 12, 2026 (`results/metrics/test_run.json`). Every
threshold was tuned on validation. The LLM test scores come from notebook 03 and are only read
here. 95% intervals resample whole test policies (1,000 times), because sentences of one policy
are not independent.

| Test macro F1 [95% interval] | Category | Polarity | Purpose | s / policy |
|---|---|---|---|---|
| **PrivBERT (fine-tuned)** | 0.536 [0.51, 0.57] | **0.882** [0.85, 0.91] | **0.588** [0.56, 0.62] | **0.12** |
| Qwen2.5-7B few-shot | **0.556** [0.51, 0.59] | 0.857 [0.81, 0.90] | 0.517 [0.49, 0.54] | 19.2 |
| Qwen2.5-7B zero-shot | 0.491 [0.46, 0.53] | 0.776 [0.73, 0.82] | 0.439 [0.40, 0.47] | 26.9 |
| Qwen2.5-1.5B few-shot | 0.502 [0.47, 0.54] | 0.614 [0.56, 0.66] | 0.394 [0.36, 0.42] | 8.4 |
| Qwen2.5-1.5B zero-shot | 0.491 [0.44, 0.55] | 0.855 [0.81, 0.90] | 0.434 [0.40, 0.47] | 5.5 |

- The 7B few-shot model's lead on category (+0.02) is not significant: in a paired bootstrap
  it beats PrivBERT in only 79% of resamples, and the interval of the difference is
  [−0.03, +0.06]. The lead comes from rare labels: Do Not Track has 4 test examples, and
  PrivBERT scores 0 on it.
- On the category the pipeline depends on, Third Party Sharing/Collection, PrivBERT is clearly
  better: F1 0.82 against 0.68.
- PrivBERT is significantly better on purpose (+0.07 to +0.19 over every LLM).
- Polarity is close for the best LLMs (−0.03, not significant). "Does Not" is the class that
  matters for contradictions: PrivBERT 0.78 against 0.73 for the 7B few-shot.
- The 1.5B few-shot model's polarity collapse on validation holds on test (0.61): it copies
  the 50/50 balance of its examples.
- PrivBERT is about 160× faster than the 7B few-shot model on the same GPU.

## Tracker evidence

A tracker that loaded shows only that the browser contacted it. `trackers/evidence.py` reads the
saved crawl and gives each tracker the strongest of four levels:

| Level | What the crawl shows |
|---|---|
| `identifier` | a request carried a user-ID parameter (`uid=`, `puid=`, `user_id=`, ...; a real value of 12+ characters with a digit, not a `${UID}` placeholder) or went to a cookie-sync endpoint (`/usersync`, `/setuid`, `/match`) |
| `persistent_cookie` | it set a third-party cookie that lives 30+ days (known non-identifying cookies such as `__cf_bm` excluded) |
| `page_url` | a request carried the URL of the page being read |
| `loaded` | none of the above |

Only parameter and cookie names are kept, never values. The levels appear in each verdict
(`evidence`), in the reports ("Data seen" column) and in the `evidence` column of the flag sheet.
They never change a verdict. On 49 of the 58 analyzable sites at least one tracker received a
user ID; the three privacy-focused controls loaded no trackers.

## Hand-label evaluation

```bash
python scripts/make_label_sheet.py              # sample 117 sentences (already done; refuses to overwrite)
python scripts/evaluate.py --certainty --flags  # scores vs. the hand labels; rerun freely
```

See `data/labels/LABELING.md` for the label definitions.

**Sentence labels** (`data/labels/certainty_labels.csv`): 117 policy sentences from the crawled
policies, stratified on rule certainty × model polarity (25 per cell, at most 3 per site, seed
354), each weighted by its stratum's size so scores estimate all claims. The labels were drafted
by an LLM (Claude) and reviewed by the annotator, who changed 5 of 117; the untouched draft is
`certainty_labels_claude_draft.csv`, and `--certainty` reports the change count.

| Weighted, 117 sentences | Accuracy | Per-class F1 |
|---|---|---|
| PrivBERT polarity | 0.996 | Does 0.998, Does Not 0.959 (precision 0.92, recall 1.00) |
| Certainty rules | 0.849 | definite 0.90, hedged 0.88, vague 0.42 |

29% of sentences (weighted) in sharing paragraphs are not data-practice claims at all.

**Flags** (`data/labels/flag_verification.csv`): all 16 contradiction and likely-contradiction
flags were checked against the full policy. **Precision 0/16** (95% upper bound 21%). Failure
types: narrow data scope (6), opt-out conditionals (3), "Do Not Sell" form names (2), legal
definitions or sale-only denials (2), missed scope words such as "other" (2), wrong subject (1).
15 of the 16 flags involve trackers that received user IDs.

## Prompts

`prompts.txt` holds every prompt: the LLM baseline's system message, prompt template, yes/no
question per label and few-shot examples with their gold labels, and the report writer's system
prompt and JSON schema.

## Sources and requirements

Code written for this project. External resources:

- PrivBERT: https://huggingface.co/mukund/privbert
- OPP-115: https://usableprivacy.org/data
- DuckDuckGo Tracker Radar: https://github.com/duckduckgo/tracker-radar
- Qwen2.5: https://huggingface.co/Qwen (baseline via transformers; reports via https://ollama.com, `qwen2.5:7b`)

Tested with Python 3.12, PyTorch 2.14 (CUDA 13.2), transformers 5.22, accelerate 1.16,
bitsandbytes 0.50, Playwright 1.66 with Google Chrome, beautifulsoup4 4.15, tldextract 5.4,
scikit-learn 1.9, numpy 2.5, PyYAML 6.0, pytest 9.2, on an NVIDIA RTX 5070 Ti Laptop GPU.
`pytest` runs 88 tests.
