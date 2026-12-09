"""Clean policy HTML, split into paragraphs, then sentences.

The sentence splitter is shared by OPP-115 preprocessing and the live pipeline, so the
models see sentences split the same way at training and inference time.
"""
import re

# Tokens ending in "." that do not end a sentence (compared case-insensitively).
_ABBREVIATIONS = {
    "e.g.", "i.e.", "etc.", "inc.", "ltd.", "llc.", "co.", "corp.", "u.s.", "u.k.", "e.u.",
    "mr.", "mrs.", "ms.", "dr.", "no.", "vs.", "st.", "jr.", "sr.", "approx.", "dept.",
}
_BOUNDARY = re.compile(r"[.!?]+[\"')\]]*\s+")


def sentence_spans(text: str) -> list[tuple[int, int]]:
    """Return (start, end) character offsets of the sentences in text.

    Boundaries are line breaks and . ! ? followed by whitespace, except after a known
    abbreviation or when the next word starts lowercase. Offsets index into text, so
    annotation spans can be mapped onto sentences.
    """
    cuts = set()
    for m in re.finditer(r"\n+", text):
        cuts.add(m.end())
    for m in _BOUNDARY.finditer(text):
        nxt = text[m.end(): m.end() + 1]
        if nxt and nxt.islower():
            continue
        last_token = text[: m.start() + 1].rsplit(None, 1)[-1].lower()
        last_token = last_token.lstrip("(\"'[")
        if last_token in _ABBREVIATIONS:
            continue
        cuts.add(m.end())

    spans, start = [], 0
    for cut in sorted(cuts) + [len(text)]:
        s, e = start, cut
        while s < e and text[s].isspace():
            s += 1
        while e > s and text[e - 1].isspace():
            e -= 1
        if e > s:
            spans.append((s, e))
        start = cut
    return spans


def paragraph_to_sentences(paragraph: str) -> list[str]:
    return [paragraph[s:e] for s, e in sentence_spans(paragraph)]


def html_to_paragraphs(html: str) -> list[str]:
    raise NotImplementedError
