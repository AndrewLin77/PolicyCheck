# Privacy policy vs. practice: cookieandkate.com

Crawled 2026-12-12 · [privacy policy](https://cookieandkate.com/privacy-policy/) · 4 pages visited

## Summary

Cookieandkate.com shares data for both advertising and analytics purposes, as stated in their privacy policy. The site loads trackers from companies like AdThrive, PubMatic, and Magnite for advertising, and also uses trackers from 33Across and Cloudflare for analytics.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 80 | 549 | 1 |
| analytics | **Consistent** | 48 | 242 | 1 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that collected data is used to guide content better. The site loads multiple advertising trackers such as AdThrive, PubMatic, and Magnite, which align with the stated purpose.

**What the policy says**

> Collected aggregate data (such as age, gender and interests) is used to guide content in order to better serve visitors.  
> — *does, definite*

**What the site loaded**

Of these trackers, 46 received a user ID, 23 set a long-lived cookie, 2 received the page URL, 9 only loaded (of 80). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| adthrive.com | AdThrive | 58 | user ID (`uid`); 8 ID-sync requests; long-lived cookie (`adthrive_rnf`, `uids`); page URL | `https://ads.adthrive.com/sites/53237591208f222c05b9a652/ads.min.js` |
| pubmatic.com | PubMatic | 54 | user ID (`piggybackCookie`, `google_gid`); 11 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| rubiconproject.com | Magnite | 53 | user ID (`google_gid`); 34 ID-sync requests; long-lived cookie (`audit_p`, `khaos`); page URL | `https://pixel.rubiconproject.com/token` |
| doubleclick.net | Google | 32 | user ID (`google_hm`, `ppid`); 18 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| googlesyndication.com | Google | 29 | loaded only | `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js` |
| *…75 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

Similarly, the policy mentions using collected data for analytics. The site indeed uses trackers from companies like 33Across and Cloudflare to gather this information.

**What the policy says**

> Collected aggregate data (such as age, gender and interests) is used to guide content in order to better serve visitors.  
> — *does, definite*

**What the site loaded**

Of these trackers, 26 received a user ID, 15 set a long-lived cookie, 1 received the page URL, 6 only loaded (of 48). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 54 | user ID (`piggybackCookie`, `google_gid`); 11 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| 33across.com | 33Across | 15 | user ID (`external_user_id`); 5 ID-sync requests; long-lived cookie (`33x_ps`) | `https://lexicon.33across.com/v1/envelope` |
| cloudflare.com | Cloudflare | 14 | loaded only | `https://challenges.cloudflare.com/turnstile/v0/b/9bc446e81c12/api.js` |
| fwmrm.net | FreeWheel | 11 | user ID (`dspuid`); long-lived cookie (`_uid`, `dsp_64`) | `https://user-sync.fwmrm.net/ad/u` |
| tapad.com | Tapad | 11 | user ID (`partner_device_id`, `ttd_puid`); 10 ID-sync requests; long-lived cookie (`TapAd_TS`, `TapAd_DID`); page URL | `https://pixel.tapad.com/idsync/ex/receive` |
| *…43 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
