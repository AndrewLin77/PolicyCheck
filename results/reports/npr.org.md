# Privacy policy vs. practice: npr.org

Crawled 2026-12-12 · [privacy policy](https://www.npr.org/about-npr/179878450/privacy-policy) · 4 pages visited

## Summary

NPR.org's privacy policy indicates that it does not suppress sponsorships based on online behavior, but a large number of advertising trackers were observed. The site also discloses using analytics services and indeed loads many such trackers from various companies, aligning with the stated purpose in its policy.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Likely contradiction** | 105 | 1732 | 1 |
| analytics | **Consistent** | 64 | 866 | 8 |

## Advertising: Likely contradiction

*Likely contradiction: the policy denies sharing for this purpose, but the denial is hedged or has an exception.*

The privacy policy states that opting out does not suppress sponsorships on NPR.org. However, numerous advertising trackers were observed, including those from PubMatic and Google. This leads to a likely contradiction verdict because the policy's denial of sharing for advertising is weakened by its disclosure elsewhere and the presence of many such trackers.

**What the policy says**

> Please note that this mechanism does not suppress sponsorship on our Services or across the Internet; rather, if you opt out, participating companies will not tailor your sponsorships based on your online behavior over time.  
> — *does not, definite*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 209 | `https://hbopenbid.pubmatic.com/translator` |
| doubleclick.net | Google | 153 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| rubiconproject.com | Magnite | 129 | `https://fastlane.rubiconproject.com/a/api/fastlane.json` |
| googlesyndication.com | Google | 99 | `https://0d09c36e0b2faa791a8b00dc2908f801.safeframe.googlesyndication.com/safefra` |
| technoratimedia.com | Synacor | 56 | `https://ad-cdn.technoratimedia.com/html/usersync.html` |
| *…100 more* | | | |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

NPR.org’s policy discloses using third-party web analytics services like Google Analytics, which are confirmed by the observed trackers from companies like PubMatic, RhythmOne, and OpenX. This matches the stated purpose in its policy, leading to a consistent verdict.

**What the policy says**

> We make use of third-party services, such as analytics, programmatic digital sponsorship platforms, and sponsorship services (collectively, "Analytics & Sponsorship Services") as follows:  
> — *does, definite*

> We may use third-party web analytics services (such as Google Analytics) on our Services to collect and analyze usage information through cookies and similar tools; engage in auditing, research, or reporting; assist with fraud prevention; and provide certain features to you.  
> — *does, hedged*

> In addition, we may use analytics data, including but not limited to, geographic, demographic, and interest reporting information to recognize and understand user preferences, make improvements, and for other operational purposes.  
> — *does, hedged*

> For example, we may share or authorize the collection of such information by service providers or vendors that help us analyze and improve our Services, provide us and other digital media organizations with ratings and ranking data, or help us to create personalized content.  
> — *does, hedged*

> For example, we may share or authorize the collection of such information by service providers or vendors that help us analyze and improve our Services, provide us and other digital media organizations with ratings and ranking data, or help us to create personalized content.  
> — *does, hedged*

*…and 3 more.*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 209 | `https://hbopenbid.pubmatic.com/translator` |
| 1rx.io | RhythmOne | 48 | `https://sync.1rx.io/usersync2/rmpssp` |
| openx.net | OpenX | 45 | `https://u.openx.net/w/1.0/cm` |
| 33across.com | 33Across | 44 | `https://ssc-cms.33across.com/ps/` |
| 360yield.com | Improve Digital | 37 | `https://dsp.360yield.com/dsp_match/275` |
| *…59 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
