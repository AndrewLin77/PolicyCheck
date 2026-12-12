# Privacy policy vs. practice: spendwithpennies.com

Crawled 2026-12-12 · [privacy policy](https://www.spendwithpennies.com/disclosure-and-privacy-policy/) · 4 pages visited

## Summary

The privacy policy at spendwithpennies.com states that they do not share your email address with third parties for advertising or analytics purposes, but the denial is weakened by disclosures elsewhere. Despite these denials, numerous trackers from companies like Google and AdThrive were observed on the site, leading to a likely contradiction in both the advertising and analytics purposes.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Likely contradiction** | 97 | 1440 | 1 |
| analytics | **Likely contradiction** | 57 | 507 | 1 |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The policy states 'We will not share your email address with any third parties,' but this denial is weakened by other disclosures. The site loaded 142 requests from Google, 117 from AdThrive, and many more from other advertising trackers, indicating significant sharing for advertising.

**What the policy says**

> We will not share your email address with any third parties.  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| doubleclick.net | Google | 142 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| adthrive.com | AdThrive | 117 | `https://ads.adthrive.com/sites/541917f5a90318f9194874cf/ads.min.js` |
| googlesyndication.com | Google | 107 | `https://0311ece1a2fe3c9773d7aa6e99a533f2.safeframe.googlesyndication.com/safefra` |
| rubiconproject.com | Magnite | 101 | `https://pixel.rubiconproject.com/token` |
| pubmatic.com | PubMatic | 90 | `https://hbopenbid.pubmatic.com/translator` |
| *…92 more* | | | |

## Analytics: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

Similarly, the policy denies sharing for analytics but is weakened by disclosures elsewhere. The site loaded 90 requests from PubMatic, 36 from OpenX, and numerous other analytics trackers, suggesting that data is being shared for this purpose.

**What the policy says**

> We will not share your email address with any third parties.  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 90 | `https://hbopenbid.pubmatic.com/translator` |
| openx.net | OpenX | 36 | `https://rtb.openx.net/openrtbb/prebidjs` |
| casalemedia.com | Index Exchange | 22 | `https://htlb.casalemedia.com/openrtb/pbjs` |
| tapad.com | Tapad | 20 | `https://pixel.tapad.com/idsync/ex/receive` |
| 1rx.io | RhythmOne | 19 | `https://sync.1rx.io/usersync2/rmpssp` |
| *…52 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
