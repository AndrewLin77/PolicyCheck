# Privacy policy vs. practice: mozilla.org

Crawled 2026-12-12 · [privacy policy](https://www.mozilla.org/en-US/privacy/websites/) · 4 pages visited

## Summary

Mozilla.org's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the trackers observed on its pages. The site uses Google Tag Manager and Google Analytics to track user engagement and improve advertising campaigns, as well as metrics on website usage.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 2 | 6 | 1 |
| analytics | **Consistent** | 2 | 6 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that data is shared for the purpose of understanding the effectiveness of advertising campaigns. The site loads trackers from Google Tag Manager and Google Analytics, which are commonly used for this purpose.

**What the policy says**

> This information helps us understand the effectiveness of our advertising campaigns and improve them.  
> — *does, definite*

**What the site loaded**

Of these trackers, 2 only loaded (of 2). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| googletagmanager.com | Google | 5 | loaded only | `https://www.googletagmanager.com/gtm.js` |
| google-analytics.com | Google | 1 | loaded only | `https://www.google-analytics.com/g/collect` |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions using cookies and third-party services like Google Analytics to understand user engagement with its websites. The site indeed uses these same trackers, confirming the stated purpose of analytics.

**What the policy says**

> Metrics: We may also use cookies, device information, and IP addresses, along with clear GIFs, cookies and third-party services to help us understand in the aggregate how users engage with our products, services, communications, websites, online campaigns, snippets, devices, and other platforms.  
> — *does, hedged*

> Google Analytics, which places a cookie on your device, to obtain metrics on how users engage with our websites.  
> — *does, definite*

> Convert.com and ShareProgress, which place a cookie on your device, to help us test variations of web content.  
> — *does, definite*

**What the site loaded**

Of these trackers, 2 only loaded (of 2). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| googletagmanager.com | Google | 5 | loaded only | `https://www.googletagmanager.com/gtm.js` |
| google-analytics.com | Google | 1 | loaded only | `https://www.google-analytics.com/g/collect` |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.

- Warning: policy text has only 7 paragraphs: check that the saved page is the full policy
