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


# ---------------------------------------------------------------------------------------------
# Policy HTML -> paragraphs
#
# Paragraphs are built to look like OPP-115 segments, the unit the category model was trained
# on: a heading travels with the text under it, and a list stays with the sentence that
# introduces it ("We share information with:" + its bullet points).
# ---------------------------------------------------------------------------------------------

_DROP_TAGS = ["script", "style", "noscript", "template", "svg", "canvas", "iframe", "object",
              "nav", "header", "footer", "aside", "form", "button", "select", "input", "dialog"]
_DROP_ROLES = re.compile(r"^(navigation|banner|contentinfo|search|dialog|alertdialog)$", re.I)
# Consent / cookie banners: the policy page is fetched without clicking, so the banner is in it.
_BANNER = re.compile(r"onetrust|cookie-?(banner|notice|consent|bar|popup|law)|consent-?(banner|manager|popup)|"
                     r"didomi|usercentrics|truste|qc-cmp|sp_message|cmp-?(container|banner)|gdpr-?(banner|consent)",
                     re.I)
_HEADING_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6", "summary", "dt", "caption", "legend"}
_LIST_TAGS = {"li"}
_BLOCK_TAGS = _HEADING_TAGS | _LIST_TAGS | {
    "p", "div", "section", "article", "main", "details", "dd", "dl", "ul", "ol", "table", "tr", "td",
    "th", "blockquote", "pre", "address", "figure", "figcaption", "body"}
_BOILERPLATE = {"back to top", "top", "print", "share", "skip to content", "skip to main content", "menu",
                "close", "expand all", "collapse all", "show more", "read more", "print this page"}
_MARK = "\x00"            # marks the start of a block in the flattened text; followed by H, L or P
MAX_PARAGRAPH_WORDS = 250  # stop growing a paragraph (with list items) past this length


_ESCAPED_TAG = re.compile(r"</?(?:p|a|div|span|b|i|em|strong|ul|li)\b[^<>]*>", re.I)
_ESCAPED_BLOCK = re.compile(r"<(p|div|span)\b[^<>]*>.*?</\1>|<a\b[^<>]*>.*?</a>", re.I | re.S)


_HIDDEN_STYLE = re.compile(r"display\s*:\s*none", re.I)


def _strip_escaped_html(text: str) -> str:
    """Drop literal tag-wrapped fragments (tooltips, "Learn More" links), then stray tags."""
    text = _ESCAPED_BLOCK.sub(" ", text)
    return re.sub(r"\s{2,}", " ", _ESCAPED_TAG.sub(" ", text))


def html_to_paragraphs(html: str) -> list[str]:
    """Readable paragraphs of a privacy policy page, in reading order.

    - Drops scripts, navigation, page header/footer, forms and cookie-consent banners.
    - Reads <main> / <article> when it holds most of the page's text, otherwise <body>.
    - Splits at block elements (p, li, headings, div, table cells, ...); <details> sections are
      kept, since many policies fold their sections into them.
    - Attaches headings (and short title-like lines) to the paragraph that follows them, and
      list items to the paragraph that introduces them. Exact duplicates are dropped (pages
      often repeat content for mobile and desktop layouts).
    """
    from bs4 import BeautifulSoup  # imported here so the sentence splitter has no dependencies

    soup = BeautifulSoup(html, "lxml")
    for tag in soup(_DROP_TAGS):
        tag.decompose()
    for tag in soup.find_all(True):
        if tag.decomposed:  # inside something already removed
            continue
        attrs = " ".join([tag.get("id") or "", *(tag.get("class") or [])])
        if _DROP_ROLES.match(tag.get("role") or "") or (attrs.strip() and _BANNER.search(attrs)):
            tag.decompose()

    root = soup.body or soup
    total = len(root.get_text(" ", strip=True))
    for candidate in soup.find_all(["main", "article"]) + soup.find_all(attrs={"role": "main"}):
        if total and len(candidate.get_text(" ", strip=True)) >= 0.5 * total:
            root = candidate
            break

    # Glossary tooltips: Disney's policy repeats a definition inside every sentence that uses the
    # term, as a hidden <span style="display:none"> holding escaped HTML ("<p>definition</p>
    # <a href=...>Learn More</a>"). Hidden inline spans go; escaped tags left anywhere are stripped.
    for span in root.find_all("span", style=_HIDDEN_STYLE):
        span.decompose()
    for node in root.find_all(string=_ESCAPED_TAG):
        node.replace_with(_strip_escaped_html(str(node)))

    for br in root.find_all("br"):
        br.replace_with("\n")
    for tag in root.find_all(_BLOCK_TAGS):
        kind = "H" if tag.name in _HEADING_TAGS else "L" if tag.name in _LIST_TAGS else "P"
        tag.insert_before(f"\n\n{_MARK}{kind}")
        tag.insert_after("\n\n")
    return _group(_blocks(root.get_text()))


def _blocks(text: str) -> list[tuple[str, str]]:
    """(kind, text) per non-empty block; kind is H (heading), L (list item) or P (other).

    An element with no text of its own before its first child block (<li><p>...</p></li>)
    passes its kind on to that child, so the li-ness is not lost.
    """
    out, pending = [], None
    for chunk in re.split(r"\n\s*\n", text):
        kinds = re.findall(f"{_MARK}([HLP])", chunk)
        body = " ".join(re.sub(f"{_MARK}[HLP]", " ", chunk).split())
        if kinds:
            kind = kinds[0] if pending is None else pending
            pending = None
        else:
            kind = "P"
        if not body:
            pending = pending or (kinds[0] if kinds and kinds[0] != "P" else None)
            continue
        out.append((kind, body))
    return out


def _looks_like_heading(text: str) -> bool:
    """Short, title-like lines styled as ordinary text: "How We Use Cookies", "What's not covered?"."""
    words = text.split()
    return len(words) <= 12 and not text[0].islower() and not re.search(r"[.!;,:]$", text) and (
        len(words) <= 8 or text.endswith("?"))


def _group(blocks: list[tuple[str, str]]) -> list[str]:
    paragraphs = []    # [heading lines, body lines]
    headings = []
    list_open = False  # the last paragraph introduces / contains a list that items can join
    for kind, text in blocks:
        if text.lower().strip(" .:") in _BOILERPLATE:
            continue
        if kind == "H" or (kind == "P" and _looks_like_heading(text)):
            headings = (headings + [text])[-2:]  # nearest section + subsection headings
            list_open = False
            continue
        body = paragraphs[-1][1] if paragraphs else []
        joins_list = (kind == "L" and paragraphs and not headings and list_open
                      and len(" ".join(body).split()) + len(text.split()) <= MAX_PARAGRAPH_WORDS)
        if joins_list:
            body.append(text)
        else:
            paragraphs.append((headings, [text]))
            headings = []
        list_open = kind == "L" or text.endswith(":")

    out, seen = [], set()
    for heads, body in paragraphs:
        key = " ".join(" ".join(body).split()).lower()  # duplicates are judged without their headings
        if key not in seen:
            seen.add(key)
            out.append("\n".join(heads + body))
    return out
