# Privacy policy vs. practice: cnet.com

Crawled 2026-12-12 · [privacy policy](https://www.ziffdavis.com/ztg-privacy-policy) · 4 pages visited

## Summary

cnet.com's privacy policy is vague about analytics, only mentioning cookies and sharing with Ziff Davis companies. However, the site loads numerous trackers from various third-party services like PubMatic, OpenX, and Criteo, making it unverifiable whether these are for analytics or other purposes. The policy does disclose sharing personal information for advertising, which aligns with the presence of many ad-related trackers such as Google's DoubleClick and Magnite's RubiconProject. Overall, while the site clearly states some privacy practices, the actual tracking activities are extensive and not fully covered by the policy details provided.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 68 | 1045 | 6 |
| advertising | **Consistent** | 111 | 2463 | 4 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The website’s privacy policy mentions cookies and sharing with Ziff Davis companies but does not provide specific details about analytics. The site loads numerous trackers from companies like PubMatic, OpenX, Criteo, and Index Exchange, which are typically used for analytics. Since the policy only makes vague claims that cannot be verified against these many trackers, the verdict is unverifiable.

**What the policy says**

> To learn more about how we use cookies, and to manage your preferences, please see our Cookie Policy.  
> — *does, definite*

> This policy, and our Cookie Policy, are only intended to cover the use of cookies as they relate to Ziff Davis businesses.  
> — *does, definite*

> If you would like to opt out of the sale or sharing of your data with other Ziff Davis Companies, you can do so via our Privacy Portal.  
> — *does, definite*

> Other Third Parties: We may also share your personal information with the following:  
> — *does, hedged*

> We remain liable under the DPF Principles if any third parties that we transfer your personal information to process it in a manner inconsistent with the DPF Principles, unless we prove that we are not responsible for the event giving rise to the damage.  
> — *does, definite, has exception*

*…and 1 more.*

**What the site loaded**

Of these trackers, 43 received a user ID, 14 set a long-lived cookie, 1 received the page URL, 10 only loaded (of 68). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 182 | user ID (`piggybackCookie`, `google_gid`); 38 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| openx.net | OpenX | 96 | user ID (`ttd_puid`, `nuid`); 3 ID-sync requests; long-lived cookie (`i`) | `https://u.openx.net/w/1.0/cm` |
| criteo.com | Criteo | 46 | 22 ID-sync requests; long-lived cookie (`uid`, `cto_bundle`); page URL | `https://gum.criteo.com/sid/json` |
| casalemedia.com | Index Exchange | 45 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`) | `https://ssum-sec.casalemedia.com/usermatch` |
| taboola.com | Taboola | 37 | user ID (`google_gid`, `uid`); 5 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`); page URL | `https://cdn.taboola.com/libtrc/unip/1479485/tfa.js` |
| *…63 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The privacy policy explicitly states sharing personal information for advertising purposes and mentions targeted ads. The site indeed loads a large number of ad-related trackers from companies such as Google (DoubleClick), PubMatic, Magnite (RubiconProject), and Smartadserver. This matches the disclosed purpose in the policy, leading to a consistent verdict.

**What the policy says**

> If you do not wish to receive this advertising, you can change your preferences by clicking here.The specific providers we use for behavioral advertising may change from time to time.  
> — *does, hedged*

> We also share information with other Ziff Davis Companies for the purposes of targeted advertising.  
> — *does, definite*

> Relevant third party provider, where our services use third party advertising, plugins or content, subject to your privacy choices and settings, and our ToU.  
> — *does, definite, has exception*

> Right to Opt-out of the Sale or Sharing for Targeted Ads: Under some circumstances we may sell or share the personal data you provide to us to provide ads to you that align with your interests.  
> — *does, hedged*

**What the site loaded**

Of these trackers, 75 received a user ID, 22 set a long-lived cookie, 2 received the page URL, 12 only loaded (of 111). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 186 | user ID (`google_hm`, `google_gid`); 116 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| pubmatic.com | PubMatic | 182 | user ID (`piggybackCookie`, `google_gid`); 38 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| smartadserver.com | Smartadserver | 170 | user ID (`partneruserid`); 16 ID-sync requests; long-lived cookie (`pid`, `TestIfCookieP`) | `https://ssbsync-us.smartadserver.com/api/sync` |
| rubiconproject.com | Magnite | 156 | user ID (`google_gid`, `nuid`); 94 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://pixel.rubiconproject.com/exchange/sync.php` |
| googlesyndication.com | Google | 129 | loaded only | `https://b5ac2747791ad8e1e46975bd08c555dc.safeframe.googlesyndication.com/safefra` |
| *…106 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
