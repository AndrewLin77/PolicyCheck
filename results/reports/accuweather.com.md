# Privacy policy vs. practice: accuweather.com

Crawled 2026-12-13 · [privacy policy](https://www.accuweather.com/en/privacy) · 4 pages visited

## Summary

AccuWeather's privacy policy states that they do not sell or share email addresses for marketing purposes, but the site loads numerous advertising trackers from companies like Google and HubSpot. This suggests a likely contradiction with their stated privacy practices.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Likely contradiction** | 14 | 76 | 1 |
| analytics | **Consistent** | 14 | 54 | 3 |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The policy states that AccuWeather does not sell or share email addresses for marketing purposes, but the site loads 14 advertising trackers from companies like Google and HubSpot. This mismatch leads to a likely contradiction verdict.

**What the policy says**

> We do not sell or share Your email address to third parties for marketing campaigns and promotional advertisements that are not for AccuWeather products and services.  
> — *does not, definite*

**What the site loaded**

Of these trackers, 3 received a user ID, 3 set a long-lived cookie, 3 received the page URL, 5 only loaded (of 14). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 15 | user ID (`ppid`, `eo_id_str`); 1 ID-sync requests; long-lived cookie (`IDE`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 14 | loaded only | `https://f5f91300a10c5d7d3144a424021075ed.safeframe.googlesyndication.com/safefra` |
| googletagmanager.com | Google | 9 | loaded only | `https://www.googletagmanager.com/gtag/js` |
| linkedin.com | Microsoft | 7 | 1 ID-sync requests; long-lived cookie (`li_sugr`, `bcookie`); page URL | `https://px.ads.linkedin.com/wa/` |
| hubspot.com | HubSpot | 6 | page URL | `https://js.hubspot.com/web-interactives-embed.js` |
| *…9 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

AccuWeather's policy discloses that they use cookies and other tools for analytics, which matches the observed trackers from companies such as Google, HubSpot, and Parsely. The site is consistent with its stated practices regarding analytics.

**What the policy says**

> Cookies help Us improve the AccuWeather Site by providing Us with information about which parts of the AccuWeather Site are most popular, enabling Us to analyze technical and navigational information about the AccuWeather Site, and helping Us to detect and prevent fraud.  
> — *does, definite*

> We also use cookies and other data collection tools to help improve Your experience with the AccuWeather Site.  
> — *does, definite*

> We keep the AccuWeather Sites secure, prevent fraud and abuse, and perform analytics to improve Our services.  
> — *does, definite*

**What the site loaded**

Of these trackers, 1 received a user ID, 3 set a long-lived cookie, 3 received the page URL, 7 only loaded (of 14). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| googletagmanager.com | Google | 9 | loaded only | `https://www.googletagmanager.com/gtag/js` |
| linkedin.com | Microsoft | 7 | 1 ID-sync requests; long-lived cookie (`li_sugr`, `bcookie`); page URL | `https://px.ads.linkedin.com/wa/` |
| hubspot.com | HubSpot | 6 | page URL | `https://js.hubspot.com/web-interactives-embed.js` |
| parsely.com | Parsely | 6 | page URL | `https://cdn.parsely.com/keys/accuweather.com/p.js` |
| hs-scripts.com | HubSpot | 4 | loaded only | `https://js.hs-scripts.com/50525569.js` |
| *…9 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
