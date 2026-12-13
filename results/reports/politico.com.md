# Privacy policy vs. practice: politico.com

Crawled 2026-12-12 · [privacy policy](https://www.politico.com/privacy-policy) · 4 pages visited

## Summary

Politico.com's privacy policy states that it does not sell personal data for monetary consideration, but the presence of 66 analytics trackers suggests a contradiction. The site also discloses sharing personal data with advertising partners and observes numerous advertising-related trackers from companies like PubMatic and Google, which aligns with its stated practices.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Likely contradiction** | 66 | 712 | 1 |
| advertising | **Consistent** | 106 | 1471 | 11 |

## Analytics: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

Politico's policy states that it does not sell Personal Data for monetary consideration. However, the site loaded 66 analytics trackers from companies like PubMatic and OpenX, indicating a likely contradiction with its stated privacy practices.

**What the policy says**

> Please note that we do not sell Personal Data and/or Personal Information for monetary consideration.  
> — *does not, definite*

**What the site loaded**

Of these trackers, 38 received a user ID, 14 set a long-lived cookie, 1 received the page URL, 13 only loaded (of 66). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 132 | user ID (`piggybackCookie`, `google_gid`); 35 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| openx.net | OpenX | 50 | user ID (`ttd_puid`, `nuid`); 2 ID-sync requests; long-lived cookie (`i`) | `https://rtb.openx.net/openrtbb/prebidjs` |
| 33across.com | 33Across | 44 | user ID (`external_user_id`); 17 ID-sync requests; long-lived cookie (`33x_ps`) | `https://lexicon.33across.com/v1/envelope` |
| 1rx.io | RhythmOne | 40 | user ID (`google_gid`); 40 ID-sync requests; long-lived cookie (`_rxuuid`) | `https://sync.1rx.io/usersync2/rmpssp` |
| casalemedia.com | Index Exchange | 27 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`); page URL | `https://htlb.casalemedia.com/openrtb/pbjs` |
| *…61 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions sharing personal data with advertising partners and observes numerous advertising-related trackers from companies such as Google and Magnite. This aligns with the site's disclosed practices of working with third-party advertising technology partners.

**What the policy says**

> Where you interact with POLITICO Germany products (such as POLITICO Pro Deutschland), your personal data may be shared with POLITICO Germany for the purpose of managing your subscription, responding to your enquiries, and providing sales and marketing communications in relation to German products and services.  
> — *does, hedged*

> We may provide personal data to third parties, such as advertising partners or other marketing partners who provide services to us.  
> — *does, hedged*

> We may disclose personal data with collaborators with whom we jointly develop or promote our Services, including sponsorships and co-branded opportunities and promotions.  
> — *does, hedged*

> To deliver programmatic advertising, POLITICO works with a range of third-party advertising technology partners, social media providers and analytics providers.  
> — *does, definite*

> (iii) data management platforms (DMPs), which process audience data to enable interest-based advertising;  
> — *does, definite*

*…and 6 more.*

**What the site loaded**

Of these trackers, 70 received a user ID, 19 set a long-lived cookie, 2 received the page URL, 15 only loaded (of 106). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 132 | user ID (`piggybackCookie`, `google_gid`); 35 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| doubleclick.net | Google | 98 | user ID (`auid`, `google_hm`); 69 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 96 | user ID (`google_gid`); 63 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| adnxs.com | Microsoft | 69 | 36 ID-sync requests; long-lived cookie (`XANDR_PANID`, `uuid2`); page URL | `https://ib.adnxs.com/ut/v3` |
| technoratimedia.com | Synacor | 55 | user ID (`uid`, `nuid`); 52 ID-sync requests; long-lived cookie (`tads_uid`, `tads_uid_cd`) | `https://ad-cdn.technoratimedia.com/html/usersync.html` |
| *…101 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
