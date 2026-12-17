---
title: 'Google Maps Demo Key: free 100 calls/day, no card'
description: 'A personal Gmail gets a Google Maps Demo Key with no card or billing: Maps JS, Places, Routes and Weather at 100 free calls a day each, paused not charged.'
date: 2026-12-11T17:00:00+08:00
lastmod: 2026-12-11
verified: '2026-12-11'
category: ai
tags:
- AI tools
cover:
  image: '/images/covers/monitor-code-lines.jpg'
  alt: 'Colourful lines of code on a computer monitor'
  hidden: false
answer: 'A personal Gmail gets a Google Maps Demo Key with no card and no Cloud billing account: 100 requests a day to each supported API, counted per API and reset the next day, and running out only pauses calls instead of billing you. It covers Maps JS, Places (New), Geocoding v4, Compute Routes and Weather, and is for testing and prototyping only, never production. Checked 11 December 2026.'
read_note: Google's Maps Demo Key page (updated 8 December 2026), the Maps Demo Project terms, the prohibited-territories page and the Google AI Studio docs, all read on 11 December 2026; where two official pages disagree on API coverage, the guide says so under Caveats.
related:
- free-ai-api-credits
aliases:
- /en/guides/google-maps-demo-key/
- /guides/google-maps-demo-key/
---

The Maps Demo Key is Google's free way into Google Maps Platform for prototyping: no card, no Cloud billing account, just a personal Gmail. This guide goes in the order that matters — eligibility and claiming, which APIs you can call, how the quota works, how AI Studio injects a key for you, and what to change before going live.

## The short answer: no card, 100 calls a day per API, prototyping only

- **What it costs**: Nothing. No card and no Cloud billing account, and running out of quota only pauses calls instead of billing you. See Step 3.
- **What you get**: 100 requests a day to each supported API, counted per API and reset the next day. See Step 3.
- **What it is for**: Testing and prototyping only, never production, covering Maps JS, Places (New), Geocoding v4, Compute Routes, Weather and more. See Steps 2 and 5.

{{< ad >}}

## Step 1: check eligibility and claim the key

- **Account**: A personal Google Account such as an @gmail.com address; Google Workspace corporate accounts are not eligible.
- **Location**: Google judges eligibility from your current IP address and your account location together, so prohibited territories are refused and a different network can be too.
- **Claiming**: Sign in, open developers.google.com/maps/demo-key, select Get a Demo Key and accept the Maps Demo Project terms; the key appears at once and a follow-up email explains how to retrieve it.
- **One per account**: Each Google account may hold only one Maps Demo Project at a time, so clear an old one before starting another.

## Step 2: which APIs you can call

- **Maps JavaScript API**: 2D and 3D maps with satellite and terrain views, markers and info windows, click handling, custom and JSON styles, the Places UI Kit, drawing tools and the Place class.
- **Places API (New)**: Place search and details.
- **Geocoding API v4**: Turn addresses or place IDs into coordinates.
- **Compute Routes**: A route between two locations.
- **Weather API**: Weather data for a place.
- **Maps Experience agent tools**: Geospatial grounding for AI applications, formerly Maps Grounding Lite.
- **Not included**: User-generated photos and reviews, plus Route Optimization, Solar and Nav Connect, which need a standard key.

## Step 3: how the quota works and why nothing is charged

- **Per API, not pooled**: Each supported API gets its own 100 requests a day rather than one shared allowance.
- **Paused, not billed**: When a day's limit is reached, usage stops until the following day instead of rolling into paid usage.
- **Limits can change**: Google says the usage limits may be enforced, adjusted or zeroed at any time without notice.
- **No SLA**: The Demo Project comes with no uptime guarantee, no support and no promise it will keep running.

## Step 4: let AI Studio inject the key

- **Automatic provisioning**: Describe a geospatial app in AI Studio Build and a Set up Google Maps Platform card appears; click Enable Google Maps.
- **Where it lands**: The key is stored in the project's secrets as GOOGLE_MAPS_PLATFORM_KEY, which your generated code reads as an environment variable.
- **Enable it by hand too**: Settings, then Integrations, then Google Maps Platform, or paste an existing key under Settings and Secrets.
- **Same quota**: A key issued through AI Studio is still a Demo Key with 100 calls a day per API.

{{< ad >}}

## Step 5: what to change before production

- **Move to a billed key**: Add a Cloud billing account to the project or create a standard key with billing enabled; the old demo key keeps working while you switch.
- **Restrict the key**: A production key should carry API restrictions and application restrictions such as HTTP referrers, an IP range or an app signature.
- **Never ship a key in client code without a referrer lock**: Keys used in browsers are visible, so the referrer and API restrictions are the actual protection.
- **Budget from the pricing page**: Once billed, usage follows Google Maps Platform pricing, so check the current pricing page for free thresholds before you rely on them.

## FAQ

- **Do I need a credit card?**: No. Neither claiming the Demo Key nor calling the supported APIs needs a billing account; billing only comes in when you upgrade to production.
- **Is 100 a day the total or per API?**: Per API. Maps JavaScript, Geocoding and Weather each get their own 100 a day, counted separately.
- **Can I be charged for going over?**: No. Reaching the limit pauses usage until the next day, which Google describes as no risk of charges.
- **Why am I not eligible?**: The usual three reasons are a Workspace account, a prohibited territory judged by IP and account location, or an existing Demo Project on the account.
- **Can I run a production site on it?**: No. The terms prohibit production use, so swap in a billed key with restrictions first.

## Caveats and open questions

- **Not a promise of "free forever"**: Google does not say the Demo Key is permanent, and the terms allow it to adjust or zero the limits and suspend the project at any time; treat it as available now, not guaranteed.
- **Two official pages disagree on coverage**: The Demo Key page lists a limited set of APIs, while the AI Studio docs table says new users get all APIs except Route Optimization, Solar and Nav Connect. Trust the Demo Key page and what your own testing shows.
- **Prohibited territories**: Google keeps a separate Maps Platform prohibited-territories list; check it before you start.
- **When the day resets**: The Demo Key page only says usage pauses until the following day and the AI Studio docs say every 24 hours; the time zone used is not stated.

## Related on this site

- [2026 free AI API credits: nine providers without a card](/articles/free-ai-api-credits/)
- [AWS, Azure, Google Cloud and Oracle free tiers compared (2026)](/articles/cloud-free-tier-comparison/)

## Sources

- [Get a Maps Demo Key and use it with Google Maps Platform](https://developers.google.com/maps/demo-key): eligibility, supported APIs, the 100-a-day quota and the claim steps.
- [Maps Demo Project Terms of Service](https://cloud.google.com/terms/maps-platform/demo-project-terms): one project per account, adjustable limits, no production use and no SLA.
- [Google Maps Platform in AI Studio](https://developers.google.com/maps/ai/ai-studio): automatic provisioning, GOOGLE_MAPS_PLATFORM_KEY and the 100-a-day quota.
- [Maps Platform prohibited territories](https://cloud.google.com/maps-platform/terms/maps-prohibited-territories): the markets where Google Maps Platform cannot be used.

