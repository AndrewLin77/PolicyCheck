# Privacy policy vs. practice: apnews.com

Crawled 2026-12-12 · [privacy policy](https://apnews.com/privacystatement) · 4 pages visited

## Summary

The privacy policy for apnews.com states that personal information should not be shared for advertising or analytics purposes, but the policy's wording is weakened by its disclosure of these activities elsewhere. Despite this, numerous trackers from companies like PubMatic and Google were observed on the site, leading to a likely contradiction verdict.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Likely contradiction** | 123 | 2855 | 1 |
| analytics | **Likely contradiction** | 75 | 1386 | 1 |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The privacy policy for apnews.com states that personal information should not be shared for advertising purposes. However, this denial is weakened because the policy discloses this purpose elsewhere and 123 advertising trackers were observed on the site, including those from PubMatic, Smartadserver, Google, Magnite, and ID5.

**What the policy says**

> Complete and submit the Do Not Sell or Share/Process My Personal Info Form, also available in our Site’s footer and in the navigation menu in the upper left corner and under Settings in our App  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 233 | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| smartadserver.com | Smartadserver | 183 | `https://ssbsync-global.smartadserver.com/api/sync` |
| doubleclick.net | Google | 171 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 161 | `https://pixel.rubiconproject.com/exchange/sync.php` |
| id5-sync.com | ID5 | 104 | `https://id5-sync.com/api/config/prebid` |
| *…118 more* | | | |

## Analytics: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The privacy policy for apnews.com states that personal information should not be shared for analytics purposes. Similar to the advertising purpose, this denial is weakened because the policy discloses this purpose elsewhere and 75 analytics trackers were observed on the site, including those from PubMatic, Index Exchange, OpenX, RhythmOne, and Criteo.

**What the policy says**

> Complete and submit the Do Not Sell or Share/Process My Personal Info Form, also available in our Site’s footer and in the navigation menu in the upper left corner and under Settings in our App  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 233 | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| casalemedia.com | Index Exchange | 100 | `https://ssum-sec.casalemedia.com/usermatchredir` |
| openx.net | OpenX | 96 | `https://u.openx.net/w/1.0/cm` |
| 1rx.io | RhythmOne | 68 | `https://sync.1rx.io/usersync2/rmpssp` |
| criteo.com | Criteo | 65 | `https://ssp-sync.criteo.com/user-sync/redirect` |
| *…70 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
