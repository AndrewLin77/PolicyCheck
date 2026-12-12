# Privacy policy vs. practice: usatoday.com

Crawled 2026-12-12 · [privacy policy](https://cm.usatoday.com/privacy) · 4 pages visited

## Summary

usatoday.com's privacy policy clearly states that it shares user data for advertising and analytics purposes, which matches the observed trackers from companies like Google, Integral Ad Science, Magnite, PubMatic, and others. This consistency leads to a verdict of 'consistent' for both advertising and analytics.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 120 | 2904 | 9 |
| analytics | **Consistent** | 70 | 1317 | 2 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that user data is shared for various business purposes including targeted advertising. The site loads trackers from major companies like Google, Integral Ad Science, Magnite, and PubMatic, which align with the stated purpose.

**What the policy says**

> Some of our Services can provide content or advertising based on your GPS (Global Positioning System) location if you enable this feature.  
> — *does, hedged*

> We use this demographic information for various business and commercial purposes such as by way of example to obtain insights about our users, evaluate the effectiveness of our Services and the likelihood of response to offers for our Services, determine what content to deliver, serve targeted advertisements and conduct marketing campaigns.  
> — *does, definite*

> We can also use these algorithms or models to create groups of users united by common attributes or interests (called “audiences”) which are identified by a random ID that is then shared with our ad server to enable targeted advertising on our Services.  
> — *does, hedged*

> We may share your information with third parties that provide advertising, content and other functionalities to us for the reasons disclosed in Section II, above.  
> — *does, hedged*

> This includes sharing your information with third parties for targeted advertising, to measure and analyze ad performance, to run sweepstakes or live events, or to improve and enhance our Product and Service functionality.  
> — *does, definite*

*…and 4 more.*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| doubleclick.net | Google | 253 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 224 | `https://8ee72fb02ab2c3f1f9aedc483c5df8d6.safeframe.googlesyndication.com/safefra` |
| adsafeprotected.com | Integral Ad Science | 218 | `https://static.adsafeprotected.com/publisher/922805/e8d59411-27ac-11f1-aa09-0e69` |
| rubiconproject.com | Magnite | 194 | `https://pixel.rubiconproject.com/exchange/sync.php` |
| pubmatic.com | PubMatic | 184 | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| *…115 more* | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions using user data to evaluate the effectiveness of services and improve functionality through analytics. Trackers from companies such as PubMatic, Mediaocean, Taboola, Index Exchange, and OpenX are observed on the site, supporting this purpose.

**What the policy says**

> We use this demographic information for various business and commercial purposes such as by way of example to obtain insights about our users, evaluate the effectiveness of our Services and the likelihood of response to offers for our Services, determine what content to deliver, serve targeted advertisements and conduct marketing campaigns.  
> — *does, definite*

> This includes sharing your information with third parties for targeted advertising, to measure and analyze ad performance, to run sweepstakes or live events, or to improve and enhance our Product and Service functionality.  
> — *does, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 184 | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| flashtalking.com | Mediaocean | 160 | `https://servedby.flashtalking.com/imp/8/225291;7892497;201;jsappend;QuantcastAdo` |
| taboola.com | Taboola | 112 | `https://cdn.taboola.com/libtrc/usatodaydemo/loader.js` |
| casalemedia.com | Index Exchange | 64 | `https://ssum-sec.casalemedia.com/usermatch` |
| openx.net | OpenX | 63 | `https://u.openx.net/w/1.0/cm` |
| *…65 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
