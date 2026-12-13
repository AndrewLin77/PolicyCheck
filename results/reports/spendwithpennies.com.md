# Privacy policy vs. practice: spendwithpennies.com

Crawled 2026-12-12 · [privacy policy](https://www.spendwithpennies.com/disclosure-and-privacy-policy/) · 4 pages visited

## Summary

The privacy policy at spendwithpennies.com states that they do not share your email address with third parties for advertising or analytics purposes, but the denial is weakened by disclosures elsewhere. Despite these denials, numerous trackers from companies like Google and AdThrive were observed on the site, leading to a likely contradiction in both the advertising and analytics purposes.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Likely contradiction** | 97 | 1440 | 1 |
| analytics | **Likely contradiction** | 57 | 507 | 1 |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The policy states 'We will not share your email address with any third parties.' However, 142 requests from Google (DoubleClick) and 117 from AdThrive were observed. This leads to a likely contradiction in the advertising purpose.

**What the policy says**

> We will not share your email address with any third parties.  
> — *does not, definite*

**What the site loaded**

Of these trackers, 64 received a user ID, 22 set a long-lived cookie, 2 received the page URL, 9 only loaded (of 97). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 142 | user ID (`google_hm`, `ppid`); 97 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| adthrive.com | AdThrive | 117 | user ID (`uid`); 15 ID-sync requests; long-lived cookie (`mcmpfreqrec`, `uids`); page URL | `https://ads.adthrive.com/sites/541917f5a90318f9194874cf/ads.min.js` |
| googlesyndication.com | Google | 107 | loaded only | `https://0311ece1a2fe3c9773d7aa6e99a533f2.safeframe.googlesyndication.com/safefra` |
| rubiconproject.com | Magnite | 101 | user ID (`google_gid`, `puid`); 50 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://pixel.rubiconproject.com/token` |
| pubmatic.com | PubMatic | 90 | user ID (`piggybackCookie`, `google_gid`); 20 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `DPSync4`) | `https://hbopenbid.pubmatic.com/translator` |
| *…92 more* | | | | |

## Analytics: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

Similarly, the policy denies sharing for analytics but 90 requests from PubMatic and other trackers like OpenX and Tapad were seen. This also results in a likely contradiction regarding analytics tracking.

**What the policy says**

> We will not share your email address with any third parties.  
> — *does not, definite*

**What the site loaded**

Of these trackers, 37 received a user ID, 13 set a long-lived cookie, 1 received the page URL, 6 only loaded (of 57). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 90 | user ID (`piggybackCookie`, `google_gid`); 20 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `DPSync4`) | `https://hbopenbid.pubmatic.com/translator` |
| openx.net | OpenX | 36 | user ID (`ttd_puid`, `nuid`); 2 ID-sync requests; long-lived cookie (`i`) | `https://rtb.openx.net/openrtbb/prebidjs` |
| casalemedia.com | Index Exchange | 22 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`) | `https://htlb.casalemedia.com/openrtb/pbjs` |
| tapad.com | Tapad | 20 | user ID (`partner_device_id`, `ttd_puid`); 16 ID-sync requests; long-lived cookie (`TapAd_TS`, `TapAd_DID`); page URL | `https://pixel.tapad.com/idsync/ex/receive` |
| 1rx.io | RhythmOne | 19 | 13 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| *…52 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
