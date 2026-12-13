import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from policy_practice.crawler.crawl import CrawlResult, pick_internal_links
from policy_practice.crawler.domains import is_third_party, registrable_domain
from policy_practice.crawler.policy_fetch import find_policy_link, looks_blocked


# --- domains ---------------------------------------------------------------

def test_registrable_domain():
    assert registrable_domain("https://www.bbc.co.uk/news") == "bbc.co.uk"
    assert registrable_domain("stats.g.doubleclick.net") == "doubleclick.net"
    assert registrable_domain("http://localhost:8000/") == "localhost"
    assert registrable_domain("127.0.0.1") == "127.0.0.1"
    assert is_third_party("https://connect.facebook.net/x.js", {"nytimes.com"})
    assert not is_third_party("https://static.nytimes.com/x.js", {"nytimes.com"})


# --- policy link -----------------------------------------------------------

def test_find_policy_link_prefers_policy_over_choices():
    html = """
      <a href="/privacy-choices">Your Privacy Choices</a>
      <a href="/about">About</a>
      <a href="/legal/privacy">Privacy Policy</a>
      <a href="/cookie-settings">Cookie Settings</a>
    """
    assert find_policy_link(html, "https://www.example.com/") == "https://www.example.com/legal/privacy"


def test_find_policy_link_accepts_parent_company_domain():
    html = '<footer><a href="https://policies.google.com/privacy?hl=en">Privacy</a></footer>'
    assert find_policy_link(html, "https://www.youtube.com/") == "https://policies.google.com/privacy?hl=en"


def test_find_policy_link_skips_childrens_policy():  # espn.com links both, kids' one last
    html = """<a href="https://privacy.thewaltdisneycompany.com/en/current-privacy-policy/">Privacy Policy</a>
      <a href="https://disneyprivacycenter.com/kids-privacy-policy/english/">Children's Online Privacy Policy</a>"""
    assert find_policy_link(html, "https://www.espn.com/") \
        == "https://privacy.thewaltdisneycompany.com/en/current-privacy-policy/"


def test_find_policy_link_prefers_own_site_over_widget_policy():  # dictionary.com embeds a video player
    html = """<div class="player"><a href="https://anyclip.com/privacy-policy/?source=policy">Privacy Policy</a></div>
      <footer><a href="/terms-and-privacy">Cookies, terms &amp; privacy</a></footer>"""
    assert find_policy_link(html, "https://www.dictionary.com/") == "https://www.dictionary.com/terms-and-privacy"


def test_find_policy_link_by_href_and_cookie_policy_text():
    assert find_policy_link('<a href="/privacy-policy"><img alt=""></a>', "https://a.com/") \
        == "https://a.com/privacy-policy"
    assert find_policy_link('<a href="/pcp">Privacy &amp; Cookie Policy</a>', "https://a.com/") \
        == "https://a.com/pcp"


def test_find_policy_link_none():
    assert find_policy_link('<a href="/about">About</a><a href="mailto:privacy@a.com">privacy</a>',
                            "https://a.com/") is None


# --- internal links --------------------------------------------------------

def test_pick_internal_links_spreads_sections_and_skips_junk():
    html = """
      <a href="/">Home</a>
      <a href="/news/one">n1</a> <a href="/news/two">n2</a> <a href="/news/one#top">dup</a>
      <a href="https://shop.example.com/sport/x">sport</a>
      <a href="https://other.com/page">offsite</a>
      <a href="/login">login</a> <a href="/privacy">privacy</a> <a href="/report.pdf">pdf</a>
      <a href="https://account.example.com/x">acct</a> <a href="/session?ptrt=/">sess</a>
      <a href="/weather/">weather</a>
    """
    links = pick_internal_links(html, "https://www.example.com/", {"example.com"}, 3)
    assert links == [
        "https://www.example.com/news/one",
        "https://shop.example.com/sport/x",
        "https://www.example.com/weather",
    ]
    # fills remaining slots in document order once each section has one page
    links4 = pick_internal_links(html, "https://www.example.com/", {"example.com"}, 4)
    assert links4[-1] == "https://www.example.com/news/two"


