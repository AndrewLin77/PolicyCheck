"""Playwright crawl: fresh headless browser, homepage + 2-3 internal pages,
log every third-party request and cookie (pre-consent state only).

Pre-consent means the crawler never clicks, so cookie banners are left untouched and only
what the site loads before any consent is observed. "Third party" means the request's
registrable domain (eTLD+1) differs from the site's. Domains owned by the same company
(nytimes.com loading nyt.com) still count as third party here; Tracker Radar's owner field
lets the matching step tell them apart.
"""
import json
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

from bs4 import BeautifulSoup

from policy_practice.crawler.domains import hostname, registrable_domain
from policy_practice.crawler.policy_fetch import find_policy_link, save_policy


@dataclass
class CrawlResult:
    site: str                      # registrable domain of the URL asked for; names the output files
    url: str = ""                  # URL we were asked to crawl
    final_url: str = ""            # homepage URL after redirects
    pages_visited: list[str] = field(default_factory=list)
    third_party_requests: list[dict] = field(default_factory=list)  # url, domain, host, page, resource_type, method
    cookies: list[dict] = field(default_factory=list)  # name, domain, path, expires, ..., third_party, page
    policy_url: str | None = None
    policy_path: str | None = None
    homepage_status: int | None = None
    blocked: bool = False          # bot protection served a challenge instead of the site
    first_party_domains: list[str] = field(default_factory=list)
    n_requests_total: int = 0
    errors: list[str] = field(default_factory=list)
    user_agent: str = ""
    started_at: str = ""

    def third_party_domains(self) -> dict[str, int]:
        """Registrable domain -> number of requests, most contacted first."""
        return dict(Counter(r["domain"] for r in self.third_party_requests).most_common())

    def save(self, out_dir: str) -> str:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        path = out / f"{self.site}.json"
        path.write_text(json.dumps(asdict(self), indent=2), encoding="utf-8")
        return str(path)

    @classmethod
    def load(cls, path: str) -> "CrawlResult":
        return cls(**json.loads(Path(path).read_text(encoding="utf-8")))


# A challenge page served as the document or a frame from one of these means the crawl saw
# a bot wall, not the site; such a crawl must not be read as "the site loads no trackers".
_BOT_WALL_HOSTS = ("captcha-delivery.com", "challenges.cloudflare.com", "perimeterx.net",
                   "hcaptcha.com")


# Internal links worth visiting: content pages, not downloads, accounts or legal pages.
_SKIP_EXT = re.compile(
    r"\.(pdf|jpe?g|png|gif|svg|webp|ico|zip|gz|mp[34]|mov|avi|xml|rss|json|txt|docx?|xlsx?|pptx?)$"
)
_SKIP_PATH = re.compile(
    r"log-?in|sign-?in|sign-?up|log-?out|sign-?out|register|account|cart|checkout|basket|"
    r"privacy|terms|cookie|legal|unsubscribe|subscribe|/auth\b|/session\b|/sso\b|"
    r"/feed\b|/amp\b|/search\b"
)
_SKIP_HOST = re.compile(r"^(accounts?|login|signin|auth|session|sso|id|my|myaccount)\.")


def pick_internal_links(page_html: str, base_url: str, first_party: set[str], n: int) -> list[str]:
    """Choose up to n same-site links from a page, in document order.

    Links are first chosen one per top-level path section (/news, /sport, ...) so the
    pages differ; remaining slots are filled in document order.
    """
    soup = BeautifulSoup(page_html, "lxml")
    base_norm = _normalize(base_url)
    candidates, seen = [], {base_norm}
    for a in soup.find_all("a", href=True):
        url = urljoin(base_url, a["href"].strip())
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https"):
            continue
        if registrable_domain(parts.hostname or "") not in first_party:
            continue
        path = parts.path.lower()
        if path in ("", "/") or _SKIP_EXT.search(path) or _SKIP_PATH.search(path) \
                or _SKIP_HOST.match(parts.hostname or ""):
            continue
        norm = _normalize(url)
        if norm in seen:
            continue
        seen.add(norm)
        candidates.append(norm)

    chosen, sections = [], set()
    for url in candidates:
        section = urlsplit(url).path.strip("/").split("/")[0]
        if section not in sections:
            sections.add(section)
            chosen.append(url)
        if len(chosen) == n:
            return chosen
    for url in candidates:
        if url not in chosen:
            chosen.append(url)
        if len(chosen) == n:
            break
    return chosen


