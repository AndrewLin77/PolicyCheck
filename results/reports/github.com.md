# Privacy policy vs. practice: github.com

Crawled 2026-12-12 · [privacy policy](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement) · 4 pages visited

## Summary

GitHub's privacy policy states that it shares data for advertising and analytics purposes, which is consistent with the third-party trackers observed on its pages. The site uses Google and Microsoft trackers for both advertising and analytics, aligning with the disclosed practices.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 4 | 8 | 10 |
| analytics | **Consistent** | 2 | 89 | 4 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions using third-party cookies for interest-based advertising and employing vendors for marketing purposes. This is supported by the presence of Google and Microsoft trackers on the site.

**What the policy says**

> We may also employ third-party Cookies to gather data for interest-based advertising.  
> — *does, hedged*

> Subprocessors and Service Providers: We may use vendors to provide services on our behalf, including hosting, marketing, advertising, social, analytics, support ticketing, credit card processing, or security services.  
> — *does, hedged*

> When visiting Enterprise Marketing pages, like resources.github.com, on a mobile device these may allow us and our third-party analytics and advertising partners to collect data for sales and marketing purposes.  
> — *does, hedged*

> Some of these cookies and technologies may be provided by third parties, including service providers and advertising partners.  
> — *does, hedged*

> We also use some analytics cookies to provide personalized advertising.  
> — *does, definite*

*…and 5 more.*

**What the site loaded**

Of these trackers, 1 set a long-lived cookie, 3 only loaded (of 4). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 3 | loaded only | `https://ad.doubleclick.net/ddm/activity/src=12280623;u1=;dc_lat=;dc_rdid=;tag_fo` |
| google.com | Google | 2 | loaded only | `https://www.google.com/gmp/conversion/_dc_unique_id=17758753846185012828;_dc_ptd` |
| microsoft.com | Microsoft | 2 | long-lived cookie (`MC1`) | `https://browser.events.data.microsoft.com/OneCollector/1.0/` |
| googleadservices.com | Google | 1 | loaded only | `https://www.googleadservices.com/pagead/conversion/923371515/` |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy indicates that it uses analytics cookies to understand user behavior and improve services, which matches the high number of requests from Contentful and Microsoft trackers observed during the audit.

**What the policy says**

> Non-essential Cookies: Depending on your jurisdiction, we may use online analytics products that use cookies to help us analyze how de-identified users use our Services and to enhance your experience when you use the Services.  
> — *does, hedged*

> Subprocessors and Service Providers: We may use vendors to provide services on our behalf, including hosting, marketing, advertising, social, analytics, support ticketing, credit card processing, or security services.  
> — *does, hedged*

> The GitHub Services use cookies and similar technologies for a variety of purposes, including to store your preferences and settings, enable you to sign-in, analyze how our Services perform, track your interaction with the Services, develop inferences, combat fraud, and fulfill other legitimate purposes.  
> — *does, definite*

> We allow third parties to use analytics cookies to understand how you use our websites so we can make them better.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 1 set a long-lived cookie, 1 only loaded (of 2). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| ctfassets.net | Contentful | 87 | loaded only | `https://images.ctfassets.net/8aevphvgewt8/home2026-9ccb55275227c79b036824fc/b44a` |
| microsoft.com | Microsoft | 2 | long-lived cookie (`MC1`) | `https://browser.events.data.microsoft.com/OneCollector/1.0/` |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
