Hand-labeled data (ours, committed to git). How to label: see `LABELING.md`.

- `sites.csv`: the 68 evaluation sites (`round` 1 = broad mix, 2 = chosen to make flags likely)
- `flag_verification.csv`: contradiction flags, verified by hand (`check`, `notes`), for precision
- `certainty_labels.csv`: 117 policy sentences sampled from the crawled policies
  (`scripts/make_label_sheet.py`), labeled for polarity and certainty by one annotator. The
  labels were drafted by an LLM and reviewed by the annotator.
- `certainty_labels_claude_draft.csv`: the untouched LLM draft, kept so the evaluation can report
  how many labels the review changed. Don't edit it.
- `certainty_key.csv`: the system's answers and the sampling weights for those sentences.
  Don't open it before labeling.

Scores: `python scripts/evaluate.py --flags` and `python scripts/evaluate.py --certainty`.
