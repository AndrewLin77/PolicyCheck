# Privacy policy vs. practice: rollingstone.com

Crawled 2026-12-12 · [privacy policy](https://pmc.com/privacy-policy) · 4 pages visited

## Summary

Rolling Stone's privacy policy is vague about analytics, making it unverifiable whether the site shares data for this purpose. The site loads numerous trackers from companies like PubMatic and Cloudflare, which suggests they are likely collecting analytics data despite the lack of clear policy statements.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 77 | 2548 | 22 |
| advertising | **Consistent** | 130 | 4912 | 13 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The privacy policy at Rolling Stone is vague about sharing information for analytics purposes. It only mentions that they may collect and use information in various ways, but does not specify how this data will be used or shared. The site loads 77 trackers from companies like PubMatic and Cloudflare, which suggests it is likely collecting and using analytics data, even though the policy doesn't clearly state this.

**What the policy says**

> The information we collect and the purposes for which we use depends on the specific Services and how you interact with PMC.  
> — *does, definite*

> We, or our service providers on our behalf, may collect the following information about you or your use of the Services:  
> — *does, hedged*

> We may aggregate or anonymize information and/or de-identify any information collected through the Services so that such information can no longer reasonably be linked to you or your device (such information, “Aggregate/De-Identified Information”).  
> — *does, hedged*

> We may use and disclose this Aggregate/De-Identified Information for any purpose permitted under the law.  
> — *does, hedged*

> PMC may disclose information collected from and about you on the Services to other companies or individuals as set forth below:  
> — *does, hedged*

*…and 17 more.*

**What the site loaded**

Of these trackers, 50 received a user ID, 16 set a long-lived cookie, 11 only loaded (of 77). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 330 | user ID (`piggybackCookie`, `google_gid`); 136 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| cloudflare.com | Cloudflare | 300 | loaded only | `https://cdnjs.cloudflare.com/ajax/libs/jquery/1.12.4/jquery.min.js` |
| 33across.com | 33Across | 118 | user ID (`external_user_id`); 29 ID-sync requests; long-lived cookie (`33x_ps`) | `https://lexicon.33across.com/v1/envelope` |
| lijit.com | Sovrn Holdings | 110 | user ID (`3pid`, `google_gid`); long-lived cookie (`ljt_reader`, `ljtrtbexp`) | `https://ap.lijit.com/pixel` |
| 1rx.io | RhythmOne | 108 | user ID (`google_gid`); 108 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| *…72 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

Rolling Stone's privacy policy explicitly states that they may share information with third parties for advertising purposes. The site loads trackers from major advertising companies such as Magnite and Google, which aligns with the policy statements. This supports the verdict that the site is consistent in sharing data for advertising.

**What the policy says**

> We may provide access to information to vendors that perform services on our behalf, including subscription and order fulfillment, Event and travel coordination, managing our email lists and sending email messages on our behalf, processing payments, providing customer support, providing analytics, and performing other administrative services, in order to carry out such services.  
> — *does, hedged*

> Third Party Contests and Promotions Providers.  
> — *does, definite*

> From time to time, we partner with a retailer or other third party to offer products, services, subscriptions, Events and summits, and other applications on a co-branded or cross-promotional basis (“Co-Branded Areas”), such as ChartStars in connection with Billboard.  
> — *does, hedged*

> We may disclose your information to third parties whose offerings may interest you such as other marketers, magazine publishers, retailers, participatory databases, Event sponsors and non-profit organizations.  
> — *does, hedged*

> This includes licensing information about your interests and activities, and marketing segments created with such data, which we may disclose to third parties for their marketing purposes.  
> — *does, hedged*

*…and 8 more.*

**What the site loaded**

Of these trackers, 95 received a user ID, 22 set a long-lived cookie, 2 received the page URL, 11 only loaded (of 130). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| rubiconproject.com | Magnite | 456 | user ID (`uid`, `google_gid`); 294 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://prebid-server.rubiconproject.com/cookie_sync` |
| pubmatic.com | PubMatic | 330 | user ID (`piggybackCookie`, `google_gid`); 136 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| doubleclick.net | Google | 285 | user ID (`auid`, `google_hm`); 186 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://googleads.g.doubleclick.net/pagead/viewthroughconversion/662871975/` |
| bidswitch.net | IPONWEB | 126 | user ID (`cr_user_id`, `user_id`); 109 ID-sync requests; long-lived cookie (`tuuid`, `c`) | `https://x.bidswitch.net/sync` |
| adsafeprotected.com | Integral Ad Science | 125 | page URL | `https://pixel.adsafeprotected.com/rjss/st/3139344/97263572/skeleton.js` |
| *…125 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