def _normalize(url: str) -> str:
    """Drop the fragment and a trailing slash so /news and /news/#top count once."""
    p = urlsplit(url)
    path = p.path.rstrip("/") or "/"
    return urlunsplit((p.scheme, p.netloc.lower(), path, p.query, ""))


DEFAULT_CHANNEL = "chrome"


def launch_browser(playwright, headless: bool = True, channel: str | None = DEFAULT_CHANNEL):
    """Launch Chromium. channel="chrome" drives the installed Google Chrome, which is signed by
    Google: Windows Smart App Control blocks Playwright's own unsigned chrome-headless-shell.exe
    ("spawn UNKNOWN"). Falls back to Playwright's bundled browser if that channel is not installed
    or channel is None."""
    if channel:
        try:
            return playwright.chromium.launch(channel=channel, headless=headless)
        except Exception:
            pass
    return playwright.chromium.launch(headless=headless)


def crawl_site(url: str, n_internal: int = 3, headless: bool = True, timeout_ms: int = 30000,
               dwell_ms: int = 3000, policy_dir: str | None = None,
               policy_url: str | None = None, channel: str | None = DEFAULT_CHANNEL) -> CrawlResult:
    """Crawl one site in a fresh browser and log its third-party traffic.

    Visits the homepage, then up to n_internal same-site pages linked from it. On each page
    it waits for the network to settle (capped), scrolls once to trigger lazy-loaded
    content, and waits dwell_ms more for delayed tags. Never clicks anything.

    The policy link is found on the homepage (else on the internal pages) unless policy_url
    is given. If policy_dir is set, the rendered policy HTML is saved there in a separate
    browser context, so fetching it does not add to the logged traffic.
    """
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import sync_playwright

    if "://" not in url:
        url = "https://" + url
    result = CrawlResult(site=registrable_domain(url), url=url,
                         started_at=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    first_party = {registrable_domain(url)}
    raw_requests: list[tuple[int, object]] = []   # (page index, playwright Request)
    cookies: dict[tuple, dict] = {}
    page_idx = [0]

    with sync_playwright() as p:
        browser = launch_browser(p, headless=headless, channel=channel)
        try:
            result.user_agent = _desktop_user_agent(browser.version)
            context = browser.new_context(
                user_agent=result.user_agent,
                viewport={"width": 1366, "height": 768},
                locale="en-US",
                service_workers="block",   # otherwise requests served by a SW can be missed
            )
            context.on("request", lambda req: raw_requests.append((page_idx[0], req)))
            page = context.new_page()

            # Homepage
            landed, result.homepage_status = _visit(page, url, timeout_ms, dwell_ms, result.errors)
            if landed is None:
                result.pages_visited.append(url)
                _collect_cookies(context, url, first_party, cookies)
            else:
                result.final_url = landed
                first_party.add(registrable_domain(landed))   # e.g. bbc.co.uk -> bbc.com
                result.pages_visited.append(landed)
                _collect_cookies(context, landed, first_party, cookies)
                html = _safe_content(page)
                if policy_url is None:
                    policy_url = find_policy_link(html, landed)
                internal = pick_internal_links(html, landed, first_party, n_internal)
                if len(internal) < n_internal:
                    result.errors.append(f"only {len(internal)} internal links found")

                # Internal pages
                for link in internal:
                    page_idx[0] += 1
                    landed_i, _ = _visit(page, link, timeout_ms, dwell_ms, result.errors)
                    result.pages_visited.append(landed_i or link)
                    _collect_cookies(context, landed_i or link, first_party, cookies)
                    if landed_i and policy_url is None:
                        policy_url = find_policy_link(_safe_content(page), landed_i)

            context.close()   # no more requests are logged after this

            result.policy_url = policy_url
            if policy_url is None:
                result.errors.append("no privacy policy link found")
            elif policy_dir:
                try:
                    result.policy_path = save_policy(policy_url, policy_dir, name=result.site,
                                                     browser=browser, timeout_ms=timeout_ms)
                except PlaywrightError as e:
                    result.errors.append(f"policy fetch failed: {_short(e)}")
        finally:
            browser.close()

    result.first_party_domains = sorted(first_party)
    result.n_requests_total = len(raw_requests)
    for idx, req in raw_requests:
        req_url = req.url
        if urlsplit(req_url).scheme not in ("http", "https"):
            continue
        host = hostname(req_url)
        domain = registrable_domain(host)
        if domain in first_party:
            continue
        result.third_party_requests.append({
            "url": req_url,
            "domain": domain,
            "host": host,
            "page": result.pages_visited[idx],
            "resource_type": req.resource_type,
            "method": req.method,
        })
    result.cookies = list(cookies.values())

    if (result.homepage_status or 0) >= 400 or any(
            r["resource_type"] == "document" and r["page"] == result.pages_visited[0]
            and r["host"].endswith(_BOT_WALL_HOSTS) for r in result.third_party_requests):
        result.blocked = True
        result.errors.insert(0, f"BLOCKED: homepage returned HTTP {result.homepage_status} "
                                "or a bot-protection challenge; observations are not the real site")
    return result


def _visit(page, url: str, timeout_ms: int, dwell_ms: int,
           errors: list[str]) -> tuple[str | None, int | None]:
    """Load url and let it settle. Returns (landed URL, HTTP status); URL is None on failure."""
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import TimeoutError as PlaywrightTimeout

    try:
        response = page.goto(url, wait_until="domcontentloaded", timeout=timeout_ms)
    except PlaywrightError as e:
        errors.append(f"{url}: {_short(e)}")
        return None, None
    status = response.status if response else None
    for state, cap in (("load", timeout_ms), ("networkidle", 10000)):
        try:
            page.wait_for_load_state(state, timeout=cap)
        except PlaywrightTimeout:
            pass   # long-polling / streaming pages never go idle; keep what loaded
    try:
        page.evaluate("window.scrollTo(0, document.body ? document.body.scrollHeight / 2 : 0)")
        page.wait_for_timeout(dwell_ms)
    except PlaywrightError as e:  # page navigated away on its own during the dwell
        errors.append(f"{url}: during dwell: {_short(e)}")
    return page.url, status


def _safe_content(page) -> str:
    from playwright.sync_api import Error as PlaywrightError

    try:
        return page.content()
    except PlaywrightError:
        return ""


def _collect_cookies(context, page_url: str, first_party: set[str], seen: dict) -> None:
    """Record cookies the first time they appear, with the page they appeared on.

    Cookie values are not stored: they are not needed for verdicts and may be identifiers.
    """
    for c in context.cookies():
        key = (c["name"], c["domain"], c["path"])
        if key in seen:
            continue
        domain = registrable_domain(c["domain"].lstrip("."))
        seen[key] = {
            "name": c["name"],
            "domain": c["domain"],
            "registrable_domain": domain,
            "path": c["path"],
            "expires": c.get("expires"),
            "http_only": c.get("httpOnly"),
            "secure": c.get("secure"),
            "same_site": c.get("sameSite"),
            "third_party": domain not in first_party,
            "page": page_url,
        }


def _desktop_user_agent(browser_version: str) -> str:
    """A regular desktop Chrome UA: headless Chromium announces "HeadlessChrome", which
    some sites block or serve differently."""
    major = browser_version.split(".")[0]
    return (f"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            f"(KHTML, like Gecko) Chrome/{major}.0.0.0 Safari/537.36")


def _short(e: Exception) -> str:
    return str(e).strip().splitlines()[0][:200]
