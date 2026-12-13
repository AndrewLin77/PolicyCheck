# Privacy policy vs. practice: tmz.com

Crawled 2026-12-12 · [privacy policy](https://www.tmz.com/privacy) · 4 pages visited

## Summary

tmz.com's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the third-party trackers observed on its pages. The site loads numerous trackers from companies like Magnite (formerly Rubicon), Google, PubMatic, Taboola, and OpenX, indicating consistent adherence to the disclosed practices.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 125 | 2650 | 12 |
| analytics | **Consistent** | 73 | 1254 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that other parties may use technologies to collect information for advertising purposes. The site loads trackers from major companies like Magnite (189 requests), Google (285 requests in total), and PubMatic (168 requests). This matches the disclosed practices.

**What the policy says**

> Other parties that support the Company Services, for example, by serving advertisements, providing analytics, or other services, may also use these technologies to collect similar information when you use the Company Services or other parties' services.  
> — *does, hedged*

> For more information about advertising networks and similar entities that use these technologies, including your choices with respect to them, see the section entitled "To deliver relevant advertisements" below.  
> — *does, definite*

> To deliver relevant advertisements.  
> — *does, definite*

> Company and our service providers may use information we collect from and about you as described in this Privacy Policy to deliver and measure relevant, more personalized ads to you when you use the Company Services or another service (on any of your devices).  
> — *does, hedged, has exception*

> In some instances, these entities may return an online identification code that we may store in a first party cookie, or other similar technology, for our use in online and cross-channel advertising and it may be shared with advertising companies to enable interest-based and targeted advertising.  
> — *does, hedged*

*…and 7 more.*

**What the site loaded**

Of these trackers, 81 received a user ID, 25 set a long-lived cookie, 4 received the page URL, 15 only loaded (of 125). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| rubiconproject.com | Magnite | 189 | user ID (`google_gid`, `puid`); 108 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| doubleclick.net | Google | 185 | user ID (`google_hm`, `auid`); 82 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/pagead/managed/js/gpt/m202612090101/pubad` |
| pubmatic.com | PubMatic | 168 | user ID (`piggybackCookie`, `google_gid`); 25 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| googlesyndication.com | Google | 122 | loaded only | `https://pagead2.googlesyndication.com/pagead/osd.js` |
| google.com | Google | 103 | user ID (`auid`); long-lived cookie (`_GRECAPTCHA`); page URL | `https://fundingchoicesmessages.google.com/i/138871148` |
| *…120 more* | | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions sharing data with analytics providers. The site uses trackers from companies such as PubMatic (168 requests), Taboola (101 requests), and OpenX (72 requests). This aligns with the disclosed practices for conducting research and analytics.

**What the policy says**

> Other parties that support the Company Services, for example, by serving advertisements, providing analytics, or other services, may also use these technologies to collect similar information when you use the Company Services or other parties' services.  
> — *does, hedged*

> Information we collect from and about you may be made available to certain service providers, such as contractors, analytics and other measurement companies, and agents or sponsors, who help us analyze and understand your use of the Company Services, and manage and/or provide the Company Services.  
> — *does, definite*

> conducting research, analytics, and data analysis;  
> — *does, definite*

**What the site loaded**

Of these trackers, 45 received a user ID, 15 set a long-lived cookie, 2 received the page URL, 11 only loaded (of 73). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| pubmatic.com | PubMatic | 168 | user ID (`piggybackCookie`, `google_gid`); 25 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| taboola.com | Taboola | 101 | user ID (`google_gid`, `uid`); 45 ID-sync requests; long-lived cookie (`t_gid`, `t_pt_gid`) | `https://cdn.taboola.com/libtrc/foxgroup1-tmz/loader.js` |
| flashtalking.com | Mediaocean | 100 | long-lived cookie (`flashtalkingad1`, `_D9J`); page URL | `https://servedby.flashtalking.com/imp/8/225291;7892523;201;jsappend;QuantcastAdo` |
| openx.net | OpenX | 72 | user ID (`ttd_puid`, `nuid`); 5 ID-sync requests; long-lived cookie (`i`) | `https://rtb.openx.net/openrtbb/prebidjs` |
| twitter.com | Twitter | 59 | page URL | `https://platform.twitter.com/widgets.js` |
| *…68 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
