# Privacy policy vs. practice: apnews.com

Crawled 2026-12-12 · [privacy policy](https://apnews.com/privacystatement) · 4 pages visited

## Summary

The privacy policy for apnews.com states that personal information should not be shared for advertising or analytics purposes, but the policy's wording is weakened by its disclosure of these activities elsewhere. Despite this, numerous trackers from companies like PubMatic and Google were observed on the site, leading to a likely contradiction verdict.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Likely contradiction** | 123 | 2855 | 1 |
| analytics | **Likely contradiction** | 75 | 1386 | 1 |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The privacy policy for apnews.com states that personal information should not be shared for advertising purposes, but this denial is weakened because the policy discloses this purpose elsewhere. The site was seen loading 123 trackers from companies like PubMatic and Google, which suggests it does share data for advertising.

**What the policy says**

> Complete and submit the Do Not Sell or Share/Process My Personal Info Form, also available in our Site’s footer and in the navigation menu in the upper left corner and under Settings in our App  
> — *does not, definite*

**What the site loaded**

Of these trackers, 84 received a user ID, 22 set a long-lived cookie, 1 received the page URL, 16 only loaded (of 123). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 233 | user ID (`piggybackCookie`, `partnerUID`); 103 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| smartadserver.com | Smartadserver | 183 | user ID (`partneruserid`); 25 ID-sync requests; long-lived cookie (`pid`, `TestIfCookieP`) | `https://ssbsync-global.smartadserver.com/api/sync` |
| doubleclick.net | Google | 171 | user ID (`google_hm`, `google_gid`); 113 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 161 | user ID (`google_gid`, `puid`); 108 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://pixel.rubiconproject.com/exchange/sync.php` |
| id5-sync.com | ID5 | 104 | user ID (`puid`); long-lived cookie (`id5`, `3pi`) | `https://id5-sync.com/api/config/prebid` |
| *…118 more* | | | | |

## Analytics: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The privacy policy for apnews.com states that personal information should not be shared for analytics purposes, but this denial is weakened because the policy discloses this purpose elsewhere. The site was seen loading 75 trackers from companies like PubMatic and Index Exchange, which suggests it does share data for analytics.

**What the policy says**

> Complete and submit the Do Not Sell or Share/Process My Personal Info Form, also available in our Site’s footer and in the navigation menu in the upper left corner and under Settings in our App  
> — *does not, definite*

**What the site loaded**

Of these trackers, 47 received a user ID, 15 set a long-lived cookie, 1 received the page URL, 12 only loaded (of 75). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 233 | user ID (`piggybackCookie`, `partnerUID`); 103 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| casalemedia.com | Index Exchange | 100 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://ssum-sec.casalemedia.com/usermatchredir` |
| openx.net | OpenX | 96 | user ID (`ttd_puid`, `nuid`); 4 ID-sync requests; long-lived cookie (`i`) | `https://u.openx.net/w/1.0/cm` |
| 1rx.io | RhythmOne | 68 | 68 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| criteo.com | Criteo | 65 | user ID (`uid`); 51 ID-sync requests; long-lived cookie (`uid`, `cto_bundle`); page URL | `https://ssp-sync.criteo.com/user-sync/redirect` |
| *…70 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
