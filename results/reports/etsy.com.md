# Privacy policy vs. practice: etsy.com

Crawled 2026-12-13 · [privacy policy](https://www.etsy.com/legal/privacy/) · 4 pages visited

## Summary

Etsy's privacy policy states that the company shares data with third parties for advertising and analytics purposes, which matches the observed trackers from companies like Google, Microsoft, The Trade Desk, and others. This consistency leads to a verdict of 'consistent' for both advertising and analytics.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 15 | 91 | 1 |
| analytics | **Consistent** | 8 | 29 | 1 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

Etsy's policy mentions engaging third-party companies for advertising purposes, such as research companies and security providers. The site loads trackers from Google (21 requests), Microsoft (15 requests), and The Trade Desk (14 requests). This aligns with the stated purpose.

**What the policy says**

> Suppliers: Etsy engages third-party companies and individuals (such as research companies, analytics services, and security providers) to help us operate, provide, and advertise the Services.  
> — *does, definite*

**What the site loaded**

Of these trackers, 8 received a user ID, 6 set a long-lived cookie, 1 only loaded (of 15). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| google.com | Google | 21 | user ID (`auid`, `client_id`); page URL | `https://accounts.google.com/gsi/client` |
| bing.com | Microsoft | 15 | long-lived cookie (`MUID`); page URL | `https://bat.bing.com/bat.js` |
| adsrvr.org | The Trade Desk | 14 | user ID (`ttd_tdid`, `google_gid`); 6 ID-sync requests; long-lived cookie (`TDID`, `TDCPM`); page URL | `https://js.adsrvr.org/up_loader.1.1.0.js` |
| doubleclick.net | Google | 8 | user ID (`auid`, `google_hm`); 2 ID-sync requests; long-lived cookie (`IDE`); page URL | `https://ad.doubleclick.net/ccm/s/collect` |
| googletagmanager.com | Google | 8 | loaded only | `https://www.googletagmanager.com/gtm.js` |
| *…10 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy also discloses sharing data for analytics purposes, involving research companies and security providers. Trackers from Google (8 requests), Silver Lake (6 requests), Facebook (4 requests), Tapad (3 requests), and Index Exchange (2 requests) were observed on the site.

**What the policy says**

> Suppliers: Etsy engages third-party companies and individuals (such as research companies, analytics services, and security providers) to help us operate, provide, and advertise the Services.  
> — *does, definite*

**What the site loaded**

Of these trackers, 3 received a user ID, 3 set a long-lived cookie, 1 received the page URL, 1 only loaded (of 8). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| googletagmanager.com | Google | 8 | loaded only | `https://www.googletagmanager.com/gtm.js` |
| qualtrics.com | Silver Lake | 6 | page URL | `https://zn9qqgp5dwqp1x5zv-etsy.siteintercept.qualtrics.com/WRSiteInterceptEngine` |
| facebook.com | Facebook | 4 | user ID (`fbp`); long-lived cookie (`fr`) | `https://www.facebook.com/tr` |
| tapad.com | Tapad | 3 | user ID (`partner_device_id`); 3 ID-sync requests; long-lived cookie (`TapAd_TS`, `TapAd_DID`) | `https://pixel.tapad.com/idsync/ex/receive` |
| casalemedia.com | Index Exchange | 2 | user ID (`external_user_id`); long-lived cookie (`CMID`, `CMPS`) | `https://dsum-sec.casalemedia.com/rum` |
| *…3 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
