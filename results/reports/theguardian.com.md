# Privacy policy vs. practice: theguardian.com

Crawled 2026-12-12 · [privacy policy](https://www.theguardian.com/help/privacy-policy) · 4 pages visited

## Summary

The Guardian's privacy policy clearly states that it shares data for advertising and analytics purposes, which is consistent with the third-party trackers observed on its pages. The site uses multiple advertising partners like Google, PubMatic, and Magnite to deliver personalized ads, while also employing services such as PubMatic, Index Exchange, and Tapad for analytics and audience insights.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 87 | 930 | 7 |
| analytics | **Consistent** | 45 | 361 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The Guardian's policy explicitly mentions sharing data with service providers like Criteo to deliver personalized advertising. This is confirmed by the presence of trackers from companies such as Google, PubMatic, and Magnite on the site.

**What the policy says**

> We may share your personal data to understand how you interact across our group products or to tailor and offer relevant advertising to you.  
> — *does, hedged*

> Service providers that allow us to deliver personalised advertising to your device, such as Criteo.  
> — *does, definite*

> Service providers that allow us to compare your personal data with information held by advertising partners and identify if you are known to both us and our advertising partner, such as Permutive.  
> — *does, definite*

> We may also share your personal data collected through our sites with our advertising partners, as set out in our cookie policy.  
> — *does, hedged, has exception*

> These partners help us deliver relevant advertising across our sites.  
> — *does, definite*

*…and 2 more.*

**What the site loaded**

Of these trackers, 57 received a user ID, 21 set a long-lived cookie, 1 received the page URL, 8 only loaded (of 87). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 109 | user ID (`google_hm`, `ttd_tdid`); 69 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://www3.doubleclick.net/` |
| pubmatic.com | PubMatic | 68 | user ID (`piggybackCookie`, `google_gid`); 12 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| rubiconproject.com | Magnite | 61 | user ID (`google_gid`); 31 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://pixel.rubiconproject.com/exchange/sync.php` |
| googlesyndication.com | Google | 51 | loaded only | `https://3bd3571fe850af7205f3c15884df5cc9.safeframe.googlesyndication.com/safefra` |
| amazon-adsystem.com | Amazon.com | 42 | long-lived cookie (`ad-id`) | `https://c.amazon-adsystem.com/aax2/apstag.js` |
| *…82 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that it shares data for analytics purposes through services like Sentry and Google Firebase. The observed trackers from companies including PubMatic, Index Exchange, and Tapad align with this purpose.

**What the policy says**

> Error tracking software providers, such as Sentry and Google Firebase, to help us diagnose and fix errors and optimise the performance of our website and apps.  
> — *does, definite*

> Service providers that help us carry out analytics, facilitate audience creation and segmentation and to measure our audience engagement.  
> — *does, definite*

> Service providers that help provide us with insights and analytics that help us to improve our products and services.  
> — *does, definite*

**What the site loaded**

Of these trackers, 32 received a user ID, 10 set a long-lived cookie, 3 only loaded (of 45). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 68 | user ID (`piggybackCookie`, `google_gid`); 12 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| casalemedia.com | Index Exchange | 37 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://ssum-sec.casalemedia.com/usermatch` |
| criteo.com | Criteo | 31 | 20 ID-sync requests; long-lived cookie (`uid`, `cto_bundle`) | `https://grid-bidder.criteo.com/openrtb_2_5/pbjs/auction/request` |
| yahoo.com | Verizon Media | 15 | user ID (`uid`, `ssp_user_id`); 4 ID-sync requests; long-lived cookie (`A3`, `uids`); page URL | `https://connectid.analytics.yahoo.com/connectId-gpt.js` |
| tapad.com | Tapad | 14 | user ID (`partner_device_id`, `ttd_puid`); 14 ID-sync requests; long-lived cookie (`TapAd_TS`, `TapAd_DID`) | `https://pixel.tapad.com/idsync/ex/receive` |
| *…40 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
