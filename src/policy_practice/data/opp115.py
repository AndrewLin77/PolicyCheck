"""Load OPP-115 and build the three training datasets.

Raw layout (data/raw/opp115/OPP-115/):
  sanitized_policies/<id>_<site>.html   segments separated by "|||"
  consolidation/threshold-0.5-overlap-similarity/<id>_<site>.csv
      one row per (annotator, segment, category) with no header:
      annotation_id, batch_id, annotator_id, policy_uid, segment_id, category,
      attributes_json, date, url

Datasets (one JSON record per item):
  category   paragraph (segment) -> multilabel over the 10 categories
  polarity   sentence -> "Does" / "Does Not"   (First Party + Third Party annotations)
  purpose    sentence -> multilabel purpose groups (Third Party Sharing annotations)

The spec's "recipient" model is trained on the Purpose attribute: OPP-115's Third Party
Entity values (named/unnamed third party, affiliate, ...) say nothing about advertisers vs.
analytics, but Purpose (Advertising, Analytics/Research, ...) does.
"""
import csv
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from bs4 import BeautifulSoup

from policy_practice.claims.segment import sentence_spans

CATEGORIES = [
    "First Party Collection/Use",
    "Third Party Sharing/Collection",
    "User Choice/Control",
    "User Access, Edit and Deletion",
    "Data Retention",
    "Data Security",
    "Policy Change",
    "Do Not Track",
    "International and Specific Audiences",
    "Other",
]
FIRST_PARTY = "First Party Collection/Use"
THIRD_PARTY = "Third Party Sharing/Collection"

POLARITY_LABELS = ["Does", "Does Not"]

# Raw Purpose value -> coarse group used by the purpose model and the matching engine.
# "Unspecified" maps to no group: a sentence with no group means no stated purpose.
PURPOSE_GROUPS = {
    "Advertising": "advertising",
    "Marketing": "advertising",
    "Analytics/Research": "analytics",
    "Basic service/feature": "service",
    "Additional service/feature": "service",
    "Service operation and security": "service",
    "Personalization/Customization": "service",
    "Legal requirement": "legal",
    "Merger/Acquisition": "legal",
    "Other": "other",
}
PURPOSE_LABELS = ["advertising", "analytics", "service", "legal", "other"]

# Attribute used to locate the polarity sentence when "Does/Does Not" has no span.
_ACTION_ATTR = {FIRST_PARTY: "Action First-Party", THIRD_PARTY: "Action Third Party"}

CONSOLIDATION = "consolidation/threshold-0.5-overlap-similarity"


# ---------------------------------------------------------------- raw loading

@dataclass
class Annotation:
    annotator_id: str
    segment_id: int
    category: str
    attributes: dict


@dataclass
class Policy:
    policy_id: str          # file prefix, e.g. "1017"
    name: str               # e.g. "sci-news.com"
    segments: list[str]     # cleaned text, "\n" at line breaks
    annotations: list[Annotation] = field(default_factory=list)


def clean_segment_html(segment_html: str) -> str:
    """Strip tags from one sanitized segment. Line breaks and list items become "\n";
    other whitespace collapses to single spaces."""
    html = re.sub(r"<\s*/?\s*br\s*/?\s*>", "\n", segment_html, flags=re.I)
    html = re.sub(r"<\s*li[^>]*>", "\n", html, flags=re.I)
    text = BeautifulSoup(html, "html.parser").get_text("")
    text = re.sub(r"[ \t\r\f\v ]+", " ", text)
    text = re.sub(r" *\n[ \n]*", "\n", text)
    return text.strip()


def load_raw(root: str | Path) -> list[Policy]:
    """Load all 115 policies with their segments and consolidated annotations."""
    root = Path(root)
    policies = []
    for html_path in sorted(root.glob("sanitized_policies/*.html"), key=_policy_sort_key):
        pid, name = html_path.stem.split("_", 1)
        raw = html_path.read_text(encoding="utf-8")
        segments = [clean_segment_html(s) for s in raw.split("|||")]
        policy = Policy(pid, name, segments)

        csv_path = root / CONSOLIDATION / f"{html_path.stem}.csv"
        with open(csv_path, encoding="utf-8", newline="") as f:
            for row in csv.reader(f):
                policy.annotations.append(
                    Annotation(row[2], int(row[4]), row[5], json.loads(row[6]))
                )
        policies.append(policy)
    return policies


def _policy_sort_key(p: Path) -> int:
    return int(p.stem.split("_", 1)[0])


# ---------------------------------------------------------------- span helpers

def _span_text(attr: dict | None) -> str | None:
    if not attr:
        return None
    s = attr.get("selectedText")
    if s in (None, "", "null", "Not selected"):
        return None
    return s


