# Privacy policy vs. practice: buzzfeed.com

Crawled 2026-12-12 · [privacy policy](https://www.buzzfeed.com/about/privacy?country=en-us) · 4 pages visited

## Summary

BuzzFeed's privacy policy clearly states that it shares data for advertising and analytics purposes, which aligns with the third-party trackers observed on its pages. The site uses multiple advertising partners like Magnite, Google, and PubMatic, as well as analytics tools from companies such as OpenX and Criteo, confirming these practices.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 113 | 3051 | 17 |
| analytics | **Consistent** | 65 | 1200 | 6 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions sharing data with third parties for advertising purposes (17 claims), which is consistent with the presence of trackers from Magnite, Google, PubMatic, and others. This indicates that BuzzFeed collaborates with various ad partners to serve targeted ads.

**What the policy says**

> From time to time, we parties with third parties to provide you with products, promotions or other experiences.  
> — *does, hedged*

> Third parties who provide advertising and related services (such as analytics providers and ad networks, our “Advertising Partners” may give us your personal data so that we can compare it to personal data we hold in order to determine if you are the same individual (this is sometimes called “cookie-matching”).  
> — *does, hedged*

> We may collect data from unaffiliated third parties so we can better understand you and provide you with information and offers that may be of interest to you.  
> — *does, hedged*

> We will send marketing messages to you if you have asked us to send you information, bought goods or services from us, or if you provided us with your details when you entered a competition or registered for a promotion.  
> — *does, definite*

> If you opt out of receiving marketing messages, we may still send you non-promotional emails, such as those about your Account or our ongoing business relations.  
> — *does, hedged*

*…and 12 more.*

**What the site loaded**

Of these trackers, 80 received a user ID, 21 set a long-lived cookie, 12 only loaded (of 113). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| rubiconproject.com | Magnite | 288 | user ID (`uid`, `google_gid`); 159 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`) | `https://micro.rubiconproject.com/prebid/dynamic/13062.js` |
| smartadserver.com | Smartadserver | 192 | user ID (`partneruserid`); 34 ID-sync requests; long-lived cookie (`pid`, `TestIfCookieP`) | `https://ssb-global.smartadserver.com/api/bid` |
| googlesyndication.com | Google | 172 | loaded only | `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js` |
| doubleclick.net | Google | 171 | user ID (`google_hm`, `ttd_tdid`); 90 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| pubmatic.com | PubMatic | 163 | user ID (`piggybackCookie`, `google_gid`); 45 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| *…108 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy discloses sharing data for analytics purposes (6 claims), matching the observed trackers from companies like OpenX and Criteo. These tools help BuzzFeed understand user behavior on its site, improve services, and conduct research.

**What the policy says**

> With vendors, consultants, and other service providers who process your data on our behalf when they provide services to us, for example data analytics, research, marketing and financial services;  
> — *does, definite*

> For example, we may share aggregated or de-identified information with our ad partners and service providers so that we, and they, can understand how people use our Services; this helps us grow our business and improve and develop our products and services.  
> — *does, hedged*

> We also use the analytics tools provided by the social media platforms to help us to understand how people interact with our social media presence, to identify trends and to carry out joint promotional activities with those platforms.  
> — *does, definite*

> Analytics cookies are used by us and by third parties who process data for us for data analytics purposes (for example Google Analytics) so that we can manage and improve the performance and design of our Services and for monitoring, auditing, research and reporting.  
> — *does, hedged*

> On our behalf, Google will use this information to evaluate your use of the Sites, to compile reports on Site activity and to provide us with other services relating to website and internet use.  
> — *does, definite*

*…and 1 more.*

**What the site loaded**

Of these trackers, 43 received a user ID, 14 set a long-lived cookie, 8 only loaded (of 65). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 163 | user ID (`piggybackCookie`, `google_gid`); 45 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| openx.net | OpenX | 81 | user ID (`ttd_puid`, `nuid`); 5 ID-sync requests; long-lived cookie (`i`) | `https://rtb.openx.net/openrtbb/prebidjs` |
| 1rx.io | RhythmOne | 78 | 78 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| 33across.com | 33Across | 77 | user ID (`external_user_id`); 25 ID-sync requests; long-lived cookie (`33x_ps`) | `https://lexicon.33across.com/v1/envelope` |
| criteo.com | Criteo | 71 | 42 ID-sync requests; long-lived cookie (`uid`, `cto_bundle`); page URL | `https://gum.criteo.com/sid/json` |
| *…60 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
