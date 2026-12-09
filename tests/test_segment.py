from policy_practice.claims.segment import paragraph_to_sentences, sentence_spans


def test_sentence_splitter_keeps_abbreviations():
    s = "We may share data with partners, e.g. Google. We do not sell it! Contact us."
    assert paragraph_to_sentences(s) == [
        "We may share data with partners, e.g. Google.", "We do not sell it!", "Contact us."
    ]


def test_line_breaks_are_boundaries_and_offsets_index_text():
    s = "Sharing\nWe do not share your data with advertisers."
    spans = sentence_spans(s)
    assert [s[a:b] for a, b in spans] == ["Sharing", "We do not share your data with advertisers."]
