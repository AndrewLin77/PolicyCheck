# Privacy policy vs. practice: variety.com

Crawled 2026-12-12 · [privacy policy](https://pmc.com/privacy-policy) · 4 pages visited

## Summary

Variety.com's privacy policy is vague about analytics, making it unverifiable. The site loads numerous trackers from companies like Cloudflare and PubMatic, which suggests they are likely collecting data for analytics purposes despite the lack of clear statements in the policy.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 82 | 2800 | 22 |
| advertising | **Consistent** | 132 | 4999 | 13 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The privacy policy at Variety.com mentions that information may be collected and used for unspecified services. However, it does not provide specific details or guarantees about data collection for analytics purposes. The site loads many trackers from companies like Cloudflare and PubMatic, indicating extensive tracking activity, which makes the policy's vague statements unverifiable.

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

Of these trackers, 48 received a user ID, 15 set a long-lived cookie, 3 received the page URL, 16 only loaded (of 82). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| cloudflare.com | Cloudflare | 330 | loaded only | `https://cdnjs.cloudflare.com/ajax/libs/jquery/1.12.4/jquery.min.js` |
| pubmatic.com | PubMatic | 304 | user ID (`piggybackCookie`, `google_gid`); 117 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| tinypass.com | Piano Software | 220 | page URL | `https://cdn.tinypass.com/api/tinypass.min.js` |
| 33across.com | 33Across | 112 | user ID (`external_user_id`, `uid`); 24 ID-sync requests; long-lived cookie (`33x_ps`) | `https://lexicon.33across.com/v1/envelope` |
| 1rx.io | RhythmOne | 108 | user ID (`google_gid`); 108 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| *…77 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that Variety.com may share information with third parties for various services, including advertising. The site indeed loads numerous trackers from companies like Magnite and Google, consistent with this purpose. This matches the observed trackers, leading to a consistent verdict.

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

Of these trackers, 92 received a user ID, 21 set a long-lived cookie, 5 received the page URL, 14 only loaded (of 132). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| rubiconproject.com | Magnite | 457 | user ID (`uid`, `google_gid`); 307 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://prebid-server.rubiconproject.com/cookie_sync` |
| pubmatic.com | PubMatic | 304 | user ID (`piggybackCookie`, `google_gid`); 117 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| tinypass.com | Piano Software | 220 | page URL | `https://cdn.tinypass.com/api/tinypass.min.js` |
| doubleclick.net | Google | 219 | user ID (`google_hm`, `ppid`); 160 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://stats.g.doubleclick.net/g/collect` |
| smartadserver.com | Smartadserver | 142 | user ID (`partneruserid`, `google_gid`); 68 ID-sync requests; long-lived cookie (`pid`, `TestIfCookieP`) | `https://ssbsync-us.smartadserver.com/api/sync` |
| *…127 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
