# Privacy policy vs. practice: dictionary.com

Crawled 2026-12-12 · [privacy policy](https://www.dictionary.com/terms-and-privacy) · 4 pages visited

## Summary

Dictionary.com's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the third-party trackers observed on its pages. The site uses numerous tracking services from companies like Google, PubMatic, and OpenX to deliver targeted ads and analyze user behavior.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 118 | 4033 | 18 |
| analytics | **Consistent** | 66 | 1585 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy explicitly states that data is shared for advertising purposes, including serving advertisements and delivering targeted ads. The site loads trackers from major companies such as Google (DoubleClick), PubMatic, and Amazon, which are commonly used for this purpose.

**What the policy says**

> TARGETED ADVERTISING AND ANALYTICS.  
> — *does, definite*

> We engage others to provide analytics services, serve advertisements, and perform related services across the web and in mobile applications.  
> — *does, definite*

> This information is used to deliver advertising targeted to your interests on other companies’ sites or mobile apps and to analyze and track data, determine the popularity of certain content, and better understand your activity.  
> — *does, definite*

> Some of the activities described in this section may constitute “targeted advertising,” “sharing,” or “selling” under certain laws.  
> — *does, hedged*

> We require all third parties to respect your privacy and to treat your information in accordance with the law, including when you opt-out of targeted advertising.  
> — *does, definite*

*…and 13 more.*

**What the site loaded**

Of these trackers, 83 received a user ID, 15 set a long-lived cookie, 20 only loaded (of 118). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 296 | user ID (`google_hm`, `google_gid`); 163 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| pubmatic.com | PubMatic | 285 | user ID (`piggybackCookie`, `google_gid`); 109 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| rubiconproject.com | Magnite | 280 | user ID (`puid`, `google_gid`); 171 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| amazon-adsystem.com | Amazon.com | 180 | long-lived cookie (`ad-id`) | `https://c.amazon-adsystem.com/aax2/apstag.js` |
| googlesyndication.com | Google | 180 | loaded only | `https://pagead2.googlesyndication.com/pagead/ping` |
| *…113 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions using data to analyze website traffic and user behavior through pixel tags and other tracking methods. The site indeed loads trackers from companies like PubMatic, OpenX, and Criteo, which are typical tools for analytics.

**What the policy says**

> This information is used to deliver advertising targeted to your interests on other companies’ sites or mobile apps and to analyze and track data, determine the popularity of certain content, and better understand your activity.  
> — *does, definite*

> A pixel tag (also called a web beacon or clear GIF) is a tiny graphic with a unique identifier, embedded invisibly on a webpage (or an online ad or email) that links web pages to particular web servers and their cookies, and may be used for a variety of purposes, such as counting the number of visitors to the Sites, analyzing how users navigate around the Sites, assessing what content or ads are viewed or clicked on by our visitors.  
> — *does, hedged*

> This information is used for frequency capping purposes, to help tailor the ads you see, and to measure the effectiveness of ads.  
> — *does, definite*

**What the site loaded**

Of these trackers, 46 received a user ID, 8 set a long-lived cookie, 12 only loaded (of 66). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 285 | user ID (`piggybackCookie`, `google_gid`); 109 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| openx.net | OpenX | 119 | user ID (`ttd_puid`, `nuid`); 7 ID-sync requests; long-lived cookie (`i`); page URL | `https://rtb.openx.net/openrtbb/prebidjs` |
| 1rx.io | RhythmOne | 100 | 100 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/beachfront` |
| criteo.com | Criteo | 76 | user ID (`uid`); 72 ID-sync requests; long-lived cookie (`uid`, `cto_bundle`); page URL | `https://ssp-sync.criteo.com/user-sync/redirect` |
| 33across.com | 33Across | 69 | user ID (`external_user_id`, `uid`); 17 ID-sync requests; long-lived cookie (`33x_ps`) | `https://cdn-ima.33across.com/ima.js` |
| *…61 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
