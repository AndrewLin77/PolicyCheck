# Privacy policy vs. practice: tmz.com

Crawled 2026-12-12 · [privacy policy](https://www.tmz.com/privacy) · 4 pages visited

## Summary

tmz.com's privacy policy clearly states that it shares data for advertising and analytics purposes, which matches the third-party trackers observed on its pages. The site loads numerous trackers from companies like Magnite, Google, PubMatic, and Taboola, indicating extensive tracking for both ad delivery and analysis.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 125 | 2650 | 12 |
| analytics | **Consistent** | 73 | 1254 | 3 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy states that the company shares data with parties to serve advertisements. This is consistent with the presence of trackers from major advertising networks like Magnite, Google, and PubMatic on the site.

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

| Domain | Company | Requests | Example |
|---|---|---|---|
| rubiconproject.com | Magnite | 189 | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| doubleclick.net | Google | 185 | `https://securepubads.g.doubleclick.net/pagead/managed/js/gpt/m202612090101/pubad` |
| pubmatic.com | PubMatic | 168 | `https://hbopenbid.pubmatic.com/translator` |
| googlesyndication.com | Google | 122 | `https://pagead2.googlesyndication.com/pagead/osd.js` |
| google.com | Google | 103 | `https://fundingchoicesmessages.google.com/i/138871148` |
| *…120 more* | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions sharing data for analytics purposes, which aligns with the observed use of trackers from companies such as Taboola, OpenX, and Mediaocean to conduct research and analysis.

**What the policy says**

> Other parties that support the Company Services, for example, by serving advertisements, providing analytics, or other services, may also use these technologies to collect similar information when you use the Company Services or other parties' services.  
> — *does, hedged*

> Information we collect from and about you may be made available to certain service providers, such as contractors, analytics and other measurement companies, and agents or sponsors, who help us analyze and understand your use of the Company Services, and manage and/or provide the Company Services.  
> — *does, definite*

> conducting research, analytics, and data analysis;  
> — *does, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 168 | `https://hbopenbid.pubmatic.com/translator` |
| taboola.com | Taboola | 101 | `https://cdn.taboola.com/libtrc/foxgroup1-tmz/loader.js` |
| flashtalking.com | Mediaocean | 100 | `https://servedby.flashtalking.com/imp/8/225291;7892523;201;jsappend;QuantcastAdo` |
| openx.net | OpenX | 72 | `https://rtb.openx.net/openrtbb/prebidjs` |
| twitter.com | Twitter | 59 | `https://platform.twitter.com/widgets.js` |
| *…68 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
