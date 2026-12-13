# Privacy policy vs. practice: recipetineats.com

Crawled 2026-12-12 · [privacy policy](https://www.recipetineats.com/nagi-recipetin-eats/privacy-disclosure/) · 4 pages visited

## Summary

Recipetineats.com has an undisclosed analytics tracking issue. The site loads numerous trackers from companies like PubMatic, OpenX, and LiveIntent for analytics purposes, but the privacy policy does not mention any such data collection.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Undisclosed** | 51 | 328 | 0 |
| advertising | **Consistent** | 79 | 1101 | 1 |

## Analytics: Undisclosed

*Undisclosed: the site loads trackers for this purpose, but the policy says nothing about it.*

The website's privacy policy does not disclose any information about tracking visitors for analytics. However, it loads 51 trackers from companies like PubMatic and OpenX, which suggests they are collecting data on user behavior without clear disclosure.

**What the site loaded**

Of these trackers, 28 received a user ID, 15 set a long-lived cookie, 1 received the page URL, 7 only loaded (of 51). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 68 | user ID (`piggybackCookie`, `google_gid`); 26 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| openx.net | OpenX | 18 | user ID (`ttd_puid`); 2 ID-sync requests; long-lived cookie (`i`) | `https://us-u.openx.net/w/1.0/cm` |
| liadm.com | LiveIntent | 16 | user ID (`bidder_uuid`); long-lived cookie (`lidid`, `_li_ss`); page URL | `https://idx.liadm.com/idex/unknown/any` |
| 33across.com | 33Across | 15 | user ID (`external_user_id`); 5 ID-sync requests; long-lived cookie (`33x_ps`) | `https://lexicon.33across.com/v1/envelope` |
| tapad.com | Tapad | 15 | user ID (`partner_device_id`, `ttd_puid`); 13 ID-sync requests; long-lived cookie (`TapAd_TS`, `TapAd_DID`); page URL | `https://pixel.tapad.com/idsync/ex/receive` |
| *…46 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that third-party companies can serve ads and collect anonymous information for advertising. This is consistent with the 79 trackers from companies like Google and Integral Ad Science being loaded on the site, indicating that the site does share data for advertising purposes as stated.

**What the policy says**

> I allow third-party companies (Third Party Companies) to serve ads and in doing so, they may collect certain anonymous information when you visit this web site or mobile application.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 46 received a user ID, 22 set a long-lived cookie, 2 received the page URL, 9 only loaded (of 79). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| adsafeprotected.com | Integral Ad Science | 135 | page URL | `https://unified.adsafeprotected.com/v2/2752737/93888651` |
| doubleclick.net | Google | 132 | user ID (`google_hm`, `ppid`); 75 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 105 | loaded only | `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js` |
| adthrive.com | AdThrive | 83 | user ID (`uid`); 4 ID-sync requests; long-lived cookie (`adthrive_rnf`, `adt_i`); page URL | `https://ads.adthrive.com/sites/55cb7e3b4bc841bd0c4ea577/ads.min.js` |
| pubmatic.com | PubMatic | 68 | user ID (`piggybackCookie`, `google_gid`); 26 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| *…74 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
