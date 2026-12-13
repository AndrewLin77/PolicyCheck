# Privacy policy vs. practice: espn.com

Crawled 2026-12-12 · [privacy policy](https://privacy.thewaltdisneycompany.com/en/current-privacy-policy/) · 4 pages visited

## Summary

ESPN's privacy policy clearly states that they share data for advertising purposes, which is consistent with the numerous trackers from companies like Google and Taboola being loaded on their pages. Additionally, ESPN mentions using analytics tools to understand site usage, aligning with the presence of trackers from companies such as The Nielsen Company and OpenX.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 69 | 462 | 4 |
| analytics | **Consistent** | 46 | 246 | 1 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

ESPN's policy states that they share data for advertising purposes, including sending offers and providing targeted ads. This is supported by the frequent loading of trackers from Google (79 requests) and Taboola (62 requests), among others.

**What the policy says**

> Send you offers and promotions for our products and services or third-party products and services;  
> — *does, definite*

> Provide you with targeted advertising based on your activity on our sites and applications and on third-party sites and applications;  
> — *does, definite*

> When we provide you with relevant advertising on third-party sites and applications, we may share limited personal information about you, such as certain identifiers or hashed email address, with third parties.  
> — *does, hedged*

> We may also share such information to provide you with and to measure relevant third-party advertising on our sites and applications.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 36 received a user ID, 17 set a long-lived cookie, 1 received the page URL, 15 only loaded (of 69). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| google.com | Google | 79 | user ID (`auid`); long-lived cookie (`_GRECAPTCHA`); page URL | `https://fundingchoicesmessages.google.com/i/21783347309` |
| taboola.com | Taboola | 62 | user ID (`uid`, `google_gid`); 24 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`) | `https://display.bidder.taboola.com/OpenRTB/TaboolaHB/auction` |
| doubleclick.net | Google | 44 | user ID (`ppid`, `google_hm`); 10 ID-sync requests; long-lived cookie (`IDE`); page URL | `https://securepubads.g.doubleclick.net/pagead/managed/js/gpt/m202612080101/pubad` |
| googlesyndication.com | Google | 28 | loaded only | `https://9b77b12e9087d88eb870b893fa5e12c2.safeframe.googlesyndication.com/safefra` |
| imrworldwide.com | The Nielsen Company | 24 | long-lived cookie (`IMRID`); page URL | `https://cdn-gl.imrworldwide.com/conf/P07264C85-15CD-4A80-8E56-B5BFA6D93296.js` |
| *…64 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions using analytics tools to understand site usage. This matches the presence of trackers from companies like The Nielsen Company (24 requests) and OpenX (14 requests). These trackers help ESPN optimize their services based on user behavior.

**What the policy says**

> Operate, understand, optimize, develop, or improve our sites, applications, products, services and operations, including by using guest survey research and analytics tools; and  
> — *does, definite*

**What the site loaded**

Of these trackers, 19 received a user ID, 13 set a long-lived cookie, 1 received the page URL, 13 only loaded (of 46). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| taboola.com | Taboola | 62 | user ID (`uid`, `google_gid`); 24 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`) | `https://display.bidder.taboola.com/OpenRTB/TaboolaHB/auction` |
| imrworldwide.com | The Nielsen Company | 24 | long-lived cookie (`IMRID`); page URL | `https://cdn-gl.imrworldwide.com/conf/P07264C85-15CD-4A80-8E56-B5BFA6D93296.js` |
| openx.net | OpenX | 14 | user ID (`ttd_puid`); 1 ID-sync requests; long-lived cookie (`i`); page URL | `https://rtb.openx.net/esp` |
| scorecardresearch.com | comScore | 13 | long-lived cookie (`UID`, `XID`); page URL | `https://sb.scorecardresearch.com/cs/3000005/beacon.js` |
| casalemedia.com | Index Exchange | 12 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://htlb.casalemedia.com/openrtb/pbjs` |
| *…41 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
