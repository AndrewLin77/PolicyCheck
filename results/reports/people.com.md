# Privacy policy vs. practice: people.com

Crawled 2026-12-12 · [privacy policy](https://www.people.inc/brands-privacy) · 4 pages visited

## Summary

People.com's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the trackers observed on its pages. The site uses numerous third-party services like Google, PubMatic, and LiveIntent to facilitate these activities.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 109 | 1777 | 19 |
| analytics | **Consistent** | 65 | 733 | 2 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that personal information is shared for advertising purposes (19 claims), which aligns with the presence of trackers from companies like Google, PubMatic, and Amazon. This leads to a consistent verdict.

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

Of these trackers, 77 received a user ID, 14 set a long-lived cookie, 3 received the page URL, 15 only loaded (of 109). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 197 | user ID (`google_hm`, `ppid`); 92 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 120 | long-lived cookie (`__eoi`) | `https://dc8bf92c58a0404008a0bf0b8713400c.safeframe.googlesyndication.com/safefra` |
| pubmatic.com | PubMatic | 105 | user ID (`partnerUID`, `piggybackCookie`); 29 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_148`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| amazon-adsystem.com | Amazon.com | 94 | user ID (`uid`, `dvp_tuid`); long-lived cookie (`ad-id`) | `https://c.amazon-adsystem.com/aax2/apstag.js` |
| rubiconproject.com | Magnite | 75 | user ID (`google_gid`); 36 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| *…104 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

While the policy mentions analytics as one of several services provided by third parties (2 claims), it is supported by the presence of trackers from companies such as PubMatic, LiveIntent, and OpenX. This also results in a consistent verdict.

**What the policy says**

> We use this information to allow you to log into your account, to communicate or interact with individuals on the social network, to better understand the demographics of our visitors, and to personalize content and advertising.  
> — *does, definite*

> This may include certain vendors and providers who engage in marketing or advertising activities, analytics, or provide mailing or email services, tax and accounting services, product fulfillment, delivery services, payments processing, data enhancement services, fraud prevention, web hosting, or analytic services.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 42 received a user ID, 11 set a long-lived cookie, 2 received the page URL, 10 only loaded (of 65). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 105 | user ID (`partnerUID`, `piggybackCookie`); 29 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_148`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| liadm.com | LiveIntent | 55 | user ID (`bidder_uuid`); 5 ID-sync requests; long-lived cookie (`_li_ss`, `lidid`); page URL | `https://b-code.liadm.com/a-01bi.min.js` |
| flashtalking.com | Mediaocean | 45 | long-lived cookie (`flashtalkingad1`); page URL | `https://servedby.flashtalking.com/imp/8/339843;11385968;201;js;PeopleInc;PeopleD` |
| openx.net | OpenX | 42 | user ID (`ttd_puid`, `nuid`); 1 ID-sync requests; long-lived cookie (`i`); page URL | `https://rtb.openx.net/esp` |
| casalemedia.com | Index Exchange | 41 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`) | `https://htlb.casalemedia.com/openrtb/pbjs` |
| *…60 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
