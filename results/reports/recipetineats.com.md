# Privacy policy vs. practice: recipetineats.com

Crawled 2026-12-12 · [privacy policy](https://www.recipetineats.com/nagi-recipetin-eats/privacy-disclosure/) · 4 pages visited

## Summary

Recipetineats.com has an undisclosed analytics tracking issue. The site loads numerous trackers from companies like PubMatic, OpenX, and LiveIntent for analytics purposes, but the privacy policy does not mention any sharing related to analytics.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Undisclosed** | 51 | 328 | 0 |
| advertising | **Consistent** | 79 | 1101 | 1 |

## Analytics: Undisclosed

*Undisclosed: the site loads trackers for this purpose, but the policy says nothing about it.*

The website's privacy policy does not disclose any information about tracking for analytics. However, it loads 51 trackers from companies such as PubMatic, OpenX, and LiveIntent, which are commonly used for analytics. This mismatch leads to the 'undisclosed' verdict.

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 68 | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| openx.net | OpenX | 18 | `https://us-u.openx.net/w/1.0/cm` |
| liadm.com | LiveIntent | 16 | `https://idx.liadm.com/idex/unknown/any` |
| 33across.com | 33Across | 15 | `https://lexicon.33across.com/v1/envelope` |
| tapad.com | Tapad | 15 | `https://pixel.tapad.com/idsync/ex/receive` |
| *…46 more* | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The privacy policy states that third-party companies can serve ads and collect anonymous information, which aligns with the presence of 79 trackers from companies like Google, Integral Ad Science, and AdThrive. This matches the observed trackers, leading to a 'consistent' verdict.

**What the policy says**

> I allow third-party companies (Third Party Companies) to serve ads and in doing so, they may collect certain anonymous information when you visit this web site or mobile application.  
> — *does, hedged*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| adsafeprotected.com | Integral Ad Science | 135 | `https://unified.adsafeprotected.com/v2/2752737/93888651` |
| doubleclick.net | Google | 132 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 105 | `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js` |
| adthrive.com | AdThrive | 83 | `https://ads.adthrive.com/sites/55cb7e3b4bc841bd0c4ea577/ads.min.js` |
| pubmatic.com | PubMatic | 68 | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| *…74 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
