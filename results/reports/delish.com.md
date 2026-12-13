# Privacy policy vs. practice: delish.com

Crawled 2026-12-12 · [privacy policy](https://www.hearst.com/-/us-magazines-privacy-notice) · 4 pages visited

## Summary

Delish.com's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the observed trackers from companies like Google, Facebook, and Integral Ad Science. The site uses these services to provide targeted ads and measure content performance.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 53 | 605 | 21 |
| analytics | **Consistent** | 36 | 228 | 4 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that data is shared for advertising purposes, such as serving you relevant ads across different devices. This aligns with the presence of trackers from Google (113 requests) and other companies like Facebook (30 requests).

**What the policy says**

> On the Hearst Services and on third-party websites, apps or other media, we, our service providers and third parties may use automated means to (a) collect information for targeted advertising purposes or (b) serve you targeted ads.  
> — *does, hedged*

> These technologies may use unique identifiers associated with your browser or device to support targeted advertising.  
> — *does, hedged*

> This helps us provide you with a seamless experience across the browsers and devices you use and serve you with more relevant content and ads on the Hearst Services or elsewhere (e.g., so that we don’t show you the same article twice or to show you personalized or preferred content and ads on the different devices you may use).  
> — *does, definite*

> See section Website (Browser) Opt-Outs for steps you can take to limit browser and mobile app tracking for targeted advertising purposes.  
> — *does, definite*

> Analyzing and measuring the performance, effectiveness and reach of our advertising (including targeted ads) and marketing efforts on the Hearst Services and elsewhere.  
> — *does, definite*

*…and 16 more.*

**What the site loaded**

Of these trackers, 24 received a user ID, 14 set a long-lived cookie, 6 received the page URL, 9 only loaded (of 53). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 113 | user ID (`ppid`, `eo_id_str`); 37 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| adsafeprotected.com | Integral Ad Science | 68 | page URL | `https://cdn.adsafeprotected.com/iasPET.1.js` |
| googlesyndication.com | Google | 66 | loaded only | `https://7f6f32aee33456eb807b784c61fca97a.safeframe.googlesyndication.com/safefra` |
| google.com | Google | 40 | user ID (`client_id`); long-lived cookie (`_GRECAPTCHA`); page URL | `https://accounts.google.com/gsi/client` |
| facebook.com | Facebook | 30 | user ID (`fbp`); long-lived cookie (`fr`); page URL | `https://www.facebook.com/tr/` |
| *…48 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions sharing data with content measurement companies to learn about content performance, which is supported by trackers from services like Facebook (30 requests), Skimbit (28 requests), and Ensighten (20 requests).

**What the policy says**

> To content measurement companies, which help us learn about the performance of content across the internet, including on the Hearst Services.  
> — *does, definite*

> These services include: payment card processing, detecting and preventing fraud and illegal activities, monitoring and maintaining the brand safety and information security, account authentication, email distribution, list processing, postal mailing, cloud computing, analytics, personalization (including for content, ads, and offers), digital content performance measurement and managing sweepstakes, contests, promotions or events.  
> — *does, definite*

> Service providers also facilitate certain advertising and marketing functions, including audience overlap analysis, ad serving, and measurement and auditing of ad performance.  
> — *does, definite*

> We may include third-party measurement software in the Hearst Services to enable market research or to measure digital and video content consumption.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 15 received a user ID, 9 set a long-lived cookie, 4 received the page URL, 8 only loaded (of 36). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| facebook.com | Facebook | 30 | user ID (`fbp`); long-lived cookie (`fr`); page URL | `https://www.facebook.com/tr/` |
| skimresources.com | Skimbit | 28 | loaded only | `https://s.skimresources.com/js/74968X1525073.skimlinks.js` |
| ensighten.com | Ensighten | 20 | page URL | `https://nexus.ensighten.com/hearst/mag/Bootstrap.js` |
| stackadapt.com | Collective Roll | 18 | user ID (`uid`); long-lived cookie (`sa-user-id`, `sa-user-id-v2`); page URL | `https://tags.srv.stackadapt.com/events.js` |
| casalemedia.com | Index Exchange | 10 | user ID (`external_user_id`); long-lived cookie (`CMID`, `CMPS`) | `https://htlb.casalemedia.com/openrtb/pbjs` |
| *…31 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
