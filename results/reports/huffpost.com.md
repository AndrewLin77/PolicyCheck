# Privacy policy vs. practice: huffpost.com

Crawled 2026-12-12 · [privacy policy](https://www.huffpost.com/static/privacy-policy) · 4 pages visited

## Summary

HuffPost's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the third-party trackers observed on its pages. The site loads numerous tracking scripts from companies like Google, Magnite, and PubMatic for advertising, while also using tools from OpenX and RhythmOne for analytics.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 129 | 4220 | 18 |
| analytics | **Consistent** | 75 | 1874 | 6 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

HuffPost's policy mentions working with third parties to provide products or promotions, including sharing data with 'Advertising Partners' like Google. The site loads trackers from major advertising companies such as Google and Magnite, consistent with the policy.

**What the policy says**

> From time to time, we work with third parties to provide you with products, promotions or other experiences.  
> — *does, hedged*

> Third parties who provide advertising and related services (such as analytics providers and ad networks, our “Advertising Partners” may give us your personal data so that we can compare it to personal data we hold in order to determine if you are the same individual (this is sometimes called “cookie-matching”).  
> — *does, hedged*

> We may collect data from unaffiliated third parties so we can better understand you and provide you with information and offers that may be of interest to you.  
> — *does, hedged*

> We will send marketing messages to you if you have asked us to send you information, bought goods or services from us, or if you provided us with your details when you entered a competition or registered for a promotion.  
> — *does, definite*

> If you opt out of receiving marketing messages, we may still send you non-promotional emails, such as those about your Account or our ongoing business relations.  
> — *does, hedged*

*…and 13 more.*

**What the site loaded**

Of these trackers, 91 received a user ID, 21 set a long-lived cookie, 1 received the page URL, 16 only loaded (of 129). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 351 | user ID (`google_hm`, `eo_id_str`); 130 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 334 | user ID (`google_gid`, `uid`); 195 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`) | `https://pixel.rubiconproject.com/exchange/sync.php` |
| pubmatic.com | PubMatic | 240 | user ID (`piggybackCookie`, `google_gid`); 107 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image8.pubmatic.com/AdServer/ImgSync` |
| amazon-adsystem.com | Amazon.com | 204 | long-lived cookie (`ad-id`) | `https://config.aps.amazon-adsystem.com/configs/3713` |
| googlesyndication.com | Google | 168 | loaded only | `https://pagead2.googlesyndication.com/omsdk/releases/live/omweb-v1.js` |
| *…124 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy discloses that it shares data for analytics purposes, using tools like Google Analytics. The site indeed uses trackers from various analytics providers including PubMatic and OpenX to monitor and improve its services.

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

Of these trackers, 51 received a user ID, 14 set a long-lived cookie, 10 only loaded (of 75). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 240 | user ID (`piggybackCookie`, `google_gid`); 107 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image8.pubmatic.com/AdServer/ImgSync` |
| openx.net | OpenX | 113 | user ID (`ttd_puid`, `nuid`); 9 ID-sync requests; long-lived cookie (`i`) | `https://u.openx.net/w/1.0/cm` |
| 1rx.io | RhythmOne | 101 | user ID (`google_gid`); 101 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| outbrain.com | Outbrain | 95 | user ID (`uid`, `puid`); 66 ID-sync requests; long-lived cookie (`obuid`); page URL | `https://widgets.outbrain.com/outbrain.js` |
| 33across.com | 33Across | 88 | user ID (`external_user_id`, `uid`); 14 ID-sync requests; long-lived cookie (`33x_ps`) | `https://ssc-cms.33across.com/ps/` |
| *…70 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
