# Privacy policy vs. practice: merriam-webster.com

Crawled 2026-12-12 · [privacy policy](https://www.merriam-webster.com/privacy-policy) · 4 pages visited

## Summary

Merriam-Webster's privacy policy states it does not use Puku for advertising without consent, but the site still loads numerous advertising trackers from companies like Magnite and Google. This leads to a likely contradiction verdict. The analytics purpose is consistent as the policy discloses using data from services like Google Analytics Demographics and Interest reports, which matches the observed trackers from various analytics providers such as PubMatic and RhythmOne. Overall, the site appears to be more focused on analytics than strictly adhering to its advertising privacy claims.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Likely contradiction** | 123 | 3768 | 1 |
| analytics | **Consistent** | 75 | 1551 | 1 |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The policy states that they do not use Puku for advertising without consent or online behavioral advertising. However, the site loaded over 123 different advertising trackers from companies like Magnite and Google, which contradicts this claim.

**What the policy says**

> For example, we do not use Puku to collect personal information (as broadly defined by COPPA) without a parent or guardian's consent or for purposes of online behavioral advertising.  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| rubiconproject.com | Magnite | 239 | `https://pixel.rubiconproject.com/exchange/sync.php` |
| pubmatic.com | PubMatic | 229 | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| doubleclick.net | Google | 216 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| adsrvr.org | The Trade Desk | 162 | `https://match.adsrvr.org/track/rid` |
| googlesyndication.com | Google | 149 | `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js` |
| *…118 more* | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy discloses using data provided by Google Analytics Demographics and Interest reports for developing services based on user demographics. This is consistent with the observed trackers from analytics providers such as PubMatic and RhythmOne, indicating that the site does engage in analytics tracking.

**What the policy says**

> For our legitimate business interests, we use the data provided by Google Analytics Demographics and Interest reports to develop our services and content around our user demographics, interests, and behavior on our Services.  
> — *does, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 229 | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| 1rx.io | RhythmOne | 100 | `https://sync.1rx.io/usersync2/rmpssp` |
| openx.net | OpenX | 87 | `https://u.openx.net/w/1.0/cm` |
| flashtalking.com | Mediaocean | 85 | `https://secure.flashtalking.com/oba/icon/consumer-privacy-logo-16.png` |
| 33across.com | 33Across | 68 | `https://lexicon.33across.com/v1/envelope` |
| *…70 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
