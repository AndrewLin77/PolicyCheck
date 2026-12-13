"""How strong is the evidence that a tracker received data about the visitor?

A tracker that merely loaded proves little: the browser sent an IP address and user agent, as for
any resource. These signals, read from the saved crawl, show more:

  identifier         a request carried a user-ID parameter (uid=, puid=, user_id=, ...) with a
                     real value, or went to a cookie-sync endpoint (/usersync, /setuid, /match),
                     where ad companies exchange their IDs for the same visitor
  persistent_cookie  the tracker set a third-party cookie that lives at least 30 days, so it can
                     recognize the browser on other sites (values are not stored, so whether the
                     cookie holds an ID is inferred from its lifetime and a list of known
                     non-identifying cookies)
  page_url           a request carried the full URL of the page being read, i.e. browsing data
  loaded             none of the above was seen

A tracker's level is the strongest signal seen. Only parameter *names* are kept, never values.
"""
import re
from datetime import datetime
from urllib.parse import parse_qsl, unquote, urlsplit

from policy_practice.crawler.domains import registrable_domain

LEVELS = ["identifier", "persistent_cookie", "page_url", "loaded"]   # strongest first
PERSISTENT_DAYS = 30

# Query parameters that name a user or browser ID. Generic names ("id", "cid", "sid") are left out:
# they are as often a campaign, site or slot ID.
_ID_PARAM = re.compile(
    r"^(?:[a-z0-9]*_)?(?:uid|puid|nuid|xuid|auid|tuid|suid|tdid|uuid|user_?id|userid|visitor_?id|"
    r"device_?id|client_?id|partner_?uid|partneruserid|external_user_id|dspuserid|dspuid|"
    r"ssp_user_id|bidder_uuid|ppid|3pid|google_gid|google_hm|piggybackcookie|sextcookieid|"
    r"eo_id_str|fbp|_fbp|_ga|id5)$", re.I)
# A path segment naming a sync ("/sync", "/usersync2", "/ImgSync", "user_sync.html", "/setuid",
# "/match/"); "async.js" is not one.
_SYNC_PATH = re.compile(r"(?:^|[/_.-])(?:img|pixel|multi-|user[-_]?|cookie[-_]?|id|ps|u|p)?sync(?![a-z])"
                        r"|/(?:set|get)uid(?![a-z])|(?:^|[/_])(?:server_)?match(?![a-z])", re.I)
_SYNC_HOST = re.compile(r"^(?:sync|usersync|cm|match|idsync|cookie-?sync)[.-]", re.I)
# Unfilled template macros ("${UID}", "[UID]", "__UID__", "%%UID%%") are not real IDs.
_MACRO = re.compile(r"[\[\]{}$%]|__|^(?:null|undefined|none|0+|-1)$", re.I)
# Long-lived third-party cookies that do not identify the visitor (bot protection, browser tests).
_NON_ID_COOKIES = {"__cf_bm", "_cfuvid", "cf_clearance", "receive-cookie-deprecation", "test_cookie",
                   "ad-privacy", "bitoissecure", "__cflb", "ar_debug", "dpm"}


def request_signals(url: str, first_party: set[str]) -> dict:
    """{'id_params': [...names], 'sync': bool, 'page_url': bool} for one third-party request."""
    parts = urlsplit(url)
    id_params, page_url = [], False
    for key, value in parse_qsl(parts.query, keep_blank_values=True):
        value = unquote(value).strip()
        # Real IDs are long and contain digits (UUIDs, 19-digit cookie IDs); placeholders such as
        # "NO_USER_ID" and short codes such as Google's "1~abcdefgh" are not counted.
        if (_ID_PARAM.match(key) and len(value) >= 12 and any(ch.isdigit() for ch in value)
                and not _MACRO.search(value)):
            id_params.append(key)
        if not page_url and value.lower().startswith(("http://", "https://")):
            try:
                page_url = registrable_domain(value) in first_party
            except Exception:
                pass
    sync = bool(_SYNC_PATH.search(parts.path) or _SYNC_HOST.match(parts.hostname or ""))
    return {"id_params": id_params, "sync": sync, "page_url": page_url}


def is_persistent(cookie: dict, crawl_started: str | None) -> bool:
    """A third-party cookie that outlives the visit by PERSISTENT_DAYS and is not known to be non-identifying."""
    expires = cookie.get("expires")
    if not crawl_started or not expires or expires < 0 or cookie["name"].lower() in _NON_ID_COOKIES:
        return False
    start = datetime.fromisoformat(crawl_started).timestamp()
    return expires - start >= PERSISTENT_DAYS * 86400


def level(id_params: list, n_sync: int, persistent_cookies: list, sends_page_url: bool) -> str:
    if id_params or n_sync:
        return "identifier"
    if persistent_cookies:
        return "persistent_cookie"
    if sends_page_url:
        return "page_url"
    return "loaded"


def summarize(trackers: list) -> dict:
    """Level -> number of trackers, over a verdict's observed trackers (dicts or ObservedTracker)."""
    out = {lv: 0 for lv in LEVELS}
    for t in trackers:
        out[t.get("evidence", "loaded") if isinstance(t, dict) else getattr(t, "evidence", "loaded")] += 1
    return out


def describe(counts: dict) -> str:
    """'31 received a user ID, 8 set a long-lived cookie, 14 only loaded (of 53)'."""
    words = {"identifier": "received a user ID", "persistent_cookie": "set a long-lived cookie",
             "page_url": "received the page URL", "loaded": "only loaded"}
    total = sum(counts.values())
    parts = [f"{counts[lv]} {words[lv]}" for lv in LEVELS if counts.get(lv)]
    return f"{', '.join(parts)} (of {total})" if parts else "no trackers"
