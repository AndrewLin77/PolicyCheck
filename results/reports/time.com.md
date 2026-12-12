# Privacy policy vs. practice: time.com

Crawled 2026-12-12 · [privacy policy](https://legal.time.com/us-privacy-policy) · 4 pages visited

## Summary

Time.com's privacy policy states it does not share personal information for advertising or analytics purposes, but the presence of numerous trackers from companies like Google and Media.net for advertising, and OpenX for analytics, suggests these practices may still occur. This leads to a likely contradiction in their stated privacy policies.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Likely contradiction** | 111 | 2338 | 1 |
| analytics | **Likely contradiction** | 62 | 892 | 1 |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The policy states it will not share personal information for advertising purposes if you opt-out. However, 111 advertising trackers from companies like Google and Media.net were observed on the site. This suggests a contradiction between the policy's stance and actual practices.

**What the policy says**

> If you opt-out using these choices, we will not disclose or make available such personal information in ways that are considered a “sale” or “sharing” under the CCPA.  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| doubleclick.net | Google | 221 | `https://ad.doubleclick.net/favicon.ico` |
| media.net | Media.net Advertising | 200 | `https://warp.media.net/js/tags/clientag.js` |
| pubmatic.com | PubMatic | 139 | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| rubiconproject.com | Magnite | 127 | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| googlesyndication.com | Google | 113 | `https://b04ac2de6db290220a75aa2fd6aeee33.safeframe.googlesyndication.com/safefra` |
| *…106 more* | | | |

## Analytics: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The policy similarly states it will not share personal information for analytics purposes if you opt-out, but 62 trackers from companies like OpenX were found. This indicates a mismatch between the stated privacy protections and observed activities.

**What the policy says**

> If you opt-out using these choices, we will not disclose or make available such personal information in ways that are considered a “sale” or “sharing” under the CCPA.  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 139 | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| openx.net | OpenX | 75 | `https://rtb.openx.net/esp` |
| ml314.com | Bombora | 41 | `https://ml314.com/tag.aspx` |
| 1rx.io | RhythmOne | 38 | `https://sync.1rx.io/usersync2/rmpssp` |
| casalemedia.com | Index Exchange | 37 | `https://htlb.casalemedia.com/openrtb/pbjs` |
| *…57 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
