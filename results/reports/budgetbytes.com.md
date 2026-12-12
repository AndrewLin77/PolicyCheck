# Privacy policy vs. practice: budgetbytes.com

Crawled 2026-12-12 · [privacy policy](https://www.budgetbytes.com/privacy-policy/) · 4 pages visited

## Summary

BudgetBytes.com clearly states in its privacy policy that it shares data for advertising and analytics purposes, which matches the third-party trackers observed on the site. The company uses AdThrive, Google, and other services to deliver ads and track user behavior, while also employing tools like Google Analytics to monitor website usage.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 16 | 55 | 3 |
| analytics | **Consistent** | 11 | 37 | 1 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that third-party cookies are used for advertising purposes, which is consistent with the presence of trackers from AdThrive and Google. These companies, such as AdThrive and Google, frequently place tags to monitor interactions and target ads.

**What the policy says**

> A third-party cookie is frequently used in behavioral advertising and analytics and is created by a domain other than the website you are visiting.  
> — *does, definite, has exception*

> Third-party cookies, tags, pixels, beacons and other similar technologies (collectively, “Tags”) may be placed on the Website to monitor interaction with advertising content and to target and optimize advertising.  
> — *does, hedged*

> We utilize third party service providers to deliver our advertising, host our mobile content, process payments and host the shop for the sale of our goods.  
> — *does, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| adthrive.com | AdThrive | 23 | `https://ads.adthrive.com/sites/55cb7b5d4bc841bd0c4e9b78/ads.min.js` |
| doubleclick.net | Google | 6 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| google.com | Google | 6 | `https://www.google.com/rmkt/collect/10792806586/` |
| id5-sync.com | ID5 | 4 | `https://id5-sync.com/api/config/prebid` |
| googletagmanager.com | Google | 3 | `https://www.googletagmanager.com/gtm.js` |
| *…11 more* | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions using Google Analytics for analytics, which aligns with the observed trackers from Cloudflare and comScore. While other services like LiveIntent are also present, they do not contradict the stated purpose of using Google Analytics for tracking website usage.

**What the policy says**

> The Website uses Google Analytics, a web analytics service of Google Inc. (“Google”) which uses Cookies to identify the frequency of use of certain areas of our website and to identify preferences.  
> — *does, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| cloudflare.com | Cloudflare | 21 | `https://challenges.cloudflare.com/turnstile/v0/b/9bc446e81c12/api.js` |
| scorecardresearch.com | comScore | 4 | `https://sb.scorecardresearch.com/cs/6035453/beacon.js` |
| googletagmanager.com | Google | 3 | `https://www.googletagmanager.com/gtm.js` |
| liadm.com | LiveIntent | 2 | `https://idx.liadm.com/idex/unknown/any` |
| 33across.com | 33Across | 1 | `https://lexicon.33across.com/v1/envelope` |
| *…6 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
