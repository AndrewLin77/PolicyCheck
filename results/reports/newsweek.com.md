# Privacy policy vs. practice: newsweek.com

Crawled 2026-12-12 · [privacy policy](https://www.newsweek.com/privacy-policy) · 4 pages visited

## Summary

Newsweek.com's privacy policy mentions sharing information for analytics and advertising purposes, but the actual trackers loaded on its pages include many third-party services not explicitly named in the policy. For analytics, the policy is vague about specific practices, while for advertising, it discloses collaboration with partners like Google and The Trade Desk, which matches the observed trackers.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 27 | 189 | 7 |
| advertising | **Consistent** | 45 | 321 | 10 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The privacy policy states that information may be shared 'for analytic purposes' but does not specify any particular tools or services. However, the site loads numerous trackers from companies like LiveIntent and Bombora, which are not mentioned in the policy. This leads to a verdict of 'unverifiable,' as the vague claims cannot be checked against the observed trackers.

**What the policy says**

> We may receive information from third parties, (including, for example, business partners, sub-contractors in technical, payment and delivery services, social media entities, advertising networks, search information providers, credit reference agencies), or from third-party providers for analytic purposes, such as Google Analytics.  
> — *does, vague*

> Personal Information We Collect From Third Parties.  
> — *does, definite*

> To opt-out of Google Analytics, visit https://tools.google.com/dlpage/gaoptout.To learn about how Google processes personal information, visit Business Data Responsibility (safety.google).  
> — *does, definite*

> By accessing and using our Digital Network, you expressly confirm that you have read, understand, and consent to the practices set forth in the terms and conditions of our Privacy Notice, and that you have given us your consent to use or share your information:  
> — *does, definite*

> When you use our website, we share information that we may collect from you, such as your email (in hashed form), IP address or information about your browser or operating system, with our partner/service provider, LiveRamp Inc and its group companies ('LiveRamp').  
> — *does, hedged*

*…and 2 more.*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| liadm.com | LiveIntent | 48 | `https://b-code.liadm.com/a-08dr.min.js` |
| ml314.com | Bombora | 20 | `https://ml314.com/tag.aspx` |
| onesignal.com | OneSignal | 16 | `https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js` |
| cxense.com | Piano Software | 13 | `https://cdn.cxense.com/cx.cce.js` |
| scorecardresearch.com | comScore | 13 | `https://sb.scorecardresearch.com/cs/6972086/beacon.js` |
| *…22 more* | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy clearly states that personal information is shared for advertising purposes and mentions collaboration with partners like Google and The Trade Desk. This matches the actual trackers loaded, such as those from Google (48 requests) and The Trade Desk (22 requests). Therefore, the verdict is 'consistent,' indicating a match between the disclosed practices and observed activities.

**What the policy says**

> for our own marketing purposes, whether through the use of pixels, web beacons, or other technologies.  
> — *does, definite*

> At times, we may collaborate with others to provide products and services, including informational experiences.  
> — *does, hedged*

> to offer you the opportunity to participate in (and to track your participation in) surveys, contests, and promotions.  
> — *does, definite*

> We may share the personal information we collect about you from our Digital Network through the use of pixels, web beacons, analytics, session replays, or other technologies, or information you provide to us directly by other means, for the purpose of improving our Digital Network and/or providing and advertising our products and services, rendering our business operations, including the sharing of information with third-party service providers, vendors, or other organizations we may collaborate with for targeted advertising.  
> — *does, hedged*

> We may share personal information with our advertising partners who help us deliver advertising and content on our Digital Properties and third party services.  
> — *does, hedged*

*…and 5 more.*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| liadm.com | LiveIntent | 48 | `https://b-code.liadm.com/a-08dr.min.js` |
| google.com | Google | 24 | `https://analytics.google.com/g/collect` |
| doubleclick.net | Google | 23 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| adsrvr.org | The Trade Desk | 22 | `https://openads-cdn.adsrvr.org/openadsjs/build/v1.9.0/newsweek/openads-20260820T` |
| ml314.com | Bombora | 20 | `https://ml314.com/tag.aspx` |
| *…40 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
