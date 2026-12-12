# Privacy policy vs. practice: weather.com

Crawled 2026-12-12 · [privacy policy](https://weather.com/privacy/privacy-policy) · 4 pages visited

## Summary

The weather.com website consistently discloses and implements tracking for both advertising and analytics purposes, as detailed in its privacy policy. For advertising, the site shares data with companies like Google and Magnite to deliver targeted ads based on your location. For analytics, it uses tools from PubMatic and Taboola to measure how users interact with the site, improving its services. This aligns with the company's stated practices.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 134 | 4110 | 16 |
| analytics | **Consistent** | 80 | 1722 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The weather.com policy states that they share data for advertising purposes, such as showing location-based ads through partners like Google and Magnite. The site indeed loads trackers from these companies, confirming this practice.

**What the policy says**

> Targeted Advertising cookies/trackers allow our advertising partners to deliver ads and content personalized to your interests, resulting in a more relevant browsing experience.  
> — *does, definite*

> Geographically Relevant Advertising cookies/trackers enable the use and sharing of location information embedded within your IP address for advertising purposes.  
> — *does, definite*

> This enables our advertising vendors to show you ads related to your current location, creating a more relevant browsing experience.  
> — *does, definite*

> We work with Advertising Vendors and our advertisers (including their vendors) to serve relevant ads and optimize our Services.  
> — *does, definite*

> We also partner with our Advertising Vendors, including third-party advertising networks, to enable targeted advertising outside of our Services.  
> — *does, definite*

*…and 11 more.*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| googlesyndication.com | Google | 456 | `https://pagead2.googlesyndication.com/pagead/js/rum.js` |
| doubleclick.net | Google | 347 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 283 | `https://micro.rubiconproject.com/prebid/dynamic/10738.js` |
| doubleverify.com | DoubleVerify | 248 | `https://pub.doubleverify.com/dvtag/29468306/DV1203452/pub.js` |
| pubmatic.com | PubMatic | 200 | `https://hbopenbid.pubmatic.com/translator` |
| *…129 more* | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

Weather.com mentions using functional technology cookies to improve its services by analyzing user behavior. This is supported by the presence of analytics tools from PubMatic and Taboola on the pages visited.

**What the policy says**

> Functional Technology cookies/trackers allow permission for our websites to remember choices you make and collect information about how you use the Services in order to improve our weather offerings and business.  
> — *does, definite*

> They enable us to provide you with the most accurate forecasts while also measuring performance, and improving our weather and forecast products and our Services.  
> — *does, definite*

> Analyze and measure how you use the Services;  
> — *does, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 200 | `https://hbopenbid.pubmatic.com/translator` |
| taboola.com | Taboola | 184 | `https://c2.taboola.com/nr/theweatherchannel/newsroom.js` |
| flashtalking.com | Mediaocean | 172 | `https://servedby.flashtalking.com/imp/8/274469;10127445;201;js;AdobeAdCloud;Nov2` |
| 1rx.io | RhythmOne | 113 | `https://sync.1rx.io/usersync2/rmpssp` |
| openx.net | OpenX | 113 | `https://rtb.openx.net/openrtbb/prebidjs` |
| *…75 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
