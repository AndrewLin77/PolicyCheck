# Privacy policy vs. practice: eonline.com

Crawled 2026-12-12 · [privacy policy](https://www.versantprivacy.com/privacy) · 4 pages visited

## Summary

eonline.com's privacy policy suggests it does not share data for advertising purposes, but the site loads numerous advertising trackers from companies like Taboola and Google. This leads to a likely contradiction verdict. For analytics, the policy is consistent with the observed trackers from companies such as Nielsen TV Ratings and Adobe, leading to a consistent verdict.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Likely contradiction** | 111 | 1874 | 1 |
| analytics | **Consistent** | 70 | 1064 | 1 |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The privacy policy states that disclosure to Affiliates is not considered sharing for targeted advertising. However, the site loads 111 advertising trackers from companies like Taboola and Google, which suggests a contradiction in practice.

**What the policy says**

> In many locations, disclosure to Affiliates is not a sale or sharing for targeted advertising.  
> — *does not, definite*

**What the site loaded**

Of these trackers, 67 received a user ID, 22 set a long-lived cookie, 4 received the page URL, 18 only loaded (of 111). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| taboola.com | Taboola | 302 | user ID (`google_gid`, `uid`); 46 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`); page URL | `https://c2.taboola.com/nr/eonline-eonline/newsroom.js` |
| doubleclick.net | Google | 172 | user ID (`auid`, `google_hm`); 108 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 96 | page URL | `https://pagead2.googlesyndication.com/ccm/collect` |
| tribalfusion.com | Exponential Interactive | 93 | user ID (`userId`, `cm_user_id`); long-lived cookie (`ANON_ID`); page URL | `https://a4.tribalfusion.com/tags/rubiconusbidder/rubiconus/tags.js` |
| adobedtm.com | Adobe | 79 | loaded only | `https://assets.adobedtm.com/launch-ENfb0d8c9c83a248f186134c5888716f23.min.js` |
| *…106 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy clearly discloses sharing data with analytics providers such as Nielsen TV Ratings and Adobe. The site indeed loads trackers from these companies, making the verdict consistent.

**What the policy says**

> Research and Measurement Companies: We provide information about content you view on the Versant Services with video measurement services such as Nielsen TV Ratings, as well as other analytics providers.  
> — *does, definite*

**What the site loaded**

Of these trackers, 39 received a user ID, 14 set a long-lived cookie, 2 received the page URL, 15 only loaded (of 70). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| taboola.com | Taboola | 302 | user ID (`google_gid`, `uid`); 46 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`); page URL | `https://c2.taboola.com/nr/eonline-eonline/newsroom.js` |
| adobedtm.com | Adobe | 79 | loaded only | `https://assets.adobedtm.com/launch-ENfb0d8c9c83a248f186134c5888716f23.min.js` |
| pubmatic.com | PubMatic | 74 | user ID (`piggybackCookie`, `partnerUID`); 12 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| imrworldwide.com | The Nielsen Company | 59 | long-lived cookie (`IMRID`); page URL | `https://cdn-gl.imrworldwide.com/conf/P7B7DDF6C-EBA7-42BE-BEF2-232D0A48C49A.js` |
| casalemedia.com | Index Exchange | 52 | user ID (`external_user_id`, `userID`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://htlb.casalemedia.com/openrtb/pbjs` |
| *…65 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