# --- end to end against local servers --------------------------------------

def _serve(routes: dict[str, tuple[str, str, dict]]):
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            path = self.path.split("?")[0]
            body, ctype, headers = routes.get(path, ("not found", "text/plain", {}))
            self.send_response(200 if path in routes else 404)
            self.send_header("Content-Type", ctype)
            for k, v in headers.items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(body.encode())

        do_POST = do_GET

        def log_message(self, *a):
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def _chromium_available() -> bool:
    try:
        from playwright.sync_api import sync_playwright

        from policy_practice.crawler.crawl import launch_browser
        with sync_playwright() as p:
            launch_browser(p).close()
        return True
    except Exception:
        return False


@pytest.mark.skipif(not _chromium_available(),
                    reason="needs `pip install playwright` and `playwright install chromium`")
def test_crawl_site_end_to_end(tmp_path):
    tracker = _serve({
        "/tag.js": ("navigator.sendBeacon(location.protocol + '//127.0.0.1:' + "
                    "document.currentScript.dataset.port + '/collect');",
                    "application/javascript", {}),
        "/px.gif": ("", "image/gif", {}),
        "/collect": ("", "text/plain", {}),
    })
    tport = tracker.server_address[1]
    t = f"http://127.0.0.1:{tport}"
    page = (f'<script src="{t}/tag.js" data-port="{tport}"></script>'
            f'<img src="{t}/px.gif">')
    site = _serve({
        "/": (page + '<a href="/news/a">a</a><a href="/sport/b">b</a><a href="/news/c">c</a>'
                     '<footer><a href="/privacy-policy">Privacy Policy</a></footer>',
              "text/html", {"Set-Cookie": "session=1; Path=/"}),
        "/news/a": (page, "text/html", {}),
        "/sport/b": ("<p>no trackers here</p>", "text/html", {}),
        "/privacy-policy": ("<h1>Privacy</h1><p>We do not sell your data.</p>", "text/html", {}),
    })
    base = f"http://localhost:{site.server_address[1]}/"
    try:
        r = crawl_site_fast(base, tmp_path)
    finally:
        site.shutdown()
        tracker.shutdown()

    assert r.site == "localhost"
    assert [p.split(":")[-1] for p in r.pages_visited] == \
        [f"{site.server_address[1]}/", f"{site.server_address[1]}/news/a",
         f"{site.server_address[1]}/sport/b"]
    assert set(r.third_party_domains()) == {"127.0.0.1"}
    paths = {(req["url"].split(str(tport))[1], req["page"].rsplit("/", 1)[-1])
             for req in r.third_party_requests}
    assert ("/tag.js", "") in paths and ("/px.gif", "a") in paths and ("/collect", "a") in paths
    assert not any(req["page"].endswith("/sport/b") for req in r.third_party_requests)
    assert r.policy_url == base + "privacy-policy"
    assert "We do not sell" in (tmp_path / "localhost.html").read_text(encoding="utf-8")
    assert any(c["name"] == "session" and not c["third_party"] for c in r.cookies)

    saved = CrawlResult.load(r.save(str(tmp_path / "crawls")))
    assert saved.third_party_domains() == r.third_party_domains()


def crawl_site_fast(url, tmp_path):
    from policy_practice.crawler.crawl import crawl_site
    return crawl_site(url, n_internal=2, timeout_ms=10000, dwell_ms=300, policy_dir=str(tmp_path))


def test_looks_blocked():
    assert looks_blocked("<title>Just a moment...</title><body>Performing security verification</body>")
    assert looks_blocked("<title>ERROR: The request could not be satisfied</title><body>403 ERROR</body>")
    long_policy = "<body>" + "We share data with advertisers. " * 100 + "Access denied requests are logged.</body>"
    assert not looks_blocked(long_policy)
