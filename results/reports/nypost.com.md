# Privacy policy vs. practice: nypost.com

Crawled 2026-12-12 · [privacy policy](https://nypost.com/privacy/) · 4 pages visited

## Summary

The NYPost's privacy policy is vague about analytics, making it unverifiable whether the site shares user data for this purpose. However, the site loads numerous trackers from companies like PubMatic and Criteo, indicating that advertising tracking likely occurs as per the policy statement on sharing with third parties for marketing purposes. Overall, the site appears to be heavily involved in both analytics and advertising through third-party trackers without clear policy details on analytics activities.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 75 | 1390 | 3 |
| advertising | **Consistent** | 124 | 3141 | 1 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The NYPost's privacy policy mentions that they may share information with third parties but does not specify for analytics. The site loads many trackers from companies like PubMatic, Criteo, and Index Exchange, which are primarily used for analytics. Since the policy is vague on this point, it cannot be verified whether these trackers are being used for analytics purposes.

**What the policy says**

> We may share your information in certain situations, including:  
> — *does, hedged*

> Where we have obtained your consent, including video content and third party platform accounts as described in our Video Services Notice and Third Party Platform Account Notice;  
> — *does, definite, has exception*

> With our third party service providers;  
> — *does, definite*

**What the site loaded**

Of these trackers, 48 received a user ID, 14 set a long-lived cookie, 1 received the page URL, 12 only loaded (of 75). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 176 | user ID (`piggybackCookie`, `google_gid`); 36 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_699`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| criteo.com | Criteo | 108 | user ID (`google_gid`); 40 ID-sync requests; long-lived cookie (`uid`, `cto_bundle`); page URL | `https://gum.criteo.com/sid/json` |
| casalemedia.com | Index Exchange | 101 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://htlb.casalemedia.com/openrtb/pbjs` |
| liadm.com | LiveIntent | 92 | user ID (`bidder_uuid`); 5 ID-sync requests; long-lived cookie (`_li_ss`, `lidid`); page URL | `https://b-code.liadm.com/a-01qt.min.js` |
| bounceexchange.com | Bounce Exchange | 74 | user ID (`device_id`) | `https://tag.bounceexchange.com/2045/i.js` |
| *…70 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The NYPost's privacy policy explicitly states that they share information with third parties for their own marketing or commercial purposes. The site loads numerous advertising-related trackers from companies such as Magnite, Google, and Amazon.com, which aligns with the stated purpose in the policy.

**What the policy says**

> With third parties for those parties’ own marketing or other commercial purposes;  
> — *does, definite*

**What the site loaded**

Of these trackers, 87 received a user ID, 20 set a long-lived cookie, 2 received the page URL, 15 only loaded (of 124). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| rubiconproject.com | Magnite | 244 | user ID (`puid`, `google_gid`); 131 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| doubleclick.net | Google | 206 | user ID (`google_hm`, `google_gid`); 129 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| pubmatic.com | PubMatic | 176 | user ID (`piggybackCookie`, `google_gid`); 36 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_699`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| googlesyndication.com | Google | 156 | loaded only | `https://tpc.googlesyndication.com/sodar/56-y-0RG.js` |
| amazon-adsystem.com | Amazon.com | 140 | long-lived cookie (`ad-id`) | `https://config.aps.amazon-adsystem.com/configs/3105` |
| *…119 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
