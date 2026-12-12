# Privacy policy vs. practice: cnet.com

Crawled 2026-12-12 · [privacy policy](https://www.ziffdavis.com/ztg-privacy-policy) · 4 pages visited

## Summary

CNET's privacy policy mentions sharing data for analytics and advertising purposes, but the details are vague. The site loads numerous trackers from companies like PubMatic, OpenX, and Google, which align with these purposes, leading to consistent verdicts in both categories despite the lack of specific disclosures in the policy.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 68 | 1045 | 6 |
| advertising | **Consistent** | 111 | 2463 | 4 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The privacy policy at CNET only vaguely mentions using cookies for unspecified Ziff Davis businesses and sharing data with third parties. However, the site loads many analytics trackers from companies like PubMatic, OpenX, and Criteo, which cannot be verified against these vague statements.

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

| Domain | Company | Requests | Example |
|---|---|---|---|
| pubmatic.com | PubMatic | 182 | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| openx.net | OpenX | 96 | `https://u.openx.net/w/1.0/cm` |
| criteo.com | Criteo | 46 | `https://gum.criteo.com/sid/json` |
| casalemedia.com | Index Exchange | 45 | `https://ssum-sec.casalemedia.com/usermatch` |
| taboola.com | Taboola | 37 | `https://cdn.taboola.com/libtrc/unip/1479485/tfa.js` |
| *…63 more* | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

CNET's policy states that it shares data for targeted advertising with other Ziff Davis Companies. The site indeed loads numerous advertising trackers from companies such as Google, PubMatic, and Smartadserver, which matches the disclosed purpose.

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

| Domain | Company | Requests | Example |
|---|---|---|---|
| doubleclick.net | Google | 186 | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| pubmatic.com | PubMatic | 182 | `https://ads.pubmatic.com/AdServer/js/user_sync.html` |
| smartadserver.com | Smartadserver | 170 | `https://ssbsync-us.smartadserver.com/api/sync` |
| rubiconproject.com | Magnite | 156 | `https://pixel.rubiconproject.com/exchange/sync.php` |
| googlesyndication.com | Google | 129 | `https://b5ac2747791ad8e1e46975bd08c555dc.safeframe.googlesyndication.com/safefra` |
| *…106 more* | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
