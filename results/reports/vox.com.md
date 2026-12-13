# Privacy policy vs. practice: vox.com

Crawled 2026-12-12 · [privacy policy](https://www.voxmedia.com/legal/privacy-notice) · 4 pages visited

## Summary

Vox.com's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the third-party trackers observed on its pages. This indicates consistent behavior with their stated practices.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 126 | 3162 | 23 |
| analytics | **Consistent** | 74 | 1288 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy explicitly mentions sharing Usage Data to target ads both on and off the Services (23 claims). The site loads numerous trackers from companies like Google, Magnite, and Smartadserver, which are commonly used for advertising. This aligns with the policy's disclosure.

**What the policy says**

> We and our third-party service providers use such Usage Data for a variety of purposes including to diagnose problems with our servers and software, to administer the Services, to gather demographic information and to target advertising to you on the Services and elsewhere online.  
> — *does, definite*

> Accordingly, our third-party advertising networks and ad servers will also provide us with information, including reports that will tell us how many ads were presented and clicked on the Services in a manner that does not identify personally any specific individual.  
> — *does, definite*

> We use pixel tags, either provided by us or by our third-party advertisers, service providers and ad networks, to collect information about your visit, including the pages you view, the links you click and other actions taken in connection with our sites and Services and use them in combination with our cookies to provide offers and information of interest to you.  
> — *does, definite*

> Pixel tags also enable ad networks to serve targeted advertisements to you when you visit the Services or other websites.  
> — *does, definite*

> These SDKs allow us to track our conversions and communicate with you across devices, bring you advertising both on and off the Services, customize the app to your interests and preferences and link such across platforms and devices, and provide you with additional functionality, such as the ability to connect our Service with your social media account.  
> — *does, definite*

*…and 18 more.*

**What the site loaded**

Of these trackers, 86 received a user ID, 25 set a long-lived cookie, 2 received the page URL, 13 only loaded (of 126). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 327 | user ID (`auid`, `google_hm`); 143 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 205 | user ID (`google_gid`, `uid`); 106 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`) | `https://micro.rubiconproject.com/prebid/dynamic/7470.js` |
| smartadserver.com | Smartadserver | 196 | user ID (`partneruserid`); 28 ID-sync requests; long-lived cookie (`pid`, `TestIfCookieP`) | `https://ssb-global.smartadserver.com/api/bid` |
| googlesyndication.com | Google | 173 | loaded only | `https://e10a531c9b4e899201d1fb50869f93a5.safeframe.googlesyndication.com/safefra` |
| pubmatic.com | PubMatic | 158 | user ID (`piggybackCookie`, `google_gid`); 36 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_148`) | `https://hbopenbid.pubmatic.com/translator` |
| *…121 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that third parties may collect information on behalf of Vox.com for analytics purposes (3 claims). The site uses trackers from companies such as PubMatic, OpenX, and Index Exchange, which are typically used for analytics. This matches the disclosed practices.

**What the policy says**

> We may contract with third parties to collect this information on our behalf for analytics purposes.  
> — *does, hedged*

> We and our third-party service providers use such Usage Data for a variety of purposes including to diagnose problems with our servers and software, to administer the Services, to gather demographic information and to target advertising to you on the Services and elsewhere online.  
> — *does, definite*

> We share your information with third parties for the purposes of facilitating your requests (such as when you choose to share information with a social network about your activities on the Services) and in connection with tailoring advertisements, measuring and improving our Services and advertising effectiveness, and other enabling enhancements.  
> — *does, definite*

**What the site loaded**

Of these trackers, 47 received a user ID, 16 set a long-lived cookie, 1 received the page URL, 10 only loaded (of 74). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 158 | user ID (`piggybackCookie`, `google_gid`); 36 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_148`) | `https://hbopenbid.pubmatic.com/translator` |
| openx.net | OpenX | 84 | user ID (`ttd_puid`, `nuid`); 8 ID-sync requests; long-lived cookie (`i`) | `https://u.openx.net/w/1.0/cm` |
| casalemedia.com | Index Exchange | 78 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://htlb.casalemedia.com/openrtb/pbjs` |
| 33across.com | 33Across | 65 | user ID (`external_user_id`); 17 ID-sync requests; long-lived cookie (`33x_ps`) | `https://cdn-ima.33across.com/ima.js` |
| 1rx.io | RhythmOne | 63 | 63 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| *…69 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
