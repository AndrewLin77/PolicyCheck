# Privacy policy vs. practice: allrecipes.com

Crawled 2026-12-12 · [privacy policy](https://www.people.inc/brands-privacy) · 4 pages visited

## Summary

Allrecipes.com's privacy policy clearly states that it shares information for advertising and analytics purposes, which matches the trackers observed on its pages. The site loads numerous trackers from companies like Google, PubMatic, and LiveIntent, consistent with these disclosures.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 99 | 1348 | 19 |
| analytics | **Consistent** | 63 | 593 | 2 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that personal information is shared for advertising purposes, such as marketing activities and online advertising. The site loads trackers from major companies like Google (PubMatic, DoubleClick), which are commonly used for advertising. This matches the policy's disclosure.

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

Of these trackers, 67 received a user ID, 14 set a long-lived cookie, 3 received the page URL, 15 only loaded (of 99). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 129 | user ID (`partnerUID`, `piggybackCookie`); 32 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_148`) | `https://hbopenbid.pubmatic.com/translator` |
| doubleclick.net | Google | 126 | user ID (`google_hm`, `ppid`); 68 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 91 | loaded only | `https://dfa26a8bdb8a0525d0e00f84ce49ddd7.safeframe.googlesyndication.com/safefra` |
| google.com | Google | 77 | user ID (`auid`); page URL | `https://fundingchoicesmessages.google.com/i/21743608948` |
| liadm.com | LiveIntent | 62 | user ID (`bidder_uuid`); 5 ID-sync requests; long-lived cookie (`_li_ss`, `lidid`); page URL | `https://b-code.liadm.com/a-01b5.min.js` |
| *…94 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions sharing information for analytics purposes, including vendors who engage in such activities. The site indeed loads trackers from companies like PubMatic, LiveIntent, and Index Exchange, which are typically used for analytics. This aligns with the stated purpose.

**What the policy says**

> We use this information to allow you to log into your account, to communicate or interact with individuals on the social network, to better understand the demographics of our visitors, and to personalize content and advertising.  
> — *does, definite*

> This may include certain vendors and providers who engage in marketing or advertising activities, analytics, or provide mailing or email services, tax and accounting services, product fulfillment, delivery services, payments processing, data enhancement services, fraud prevention, web hosting, or analytic services.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 39 received a user ID, 11 set a long-lived cookie, 2 received the page URL, 11 only loaded (of 63). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 129 | user ID (`partnerUID`, `piggybackCookie`); 32 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_148`) | `https://hbopenbid.pubmatic.com/translator` |
| liadm.com | LiveIntent | 62 | user ID (`bidder_uuid`); 5 ID-sync requests; long-lived cookie (`_li_ss`, `lidid`); page URL | `https://b-code.liadm.com/a-01b5.min.js` |
| casalemedia.com | Index Exchange | 33 | user ID (`external_user_id`, `userId`); long-lived cookie (`CMID`, `CMPS`) | `https://htlb.casalemedia.com/openrtb/pbjs` |
| openx.net | OpenX | 26 | user ID (`ttd_puid`, `google_gid`); 2 ID-sync requests; long-lived cookie (`i`) | `https://rtb.openx.net/openrtbb/prebidjs` |
| 1rx.io | RhythmOne | 25 | user ID (`google_gid`); 25 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| *…58 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
