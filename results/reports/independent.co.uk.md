# Privacy policy vs. practice: independent.co.uk

Crawled 2026-12-12 · [privacy policy](https://www.independent.co.uk/service/privacy-notice-a6184181.html) · 4 pages visited

## Summary

The Independent's privacy policy mentions sharing data for analytics and advertising purposes, but the details are vague. The site loads numerous trackers from companies like PubMatic, RhythmOne, and OpenX, making it difficult to verify these claims fully. For advertising, the policy is more clear, stating that data can be shared with advertisers for targeted ads based on user behavior, which aligns with the observed trackers from Magnite and Google. Overall, while the site discloses some practices, there's limited transparency in how analytics are handled, leading to unverifiable verdicts in this area.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 75 | 1388 | 10 |
| advertising | **Consistent** | 123 | 3031 | 6 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The policy states that data is shared with a secure third party provider for analytics but does not specify which companies or the exact nature of their activities. The site loads numerous trackers from companies like PubMatic, RhythmOne, and Index Exchange, making it hard to confirm these claims. Therefore, the verdict is unverifiable.

**What the policy says**

> Instead they are handled by a secure, trusted third party provider.  
> — *does, definite*

> We may share your company name but only if you choose to provide this.  
> — *does, hedged*

> Our partners use this information to create an online identification code to be able to recognise you on your devices.  
> — *does, vague*

> We and the below partners process your data to create this code as joint controllers under data protection law.  
> — *does, definite*

> The data these companies may hold about you is collected from publicly available records, such as the electoral roll, or from other sources where you have agreed for your information to be shared with third parties.  
> — *does, hedged*

*…and 5 more.*

**What the site loaded**

Of these trackers, 46 received a user ID, 13 set a long-lived cookie, 2 received the page URL, 14 only loaded (of 75). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 186 | user ID (`piggybackCookie`, `google_gid`); 55 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| 1rx.io | RhythmOne | 79 | user ID (`google_gid`); 79 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| casalemedia.com | Index Exchange | 67 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://htlb.casalemedia.com/openrtb/pbjs` |
| openx.net | OpenX | 59 | user ID (`ttd_puid`, `nuid`); 5 ID-sync requests; long-lived cookie (`i`); page URL | `https://rtb.openx.net/esp` |
| taboola.com | Taboola | 57 | user ID (`google_uid`); 7 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`) | `https://display.bidder.taboola.com/OpenRTB/TaboolaHB/auction` |
| *…70 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy clearly states that data can be shared for advertising purposes, such as tailoring ads based on user behavior. The site indeed loads trackers from companies like Magnite and Google, which are commonly used for targeted advertising. This matches the disclosed practices in the policy, leading to a consistent verdict.

**What the policy says**

> This code may be shared with advertising companies to enable interest-based and targeted advertising, that is more relevant to you.  
> — *does, hedged*

> APS will use this to determine, in real-time, if any of their business customers want to market to a profile similar to yours.  
> — *does, definite*

> We may tailor advertising you see on our website based on the type of articles you read, so it is more relevant to your interests.  
> — *does, hedged*

> For example, if you have read three articles about travel or commented on a travel article in the last 30 days, or if you have visited a travel website prior to coming onto our website we may place your ID into the travel segment, and you will subsequently be shown more travel-related advertising.  
> — *does, hedged*

> If you consent to the use of advertising cookies on our website, advertisers and advertising agencies sometimes require data to select and serve relevant advertisements to you based on your onsite behaviour e.g. whether you’ve clicked on an ad and are re-targeted with another ad from the same advertiser.  
> — *does, hedged*

*…and 1 more.*

**What the site loaded**

Of these trackers, 86 received a user ID, 17 set a long-lived cookie, 3 received the page URL, 17 only loaded (of 123). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| rubiconproject.com | Magnite | 236 | user ID (`google_gid`, `nuid`); 137 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| doubleclick.net | Google | 195 | user ID (`auid`, `google_hm`); 135 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| pubmatic.com | PubMatic | 186 | user ID (`piggybackCookie`, `google_gid`); 55 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://image6.pubmatic.com/AdServer/UCookieSetPug` |
| gumgum.com | GumGum | 133 | user ID (`nuid`); 41 ID-sync requests; long-lived cookie (`vst`); page URL | `https://g2.gumgum.com/hbid/imp` |
| googlesyndication.com | Google | 88 | loaded only | `https://b01dddedf006a8c4698d7b85744df01a.safeframe.googlesyndication.com/safefra` |
| *…118 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
