# Privacy policy vs. practice: cbsnews.com

Crawled 2026-12-12 · [privacy policy](https://www.viacomcbsprivacy.com/policy) · 4 pages visited

## Summary

CBS News' privacy policy mentions sharing information for analytics and advertising purposes, but the specific trackers observed do not align with these disclosures. The site loads numerous tracking scripts from various companies like Google, PubMatic, and RhythmOne, which are typically used for advertising and analytics, yet the policy is vague about how this data is shared and used, making it hard to verify their claims. Overall, CBS News appears to be using more trackers than its privacy policy clearly describes or justifies based on stated purposes.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 79 | 1692 | 9 |
| advertising | **Consistent** | 133 | 3986 | 17 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The policy states that the company shares information with business partners for various services, including analytics and market research. However, it does not specify which types of personal data are shared or how they are used. The site loads many trackers from companies like PubMatic, RhythmOne, and Mediaocean, indicating extensive tracking activities. Since the policy is vague about these details, the verdict is 'unverifiable'.

**What the policy says**

> The information we share about you varies based on the Paramount Services you are interacting with.  
> — *does, definite*

> The types of personal information we share include all the types of personal information listed above.  
> — *does, definite*

> These business partners use the information we give them as described in their privacy policies.  
> — *does, vague, has exception*

> The types of personal information that we share include online identifiers and information about what you like to do online, your preferences, as well as other details we learn about you.  
> — *does, definite*

> Sometimes we segment our consumers based on their interests and we share those groups with companies that will provide additional insights about that group.  
> — *does, hedged*

*…and 4 more.*

**What the site loaded**

Of these trackers, 53 received a user ID, 14 set a long-lived cookie, 2 received the page URL, 10 only loaded (of 79). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 207 | user ID (`piggybackCookie`, `google_gid`); 80 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| 1rx.io | RhythmOne | 141 | user ID (`google_gid`); 132 ID-sync requests; long-lived cookie (`_rxuuid`); page URL | `https://sync.1rx.io/usersync/liveintent/6f7e54d1-b168-4006-854c-e5b2957a0746` |
| flashtalking.com | Mediaocean | 111 | long-lived cookie (`flashtalkingad1`, `_D9J`); page URL | `https://servedby.flashtalking.com/imp/8/225291;7892497;201;jsappend;QuantcastAdo` |
| liadm.com | LiveIntent | 94 | user ID (`bidder_uuid`); 6 ID-sync requests; long-lived cookie (`_li_ss`, `lidid`); page URL | `https://b-code.liadm.com/a-016b.min.js` |
| openx.net | OpenX | 91 | user ID (`ttd_puid`, `nuid`); 7 ID-sync requests; long-lived cookie (`i`); page URL | `https://rtb.openx.net/esp` |
| *…74 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy explicitly states that personal information is shared with advertisers to show relevant ads and track their effectiveness. The site indeed loads numerous advertising-related trackers from companies such as Google, Magnite, and Amazon.com, which aligns with the stated purpose. Therefore, the verdict is 'consistent', indicating that the policy matches the observed activities.

**What the policy says**

> We also share personal information with sponsors and other partners for events, giveaways, sweepstakes, and promotions.  
> — *does, definite*

> These providers include business support services, customer support providers, web hosting providers, information technology providers, payment processors, event service providers, direct mail and email distribution service providers, partners supporting our contests, sweepstakes, giveaways and promotions, and analytics and market research services.  
> — *does, definite*

> We share your information with our advertisers and other companies to help show ads that you might be interested in and to check how effective those ads are.  
> — *does, definite*

> This includes advertisers that want to advertise to you, agencies that help them do that, websites and apps that show ads, advertising technology partners that connect advertisers with places to show ads, and other companies that help us see how well our ads work (like if you buy something after clicking an ad that tells us whether the ad worked), and identity partners.  
> — *does, definite*

> For more information about your advertising choices, please see the “Cookies and other tracking technologies” section below.  
> — *does, definite*

*…and 12 more.*

**What the site loaded**

Of these trackers, 95 received a user ID, 22 set a long-lived cookie, 3 received the page URL, 13 only loaded (of 133). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 256 | user ID (`google_hm`, `ppid`); 137 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 245 | user ID (`google_gid`, `puid`); 155 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| googlesyndication.com | Google | 237 | page URL | `https://pagead2.googlesyndication.com/omsdk/releases/live/omweb-v1.js` |
| pubmatic.com | PubMatic | 207 | user ID (`piggybackCookie`, `google_gid`); 80 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| amazon-adsystem.com | Amazon.com | 158 | long-lived cookie (`ad-id`) | `https://aax.amazon-adsystem.com/e/dtb/bid/72995.53/0/prebid` |
| *…128 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
