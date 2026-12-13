# Privacy policy vs. practice: nbcnews.com

Crawled 2026-12-12 · [privacy policy](https://www.nbcuniversalprivacy.com/privacy#accordionheader5) · 4 pages visited

## Summary

The NBCNews.com website consistently discloses sharing personal information for advertising and analytics purposes, which matches the observed trackers from companies like Adobe, Google, and others. This indicates that the site is using third-party tools to personalize ads and track user behavior across different services.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 90 | 1130 | 9 |
| analytics | **Consistent** | 59 | 699 | 1 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that NBCNews.com may share your information with related businesses for advertising purposes, such as delivering personalized marketing. The site loads trackers from companies like Adobe, Google, and Taboola, which are commonly used for targeted advertising.

**What the policy says**

> Our Related Businesses: We may disclose your personal information, including information that personally identifies you, to Our Related Businesses for purposes consistent with those described in our Privacy Policy, including to provide you better services, to personalize your experience, and marketing and advertising.  
> — *does, hedged, has exception*

> Advertising Partners: We may disclose information to better tailor marketing and advertising on our Services and on third-party platforms.  
> — *does, hedged*

> We may also use cookies or other technologies—including tracking technologies offered by third parties—to process this information and deliver personalized advertising to you when you visit other services, including advertising based on certain of your activities on our Services.  
> — *does, hedged*

> Third Party Partners: We may disclose your information to certain third-party partners such as former affiliates, like Versant and its brands; businesses whose products and services we think may interest you; businesses that provide part of the services you are using or have requested; and co-branded and loyalty program partners.  
> — *does, hedged*

> If we believe you may be interested in a partner’s products or services, we may disclose information for them to market to you.  
> — *does, hedged*

*…and 4 more.*

**What the site loaded**

Of these trackers, 56 received a user ID, 17 set a long-lived cookie, 2 received the page URL, 15 only loaded (of 90). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| adobedtm.com | Adobe | 176 | loaded only | `https://assets.adobedtm.com/launch-EN03682f66064449c8b87d78eae3e2fc57.min.js` |
| taboola.com | Taboola | 126 | user ID (`uid`, `google_gid`); 8 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`); page URL | `https://cdn.taboola.com/libtrc/nbcnews/loader.js` |
| doubleclick.net | Google | 85 | user ID (`google_hm`, `auid`); 25 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://cm.g.doubleclick.net/pixel` |
| googlesyndication.com | Google | 77 | loaded only | `https://3d66a7cfbcc4c81beac9cdb24983dc2c.safeframe.googlesyndication.com/safefra` |
| rubiconproject.com | Magnite | 67 | user ID (`google_gid`, `nuid`); 28 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://pixel.rubiconproject.com/exchange/sync.php` |
| *…85 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

NBCNews.com discloses sharing data with analytics providers to measure audience engagement. Trackers from companies such as Adobe, Criteo, and OpenX are observed on the site, confirming this practice.

**What the policy says**

> Audience Measurement and Analytics Companies: We provide information about content you view on the NBCUniversal Services with video measurement services such as Nielsen TV Ratings, as well as other analytics providers.  
> — *does, definite*

**What the site loaded**

Of these trackers, 34 received a user ID, 11 set a long-lived cookie, 1 received the page URL, 13 only loaded (of 59). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| adobedtm.com | Adobe | 176 | loaded only | `https://assets.adobedtm.com/launch-EN03682f66064449c8b87d78eae3e2fc57.min.js` |
| taboola.com | Taboola | 126 | user ID (`uid`, `google_gid`); 8 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`); page URL | `https://cdn.taboola.com/libtrc/nbcnews/loader.js` |
| casalemedia.com | Index Exchange | 45 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://ssum-sec.casalemedia.com/usermatch` |
| criteo.com | Criteo | 42 | 22 ID-sync requests; long-lived cookie (`uid`, `cto_bundle`); page URL | `https://gum.criteo.com/sid/json` |
| openx.net | OpenX | 32 | user ID (`ttd_puid`, `nuid`); long-lived cookie (`i`) | `https://u.openx.net/w/1.0/cm` |
| *…54 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
