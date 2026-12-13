# Privacy policy vs. practice: food.com

Crawled 2026-12-12 · [privacy policy](https://www.wbdprivacy.com/policycenter/b2c/en-us) · 4 pages visited

## Summary

The food.com website consistently discloses sharing data for advertising and analytics purposes, which matches the observed trackers from companies like Google, Integral Ad Science, Mediaocean, and others. This indicates that the site is likely using these services to personalize ads and gather user behavior data.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 116 | 2292 | 9 |
| analytics | **Consistent** | 73 | 937 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that food.com works with advertising partners like WBD Advertising and Marketing Partners and discloses sharing for advertising purposes. The site loads trackers from companies such as Integral Ad Science, Google, and Mediaocean, which are commonly used for ad targeting and personalization.

**What the policy says**

> WBD Advertising and Marketing Partners.  
> — *does, definite*

> We work with advertising and marketing partners, such as advertisers, app developers, publishers, and data providers that enable us to purchase or deliver ads as well as personalize, target, and measure the performance of those ads or campaigns.  
> — *does, definite*

> WBD hires vendors and other companies to perform services for us such as creation, maintenance, hosting, delivery, and marketing of our Services.  
> — *does, definite*

> Sponsors, Co-promotions, and Branded Programs.  
> — *does, definite*

> Advertising and Marketing Companies.  
> — *does, definite*

*…and 4 more.*

**What the site loaded**

Of these trackers, 78 received a user ID, 19 set a long-lived cookie, 2 received the page URL, 17 only loaded (of 116). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| adsafeprotected.com | Integral Ad Science | 225 | page URL | `https://static.adsafeprotected.com/publisher/925660/ebfdc39c-b42a-11f0-aa09-0e69` |
| doubleclick.net | Google | 214 | user ID (`google_hm`, `auid`); 115 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| flashtalking.com | Mediaocean | 181 | long-lived cookie (`flashtalkingad1`); page URL | `https://cdn.flashtalking.com/armada/tags/placement-ft-inserts/10921879-ftInsert.` |
| rubiconproject.com | Magnite | 165 | user ID (`uid`, `google_gid`); 85 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`) | `https://micro.rubiconproject.com/prebid/dynamic/11078.js` |
| googlesyndication.com | Google | 156 | loaded only | `https://91cd7a61812c0016c284eb95d7795463.safeframe.googlesyndication.com/safefra` |
| *…111 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

food.com mentions using services like Google Analytics and Nielsen for analytics, including recording user interactions. The site indeed loads trackers from companies such as Mediaocean, PubMatic, and Criteo, which are typically used for similar purposes.

**What the policy says**

> This may include processing payments, email and order fulfillment, administration of contests, customer service, or conducting research and analytics, including recording of mouse movements or clicks, keyboard strokes/touches, page scrolls, typed text or other interactions during a user session.  
> — *does, hedged*

> For example, WBD uses Google Analytics and other third-party services to improve the performance of the Services and for other analytics purposes.  
> — *does, definite*

> On some Services, WBD also uses Nielsen to allow users to contribute to market research.  
> — *does, definite*

**What the site loaded**

Of these trackers, 42 received a user ID, 13 set a long-lived cookie, 2 received the page URL, 16 only loaded (of 73). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| flashtalking.com | Mediaocean | 181 | long-lived cookie (`flashtalkingad1`); page URL | `https://cdn.flashtalking.com/armada/tags/placement-ft-inserts/10921879-ftInsert.` |
| pubmatic.com | PubMatic | 127 | user ID (`piggybackCookie`, `google_gid`); 22 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`); page URL | `https://hbopenbid.pubmatic.com/translator` |
| casalemedia.com | Index Exchange | 67 | user ID (`external_user_id`, `userId`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://htlb.casalemedia.com/openrtb/pbjs` |
| 33across.com | 33Across | 52 | user ID (`external_user_id`); 22 ID-sync requests; long-lived cookie (`33x_ps`) | `https://ssc-cms.33across.com/ps/` |
| criteo.com | Criteo | 38 | 17 ID-sync requests; long-lived cookie (`uid`, `cto_bundle`); page URL | `https://gum.criteo.com/sid/json` |
| *…68 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
