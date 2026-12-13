# Privacy policy vs. practice: sallysbakingaddiction.com

Crawled 2026-12-12 · [privacy policy](https://sallysbakingaddiction.com/privacy-policy/) · 4 pages visited

## Summary

Sally's Baking Addiction's privacy policy mentions sharing information with third parties for analytics and advertising, but the details are vague. The site loads multiple trackers from companies like Cloudflare, comScore, Google, and AdThrive, which suggests it is engaging in both analytics and targeted advertising activities, consistent with the policy statements.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 11 | 37 | 8 |
| advertising | **Consistent** | 15 | 44 | 4 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The privacy policy states that third parties may use cookies to collect information about users when they visit the site. However, the policy does not specify which companies are involved or how this data is used. The site loads trackers from Cloudflare, comScore, Google, and others, indicating it likely uses analytics services but the exact details cannot be verified.

**What the policy says**

> These third parties may use cookies alone or in conjunction with web beacons or other tracking technologies to collect information about you when you use our website.  
> — *does, hedged*

> The information they collect may be associated with your personal information or they may collect information, including personal information, about your online activities over time and across different websites and other online services.  
> — *does, hedged*

> In any other way we may describe when you provide the information.  
> — *does, hedged*

> We may disclose aggregated information about our users, and information that does not identify any individual, without restriction.  
> — *does, hedged*

> We may disclose personal information that we collect or you provide as described in this privacy policy:  
> — *does, hedged, has exception*

*…and 3 more.*

**What the site loaded**

Of these trackers, 6 set a long-lived cookie, 1 received the page URL, 4 only loaded (of 11). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| cloudflare.com | Cloudflare | 21 | loaded only | `https://challenges.cloudflare.com/turnstile/v0/b/9bc446e81c12/api.js` |
| scorecardresearch.com | comScore | 4 | long-lived cookie (`UID`, `XID`); page URL | `https://sb.scorecardresearch.com/cs/6035453/beacon.js` |
| googletagmanager.com | Google | 3 | loaded only | `https://www.googletagmanager.com/gtag/js` |
| liadm.com | LiveIntent | 2 | long-lived cookie (`lidid`); page URL | `https://idx.liadm.com/idex/unknown/any` |
| criteo.com | Criteo | 1 | long-lived cookie (`cto_bundle`, `uid`); page URL | `https://gum.criteo.com/sid/json` |
| *…6 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy clearly states that third parties serve ads on the site and may use this information for interest-based advertising. The site indeed loads trackers from companies like AdThrive, ID5, Google, and The Trade Desk, which are commonly used in targeted advertising. This aligns with the policy's disclosure.

**What the policy says**

> Some content or applications, including advertisements, on the Website are served by third-parties, including advertisers, ad networks and servers, content providers, and application providers.  
> — *does, definite*

> They may use this information to provide you with interest-based (behavioral) advertising or other targeted content.  
> — *does, hedged*

> Sally’s Baking may also participate in other non-specified affiliate programs, which have the capability to track the referrals to their websites and utilize cookies to track visits for the purposes of assigning commission on these sales.  
> — *does, hedged*

> To third parties to market their products or services to you.  
> — *does, definite*

**What the site loaded**

Of these trackers, 1 received a user ID, 9 set a long-lived cookie, 1 received the page URL, 4 only loaded (of 15). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| adthrive.com | AdThrive | 21 | long-lived cookie (`adthrive_rnf`); page URL | `https://ads.adthrive.com/sites/566aefa94856897050ee7303/ads.min.js` |
| id5-sync.com | ID5 | 4 | long-lived cookie (`id5`) | `https://id5-sync.com/api/config/prebid` |
| doubleclick.net | Google | 3 | loaded only | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googletagmanager.com | Google | 3 | loaded only | `https://www.googletagmanager.com/gtag/js` |
| adsrvr.org | The Trade Desk | 2 | 2 ID-sync requests; long-lived cookie (`TDID`) | `https://match.adsrvr.org/track/rid` |
| *…10 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
