# Privacy policy vs. practice: ign.com

Crawled 2026-12-12 · [privacy policy](https://www.ign.com/privacy-policy) · 4 pages visited

## Summary

ign.com's privacy policy mentions sharing data for analytics and advertising purposes, but it does not provide specific details that can be verified. The site loads numerous trackers from companies like PubMatic, OpenX, and Google, which align with the stated purposes of analytics and advertising.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 59 | 698 | 6 |
| advertising | **Consistent** | 103 | 1734 | 6 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The policy states that cookies are used for learning more about how they use them, but it does not specify analytics. The site loads many trackers from companies like PubMatic, OpenX, and RhythmOne, which suggests analytics tracking is happening despite the vague policy.

**What the policy says**

> To learn more about how we use cookies, and to manage your preferences, please see our Cookie Policy.  
> — *does, definite*

> This policy, and our Cookie Policy, are only intended to cover the use of cookies as they relate to IGN businesses.  
> — *does, definite*

> If you would like to opt out of the sale or sharing of your data with other Ziff Davis Companies, you can do so via our Privacy Portal.  
> — *does, definite*

> Other Third Parties: We may also share your personal information with the following:  
> — *does, hedged*

> We remain liable under the DPF Principles if any third parties that we transfer your personal information to process it in a manner inconsistent with the DPF Principles, unless we prove that we are not responsible for the event giving rise to the damage.  
> — *does, definite, has exception*

*…and 1 more.*

**What the site loaded**

Of these trackers, 38 received a user ID, 12 set a long-lived cookie, 2 received the page URL, 7 only loaded (of 59). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 116 | user ID (`piggybackCookie`, `google_gid`); 31 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| openx.net | OpenX | 54 | user ID (`ttd_puid`, `nuid`); 4 ID-sync requests; long-lived cookie (`i`) | `https://u.openx.net/w/1.0/cm` |
| 1rx.io | RhythmOne | 30 | 30 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| 33across.com | 33Across | 30 | user ID (`external_user_id`); 12 ID-sync requests; long-lived cookie (`33x_ps`) | `https://ssc-cms.33across.com/ps/` |
| casalemedia.com | Index Exchange | 28 | user ID (`external_user_id`, `puid`); long-lived cookie (`CMID`, `CMPS`) | `https://ssum-sec.casalemedia.com/usermatch` |
| *…54 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy clearly states that data can be shared for targeted advertising purposes, and this matches the numerous trackers from Google, Magnite, and PubMatic observed on the site. This leads to a consistent verdict as the policy aligns with the actual tracking activities.

**What the policy says**

> If you do not wish to receive this advertising, you can change your preferences by clicking here.  
> — *does, definite*

> The specific providers we use for behavioral advertising may change from time to time.  
> — *does, hedged*

> We also share information with other Ziff Davis Companies for the purposes of targeted advertising.  
> — *does, definite*

> Relevant third party provider, where our services use third party advertising, plugins or content, subject to your privacy choices and settings, and our ToU.  
> — *does, definite, has exception*

> Right to Opt-out of the Sale or Sharing for Targeted Ads: Under some circumstances we may sell or share the personal data you provide to us to provide ads to you that align with your interests.  
> — *does, hedged*

*…and 1 more.*

**What the site loaded**

Of these trackers, 70 received a user ID, 20 set a long-lived cookie, 3 received the page URL, 10 only loaded (of 103). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 181 | user ID (`google_hm`, `eo_id_str`); 101 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 156 | user ID (`uid`, `google_gid`); 102 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://pixel.rubiconproject.com/token` |
| pubmatic.com | PubMatic | 116 | user ID (`piggybackCookie`, `google_gid`); 31 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| googlesyndication.com | Google | 81 | loaded only | `https://pagead2.googlesyndication.com/omsdk/releases/live/omweb-v1.js` |
| google.com | Google | 64 | user ID (`auid`); page URL | `https://fundingchoicesmessages.google.com/i/5691` |
| *…98 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
