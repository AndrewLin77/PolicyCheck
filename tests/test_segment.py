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


from policy_practice.claims.segment import html_to_paragraphs

POLICY_HTML = """<html><body>
<header><nav><a href="/">Home</a><a href="/news">News</a></nav></header>
<div id="onetrust-banner-sdk"><p>We use cookies. Accept all cookies?</p></div>
<main>
  <h1>Privacy Policy</h1>
  <h2>Sharing</h2>
  <p>We share information with:</p>
  <ul><li><p>Service providers who host our site.</p></li><li>Advertising partners.</li></ul>
  <p><b>Advertising</b></p>
  <p>We do not sell your data.<br>We never share your email address.</p>
  <details><summary>Cookies</summary><div>We use cookies to measure traffic.</div></details>
  <p>Back to top</p>
  <p>We do not sell your data.<br>We never share your email address.</p>
</main>
<footer><p>Copyright 2026. All rights reserved.</p></footer>
</body></html>"""


def test_html_to_paragraphs_keeps_policy_text_only():
    assert html_to_paragraphs(POLICY_HTML) == [
        # headings join the text below them; the list joins its lead-in sentence
        "Privacy Policy\nSharing\nWe share information with:\nService providers who host our site.\nAdvertising partners.",
        # a short bold line counts as a heading; the repeated copy at the end is dropped
        "Advertising\nWe do not sell your data. We never share your email address.",
        # <details> sections are kept, with their <summary> as the heading
        "Cookies\nWe use cookies to measure traffic.",
    ]


def test_html_to_paragraphs_falls_back_to_body_without_main():
    html = "<html><body><div>We collect your email address when you register.</div></body></html>"
    assert html_to_paragraphs(html) == ["We collect your email address when you register."]


def test_hidden_tooltips_and_escaped_html_are_dropped():
    html = ("<main><p>We will not share your <a>personal information<span style='display:none'>"
            "&lt;p&gt;Personal information means your name.&lt;/p&gt;&lt;a href='/d'&gt;Learn More&lt;/a&gt;</span></a>"
            " with a third party except in limited circumstances.</p>"
            "<p>Shown &lt;p&gt;definition&lt;/p&gt; text.</p></main>")
    from policy_practice.claims.segment import html_to_paragraphs
    assert html_to_paragraphs(html) == [
        "We will not share your personal information with a third party except in limited circumstances.",
        "Shown text."]