def _find_span(segment: str, selected: str) -> tuple[int, int] | None:
    """Locate an annotator's selected text in the cleaned segment.

    Start/end indices in OPP-115 are unreliable (see documentation/errant_span_indexes),
    so match on text with whitespace collapsed. "\n" -> " " keeps offsets aligned.
    """
    flat = segment.replace("\n", " ")
    needle = re.sub(r"\s+", " ", selected).strip()
    if not needle:
        return None
    i = flat.find(needle)
    if i < 0 and len(needle) > 40:  # selections are sometimes cut or extended at the end
        i = flat.find(needle[:40])
        if i >= 0:
            return i, min(len(flat), i + len(needle))
    if i < 0:
        return None
    return i, i + len(needle)


def _overlapping(spans: list[tuple[int, int]], start: int, end: int) -> list[int]:
    return [k for k, (s, e) in enumerate(spans) if s < end and start < e]


# ---------------------------------------------------------------- datasets

def build_category_dataset(policies: list[Policy], min_annotators: int = 2) -> list[dict]:
    """One record per segment. A category is a label when at least min_annotators distinct
    annotators assigned it (2 = majority of the usual 3). Segments with no label are kept
    as all-negative examples, since the live pipeline will see such paragraphs too."""
    records = []
    for p in policies:
        votes: dict[int, dict[str, set]] = defaultdict(lambda: defaultdict(set))
        for a in p.annotations:
            votes[a.segment_id][a.category].add(a.annotator_id)
        for sid, text in enumerate(p.segments):
            if not text:
                continue
            labels = [c for c in CATEGORIES if len(votes[sid].get(c, ())) >= min_annotators]
            records.append({
                "policy_id": p.policy_id,
                "segment_id": sid,
                "text": text,
                "labels": labels,
            })
    return records


def build_polarity_dataset(policies: list[Policy]) -> list[dict]:
    """One record per sentence covered by a First/Third Party annotation's polarity span.

    The sentence comes from the "Does/Does Not" span, or the action span when that is
    empty (about half of "Does" annotations; every "Does Not" has a span). A sentence's
    label is the majority over the annotations that cover it; ties are dropped.
    """
    votes: dict[tuple, Counter] = defaultdict(Counter)
    texts: dict[tuple, str] = {}
    for p in policies:
        for a in p.annotations:
            if a.category not in _ACTION_ATTR:
                continue
            pol = a.attributes.get("Does/Does Not", {})
            label = pol.get("value")
            if label not in POLARITY_LABELS:
                continue
            selected = _span_text(pol) or _span_text(a.attributes.get(_ACTION_ATTR[a.category]))
            if not selected or a.segment_id >= len(p.segments):
                continue
            seg = p.segments[a.segment_id]
            loc = _find_span(seg, selected)
            if loc is None:
                continue
            spans = sentence_spans(seg)
            for k in _overlapping(spans, *loc):
                key = (p.policy_id, a.segment_id, k)
                votes[key][label] += 1
                texts[key] = seg[spans[k][0]: spans[k][1]]

    records = []
    for key, c in votes.items():
        (top, n1), *rest = c.most_common()
        if rest and rest[0][1] == n1:
            continue
        records.append({
            "policy_id": key[0],
            "segment_id": key[1],
            "sentence_id": key[2],
            "text": texts[key],
            "label": top,
            "votes": dict(c),
        })
    return records


# Spans that mark the sharing statement itself. Other attributes (e.g. Personal Information
# Type) often point at a neighbouring sentence and would add false "no purpose" examples.
_PURPOSE_UNIT_ATTRS = ["Purpose", "Action Third Party", "Third Party Entity", "Does/Does Not"]


def build_purpose_dataset(policies: list[Policy]) -> list[dict]:
    """One record per sentence covered by a Third Party Sharing annotation's purpose,
    action, entity or polarity span.

    Labels are the purpose groups whose Purpose span overlaps the sentence (union over
    annotators). A sentence with spans but no purpose gets an empty label list, which
    teaches the model when no purpose is stated.
    """
    labels: dict[tuple, set] = defaultdict(set)
    raw: dict[tuple, set] = defaultdict(set)
    texts: dict[tuple, str] = {}
    for p in policies:
        for a in p.annotations:
            if a.category != THIRD_PARTY or a.segment_id >= len(p.segments):
                continue
            seg = p.segments[a.segment_id]
            spans = sentence_spans(seg)
            purpose = a.attributes.get("Purpose", {})
            group = PURPOSE_GROUPS.get(purpose.get("value"))
            for name in _PURPOSE_UNIT_ATTRS:
                selected = _span_text(a.attributes.get(name))
                loc = _find_span(seg, selected) if selected else None
                if loc is None:
                    continue
                for k in _overlapping(spans, *loc):
                    key = (p.policy_id, a.segment_id, k)
                    texts[key] = seg[spans[k][0]: spans[k][1]]
                    if name == "Purpose" and group:
                        labels[key].add(group)
                        raw[key].add(purpose["value"])

    return [
        {
            "policy_id": key[0],
            "segment_id": key[1],
            "sentence_id": key[2],
            "text": text,
            "labels": [g for g in PURPOSE_LABELS if g in labels[key]],
            "raw_purposes": sorted(raw[key]),
        }
        for key, text in texts.items()
    ]


# ---------------------------------------------------------------- io

def write_jsonl(records: list[dict], path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def read_jsonl(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]
