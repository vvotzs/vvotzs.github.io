---
title: 'ChatGPT Pro/Business: $100–$500 API Credit Monthly'
description: ChatGPT Pro pays $100, $200 or $500 into a linked API org monthly, Business pools seats up to $500 a workspace, and credit expires if unused.
date: 2026-12-06
lastmod: 2026-12-06
verified: '2026-12-06'
category: ai
tags:
- AI tools
cover:
  image: '/images/covers/monitor-code-lines.jpg'
  alt: 'Colourful lines of code on a computer monitor'
  hidden: false
answer: ChatGPT Pro 100, Pro 200 and Pro 500 pay $100, $200 and $500 of API credit into a linked API organization every month, and a Business workspace pools $20 per Standard seat and $100 per Premium seat up to $500. Plus, Free, Enterprise, Edu and legacy Codex seats get nothing, the paid subscription must have been active for seven days before the credit appears, and unused credit expires at the end of each cycle instead of rolling over. Checked 6 December 2026.
read_note: OpenAI's official help page “API credits benefit for eligible ChatGPT subscriptions” (read 6 December 2026) and the API docs; the page governs amounts, eligibility and expiry, while the site entry is a summary.
related: []
aliases:
- /en/guides/chatgpt-subscription-api-credits/
- /guides/chatgpt-subscription-api-credits/
---

This isn't free credit but a benefit attached to a paid subscription: Pro 100/200/500 each month grants the same dollar amount to one linked API organization, while Business pools paid seats up to $500 a workspace. It doesn't raise ChatGPT or Codex limits and doesn't go into a personal usage-credit balance, so decide which organization to link and what happens to unused credit first.

## The short answer: the credit follows the subscription into one API organization

- **Which plans qualify**: ChatGPT Pro 100, Pro 200 and Pro 500, plus Business workspaces with paid Standard or Premium seats. Plus, Free, free trials, Enterprise, Edu and legacy Codex seats don't qualify. See Step 1.
- **How much**: The three Pro tiers grant $100 / $200 / $500 a month; Business adds $20 per Standard seat and $100 per Premium seat, pooled and capped at $500 a workspace. See Step 1.
- **When you can claim**: The paid subscription must have been active for seven days. Changing Pro tiers can create a new subscription with the billing provider, restarting the wait. See Step 2.
- **Does it renew**: Once linked, it is granted automatically each billing period; unused credit expires at the end of the cycle and does not roll over. See Step 4.

{{< ad >}}

## Step one: check the subscription and seat qualify

### Only these plans qualify

The official list is narrow: Pro 100/200/500 and Business workspaces with paid Standard or Premium seats. Business credit pools by seat: five Standard plus three Premium is $100 + $300 = $400; ten Standard plus four Premium would be $600 but the workspace cap makes it $500.

- **Not eligible**: Plus, Free, free trials, Enterprise, Edu, legacy Codex seats and any account without a paid Pro or Business subscription.
- **Seven-day wait**: Seven days from when the billing provider confirms the subscription started; changing tiers can restart the clock.
- **One subscription, one organization**: One eligible subscription or workspace links to one API organization, and an organization can hold only one such active link.

## Step two: link the organization in ChatGPT or the API platform

### Two entry points, either works

Either entry works; the keys are the same email and owning both the subscription and the API organization.

1. ChatGPT route: sign in with the account holding Pro, open Settings → Billing for Pro or the workspace billing settings for Business, and start the API credits claim.
2. API route: sign in to the API Platform with the subscription email, choose an organization you own, open Billing and pick the subscription or workspace.
3. Check the receiving organization's name and ID: granted credit cannot move to another organization, and unlinking immediately loses unused promotional credit.
4. After linking, check API Billing → Credit grants, then call with that organization's key.

> [!NOTE]
> **The first grant can be partial**: The first grant is prorated for the days left in the current cycle: a $100 tier activated halfway through gets about $50, with the full amount next cycle. Annual Business gets the year upfront, capped at $6,000.

## Step three: what the credit pays for, and what it doesn't

### What the credit offsets

The credit covers paid API usage billed to the linked organization, including Responses, Chat Completions, Agents, Decisions, GPT-Live and Realtime. Promotional credit is used before purchased API balance. It doesn't raise ChatGPT or signed-in Codex limits and doesn't feed ChatGPT's personal usage-credit or Business workspace balance.

