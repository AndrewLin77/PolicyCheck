# Labeling guide

Two hand-labeling tasks, done by **one annotator** (Andrew). With one annotator there is no
inter-annotator agreement to report; say so in the write-up as a limitation.

The sentence labels were **drafted by an LLM (Claude) and then reviewed** by the annotator.
The untouched draft is `certainty_labels_claude_draft.csv`: don't edit it.
`evaluate.py --certainty` compares it with the reviewed sheet and reports how many labels the
review changed. Report that number.

## 1. Sentence labels: `certainty_labels.csv`

Check `polarity` and `certainty` on every row and correct them where needed, adding `notes` if
useful. Rows whose note starts with "borderline" are the ones to look at hardest.
`context` is the paragraph the sentence came from. Use it to understand the sentence, but
label **the sentence**.

**Do not open `certainty_key.csv`** until you are done. It holds the system's answers.

### polarity

Does the sentence say the data practice happens?

| value | use when | example |
|---|---|---|
| `Does` | the practice happens, or may happen | "We share usage data with analytics providers." / "We may share…" |
| `Does Not` | the sentence says the practice does **not** happen | "We do not sell your personal information." / "…will not be shared with third parties." |
| `n/a` | not a statement about collecting, using or sharing data | "To learn more, see our Cookie Policy." / "We are not responsible for third-party sites." |

For `n/a` rows, leave `certainty` empty.

### certainty

How firmly is the practice stated? If both hedged and vague apply, choose **vague**.

| value | use when | cue examples |
|---|---|---|
| `definite` | stated plainly; you could check it | "We share your email address with Mailchimp." / "We do not sell your data." |
| `hedged` | it might or might not happen | "may", "might", "can", "from time to time", "generally", "in some cases", "where appropriate" |
| `vague` | who gets the data, what data, or why is too unspecific to check | "trusted partners", "certain information", "for various purposes", "such as … and others", "including but not limited to" |

Notes:
- **"third parties", "service providers" or "advertising partners" on their own are not vague.**
  These are ordinary category names. They become vague with weasel words like "trusted",
  "select" or "certain".
- A negated modal is **not** a hedge: "we may not share", "we cannot sell" are definite denials.
- "You may opt out" is about the user's choice, not the company's practice: not a hedge.
- An exception ("…except as described below", "…unless you consent") does not change certainty.
  Label the main statement, and write "exception" in `notes`.

## 2. Flag verification: `flag_verification.csv`

Each row is a contradiction or likely contradiction the pipeline flagged. Read the quoted
sentences (`claim_sentences`), open `policy_url` if the context is unclear, and look at
`top_trackers`. In the `check` column, write:

- `correct`: the policy really denies sharing data for this purpose (allowing for any stated
  exception), and trackers for that purpose loaded anyway.
- `incorrect`: the sentence doesn't deny it. For example, it's about something else, it's
  conditional on opting out, it's a form name like "Do Not Sell…", or it covers only one kind
  of data, such as email addresses.
- `unsure`: you can't decide from the policy.

Put the reason in `notes` (one short phrase). It becomes the error analysis.

The `evidence` column says how many of the trackers were seen receiving a user ID, a long-lived
cookie or the page URL, versus only loading. It doesn't change what `correct` means (that is
about the policy text), but a correct flag whose trackers received IDs is the strongest kind:
cite those in the write-up.

## Then

```bash
python scripts/evaluate.py --flags       # flag precision
python scripts/evaluate.py --certainty   # certainty rules + polarity model vs. your labels
```
