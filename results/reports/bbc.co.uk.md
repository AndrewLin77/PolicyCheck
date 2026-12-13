# Privacy policy vs. practice: bbc.co.uk

Crawled 2026-12-12 · [privacy policy](https://www.bbc.com/pages/privacy-policy) · 4 pages visited

## Summary

The BBC's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the trackers observed on its pages. For advertising, the site uses Google, Magnite, PubMatic, DoubleVerify, and others to serve personalized ads. For analytics, it employs services from companies like PubMatic, Cloudflare, and OpenX to measure engagement and performance.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 82 | 967 | 7 |
| analytics | **Consistent** | 48 | 346 | 4 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that data is shared for advertising purposes, including hashed email addresses and advertising IDs. The site loads trackers from Google, Magnite, PubMatic, DoubleVerify, and others, which align with this purpose.

**What the policy says**

> Depending on your browser and cookie settings, we share the following data when ads are requested and delivered on our digital services:  
> — *does, definite*

> Information we and our advertising partners use:  
> — *does, definite*

> Hashed email address (transformed into a unique identifier that can be used to personalise advertising across the internet)  
> — *does, hedged*

> Advertising ID (IDs created by us for sharing with advertising platforms to personalise and measure advertising)  
> — *does, definite*

> To improve your experience of our services and brands, and to enable us to cross-promote our services, your information may be shared between companies in the BBC group (including BBC Public Service and BBC Studios companies such as UKTV and Britbox International) for the purposes of research, analysis, marketing and ad-serving.  
> — *does, hedged*

*…and 2 more.*

**What the site loaded**

Of these trackers, 52 received a user ID, 20 set a long-lived cookie, 1 received the page URL, 9 only loaded (of 82). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 127 | user ID (`auid`, `google_hm`); 84 ID-sync requests; long-lived cookie (`IDE`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 89 | loaded only | `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js` |
| rubiconproject.com | Magnite | 61 | user ID (`google_gid`); 37 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`) | `https://pixel.rubiconproject.com/exchange/sync.php` |
| pubmatic.com | PubMatic | 60 | user ID (`piggybackCookie`, `google_gid`); 20 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| doubleverify.com | DoubleVerify | 44 | user ID (`uid`, `dvp_tuid`); page URL | `https://pub.doubleverify.com/dvtag/29028254/DV1298722/pub.js` |
| *…77 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions using third parties to measure the performance of ads and conduct market research. Trackers from companies like PubMatic, Cloudflare, and OpenX are observed on the site, supporting these activities.

**What the policy says**

> Subject to applicable law, we allow third parties such as our service providers and those of our advertiser clients to directly collect aggregated data or other information that is not reasonably linkable to you personally, in order to measure the performance of the ads and the effectiveness of the campaigns.  
> — *does, definite, has exception*

> To conduct market research into our brands and services and to invite you to take part  
> — *does, definite*

> We may use specialist agencies to carry out market research on our behalf.  
> — *does, hedged*

> We work with third parties who use cookies and similar technologies to provide a variety of services to us, including to: measure and analyse use of and engagement with our services and emails; deliver and personalise our online marketing and third-party advertising on our services.  
> — *does, definite*

**What the site loaded**

Of these trackers, 27 received a user ID, 14 set a long-lived cookie, 1 received the page URL, 6 only loaded (of 48). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 60 | user ID (`piggybackCookie`, `google_gid`); 20 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| cxense.com | Piano Software | 28 | long-lived cookie (`gckp`); page URL | `https://cdn.cxense.com/ari.js` |
| cloudflare.com | Cloudflare | 22 | loaded only | `https://cdnjs.cloudflare.com/ajax/libs/jquery/1.12.4/jquery.min.js` |
| openx.net | OpenX | 15 | user ID (`ttd_puid`); 4 ID-sync requests; long-lived cookie (`i`) | `https://us-u.openx.net/w/1.0/cm` |
| optimizely.com | Optimizely | 14 | long-lived cookie (`https://www.bbc.com_oeu1797040272930r0.7766469300409884$$27302320011$$session_state`) | `https://cdn.optimizely.com/datafiles/Au22auYqZXzjcyGBqtzfa.json` |
| *…43 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