- **ChatGPT and API bill separately**: The subscription is billed by ChatGPT and API usage by the organization; the credit only offsets the latter.
- **Codex via API key**: OpenAI says this usage isn't covered; don't treat it as extra Codex capacity.
- **Teammates need separate access**: A Business seat doesn't grant API organization or project access; invite teammates separately.

{{< ad >}}

## Step four: unused credit expires with the cycle

- **Monthly expiry**: Monthly grants expire at the end of the subscription billing cycle with no rollover; annual Business credit expires at the end of the annual cycle.
- **The benefit can change**: OpenAI says the benefit may change or be removed, and automatic grants depend on it remaining available and the subscription staying eligible.
- **Tier changes and cancellations**: Changing Pro tiers can create a new subscription and restart the seven days; after cancelling, grants stop and unused credit expires with the cycle.

## Step five: is upgrading to Pro for the credit worth it?

The arithmetic is simple: Pro 100 costs $100 a month and grants $100 of API credit, the 200 tier is $200/$200 and the 500 tier $500/$500 — always 1:1. If you already spend that much on the API each month, using the full credit means the subscription covers your API bill. But unused credit expires with the cycle, can't be cashed out or moved to another organization, and doesn't raise ChatGPT or Codex limits.

- **You already use the API**: If your monthly API spend reliably matches the subscription price, the matching tier effectively makes ChatGPT free — provided you use the full credit each month.
- **Only for the credit**: If your API spend is below the subscription price, the difference is a net cost; don't upgrade because the credit looks like free money.
- **Teams: look at seats**: Business pools paid seats up to $500 a workspace a month; work out the team's real API usage before adding seats.

## Step six: how it compares with Google AI Pro's AI Studio credit

Both attach API credit to a subscription, but differently: OpenAI grants the subscription price in credit each month and it expires with the cycle; Google AI Pro grants $10 a month in Google Cloud credit ($40 on Ultra 5x, $100 on Ultra 20x), claimed in AI Studio and valid for 12 months per grant. Google's amount is smaller and lasts longer; OpenAI's ratio is higher but the credit must be used that month.

- **Monthly credit**: OpenAI grants $100/$200/$500 on the three Pro tiers (Business pools to $500); Google grants $10, $40 on Ultra 5x and $100 on Ultra 20x.
- **Validity**: OpenAI expires at the end of the billing cycle with no rollover; each Google grant lasts 12 months.
- **How to claim**: OpenAI links one organization in ChatGPT Billing or the API Platform with the same email; Google is claimed in AI Studio and needs a developer profile.
- **Which to pick**: If your monthly API spend already matches a Pro price, OpenAI's 1:1 credit is worth more; for small usage you want to keep for a year, Google's 12-month validity suits better. The rules are separate, so don't mix them.

> [!NOTE]
> **Google's rules live in the other guide**: The Google amounts, claim path and 12-month validity come from our other guide, written against Google's official pages; the two sets of rules are separate, so don't mix up their expiry.

## FAQ

- **Does ChatGPT Plus qualify?**: No. The official list is Pro 100/200/500 and Business with paid Standard or Premium seats; Plus, Free and free trials are excluded.
- **When do the seven days start?**: From when the billing provider confirms the subscription started; changing Pro tiers can create a new subscription and restart the seven days.
- **Can credit be cashed out or moved?**: No. It only goes to the linked API organization, and unlinking immediately loses unused promotional credit.
- **What if I don't use it all?**: It expires at the end of the cycle with no rollover; annual Business credit expires at the end of the annual cycle.
- **Does it change Codex or ChatGPT limits?**: No. OpenAI says it doesn't raise ChatGPT or signed-in Codex limits, and Codex usage via API key isn't covered.
- **Do teammates get API access?**: No. A Business seat doesn't grant API organization or project access; invite them separately.

## Related on this site

- [ChatGPT Pro/Business API credits: up to $500 a month](https://developers.openai.com/api/docs/guides/chatgpt-api-credits): The entry version with allowance, conditions and steps →
- [Google AI plans and Cloud credit: Pro $10, Ultra $40/$100](/articles/google-ai-plan-api-credits/): The same subscription-benefit idea at Google Cloud →

