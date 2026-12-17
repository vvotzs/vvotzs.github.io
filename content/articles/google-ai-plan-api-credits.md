---
title: 'Google AI plan API credits: $10 to $100 a month'
description: Google AI Pro includes $10 of Gemini API credit a month, Ultra $40 or $100 — but you must create a developer profile and prepay $5 first.
date: 2026-12-05
lastmod: 2026-12-05
verified: '2026-12-05'
category: ai
tags:
- AI tools
cover:
  image: '/images/covers/monitor-code-lines.jpg'
  alt: 'Colourful lines of code on a computer monitor'
  hidden: false
answer: 'Google AI Pro carries $10 a month in Google Cloud credits, Ultra 5x $40 and Ultra 20x $100, each valid for 12 months, and AI Plus gets none. You have to claim it and create a developer profile first: months before that profile are not paid out, the Gemini API requires a $5 prepay, and the credit stops applying once that prepaid balance hits zero. Checked 5 December 2026.'
read_note: Google's official Developer Program, AI Studio, Gemini API, Google One and Google Cloud pages, read 5 Dec 2026; anything not stated is marked unverified.
related: []
aliases:
- /en/guides/google-ai-plan-api-credits/
- /guides/google-ai-plan-api-credits/
---

Most people sign up for Google AI Pro or Ultra for the Gemini app and the storage, and miss one line in the plan table: Google Developer Program premium benefits, a Google Cloud credit every month that can pay for metered usage such as the Gemini API. It doesn't land on its own: you create a developer profile and link a billing account to claim it.

## The short answer: you claim it, and prepay first

- **What you get**: Google AI Pro gets $10 a month in Google Cloud credits, Ultra 5x $40 and Ultra 20x $100; AI Plus gets none. Each grant is valid for 12 months. See Step 1.
- **Who it suits**: People already paying for Pro or Ultra who want the Gemini API for scripts, coding tools or small apps; subscribing just for the credit doesn't add up, since it's about half the monthly price. See Step 3.
- **The big catch**: Months before you create a developer profile aren't paid out; on the Gemini API you must prepay at least $5 first, and the credit stops applying when that prepaid balance hits zero. See Steps 2 and 4.

{{< ad >}}

## Step 1: how much each plan gets

Amounts from the Developer Program benefits FAQ and the Google One plan table; prices are US prices.

Credits are granted in US dollars and converted to the billing account's currency when claimed; prices in other countries are on the local plan page.

