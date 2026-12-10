"""Registrable-domain helpers (eTLD+1), shared by the crawler and the tracker lookup.

Uses the public suffix list snapshot bundled with tldextract, so results do not depend on
network access or on when the list was last downloaded.
"""
from functools import lru_cache
from urllib.parse import urlsplit

import tldextract

_extract = tldextract.TLDExtract(suffix_list_urls=())


@lru_cache(maxsize=65536)
def registrable_domain(host_or_url: str) -> str:
    """eTLD+1 of a hostname or URL: "https://www.bbc.co.uk/news" -> "bbc.co.uk".

    IP addresses and single-label hosts ("localhost") are returned as they are.
    """
    host = hostname(host_or_url) if "/" in host_or_url else host_or_url.lower().strip(".")
    ext = _extract(host)
    if ext.domain and ext.suffix:
        return f"{ext.domain}.{ext.suffix}"
    return ext.domain or ext.suffix or host


def hostname(url: str) -> str:
    return (urlsplit(url).hostname or "").lower().strip(".")


def is_third_party(url_or_host: str, first_party: set[str]) -> bool:
    """True if the request's registrable domain is not one of the site's own."""
    return registrable_domain(url_or_host) not in first_party
