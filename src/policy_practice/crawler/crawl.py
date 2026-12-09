"""Playwright crawl: fresh headless browser, homepage + 2-3 internal pages,
log every third-party request and cookie (pre-consent state only)."""
from dataclasses import dataclass, field


@dataclass
class CrawlResult:
    site: str
    pages_visited: list[str] = field(default_factory=list)
    third_party_requests: list[dict] = field(default_factory=list)  # url, domain, page, resource_type
    cookies: list[dict] = field(default_factory=list)
    policy_url: str | None = None


def crawl_site(url: str, n_internal: int = 3) -> CrawlResult:
    raise NotImplementedError
