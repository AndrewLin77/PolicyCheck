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
# Links that mention privacy but are not the policy itself (including children's policies,
# which a site may link next to its general one).
_NEGATIVE = re.compile(
    r"choices|settings|preferences|opt[- ]?out|do not sell|don.t sell|sell or share|"
    r"\bkids?\b|children|\bchild\b|coppa|"
    r"ad ?choices|manage|request|contact|faq|shield|framework|\.pdf$"
)
SAME_SITE_MIN = 7   # e.g. "privacy" text (5) + "privacy" in the href (2)
_NON_HTTP = ("mailto:", "tel:", "javascript:", "#")


def find_policy_link(page_html: str, base_url: str) -> str | None:
    """Return the absolute URL of the page's privacy policy link, or None.

    Scores every <a> by its text and href. A same-site link that clearly mentions privacy
    (score >= SAME_SITE_MIN) beats any off-site link: off-site "Privacy Policy" links are often
    an embedded widget's own policy (e.g. a video player's). Otherwise, policies hosted on a
    parent company's domain are accepted, same-site links win ties, and later links win ties
    over earlier ones because the policy link usually sits in the footer.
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
        same_site = registrable_domain(url) == site
        key = (same_site and score >= SAME_SITE_MIN, score, same_site, i)
        if best_key is None or key > best_key:
            best, best_key = url, key
    return best


def _score(text: str, url: str) -> int:
    score = max((s for pat, s in _TEXT_SCORES if pat.search(text)), default=0)
    score += max((s for pat, s in _HREF_SCORES if pat.search(url)), default=0)
    if score and (_NEGATIVE.search(text) or _NEGATIVE.search(urlsplit(url).path)):
        score -= 8
    return score


_BOT_WALL_TEXT = re.compile(
    r"just a moment|performing security verification|request could not be satisfied|"
    r"you'?ve been blocked|access denied|attention required|verify (that )?you are (a )?human|"
    r"are you a robot|enable javascript and cookies to continue|checking your browser", re.I)


def looks_blocked(html: str) -> bool:
    """True if a saved policy page is a bot-protection or error page rather than a policy."""
    soup = BeautifulSoup(html, "lxml")
    title = soup.title.get_text(" ", strip=True) if soup.title else ""
    text = soup.body.get_text(" ", strip=True) if soup.body else ""
    return len(text.split()) < 300 and bool(_BOT_WALL_TEXT.search(f"{title} {text}"))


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

        from policy_practice.crawler.crawl import launch_browser  # here: crawl imports this module

        with sync_playwright() as p:
            b = launch_browser(p, headless=True)
            try:
                html = _render(b, url, timeout_ms)
            finally:
                b.close()
    else:
        html = _render(browser, url, timeout_ms)

    path.write_text(html, encoding="utf-8")
    return str(path)


# Scroll to the bottom in steps, then open collapsed sections inside the main content
# (aria-expanded="false" buttons and closed <details>). Only main/article is touched, so
# menus and cookie banners stay closed.
_REVEAL_JS = """async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  for (let y = 0; y < document.body.scrollHeight && y < 60000; y += 1500) { window.scrollTo(0, y); await sleep(150); }
  const root = document.querySelector('main, article, [role=main]') || document.body;
  root.querySelectorAll('details:not([open])').forEach(d => d.open = true);
  const buttons = [...root.querySelectorAll('[aria-expanded="false"]')].slice(0, 80);
  for (const b of buttons) { try { b.click(); } catch (e) {} await sleep(30); }
}"""


def _settle(page, timeout_error):
    try:
        page.wait_for_load_state("networkidle", timeout=5000)
    except timeout_error:
        pass


def _render(browser, url: str, timeout_ms: int) -> str:
    from playwright.sync_api import TimeoutError as PlaywrightTimeout

    from policy_practice.crawler.crawl import _desktop_user_agent  # here: crawl imports this module
    # Same browser identity as the crawl: the default "HeadlessChrome" user agent gets policy
    # pages blocked (403 / challenge pages) on sites whose homepage loaded fine.
    context = browser.new_context(service_workers="block", user_agent=_desktop_user_agent(browser.version),
                                  viewport={"width": 1366, "height": 768}, locale="en-US")
    try:
        page = context.new_page()
        page.goto(url, wait_until="load", timeout=timeout_ms)
        _settle(page, PlaywrightTimeout)
        try:  # lazy-loaded text appears on scroll; accordion sections load when opened
            page.evaluate(_REVEAL_JS)
            page.wait_for_timeout(1500)
            _settle(page, PlaywrightTimeout)
        except Exception:
            pass  # a page that resists is saved as it is
        return page.content()
    finally:
        context.close()
