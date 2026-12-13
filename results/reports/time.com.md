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

The policy states it will not share personal information for advertising purposes if you opt-out, but the presence of 111 advertising trackers from companies like Google and Media.net indicates that these practices are still occurring. This mismatch leads to a likely contradiction.

**What the policy says**

> If you opt-out using these choices, we will not disclose or make available such personal information in ways that are considered a “sale” or “sharing” under the CCPA.  
> — *does not, definite*

**What the site loaded**

Of these trackers, 76 received a user ID, 22 set a long-lived cookie, 3 received the page URL, 10 only loaded (of 111). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 221 | user ID (`google_hm`, `ppid`); 104 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://ad.doubleclick.net/favicon.ico` |
| media.net | Media.net Advertising | 200 | user ID (`uid`, `google_gid`); 6 ID-sync requests; long-lived cookie (`visitor-id`, `data-ris`); page URL | `https://warp.media.net/js/tags/clientag.js` |
| pubmatic.com | PubMatic | 139 | user ID (`piggybackCookie`, `google_gid`); 31 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| rubiconproject.com | Magnite | 127 | user ID (`google_gid`); 68 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| googlesyndication.com | Google | 113 | page URL | `https://b04ac2de6db290220a75aa2fd6aeee33.safeframe.googlesyndication.com/safefra` |
| *…106 more* | | | | |

## Analytics: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

Similarly, while the policy denies sharing for analytics purposes, 62 analytics trackers from companies such as OpenX and Index Exchange were observed. This discrepancy also results in a likely contradiction with their stated privacy practices.

**What the policy says**

> If you opt-out using these choices, we will not disclose or make available such personal information in ways that are considered a “sale” or “sharing” under the CCPA.  
> — *does not, definite*

**What the site loaded**

Of these trackers, 42 received a user ID, 12 set a long-lived cookie, 1 received the page URL, 7 only loaded (of 62). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 139 | user ID (`piggybackCookie`, `google_gid`); 31 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| openx.net | OpenX | 75 | user ID (`ttd_puid`, `nuid`); 4 ID-sync requests; long-lived cookie (`i`); page URL | `https://rtb.openx.net/esp` |
| ml314.com | Bombora | 41 | long-lived cookie (`pi`); page URL | `https://ml314.com/tag.aspx` |
| 1rx.io | RhythmOne | 38 | user ID (`google_gid`); 38 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| casalemedia.com | Index Exchange | 37 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`) | `https://htlb.casalemedia.com/openrtb/pbjs` |
| *…57 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
