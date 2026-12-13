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

The policy clearly states 'We will not share your email address with any third parties' and similar denials, but the site loaded 53 analytics trackers from companies like PubMatic, OpenX, and Verizon Media. This contradiction indicates a mismatch between what the policy promises and what actually happens.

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

Of these trackers, 33 received a user ID, 14 set a long-lived cookie, 1 received the page URL, 5 only loaded (of 53). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 39 | user ID (`piggybackCookie`, `google_gid`); 14 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| openx.net | OpenX | 24 | user ID (`ttd_puid`); 3 ID-sync requests; long-lived cookie (`i`) | `https://rtb.openx.net/openrtbb/prebidjs` |
| casalemedia.com | Index Exchange | 18 | user ID (`external_user_id`); long-lived cookie (`CMID`, `CMPS`) | `https://htlb.casalemedia.com/openrtb/pbjs` |
| yahoo.com | Verizon Media | 18 | user ID (`puid`, `uid`); 4 ID-sync requests; long-lived cookie (`A3`, `uids`); page URL | `https://ups.analytics.yahoo.com/ups/58404/fed` |
| criteo.com | Criteo | 17 | 13 ID-sync requests; long-lived cookie (`uid`, `cto_bundle`); page URL | `https://gum.criteo.com/sid/json` |
| *…48 more* | | | | |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

While the policy denies sharing for advertising purposes, it is weakened by disclosures elsewhere on the site. Additionally, 90 advertising trackers from companies such as Google and AdThrive were observed, leading to a likely contradiction verdict.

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

Of these trackers, 58 received a user ID, 22 set a long-lived cookie, 2 received the page URL, 8 only loaded (of 90). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 121 | user ID (`google_hm`, `ppid`); 75 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| adthrive.com | AdThrive | 119 | user ID (`uid`); 18 ID-sync requests; long-lived cookie (`adthrive_rnf`, `adt_i`); page URL | `https://ads.adthrive.com/sites/5531445f4f3ba0833a7842a4/ads.min.js` |
| rubiconproject.com | Magnite | 85 | user ID (`google_gid`, `nuid`); 39 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://pixel.rubiconproject.com/token` |
| googlesyndication.com | Google | 71 | loaded only | `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js` |
| pubmatic.com | PubMatic | 39 | user ID (`piggybackCookie`, `google_gid`); 14 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| *…85 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
