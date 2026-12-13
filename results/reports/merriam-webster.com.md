# Privacy policy vs. practice: merriam-webster.com

Crawled 2026-12-12 · [privacy policy](https://www.merriam-webster.com/privacy-policy) · 4 pages visited

## Summary

Merriam-Webster's privacy policy states it does not use Puku for online behavioral advertising, but the site still loads numerous trackers from companies like Magnite and PubMatic. This leads to a likely contradiction verdict under advertising purposes. For analytics, the policy is consistent with the observed trackers from companies such as OpenX and RhythmOne, leading to a clear disclosure of data sharing for this purpose.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Likely contradiction** | 123 | 3768 | 1 |
| analytics | **Consistent** | 75 | 1551 | 1 |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The site's privacy policy states it does not use Puku for online behavioral advertising. However, the site loads over 123 trackers from companies like Magnite and PubMatic, which are primarily used for advertising. This mismatch leads to a likely contradiction verdict.

**What the policy says**

> For example, we do not use Puku to collect personal information (as broadly defined by COPPA) without a parent or guardian's consent or for purposes of online behavioral advertising.  
> — *does not, definite*

**What the site loaded**

Of these trackers, 81 received a user ID, 25 set a long-lived cookie, 2 received the page URL, 15 only loaded (of 123). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| rubiconproject.com | Magnite | 239 | user ID (`google_gid`, `puid`); 131 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://pixel.rubiconproject.com/exchange/sync.php` |
| pubmatic.com | PubMatic | 229 | user ID (`piggybackCookie`, `google_gid`); 84 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| doubleclick.net | Google | 216 | user ID (`google_hm`, `ppid`); 120 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| adsrvr.org | The Trade Desk | 162 | user ID (`ttd_puid`, `TTD_PUID`); 62 ID-sync requests; long-lived cookie (`TDID`, `TDCPM`); page URL | `https://match.adsrvr.org/track/rid` |
| googlesyndication.com | Google | 149 | loaded only | `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js` |
| *…118 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy discloses that data is shared with Google Analytics Demographics and Interest reports for developing services based on user demographics and behavior. The site indeed loads trackers from companies like OpenX and RhythmOne, which aligns with the stated purpose of analytics.

**What the policy says**

> For our legitimate business interests, we use the data provided by Google Analytics Demographics and Interest reports to develop our services and content around our user demographics, interests, and behavior on our Services.  
> — *does, definite*

**What the site loaded**

Of these trackers, 48 received a user ID, 16 set a long-lived cookie, 1 received the page URL, 10 only loaded (of 75). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 229 | user ID (`piggybackCookie`, `google_gid`); 84 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| 1rx.io | RhythmOne | 100 | 97 ID-sync requests; long-lived cookie (`_rxuuid`); page URL | `https://sync.1rx.io/usersync2/rmpssp` |
| openx.net | OpenX | 87 | user ID (`ttd_puid`, `nuid`); 5 ID-sync requests; long-lived cookie (`i`) | `https://u.openx.net/w/1.0/cm` |
| flashtalking.com | Mediaocean | 85 | long-lived cookie (`_D9J`, `flashtalkingad1`); page URL | `https://secure.flashtalking.com/oba/icon/consumer-privacy-logo-16.png` |
| 33across.com | 33Across | 68 | user ID (`external_user_id`, `uid`); 19 ID-sync requests; long-lived cookie (`33x_ps`) | `https://lexicon.33across.com/v1/envelope` |
| *…70 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
