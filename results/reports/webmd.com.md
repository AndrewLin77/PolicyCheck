# Privacy policy vs. practice: webmd.com

Crawled 2026-12-12 · [privacy policy](https://www.webmd.com/about-webmd-policies/about-privacy-policy) · 4 pages visited

## Summary

WebMD's privacy policy clearly states that it shares information for advertising and analytics purposes, which matches the observed trackers from companies like Google, PubMatic, and Adobe. This indicates consistent behavior with their stated practices.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 105 | 1980 | 11 |
| analytics | **Consistent** | 60 | 775 | 4 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

WebMD's policy mentions sharing personal information to deliver targeted advertising through third parties such as Google and PubMatic. The site loads numerous trackers from these companies, confirming the use of these services for advertising.

**What the policy says**

> At registration and at various times as you use the WebMD Sites, you will be given the option of providing us with personal information in order to receive informational/promotional newsletters – such as a newsletter relating to health and wellness topics of potential interest – via email from WebMD and/or directly from third parties.  
> — *does, definite*

> Our advertising service partners may use cookies and other tracking technologies to collect information about certain uses of the WebMD Sites, including certain viewed content.  
> — *does, hedged*

> These third parties may use this information to help WebMD deliver advertising on the WebMD Sites and on other third party websites based on your interactions and browsing activity on the WebMD Sites.  
> — *does, hedged*

> WebMD may further tailor the advertising on the WebMD Sites and these other third party websites based on additional information to the extent known by WebMD or these third parties.  
> — *does, hedged*

> To provide you with certain personalization and advertising services described herein, when you use our WebMD Sites, we may disclose information that we may collect from you, such as your email address (in hashed form), IP address or information about your browser or operating system, to our partner, LiveRamp Inc. and its affiliates, which may in turn link demographic or interest-based information to your browser.  
> — *does, hedged*

*…and 6 more.*

**What the site loaded**

Of these trackers, 69 received a user ID, 19 set a long-lived cookie, 1 received the page URL, 16 only loaded (of 105). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 161 | user ID (`auid`, `ppid`); 79 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| pubmatic.com | PubMatic | 134 | user ID (`piggybackCookie`, `partnerUID`); 26 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| googlesyndication.com | Google | 121 | loaded only | `https://0432ed373fbb9b8598be456801b44f20.safeframe.googlesyndication.com/safefra` |
| rubiconproject.com | Magnite | 111 | user ID (`google_gid`); 79 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`) | `https://pixel.rubiconproject.com/exchange/sync.php` |
| 2mdn.net | Google | 83 | loaded only | `https://s0.2mdn.net/simgad/16474711601143563631` |
| *…100 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy discloses that WebMD works with service providers like PulsePoint Inc. for analytics purposes, including market research and measurement. This is supported by the presence of trackers from companies such as PubMatic, Adobe, and OpenX on the site.

**What the policy says**

> For example, information that WebMD collects about you may be combined by WebMD with other information available to WebMD through third parties for market research and measurement purposes, including measuring the effectiveness of content, advertising or programs.  
> — *does, definite*

> We partner with our affiliate, PulsePoint, Inc., for the purposes set forth in this Privacy Policy, including for measurement, analytics, identification, personalization and in connection with targeted advertising and sponsored programs.  
> — *does, definite*

> WebMD works with service providers that help us provide the Services and to otherwise assist in the operation of the WebMD Sites and Apps, including those that provide services relating to technology, data analysis, market research, email management and deployment, sweepstakes and contest administration, advertising, marketing, content distribution, customer service, website maintenance and data storage and security.  
> — *does, definite*

> If you are in the United States, we may also partner with certain service providers to better understand your experience on the WebMD Sites, including technology that enables us to review and optimize the Services based on your interactions with certain pages (e.g., how much time you spend on which pages, which links you choose to click, what you do and don’t like, etc.) in an aggregated format.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 37 received a user ID, 12 set a long-lived cookie, 1 received the page URL, 10 only loaded (of 60). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 134 | user ID (`piggybackCookie`, `partnerUID`); 26 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| adobedtm.com | Adobe | 60 | loaded only | `https://assets.adobedtm.com/2c8c1e17b98c/27339f98909a/launch-3931f206f4f7.min.js` |
| contextweb.com | Pulsepoint | 56 | long-lived cookie (`V`, `VP`); page URL | `https://bh.contextweb.com/cp` |
| 1rx.io | RhythmOne | 44 | user ID (`google_gid`); 44 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| openx.net | OpenX | 41 | user ID (`ttd_puid`, `nuid`); 4 ID-sync requests; long-lived cookie (`i`) | `https://u.openx.net/w/1.0/cm` |
| *…55 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