- **Google AI Plus**: Monthly Cloud credit: None; US price: $4.99 a month; Notes: Google says Plus includes no Developer Program credits
- **[Google AI Pro](https://blog.google/innovation-and-ai/technology/developers-tools/google-cloud-credits-gdp-ai-studio/)**: Monthly Cloud credit: $10; US price: $19.99 a month; Notes: $199.99 a year on the Google One plan page
- **[Google AI Ultra 5x](https://blog.google/innovation-and-ai/technology/developers-tools/google-cloud-credits-gdp-ai-studio/)**: Monthly Cloud credit: $40; US price: $99.99 a month; Notes: Ultra is billed monthly only
- **[Google AI Ultra 20x](https://blog.google/innovation-and-ai/technology/developers-tools/google-cloud-credits-gdp-ai-studio/)**: Monthly Cloud credit: $100; US price: $199.99 a month; Notes: Upgrading the plan raises the monthly grant

The Developer Program itself costs nothing, and its standalone paid Premium and Enterprise subscriptions are closed. Google AI Pro, Ultra 5x and Ultra 20x are now the only way to get premium benefits. If you still hold a legacy standalone Premium subscription, Google says you must cancel it to use the credits that come with a Google One plan.

## Step 2: claim it inside AI Studio

Since 13 Nov 2026 the claim flow lives inside Google AI Studio; these are the points to watch.

1. Sign in to Google AI Studio with the personal @gmail.com account that holds the Pro or Ultra plan. It must be the primary subscriber; family members get an error.
2. Open the claim-credits entry in the left menu; if you have no developer profile yet, the same dialog creates one.
3. Pick a Cloud project and API key, or keep the default one created for you, then set up billing to link or create a Cloud Billing account; Prepay accounts must buy at least $5 of credit first.
4. Accept the Developer Program terms and redeem, and leave the option to auto-apply future credits to this billing account checked, so later months need no manual claim.
5. Use the paid API key in AI Studio or your own code; balance, expiry dates and usage are on AI Studio's Billing page.
6. Before handing the key to a coding agent or long batch jobs, set a monthly spend cap for the project on the Spend page.

> [!NOTE]
> **You can also claim outside AI Studio**: The Developer Program benefits page at me.developers.google.com/benefits also lets you pick a billing account; ticking Always use this billing account applies every month automatically. If it shows a promo code instead, paste it on the Cloud console's Billing redeem page. If your billing account isn't in the list, you lack the billing.accounts.redeemPromotion role and need the billing admin to grant it.

## Step 3: what it can and can't pay for

It's a Google Cloud promotional credit, not extra usage in the Gemini app.

- **Pays for**: The benefits FAQ says it applies to Google Cloud and Google Maps Platform products, naming the Gemini API, Google AI Studio, Firebase, Gemini Enterprise Agent Platform and the Maps API; in AI Studio you can switch to the paid key once your subscription quota runs out.
- **Standard exclusions**: Google Cloud's standard Discount Exclusions for promotional credits apply, such as committed use discounts, Spot VMs, Marketplace, third-party licences and support fees.
- **No extra Gemini app or Antigravity quota**: Google One AI credits are a separate consumer system, and the AI Studio docs say they don't overlap; the plan's daily quota only applies inside the AI Studio web app, while the Cloud credit only covers requests made with a paid API key.
- **No stacking, no moving**: Credits from several subscription accounts can't be combined on one billing account, and credits already applied to a billing account can't be moved to another.
- **Not the $300 welcome credit**: Google Cloud's $300 welcome credit can't pay for the Gemini API or AI Studio on billing accounts opened after 2 Mar 2026; the Developer Program credit from your plan can.

## Step 4: expiry, no backdating and the $5 prepay

- **12 months per grant**: Each monthly grant is valid for 12 months from issue, grants stack month to month and the earliest-expiring is spent first; whatever is left after a year expires and can't roll over further.
- **Not retroactive**: Grants start only once you have a developer profile, whatever date your subscription began; months in between are lost.
- **Issued on your claim anniversary**: New grants arrive on the monthly anniversary of the day you first claimed the benefit in the Developer Program, not the start of the month or your Google One billing date.
- **Prepay $5 first**: On a Prepay billing account the Gemini API only draws promotional credits when there's some of your own balance in it; credits are spent before the prepaid money. If the prepaid balance hits zero, credits pause and every API key on that billing account returns HTTP 402 until you top up.
- **Prepaid money expires too**: Prepaid credit expires 12 months after purchase, isn't refundable and only pays for the Gemini API; billing runs about 10 minutes behind, so batch jobs and agents can overshoot the balance or a project spend cap.

{{< ad >}}

## Regions and account limits

- **Personal accounts only**: Google AI plans are only for personal Google Accounts, not Workspace; the credit is claimed with the primary subscriber's personal @gmail.com account.
- **No family sharing**: Google One help says the Developer Program premium benefit can't be shared with your family group; each account gets one grant, usable on one billing account.
- **Mainland China**: Mainland China isn't on the Gemini Help Center's list of places where Google AI Pro and Ultra are sold, nor on the Gemini API and AI Studio available-regions list.
- **Hong Kong and Macau**: Both are on the Pro and Ultra list but not on the Gemini API and AI Studio available-regions list.

## FAQ

- **How much does each plan give?**: Google AI Pro gives $10 of Cloud credit a month, Ultra 5x gives $40 and Ultra 20x gives $100; AI Plus gets none. Each grant is valid for 12 months from issue.
- **Does the credit arrive automatically?**: No. You have to create a Google developer profile and link a billing account first, and months before that are not backdated. Gemini API use also requires at least $5 of prepaid balance.
- **Is upgrading to Pro worth it for the credit?**: Usually not. The credit is roughly half the monthly fee, so it only pays off if you already subscribe and use the API. Upgrading just for the credit trades cash for expiring cloud credit.

## Caveats and open questions

> [!WARNING]
> **Once the credit is gone, it's your money**: AI Studio says requests keep working after the credit runs out and are charged to your prepaid balance; set a project spend cap and leave auto-reload off if you don't want to spend more.

- **Student offers and trials**: A student offer that gives AI Plus includes no credits, per Google; whether a free student AI Pro plan or a Google One trial gets the credit isn't stated, so it's unverified.
- **Hong Kong and Macau users**: Whether users there can claim through the Cloud console or the benefits page and spend the credit on other Cloud products, without AI Studio, is unverified.
- **Generative AI and the exclusions list**: The general Discount Exclusions list includes Generative AI, while the benefits FAQ names the Gemini API and Agent Platform; whether generative AI SKUs beyond the Gemini API are covered is unverified.
- **Developer Program region table**: The Developer Program's available-regions page was last updated on 5 May 2025, before the benefit moved to Google AI plans; which countries can claim premium benefits is unverified.

## Related on this site

- [Google AI Studio: monthly Cloud credits for subscribers, $10 on Pro and $40/$100 on Ultra](https://blog.google/innovation-and-ai/technology/developers-tools/google-cloud-credits-gdp-ai-studio/): Requirements, steps and risks.
- [Google AI student plan: 12 months free](https://gemini.google/students/): Pro or Plus by country, verification and renewal.
- [Gemini API free tier: Gemini 4 Live and Hydrogen at $0](https://ai.google.dev/gemini-api/docs/pricing): The free tier that needs no plan or card.
- [Google Cloud $300 for new customers / 90 days](https://docs.cloud.google.com/free/docs/free-cloud-features): The welcome credit, which can't pay for the Gemini API.
- [Free AI API credits in 2026](/articles/free-ai-api-credits/): Free model and search API credits with no subscription.

## Sources

- [Google Developer Program Benefits FAQ](https://developers.google.com/profile/help/benefits): $10, $40 and $100 by plan, issue dates, USD grants, 12-month expiry, eligible products and billing account settings.
- [Google Developer Program FAQ](https://developers.google.com/profile/help/faq): No retroactive grants, no stacking across subscriptions, cancelling legacy Premium, and how Prepay balances interact with credits.
- [Google AI plans](https://aistudio.google.com/docs/google-ai-plans): Claiming in AI Studio, primary subscriber only, none on Plus, separate from Google One AI credits.
- [Unlock Monthly API Credits Directly in AI Studio with Google AI Plans](https://aistudio.google.com/learn/claim-google-ai-plan-credits-in-ai-studio): The claim walkthrough, why $5 is needed, what happens when credits run out, and family members.
- [Billing](https://ai.google.dev/gemini-api/docs/billing): $5 minimum Prepay, 12-month non-refundable credit, 402 at zero balance, billing latency and the $300 welcome credit exclusion.
- [Claim your Google Cloud Credits in Google AI Studio](https://blog.google/innovation-and-ai/technology/developers-tools/google-cloud-credits-gdp-ai-studio/): 13 Nov 2026 announcement of claiming inside AI Studio, with 12-month validity and stacking.
- [Google AI plans](https://one.google.com/about/google-ai-plans/): The Developer Program credit row in the plan table, and the personal-accounts-only rule.
- [Get more out of Gemini](https://gemini.google/subscriptions/): US prices: Plus $4.99, Pro $19.99, Ultra $99.99 or $199.99.
- [Use Google AI Pro benefits](https://support.google.com/googleone/answer/14534406): The Developer Program premium benefit can't be shared with the family group.
- [Google AI plans availability](https://support.google.com/gemini/answer/16275805): Where Google AI Plus, Pro and Ultra are sold.
- [Available regions for Google AI Studio and Gemini API](https://ai.google.dev/gemini-api/docs/available-regions): Where the Gemini API and AI Studio are available.
- [Discount Exclusions](https://cloud.google.com/skus/exclusions): Standard exclusions for Google Cloud promotional credits.

