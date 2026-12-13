# Privacy policy vs. practice: foodnetwork.com

Crawled 2026-12-12 · [privacy policy](https://www.wbdprivacy.com/policycenter/b2c/en-us) · 4 pages visited

## Summary

foodnetwork.com's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the third-party trackers observed on its pages. The site uses multiple companies like Google, Magnite, and PubMatic for both advertising and analytics, indicating consistent adherence to their stated practices.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 117 | 2042 | 9 |
| analytics | **Consistent** | 78 | 941 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy explicitly mentions working with advertising partners such as Google and Magnite. The site loads numerous trackers from these companies, including DoubleClick.net and RubiconProject.com, confirming the use for advertising.

**What the policy says**

> WBD Advertising and Marketing Partners.  
> — *does, definite*

> We work with advertising and marketing partners, such as advertisers, app developers, publishers, and data providers that enable us to purchase or deliver ads as well as personalize, target, and measure the performance of those ads or campaigns.  
> — *does, definite*

> WBD hires vendors and other companies to perform services for us such as creation, maintenance, hosting, delivery, and marketing of our Services.  
> — *does, definite*

> Sponsors, Co-promotions, and Branded Programs.  
> — *does, definite*

> Advertising and Marketing Companies.  
> — *does, definite*

*…and 4 more.*

**What the site loaded**

Of these trackers, 82 received a user ID, 16 set a long-lived cookie, 1 received the page URL, 18 only loaded (of 117). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 180 | user ID (`auid`, `google_hm`); 96 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 155 | user ID (`uid`, `google_gid`); 81 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`) | `https://micro.rubiconproject.com/prebid/dynamic/11078.js` |
| adsafeprotected.com | Integral Ad Science | 146 | page URL | `https://static.adsafeprotected.com/publisher/925660/ebfdc39c-b42a-11f0-aa09-0e69` |
| pubmatic.com | PubMatic | 125 | user ID (`piggybackCookie`, `google_gid`); 19 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_377`); page URL | `https://hbopenbid.pubmatic.com/translator` |
| googlesyndication.com | Google | 78 | loaded only | `https://64d809c6129f42322e66e3580d930a29.safeframe.googlesyndication.com/safefra` |
| *…112 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

While the policy is more general about analytics, it does mention using services like Google Analytics and Nielsen. The presence of trackers from companies such as PubMatic, Index Exchange, and New Relic supports this purpose.

**What the policy says**

> This may include processing payments, email and order fulfillment, administration of contests, customer service, or conducting research and analytics, including recording of mouse movements or clicks, keyboard strokes/touches, page scrolls, typed text or other interactions during a user session.  
> — *does, hedged*

> For example, WBD uses Google Analytics and other third-party services to improve the performance of the Services and for other analytics purposes.  
> — *does, definite*

> On some Services, WBD also uses Nielsen to allow users to contribute to market research.  
> — *does, definite*

**What the site loaded**

Of these trackers, 47 received a user ID, 12 set a long-lived cookie, 1 received the page URL, 18 only loaded (of 78). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 125 | user ID (`piggybackCookie`, `google_gid`); 19 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_377`); page URL | `https://hbopenbid.pubmatic.com/translator` |
| casalemedia.com | Index Exchange | 59 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://htlb.casalemedia.com/openrtb/pbjs` |
| liadm.com | LiveIntent | 56 | user ID (`bidder_uuid`); 3 ID-sync requests; long-lived cookie (`_li_ss`, `lidid`); page URL | `https://b-code.liadm.com/a-01q4.min.js` |
| newrelic.com | New Relic | 52 | loaded only | `https://js-agent.newrelic.com/286.d701d70f-1.234.0.min.js` |
| openx.net | OpenX | 51 | user ID (`google_gid`, `nuid`); 4 ID-sync requests; long-lived cookie (`i`) | `https://us-u.openx.net/w/1.0/sd` |
| *…73 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
