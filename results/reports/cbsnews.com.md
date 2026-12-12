# Privacy policy vs. practice: cbsnews.com

Crawled 2026-12-12 · [privacy policy](https://www.viacomcbsprivacy.com/policy) · 4 pages visited

## Summary

CBS News' privacy policy is vague about analytics, making it unverifiable whether the site shares user data for this purpose. However, the site loads numerous trackers from companies like PubMatic and RhythmOne, suggesting it likely does share data for analytics. The policy clearly states that personal information is shared with advertisers to show relevant ads and track their effectiveness, which matches the presence of many ad-related trackers such as Google and Magnite. Overall, while the exact extent of data sharing for analytics cannot be confirmed due to vague policy language, the site's tracking behavior strongly indicates it engages in this practice for advertising purposes.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 79 | 1692 | 9 |
| advertising | **Consistent** | 133 | 3986 | 17 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The CBS News privacy policy mentions sharing personal information with business partners but does not specify analytics. The site loads numerous trackers from companies like PubMatic and RhythmOne, which are commonly used for analytics. Since the policy is vague on this point, it cannot be verified whether these trackers are indeed used for analytics.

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

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 207 | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| 1rx.io | RhythmOne | 141 | `https://sync.1rx.io/usersync/liveintent/6f7e54d1-b168-4006-854c-e5b2957a0746` |
| flashtalking.com | Mediaocean | 111 | `https://servedby.flashtalking.com/imp/8/225291;7892497;201;jsappend;QuantcastAdo` |
| liadm.com | LiveIntent | 94 | `https://b-code.liadm.com/a-016b.min.js` |
| openx.net | OpenX | 91 | `https://rtb.openx.net/esp` |
| *…74 more* | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

CBS News explicitly states that personal information is shared with advertisers to show relevant ads and track their effectiveness. The site loads many ad-related trackers from companies such as Google and Magnite, which aligns with the policy's disclosure of sharing for advertising purposes.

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

| Domain | Company | Requests | Example |
|---|---|---|---|
| doubleclick.net | Google | 256 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 245 | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| googlesyndication.com | Google | 237 | `https://pagead2.googlesyndication.com/omsdk/releases/live/omweb-v1.js` |
| pubmatic.com | PubMatic | 207 | `https://ads.pubmatic.com/AdServer/js/google-esp.js` |
| amazon-adsystem.com | Amazon.com | 158 | `https://aax.amazon-adsystem.com/e/dtb/bid/72995.53/0/prebid` |
| *…128 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
