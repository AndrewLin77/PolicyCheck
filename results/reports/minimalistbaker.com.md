# Privacy policy vs. practice: minimalistbaker.com

Crawled 2026-12-12 · [privacy policy](https://minimalistbaker.com/privacy-policy) · 4 pages visited

## Summary

Minimalist Baker's privacy policy mentions sharing data with third parties for analytics and advertising purposes, but the details are vague. The site loads numerous trackers from companies like Mediaocean, PubMatic, and Google, which suggests these activities are happening despite the lack of specific consent mechanisms in the policy.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| analytics | **Unverifiable** | 49 | 437 | 4 |
| advertising | **Consistent** | 82 | 1215 | 4 |

## Analytics: Unverifiable

*Unverifiable: the policy only talks about this sharing vaguely, so it can't be checked.*

The policy states that data is shared with AdThrive, Google, and other partners for analytics. However, it only provides vague information about these sharing practices, making it impossible to verify which specific trackers are being used. The site loads 49 different trackers from companies like Mediaocean, PubMatic, and OpenX, indicating that the actual tracking activities exceed what is disclosed in the policy.

**What the policy says**

> By using this Site, you consent to the use of such cookies and the sharing of data captured by such cookies with AdThrive, Google, and our other third party partners.  
> — *does, definite*

> You can also opt out of the network cookie using those settings or using the Network Advertising Initiative’s multi-cookie opt-out mechanism at: http://optout.networkadvertising.org.  
> — *does, definite*

> However, these opt-out mechanisms themselves use cookies, and if you clear the cookies from your browser your opt-out will not be maintained.  
> — *does, definite*

> You can find information about the payment services providers’ privacy policies and practices at https://stripe.com/, https://www.paypal.com/, https://gumroad.com/.  
> — *does, definite*

**What the site loaded**

Of these trackers, 32 received a user ID, 13 set a long-lived cookie, 4 only loaded (of 49). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| flashtalking.com | Mediaocean | 72 | long-lived cookie (`flashtalkingad1`, `_D9J`) | `https://cdn.flashtalking.com/armada/tags/placement-ft-inserts/10603072-ftInsert.` |
| pubmatic.com | PubMatic | 58 | user ID (`piggybackCookie`, `google_gid`); 12 ID-sync requests; long-lived cookie (`KADUSERCOOKIE`, `KRTBCOOKIE_80`) | `https://hbopenbid.pubmatic.com/translator` |
| openx.net | OpenX | 34 | user ID (`ttd_puid`); 3 ID-sync requests; long-lived cookie (`i`) | `https://rtb.openx.net/openrtbb/prebidjs` |
| casalemedia.com | Index Exchange | 32 | user ID (`external_user_id`, `google_gid`); long-lived cookie (`CMID`, `CMPS`) | `https://htlb.casalemedia.com/openrtb/pbjs` |
| contextweb.com | Pulsepoint | 27 | user ID (`google_gid`); long-lived cookie (`V`, `VP`); page URL | `https://bh.contextweb.com/bh/rtset` |
| *…44 more* | | | | |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy clearly states that data is shared for advertising purposes with AdThrive and Google. The site indeed loads numerous trackers from these companies, including DoubleClick and AdThrive itself, confirming that the site engages in interest-based advertising as described. This matches the claims made in the policy.

**What the policy says**

> This Site is affiliated with AdThrive, LLC (“AdThrive”) for the purposes of placing advertising on the Site.  
> — *does, definite*

> AdThrive uses standard and widely-available tools for the placement and serving of ads, including those provided by Google, Inc. and its affiliates.  
> — *does, definite*

> We publish interest-based advertisements on the Site; that is, ads that are tailored to reflect your interests.  
> — *does, definite*

> To help understand your interests, AdThrive, Google and our other advertising partners will track your behavior on our website and on other websites across the Internet using cookies.  
> — *does, definite*

**What the site loaded**

Of these trackers, 55 received a user ID, 20 set a long-lived cookie, 1 received the page URL, 6 only loaded (of 82). Loading alone shows only that the browser contacted the company; a user ID, a long-lived cookie or the page URL shows that data about the visit reached it.

| Domain | Company | Requests | Data seen | Example |
|---|---|---|---|---|
| doubleclick.net | Google | 121 | user ID (`google_hm`, `ppid`); 66 ID-sync requests; long-lived cookie (`IDE`, `APC`); page URL | `https://securepubads.g.doubleclick.net/tag/js/gpt.js` |
| adthrive.com | AdThrive | 116 | user ID (`uid`); 7 ID-sync requests; long-lived cookie (`adthrive_rnf`, `adt_i`); page URL | `https://ads.adthrive.com/sites/5316a872208f222c05b9a55c/ads.min.js` |
| googlesyndication.com | Google | 109 | loaded only | `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js` |
| flashtalking.com | Mediaocean | 72 | long-lived cookie (`flashtalkingad1`, `_D9J`) | `https://cdn.flashtalking.com/armada/tags/placement-ft-inserts/10603072-ftInsert.` |
| rubiconproject.com | Magnite | 69 | user ID (`google_gid`); 26 ID-sync requests; long-lived cookie (`khaos`, `khaos_p`); page URL | `https://pixel.rubiconproject.com/token` |
| *…77 more* | | | | |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
