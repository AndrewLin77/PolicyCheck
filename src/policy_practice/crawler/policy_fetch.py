"""Find the privacy policy link on a page and save the policy HTML."""
import re
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup

from policy_practice.crawler.domains import registrable_domain

# Anchor text, best first. Matched against lowercased, whitespace-collapsed link text.
_TEXT_SCORES = [
    (re.compile(r"\bprivacy (policy|notice|statement)\b"), 10),
    (re.compile(r"\bdata (privacy|protection) (policy|notice)\b"), 9),
    (re.compile(r"^privacy$"), 8),
    (re.compile(r"\bprivacy\b"), 5),
    (re.compile(r"\bdatenschutz"), 5),
]
_HREF_SCORES = [
    (re.compile(r"privacy[-_]?(policy|notice|statement)"), 4),
    (re.compile(r"privacy"), 2),
]
# Links that mention privacy but are not the policy itself.
_NEGATIVE = re.compile(
    r"choices|settings|preferences|opt[- ]?out|do not sell|don.t sell|sell or share|"
    r"ad ?choices|manage|request|contact|faq|shield|framework|\.pdf$"
)
_NON_HTTP = ("mailto:", "tel:", "javascript:", "#")


def find_policy_link(page_html: str, base_url: str) -> str | None:
    """Return the absolute URL of the page's privacy policy link, or None.

    Scores every <a> by its text and href. Same-site links win ties over off-site ones
    (policies hosted on a parent company's domain are still accepted), and later links win
    ties over earlier ones because the policy link usually sits in the footer.
    """
    soup = BeautifulSoup(page_html, "lxml")
    site = registrable_domain(base_url)
    best, best_key = None, None
    for i, a in enumerate(soup.find_all("a", href=True)):
        href = a["href"].strip()
        if not href or href.lower().startswith(_NON_HTTP):
            continue
        url = urljoin(base_url, href)
        if urlsplit(url).scheme not in ("http", "https"):
            continue
        text = " ".join(a.get_text(" ", strip=True).lower().split())
        if not text:
            text = (a.get("aria-label") or a.get("title") or "").lower()
        score = _score(text, url.lower())
        if score <= 0:
            continue
        key = (score, registrable_domain(url) == site, i)
        if best_key is None or key > best_key:
            best, best_key = url, key
    return best


def _score(text: str, url: str) -> int:
    score = max((s for pat, s in _TEXT_SCORES if pat.search(text)), default=0)
    score += max((s for pat, s in _HREF_SCORES if pat.search(url)), default=0)
    if score and (_NEGATIVE.search(text) or _NEGATIVE.search(urlsplit(url).path)):
        score -= 8
    return score


def save_policy(url: str, out_dir: str, name: str | None = None, browser=None,
                timeout_ms: int = 30000) -> str:
    """Render the policy page in a headless browser and save its HTML.

    Many policies are rendered client-side, so a plain HTTP GET is not enough. Pass an
    open Playwright `browser` to reuse it; otherwise one is launched and closed here.
    The policy is loaded in its own context so it never touches the crawl's observations.
    Returns the path written: <out_dir>/<name or registrable domain>.html
    """
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{name or registrable_domain(url)}.html"

    if browser is None:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            b = p.chromium.launch(headless=True)
            try:
                html = _render(b, url, timeout_ms)
            finally:
                b.close()
    else:
        html = _render(browser, url, timeout_ms)

    path.write_text(html, encoding="utf-8")
    return str(path)


def _render(browser, url: str, timeout_ms: int) -> str:
    from playwright.sync_api import TimeoutError as PlaywrightTimeout

    context = browser.new_context(service_workers="block")
    try:
        page = context.new_page()
        page.goto(url, wait_until="load", timeout=timeout_ms)
        try:
            page.wait_for_load_state("networkidle", timeout=5000)
        except PlaywrightTimeout:
            pass
        return page.content()
    finally:
        context.close()
