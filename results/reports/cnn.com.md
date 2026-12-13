# Privacy policy vs. practice: cnn.com

Crawled 2026-12-12 · [privacy policy](https://www.wbdprivacy.com/policycenter/b2c/en-us) · 4 pages visited

## Summary

CNN's privacy policy clearly states that they share data for advertising and analytics purposes, which matches the trackers observed on their pages. The site uses Google and Optimizely for both advertising and analytics, aligning with the disclosed practices in the policy.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 4 | 25 | 9 |
| analytics | **Consistent** | 1 | 4 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

CNN's privacy policy explicitly mentions working with advertising partners like WBD and Google, as well as hiring vendors to deliver ads. The site loads trackers from Google (15 requests) and Optimizely (4 requests), confirming the use of these services for advertising.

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

Of these trackers, 1 received a user ID, 3 only loaded (of 4). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| google.com | Google | 15 | user ID (`client_id`) | `https://accounts.google.com/gsi/client` |
| googlesyndication.com | Google | 5 | loaded only | `https://pagead2.googlesyndication.com/getconfig/sodar` |
| optimizely.com | Optimizely | 4 | loaded only | `https://cdn.optimizely.com/public/125375509/s/landingprod.js` |
| doubleclick.net | Google | 1 | loaded only | `https://pubads.g.doubleclick.net/adsid/integrator.json` |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that CNN uses third-party services like Google Analytics and Nielsen for analytics purposes, such as improving service performance. The site only loads one tracker from Optimizely, which is consistent with the disclosed use of these services for analytics.

**What the policy says**

> This may include processing payments, email and order fulfillment, administration of contests, customer service, or conducting research and analytics, including recording of mouse movements or clicks, keyboard strokes/touches, page scrolls, typed text or other interactions during a user session.  
> — *does, hedged*

> For example, WBD uses Google Analytics and other third-party services to improve the performance of the Services and for other analytics purposes.  
> — *does, definite*

> On some Services, WBD also uses Nielsen to allow users to contribute to market research.  
> — *does, definite*

**What the site loaded**

Of these trackers, 1 only loaded (of 1). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| optimizely.com | Optimizely | 4 | loaded only | `https://cdn.optimizely.com/public/125375509/s/landingprod.js` |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
