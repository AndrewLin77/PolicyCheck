# Privacy policy vs. practice: pinchofyum.com

Crawled 2026-12-12 · [privacy policy](https://pinchofyum.com/privacy-policy) · 4 pages visited

## Summary

Pinchofyum.com's privacy policy explicitly states that it does not share personal information for analytics or advertising purposes, but numerous trackers from companies like PubMatic, OpenX, and Google were observed on the site. This mismatch leads to a contradiction verdict for analytics and a likely contradiction for advertising.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Contradiction** | 53 | 355 | 4 |
| advertising | **Likely contradiction** | 90 | 1071 | 4 |

## Analytics: Contradiction

*Contradiction: the policy definitely says it does not share data for this purpose, yet the site loads such trackers.*

The policy clearly states 'We will not share your email address with any third parties' and similar denials, but the site loaded 53 analytics trackers from companies like PubMatic, OpenX, and Verizon Media. This contradiction indicates a mismatch between the stated privacy practices and actual data handling.

**What the policy says**

> We will not share your email address with any third parties.  
> — *does not, definite*

> ConvertKit will not share your information with any third parties.  
> — *does not, definite*

> At this time, your personal information is not shared with any other third-party applications.  
> — *does not, definite*

> We do not sell (which is defined in the NPICICA as “the exchange of covered information for monetary consideration by the operator to a person for the person to license or sell the covered information to additional persons”) your covered information, which includes:  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 39 | `https://hbopenbid.pubmatic.com/translator` |
| openx.net | OpenX | 24 | `https://rtb.openx.net/openrtbb/prebidjs` |
| casalemedia.com | Index Exchange | 18 | `https://htlb.casalemedia.com/openrtb/pbjs` |
| yahoo.com | Verizon Media | 18 | `https://ups.analytics.yahoo.com/ups/58404/fed` |
| criteo.com | Criteo | 17 | `https://gum.criteo.com/sid/json` |
| *…48 more* | | | |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

While the policy denies sharing for advertising purposes with similar denials as above, the presence of 90 advertising trackers from companies such as Google and AdThrive suggests that the site is likely engaging in activities contrary to its stated privacy practices. This leads to a likely contradiction verdict.

**What the policy says**

> We will not share your email address with any third parties.  
> — *does not, definite*

> ConvertKit will not share your information with any third parties.  
> — *does not, definite*

> At this time, your personal information is not shared with any other third-party applications.  
> — *does not, definite*

> We do not sell (which is defined in the NPICICA as “the exchange of covered information for monetary consideration by the operator to a person for the person to license or sell the covered information to additional persons”) your covered information, which includes:  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| doubleclick.net | Google | 121 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| adthrive.com | AdThrive | 119 | `https://ads.adthrive.com/sites/5531445f4f3ba0833a7842a4/ads.min.js` |
| rubiconproject.com | Magnite | 85 | `https://pixel.rubiconproject.com/token` |
| googlesyndication.com | Google | 71 | `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js` |
| pubmatic.com | PubMatic | 39 | `https://hbopenbid.pubmatic.com/translator` |
| *…85 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
