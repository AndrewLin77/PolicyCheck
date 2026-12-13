# Privacy policy vs. practice: healthline.com

Crawled 2026-12-12 · [privacy policy](https://www.healthline.com/about/privacy-notice) · 4 pages visited

## Summary

Healthline.com consistently discloses sharing personal information for advertising and analytics purposes, as stated in their privacy policy. The site loads trackers from companies like PubMatic, Magnite (formerly RubiconProject), Google, and OpenX, which align with the disclosed practices.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 107 | 1825 | 4 |
| analytics | **Consistent** | 65 | 882 | 1 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that Healthline shares information for advertising purposes, such as serving targeted ads. The site loads trackers from companies like PubMatic, Magnite (formerly RubiconProject), and Google, which are commonly used for advertising. This matches the disclosed practices.

**What the policy says**

> Marketing information: Details regarding promotional materials you may have requested or received from us, the services in which you are interested, your receipt of newsletters or other promotional communications, and information on your marketing or communication preferences.  
> — *does, definite*

> We may share information about your use of our website with our advertising and analytics partners, who may combine it with other information that you previously provided to them.  
> — *does, hedged*

> Healthline “sells” or “shares” (as those terms are defined by the CCPA) the following categories of personal information to various marketing and advertising vendors for the purposes of serving you with targeted advertisements, either on behalf of us or third parties.  
> — *does, definite*

> In the past 12 months, Healthline has “sold” or “shared” (as those terms are defined by the CCPA) the following categories of personal information to various marketing and advertising vendors for the purposes of serving you with targeted advertisements, either on behalf of us or third parties.  
> — *does, definite*

**What the site loaded**

Of these trackers, 70 received a user ID, 21 set a long-lived cookie, 16 only loaded (of 107). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 214 | user ID (`piggybackCookie`, `partnerUID`); 39 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| rubiconproject.com | Magnite | 135 | user ID (`google_gid`, `puid`); 88 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`) | `https://secure-assets.rubiconproject.com/utils/xapi/multi-sync.html` |
| doubleclick.net | Google | 123 | user ID (`google_hm`, `ppid`); 89 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| technoratimedia.com | Synacor | 83 | user ID (`uid`, `nuid`); 78 ID-sync requests; long-lived cookie (`tads_uid`, `tads_uid_cd`) | `https://ad-cdn.technoratimedia.com/html/usersync.html` |
| openx.net | OpenX | 64 | user ID (`ttd_puid`, `nuid`); 9 ID-sync requests; long-lived cookie (`i`) | `https://us-u.openx.net/w/1.0/cm` |
| *…102 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

Healthline's policy mentions sharing data with analytics vendors to understand website usage patterns. The site loads trackers from companies like PubMatic, OpenX, RhythmOne, 33Across, and Index Exchange, which are typically used for analytics. This aligns with the disclosed practices.

**What the policy says**

> Analytics vendors in order to understand our website traffic and usage patterns, optimize our website, track marketing conversions, and identify potential new customers or users.  
> — *does, definite*

**What the site loaded**

Of these trackers, 41 received a user ID, 13 set a long-lived cookie, 11 only loaded (of 65). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 214 | user ID (`piggybackCookie`, `partnerUID`); 39 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| openx.net | OpenX | 64 | user ID (`ttd_puid`, `nuid`); 9 ID-sync requests; long-lived cookie (`i`) | `https://us-u.openx.net/w/1.0/cm` |
| 1rx.io | RhythmOne | 52 | user ID (`google_gid`); 52 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| 33across.com | 33Across | 36 | user ID (`external_user_id`); 11 ID-sync requests; long-lived cookie (`33x_ps`) | `https://cdn-ima.33across.com/ima.js` |
| casalemedia.com | Index Exchange | 34 | user ID (`external_user_id`, `userId`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://ssum.casalemedia.com/usermatchredir` |
| *…60 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
