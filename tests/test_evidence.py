from policy_practice.trackers import evidence

FP = {"example.com"}


def test_user_id_parameter_is_an_identifier():
    s = evidence.request_signals("https://ads.x.com/px?uid=a8f3c91d22e0b7&cb=123456789", FP)
    assert s["id_params"] == ["uid"] and not s["sync"]


def test_macro_and_short_values_are_not_identifiers():
    for url in ("https://x.com/p?uid=${UID}", "https://x.com/p?uid=[UID]", "https://x.com/p?uid=__UID__",
                "https://x.com/p?uid=12", "https://x.com/p?user_id=undefined",
                "https://x.com/p?uid=NO_COOKIE_ID_SET", "https://x.com/p?puid=1~abcdefgh"):
        assert evidence.request_signals(url, FP)["id_params"] == [], url


def test_generic_id_and_cache_busters_are_ignored():
    s = evidence.request_signals("https://x.com/p?id=GTM-ABC12345&cb=99999999&correlator=123456789", FP)
    assert s["id_params"] == []


def test_cookie_sync_endpoints():
    for url in ("https://x.bidswitch.net/sync?ssp=a", "https://pixel.rubiconproject.com/exchange/sync.php",
                "https://sync.inmobi.com/setuid", "https://onetag-sys.com/match/?x=1",
                "https://image8.pubmatic.com/AdServer/ImgSync", "https://sync.1rx.io/usersync2/rmpssp",
                "https://ad.360yield.com/server_match", "https://ads.pubmatic.com/AdServer/js/user_sync.html", "https://cm.g.doubleclick.net/pixel"):
        assert evidence.request_signals(url, FP)["sync"], url
    for url in ("https://cdn.x.com/lib/async.js", "https://x.com/matches/today", "https://x.com/synchrony.js"):
        assert not evidence.request_signals(url, FP)["sync"], url


def test_page_url_parameter():
    s = evidence.request_signals("https://www.google-analytics.com/g/collect?dl=https%3A%2F%2Fwww.example.com%2Frecipes", FP)
    assert s["page_url"]
    assert not evidence.request_signals("https://x.com/p?url=https%3A%2F%2Fother.org%2F", FP)["page_url"]


def test_persistent_cookie():
    start = "2026-12-12T00:00:00+00:00"
    t0 = 1797033600  # 2026-12-12 UTC
    assert evidence.is_persistent({"name": "IDE", "expires": t0 + 400 * 86400}, start)
    assert not evidence.is_persistent({"name": "IDE", "expires": -1}, start)              # session cookie
    assert not evidence.is_persistent({"name": "IDE", "expires": t0 + 86400}, start)      # one day
    assert not evidence.is_persistent({"name": "__cf_bm", "expires": t0 + 400 * 86400}, start)


def test_level_order_and_summary():
    assert evidence.level(["uid"], 0, [], False) == "identifier"
    assert evidence.level([], 2, [], False) == "identifier"
    assert evidence.level([], 0, ["IDE"], True) == "persistent_cookie"
    assert evidence.level([], 0, [], True) == "page_url"
    assert evidence.level([], 0, [], False) == "loaded"
    counts = evidence.summarize([{"evidence": "identifier"}, {"evidence": "loaded"}, {"evidence": "identifier"}])
    assert counts == {"identifier": 2, "persistent_cookie": 0, "page_url": 0, "loaded": 1}
    assert evidence.describe(counts) == "2 received a user ID, 1 only loaded (of 3)"
