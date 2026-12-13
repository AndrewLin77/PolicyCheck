# Privacy policy vs. practice: simplyrecipes.com

Crawled 2026-12-12 · [privacy policy](https://www.people.inc/brands-privacy) · 4 pages visited

## Summary

Simply Recipes' privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the trackers observed on their site. This includes Google, Facebook, and other major ad tech companies like PubMatic and LiveIntent. The policy is consistent with the actual tracking activities, leading to a verdict of 'consistent' for both advertising and analytics purposes.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 105 | 1949 | 19 |
| analytics | **Consistent** | 67 | 839 | 2 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that personal information may be shared with third parties for marketing or advertising activities. The site loads trackers from major companies like Google, Facebook, and PubMatic, which aligns with the stated purpose.

**What the policy says**

> We use this information to allow you to log into your account, to communicate or interact with individuals on the social network, to better understand the demographics of our visitors, and to personalize content and advertising.  
> — *does, definite*

> ● Service Providers and Vendors: Our service providers that perform services on our behalf, such as payment processors or survey and third parties who conduct marketing/advertising and analytics activities on our behalf, collect personal information and may share some or all of this information with us.  
> — *does, hedged*

> ● Promotional Partners: We may disclose personal information to third parties with whom we partner to provide contests, surveys, sweepstakes, or other joint promotional activities.  
> — *does, hedged*

> ● Online Advertising Partners: We may disclose personal information to third-party online advertising partners or permit these partners to collect information from you through our Services to facilitate online advertising and related measurement/attribution activities.  
> — *does, hedged*

> This may include certain vendors and providers who engage in marketing or advertising activities, analytics, or provide mailing or email services, tax and accounting services, product fulfillment, delivery services, payments processing, data enhancement services, fraud prevention, web hosting, or analytic services.  
> — *does, hedged*

*…and 14 more.*

**What the site loaded**

Of these trackers, 70 received a user ID, 16 set a long-lived cookie, 4 received the page URL, 15 only loaded (of 105). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 219 | user ID (`google_hm`, `ppid`); 105 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 198 | loaded only | `https://a4dc356981df5c55f436004ed961775c.safeframe.googlesyndication.com/safefra` |
| facebook.com | Facebook | 111 | user ID (`fbp`); long-lived cookie (`fr`); page URL | `https://www.facebook.com/tr/` |
| pubmatic.com | PubMatic | 106 | user ID (`piggybackCookie`, `google_gid`); 24 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| amazon-adsystem.com | Amazon.com | 73 | long-lived cookie (`ad-id`) | `https://c.amazon-adsystem.com/aax2/apstag.js` |
| *…100 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

While the policy mentions using data to better understand visitor demographics and provide analytics services, it also lists tracking by companies such as Facebook, PubMatic, and LiveIntent. This matches the observed trackers on the site.

**What the policy says**

> We use this information to allow you to log into your account, to communicate or interact with individuals on the social network, to better understand the demographics of our visitors, and to personalize content and advertising.  
> — *does, definite*

> This may include certain vendors and providers who engage in marketing or advertising activities, analytics, or provide mailing or email services, tax and accounting services, product fulfillment, delivery services, payments processing, data enhancement services, fraud prevention, web hosting, or analytic services.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 40 received a user ID, 12 set a long-lived cookie, 2 received the page URL, 13 only loaded (of 67). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| facebook.com | Facebook | 111 | user ID (`fbp`); long-lived cookie (`fr`); page URL | `https://www.facebook.com/tr/` |
| pubmatic.com | PubMatic | 106 | user ID (`piggybackCookie`, `google_gid`); 24 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| liadm.com | LiveIntent | 66 | user ID (`bidder_uuid`); 5 ID-sync requests; long-lived cookie (`_li_ss`, `lidid`); page URL | `https://b-code.liadm.com/a-07mo.min.js` |
| openx.net | OpenX | 54 | user ID (`ttd_puid`, `nuid`); 3 ID-sync requests; long-lived cookie (`i`); page URL | `https://rtb.openx.net/esp` |
| casalemedia.com | Index Exchange | 43 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`) | `https://htlb.casalemedia.com/openrtb/pbjs` |
| *…62 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
