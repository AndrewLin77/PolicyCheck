# Privacy policy vs. practice: nytimes.com

Crawled 2026-12-13 · [privacy policy](https://help.nytimes.com/hc/en-us/articles/10940941449492-The-New-York-Times-Company-Privacy-Policy) · 4 pages visited

## Summary

The New York Times consistently discloses in its privacy policy that it shares data for advertising and analytics purposes, which matches the observed trackers from companies like Google, Magnite, PubMatic, and Criteo. This indicates a clear alignment between the stated practices and actual activities.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 80 | 839 | 24 |
| analytics | **Consistent** | 47 | 340 | 1 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that the New York Times allows for personalized advertising on its services and creates audiences for third-party advertisers, which is consistent with the observed trackers from companies like Google and Magnite. This means the site is sharing data to show you targeted ads.

**What the policy says**

> (G) We Allow for Personalized Advertising on Times Services and Create Audiences for Third-Party Advertisers 2.  
> — *does, definite*

> (H) We Advertise or Market Times Services to You 2.  
> — *does, definite*

> We use this information for the purposes described in this Privacy Policy including for targeted advertising.  
> — *does, definite*

> As described elsewhere in this Policy, including Section 2(G) below, we receive information about you from some of our service providers and third parties who assist us with marketing or promotional services related to how you interact with Times Services, advertisements and communications.  
> — *does, definite*

> (G) We Allow for Personalized Advertising on Times Services and Create Audiences for Third-Party Advertisers  
> — *does, definite*

*…and 19 more.*

**What the site loaded**

Of these trackers, 60 received a user ID, 13 set a long-lived cookie, 1 received the page URL, 6 only loaded (of 80). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 81 | user ID (`ppid`, `google_hm`); 40 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 76 | user ID (`google_gid`, `nuid`); 26 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| googlesyndication.com | Google | 68 | loaded only | `https://a8125dec673a6f03e849c5ee5ae07de3.safeframe.googlesyndication.com/safefra` |
| pubmatic.com | PubMatic | 62 | user ID (`piggybackCookie`, `google_gid`); 5 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_148`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| casalemedia.com | Index Exchange | 39 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://htlb.casalemedia.com/openrtb/pbjs` |
| *…75 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions working with mobile measurement partners and advertising platforms to measure marketing campaign performance, matching the presence of analytics tools such as Chartbeat and Criteo. This shows that the site uses these trackers for data analysis purposes.

**What the policy says**

> For our mobile apps, we work with mobile measurement partners, such as AppsFlyer, and with advertising platforms (for example, Meta) to measure and report on the performance of our marketing campaigns and help us improve them.  
> — *does, definite*

**What the site loaded**

Of these trackers, 34 received a user ID, 7 set a long-lived cookie, 1 received the page URL, 5 only loaded (of 47). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 62 | user ID (`piggybackCookie`, `google_gid`); 5 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_148`) | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| casalemedia.com | Index Exchange | 39 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://htlb.casalemedia.com/openrtb/pbjs` |
| criteo.com | Criteo | 34 | 15 ID-sync requests; long-lived cookie (`uid`, `cto_bundle`); page URL | `https://gum.criteo.com/sid/json` |
| chartbeat.net | Chartbeat | 18 | page URL | `https://pnytimes.chartbeat.net/ping` |
| liadm.com | LiveIntent | 16 | user ID (`bidder_uuid`, `previous_uuid`); long-lived cookie (`_li_ss`, `lidid`) | `https://i.liadm.com/s/88342` |
| *…42 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
