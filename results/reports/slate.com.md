# Privacy policy vs. practice: slate.com

Crawled 2026-12-12 · [privacy policy](https://slate.com/privacy) · 4 pages visited

## Summary

Slate.com's privacy policy clearly states that it shares user information for advertising purposes, and the site loads numerous trackers from companies like Google, Taboola, and PubMatic. This matches the policy's disclosure, leading to a consistent verdict.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 94 | 1318 | 7 |
| analytics | **Consistent** | 60 | 742 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that Slate.com shares user information with service providers for advertising purposes, such as Google and Taboola. The site indeed loads multiple trackers from these companies, including DoubleClick.net and Google, confirming the policy's disclosure.

**What the policy says**

> We share your information with our agents and service providers that perform certain functions or services on our behalf, such as to host the Services, manage databases, host a store or other e-commerce platform, perform analyses, conduct surveys, place Slate-branded content on third-party websites, or send communications and newsletters for us.  
> — *does, definite*

> Personal Identifiers: We provide your IP address, hashed email address, and Device ID to co-marketing partners, advertising platforms, social media platforms, analytics providers, and marketing companies.  
> — *does, definite*

> • Commercial Information: We provide information about your commercial transactions with us to co-marketing partners, advertising platforms, social media platforms, analytics providers, and marketing companies.  
> — *does, definite*

> • Internet or Other Electronic Network Activity Information: We provide information about your Internet or other electronic network activity information to co-marketing partners, advertising platforms, social media platforms, analytics providers, and marketing companies.  
> — *does, definite*

> • Inferences drawn to create a profile about a consumer reflecting the consumer’s preferences or characteristics: We provide our observations about you to co-marketing partners, advertising platforms, social media platforms, analytics providers, and marketing companies.  
> — *does, definite*

*…and 2 more.*

**What the site loaded**

Of these trackers, 64 received a user ID, 18 set a long-lived cookie, 12 only loaded (of 94). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 122 | user ID (`google_hm`, `ppid`); 67 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| taboola.com | Taboola | 122 | user ID (`google_gid`, `uid`); 9 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`); page URL | `https://cdn.taboola.com/libtrc/slate1-network/loader.js` |
| google.com | Google | 88 | user ID (`auid`); long-lived cookie (`_GRECAPTCHA`); page URL | `https://fundingchoicesmessages.google.com/i/91898098` |
| pubmatic.com | PubMatic | 87 | user ID (`piggybackCookie`, `google_gid`); 16 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| rubiconproject.com | Magnite | 65 | user ID (`google_gid`); 31 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| *…89 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

Slate.com mentions using analytics services to understand user interactions, which aligns with the presence of trackers like Taboola and Amplitude. The site loads various tracking technologies from these companies, supporting the policy’s claims.

**What the policy says**

> We share your information with our agents and service providers that perform certain functions or services on our behalf, such as to host the Services, manage databases, host a store or other e-commerce platform, perform analyses, conduct surveys, place Slate-branded content on third-party websites, or send communications and newsletters for us.  
> — *does, definite*

> For example, our vendors may use these technologies to collect information (i) that helps us with traffic measurement, research, and analytics, and (ii) that is used to serve advertisements on our Services and across the Internet and on other apps tailored to your apparent interests.  
> — *does, hedged*

> We use various analytics services that may use cookies or other tracking technologies to help us analyze how users interact with and use the website, compile reports on the website’s activity, and provide other services related to website activity and usage.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 35 received a user ID, 12 set a long-lived cookie, 13 only loaded (of 60). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| taboola.com | Taboola | 122 | user ID (`google_gid`, `uid`); 9 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`); page URL | `https://cdn.taboola.com/libtrc/slate1-network/loader.js` |
| pubmatic.com | PubMatic | 87 | user ID (`piggybackCookie`, `google_gid`); 16 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| cloudflare.com | Cloudflare | 55 | loaded only | `https://cdnjs.cloudflare.com/ajax/libs/jquery/1.12.4/jquery.min.js` |
| amplitude.com | Amplitude | 43 | loaded only | `https://cdn.amplitude.com/libs/analytics-browser-gtm-wrapper-2.36.2.min.js.br` |
| reddit.com | Reddit | 43 | long-lived cookie (`rbu`) | `https://alb.reddit.com/rp` |
| *…55 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
