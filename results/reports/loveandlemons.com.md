# Privacy policy vs. practice: loveandlemons.com

Crawled 2026-12-12 · [privacy policy](https://www.loveandlemons.com/privacy-policy/) · 4 pages visited

## Summary

The privacy policy of loveandlemons.com states that it does not share data for analytics or advertising purposes, but the site loads numerous trackers from companies like Mediaocean and Google. This mismatch leads to a contradiction in the analytics purpose and a likely contradiction in the advertising purpose.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Contradiction** | 35 | 257 | 1 |
| advertising | **Likely contradiction** | 58 | 755 | 3 |

## Analytics: Contradiction

*Contradiction: the policy definitely says it does not share data for this purpose, yet the site loads such trackers.*

The policy denies sharing for analytics (1 definite denial), but 35 analytics trackers were observed.

**What the policy says**

> This identifier is not your name or email address, and we do not share it with sponsors or other third parties.  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| flashtalking.com | Mediaocean | 69 | `https://cdn.flashtalking.com/armada/tags/placement-ft-inserts/11290546-ftInsert.` |
| deepintent.com | DeepIntent | 22 | `https://cdn.deepintent.com/adchoices/di-adchoices_white.png` |
| pubmatic.com | PubMatic | 20 | `https://hbopenbid.pubmatic.com/translator` |
| liadm.com | LiveIntent | 16 | `https://idx.liadm.com/idex/unknown/any` |
| googletagmanager.com | Google | 13 | `https://www.googletagmanager.com/gtag/js` |
| *…30 more* | | | |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

While the policy denies sharing data for advertising, it does so with some exceptions that are not clear. The site still loads 58 advertising trackers from companies like AdThrive and Google, suggesting a likely contradiction in its privacy practices.

**What the policy says**

> This identifier is not your name or email address, and we do not share it with sponsors or other third parties.  
> — *does not, definite*

> We do not use MCP app request data for third-party advertising or third-party analytics purposes.  
> — *does not, definite*

> We do not sell MCP app personal information, and we do not share MCP app request data with third-party advertising or analytics providers.  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| adthrive.com | AdThrive | 99 | `https://ads.adthrive.com/sites/5c62da580a04d93936608c49/ads.min.js` |
| googlesyndication.com | Google | 83 | `https://pagead2.googlesyndication.com/pagead/ping` |
| doubleclick.net | Google | 71 | `https://stats.g.doubleclick.net/g/collect` |
| flashtalking.com | Mediaocean | 69 | `https://cdn.flashtalking.com/armada/tags/placement-ft-inserts/11290546-ftInsert.` |
| doubleverify.com | DoubleVerify | 39 | `https://cdn.doubleverify.com/dvtp_src.js` |
| *…53 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
