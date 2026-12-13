# Privacy policy vs. practice: tasteofhome.com

Crawled 2026-12-12 · [privacy policy](https://www.trustedmediabrands.com/privacy-policy/) · 4 pages visited

## Summary

tasteofhome.com's privacy policy states that it does not share personally identifiable video viewing information for analytics purposes, but this is weakened by an exception. The site still loads trackers from Facebook and Google Analytics, leading to a likely contradiction verdict on analytics tracking. For advertising, the policy allows sharing personal information with third parties, which matches the observed trackers from Facebook, Google, and other partners, making the verdict consistent in this area.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Likely contradiction** | 3 | 4 | 1 |
| advertising | **Consistent** | 3 | 4 | 14 |

## Analytics: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The site's privacy policy states that it does not share personally identifiable video viewing information for analytics purposes. However, there is an exception to this rule, and trackers from Facebook, Google Analytics, and Google Tag Manager were observed on the pages visited. This leads to a likely contradiction verdict because the policy denies sharing but allows exceptions or has narrow scopes.

**What the policy says**

> We do not knowingly disclose personally identifiable video viewing information except as permitted by law or with appropriate consent.  
> — *does not, definite, has exception*

**What the site loaded**

Of these trackers, 1 received the page URL, 2 only loaded (of 3). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| facebook.net | Facebook | 2 | loaded only | `https://connect.facebook.net/en_US/sdk.js` |
| google-analytics.com | Google | 1 | page URL | `https://www.google-analytics.com/g/collect` |
| googletagmanager.com | Google | 1 | loaded only | `https://www.googletagmanager.com/gtag/js` |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The privacy policy discloses that personal information can be shared with third parties for advertising purposes, including interest-based or cross-context behavioral advertising. This matches the observed trackers from Facebook and Google, leading to a consistent verdict as the site is in line with its stated practices.

**What the policy says**

> We may disclose your personal information with our subsidiaries and affiliates, to contractors, service providers, and other external parties we use to support our business or who act on our behalf, for example, to make the Service available, enhance functionality, or provide services related to the Service or fulfillment of subscriptions or orders for any of our publications or other products and services (such as sending emails, processing credit cards, fulfilling subscriptions and other orders, providing customer service, and performing data-, information technology-, or marketing-related services), and/or who assist us in producing, delivering, billing, collecting payment for, renewing and otherwise managing content, samples, products, and gifts and prizes.  
> — *does, hedged*

> We may disclose your personal information, along with certain other information about you (such as your interest in particular health or lifestyle topics or your subscription information), available to other parties for the purpose of offering products and services that may interest you, unless you opt out of promotions and newsletters.  
> — *does, hedged, has exception*

> Advertising on CTV Services may include:  
> — *does, hedged*

> Interest-based or cross-context behavioral advertising, which may involve sharing device identifiers with advertising and measurement partners to deliver and measure ads across services  
> — *does, hedged*

> We may sell or share your personal information to third parties, including marketing, analytics, and advertising partners.  
> — *does, hedged*

*…and 9 more.*

**What the site loaded**

Of these trackers, 1 received the page URL, 2 only loaded (of 3). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| facebook.net | Facebook | 2 | loaded only | `https://connect.facebook.net/en_US/sdk.js` |
| google-analytics.com | Google | 1 | page URL | `https://www.google-analytics.com/g/collect` |
| googletagmanager.com | Google | 1 | loaded only | `https://www.googletagmanager.com/gtag/js` |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
