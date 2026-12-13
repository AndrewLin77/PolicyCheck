# Privacy policy vs. practice: seriouseats.com

Crawled 2026-12-12 · [privacy policy](https://www.people.inc/brands-privacy) · 4 pages visited

## Summary

Seriouseats.com's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the trackers observed on the site. The presence of Google, PubMatic, and other major ad tech companies indicates extensive tracking activities consistent with these disclosures.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 106 | 1634 | 19 |
| analytics | **Consistent** | 69 | 697 | 2 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that personal information is shared for advertising purposes, such as marketing and analytics. The site loads numerous trackers from Google (206 requests), PubMatic (153 requests), and other companies like The Trade Desk and Amazon.com. This aligns with the stated purpose.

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

Of these trackers, 71 received a user ID, 17 set a long-lived cookie, 3 received the page URL, 15 only loaded (of 106). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 206 | user ID (`google_hm`, `google_gid`); 98 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 167 | loaded only | `https://9872f3f8ec9e49581ef801a9ff3db5aa.safeframe.googlesyndication.com/safefra` |
| pubmatic.com | PubMatic | 153 | user ID (`piggybackCookie`, `partnerUID`); 51 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| adsrvr.org | The Trade Desk | 77 | user ID (`TTD_PUID`, `ttd_puid`); 45 ID-sync requests; long-lived cookie (`TDID`, `uids`) | `https://openads-cdn.adsrvr.org/openadsjs/build/v1.3.0/dotdash/openads-20260707T1` |
| amazon-adsystem.com | Amazon.com | 61 | long-lived cookie (`ad-id`) | `https://c.amazon-adsystem.com/aax2/apstag.js` |
| *…101 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions sharing data for analytics, including marketing activities. Trackers from PubMatic (153 requests), LiveIntent (56 requests), Index Exchange (39 requests), and OpenX (32 requests) are observed, consistent with the stated purpose.

**What the policy says**

> We use this information to allow you to log into your account, to communicate or interact with individuals on the social network, to better understand the demographics of our visitors, and to personalize content and advertising.  
> — *does, definite*

> This may include certain vendors and providers who engage in marketing or advertising activities, analytics, or provide mailing or email services, tax and accounting services, product fulfillment, delivery services, payments processing, data enhancement services, fraud prevention, web hosting, or analytic services.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 42 received a user ID, 13 set a long-lived cookie, 2 received the page URL, 12 only loaded (of 69). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 153 | user ID (`piggybackCookie`, `partnerUID`); 51 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| liadm.com | LiveIntent | 56 | user ID (`bidder_uuid`); 5 ID-sync requests; long-lived cookie (`_li_ss`, `lidid`); page URL | `https://b-code.liadm.com/a-07sk.min.js` |
| casalemedia.com | Index Exchange | 39 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`) | `https://ssum-sec.casalemedia.com/usermatch` |
| openx.net | OpenX | 32 | user ID (`ttd_puid`, `nuid`); 3 ID-sync requests; long-lived cookie (`i`); page URL | `https://rtb.openx.net/esp` |
| 1rx.io | RhythmOne | 29 | user ID (`google_gid`); 29 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync/liveintent/6a447531-73ba-48e0-b779-90aba48c8b1f` |
| *…64 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
