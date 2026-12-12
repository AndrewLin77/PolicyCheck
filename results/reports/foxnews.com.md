# Privacy policy vs. practice: foxnews.com

Crawled 2026-12-12 · [privacy policy](https://www.foxnews.com/privacy-policy) · 4 pages visited

## Summary

Fox News' privacy policy clearly states that it shares information for advertising and analytics purposes, which matches the trackers observed on their site. The site loads numerous trackers from companies like PubMatic, Google, and Taboola, indicating extensive tracking for both ads and analysis.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 96 | 1363 | 12 |
| analytics | **Consistent** | 58 | 664 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that 'Other parties that support the Company Services, for example, by serving advertisements' may use technologies to collect information. This is consistent with the site loading trackers from companies like PubMatic and Google, which are primarily used for advertising.

**What the policy says**

> Other parties that support the Company Services, for example, by serving advertisements, providing analytics, or other services, may also use these technologies to collect similar information when you use the Company Services or other parties' services.  
> — *does, hedged*

> For more information about advertising networks and similar entities that use these technologies, including your choices with respect to them, see the section entitled "To deliver relevant advertisements," below.  
> — *does, definite*

> To deliver relevant advertisements.  
> — *does, definite*

> Company and our service providers may use information we collect from and about you as described in this Privacy Policy to deliver and measure relevant, more personalized ads to you when you use the Company Services or another service (on any of your devices).  
> — *does, hedged, has exception*

> In some instances, these entities may return an online identification code that we may store in a first party cookie, or other similar technology, for our use in online and cross-channel advertising and it may be shared with advertising companies to enable interest-based and targeted advertising.  
> — *does, hedged*

*…and 7 more.*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 119 | `https://hbopenbid.pubmatic.com/translator` |
| doubleclick.net | Google | 102 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 101 | `https://b5cc9eb09b6e0d07025f75f8d7e6b90b.safeframe.googlesyndication.com/safefra` |
| google.com | Google | 68 | `https://contributor.google.com/scripts/74d5734e337a2798/loader.js` |
| casalemedia.com | Index Exchange | 66 | `https://htlb.casalemedia.com/openrtb/pbjs` |
| *…91 more* | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions sharing information 'to analyze and understand your use of the Company Services.' The presence of trackers from companies such as Taboola and Criteo supports this purpose, indicating that Fox News uses these services to conduct analytics on user behavior.

**What the policy says**

> Other parties that support the Company Services, for example, by serving advertisements, providing analytics, or other services, may also use these technologies to collect similar information when you use the Company Services or other parties' services.  
> — *does, hedged*

> Information we collect from and about you may be made available to certain service providers, such as contractors, chatbot providers, analytics and other measurement companies, and agents or sponsors, who help us analyze and understand your use of the Company Services, and manage and/or provide the Company Services, including to purchase or request a subscription to a product or service, make payments, or to receive email and other communications.  
> — *does, definite*

> conducting research, analytics, and data analysis;  
> — *does, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 119 | `https://hbopenbid.pubmatic.com/translator` |
| casalemedia.com | Index Exchange | 66 | `https://htlb.casalemedia.com/openrtb/pbjs` |
| taboola.com | Taboola | 56 | `https://cdn.taboola.com/libtrc/foxcorp1-foxnews/loader.js` |
| criteo.com | Criteo | 49 | `https://gum.criteo.com/syncframe` |
| openx.net | OpenX | 26 | `https://rtb.openx.net/openrtbb/prebidjs` |
| *…53 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
