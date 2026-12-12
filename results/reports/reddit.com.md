# Privacy policy vs. practice: reddit.com

Crawled 2026-12-12 · [privacy policy](https://www.redditinc.com/policies/privacy-policy) · 4 pages visited

## Summary

Reddit's privacy policy states that it shares data with third parties for advertising and analytics purposes, which matches the trackers from Google and LiveRamp observed on its pages. This consistency leads to a verdict of 'consistent' for both purposes.

| Purpose | Verdict | Tracker domains | Requests | Policy sentences |
|---|---|---|---|---|
| advertising | **Consistent** | 4 | 54 | 2 |
| analytics | **Consistent** | 2 | 13 | 2 |

## Advertising: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

The policy mentions working with third-party ad serving and measurement providers, such as Google through services like DoubleClick and Google Tag Manager, which aligns with the observed trackers from these companies. This supports the 'consistent' verdict.

**What the policy says**

> A few examples: (i) payment processors who process transactions on our behalf, (ii) cloud providers who host our data and our services, (iii) third-party ad serving and measurement providers who help us and advertisers serve relevant ads and measure the performance of ads (by disclosing information such as cookie IDs, your IP address, and/or a hashed version of your email; these third parties may combine that information with other information they already have about you to provide services to Reddit), (iv) age verification providers who help us confirm your age, (v) compliance providers who help us determine your eligibility to participate in Reddit Programs, and (vi) LLM providers who help us compile and summarize public content for relevant search results on Reddit.  
> — *does, hedged*

> For example, we may show the total number of times a post has been upvoted without identifying who the visitors were, or we may tell an advertiser how many people saw their ad.  
> — *does, hedged*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| google.com | Google | 38 | `https://www.google.com/recaptcha/enterprise.js` |
| googletagmanager.com | Google | 8 | `https://www.googletagmanager.com/gtag/js` |
| rlcdn.com | LiveRamp | 5 | `https://id.rlcdn.com/472486.gif` |
| doubleclick.net | Google | 3 | `https://stats.g.doubleclick.net/g/collect` |

## Analytics: Consistent

*Consistent: the policy discloses sharing for this purpose, and the site loads such trackers.*

Reddit's policy also discloses partnering with service providers for audience measurement, including LiveRamp, as seen in the observed trackers. This matches the 'consistent' verdict.

**What the policy says**

> We partner with service providers that perform audience measurement to learn demographic information about the population that uses Reddit.  
> — *does, definite*

> A few examples: (i) payment processors who process transactions on our behalf, (ii) cloud providers who host our data and our services, (iii) third-party ad serving and measurement providers who help us and advertisers serve relevant ads and measure the performance of ads (by disclosing information such as cookie IDs, your IP address, and/or a hashed version of your email; these third parties may combine that information with other information they already have about you to provide services to Reddit), (iv) age verification providers who help us confirm your age, (v) compliance providers who help us determine your eligibility to participate in Reddit Programs, and (vi) LLM providers who help us compile and summarize public content for relevant search results on Reddit.  
> — *does, hedged*

**What the site loaded**

| Domain | Company | Requests | Example |
|---|---|---|---|
| googletagmanager.com | Google | 8 | `https://www.googletagmanager.com/gtag/js` |
| rlcdn.com | LiveRamp | 5 | `https://id.rlcdn.com/472486.gif` |

## How this was checked

One automated visit to the homepage and a few internal pages from the US, without accepting or rejecting cookie banners. Third-party domains were mapped to companies and purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed rules. The explanations above were written by an LLM from that evidence only. A classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.
