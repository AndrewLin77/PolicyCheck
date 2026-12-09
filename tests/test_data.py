import json
import tempfile
from pathlib import Path

from policy_practice.claims.segment import paragraph_to_sentences
from policy_practice.data import opp115
from policy_practice.data.splits import N_TEST, N_TRAIN, N_VAL, split_by_policy


def _ann(aid, annotator, seg, cat, attrs):
    return [aid, "batch", annotator, "999", str(seg), cat, json.dumps(attrs), "Not specified", "u"]


def _make_fixture(root: Path):
    (root / "sanitized_policies").mkdir(parents=True)
    (root / opp115.CONSOLIDATION).mkdir(parents=True)
    (root / "sanitized_policies" / "7_example.com.html").write_text(
        "Intro <br> <br> We value privacy.|||"
        "<strong>Sharing</strong> <br> We do not share your data with advertisers. "
        "We may share data with analytics providers, e.g. Google, to improve the site.",
        encoding="utf-8",
    )
    tps = opp115.THIRD_PARTY
    rows = [
        _ann("a1", "1", 1, tps, {
            "Does/Does Not": {"selectedText": "do not share", "value": "Does Not"},
            "Purpose": {"selectedText": "null", "value": "Unspecified"},
        }),
        _ann("a2", "2", 1, tps, {
            "Does/Does Not": {"value": "Does"},
            "Action Third Party": {"selectedText": "may share data", "value": "Collect"},
            "Purpose": {"selectedText": "to improve the site", "value": "Analytics/Research"},
        }),
        _ann("a3", "3", 1, tps, {"Does/Does Not": {"value": "Does"}}),
        _ann("a4", "1", 0, "Other", {}),
    ]
    import csv
    with open(root / opp115.CONSOLIDATION / "7_example.com.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def test_sentence_splitter_keeps_abbreviations():
    s = "We may share data with partners, e.g. Google. We do not sell it! Contact us."
    assert paragraph_to_sentences(s) == [
        "We may share data with partners, e.g. Google.", "We do not sell it!", "Contact us."
    ]


def test_clean_segment_html():
    assert opp115.clean_segment_html("<strong>A</strong> <br> <br> b &amp; c") == "A\nb & c"


def test_datasets_from_fixture():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        _make_fixture(root)
        [p] = opp115.load_raw(root)
        assert p.policy_id == "7" and len(p.segments) == 2

        cat = opp115.build_category_dataset([p], min_annotators=2)
        # TPS on segment 1 has 3 annotators -> label; "Other" on segment 0 has only 1.
        assert cat[0]["labels"] == [] and cat[1]["labels"] == [opp115.THIRD_PARTY]

        pol = {r["text"]: r["label"] for r in opp115.build_polarity_dataset([p])}
        assert pol["We do not share your data with advertisers."] == "Does Not"
        assert pol["We may share data with analytics providers, e.g. Google, to improve the site."] == "Does"

        pur = {r["text"]: r["labels"] for r in opp115.build_purpose_dataset([p])}
        assert pur["We may share data with analytics providers, e.g. Google, to improve the site."] == ["analytics"]
        assert pur["We do not share your data with advertisers."] == []


def test_split_by_policy():
    ids = [str(i) for i in range(115)]
    s = split_by_policy(ids, seed=42)
    assert [len(s[k]) for k in ("train", "val", "test")] == [N_TRAIN, N_VAL, N_TEST]
    assert set(s["train"]) | set(s["val"]) | set(s["test"]) == set(ids)
    assert not (set(s["train"]) & set(s["test"])) and not (set(s["val"]) & set(s["test"]))
    assert s == split_by_policy(list(reversed(ids)), seed=42)
