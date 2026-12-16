---
title: "Privacy policy"
description: "A static site with no accounts and no server-side storage. Analytics is Google Analytics 4 and ads are Google AdSense: off by default in the EEA, UK, Switzerland, Canada, Turkey and Russia, on by default elsewhere, and switchable at any time."
url: "/privacy/"
ShowToc: true
ShowReadingTime: false
lastmod: 2026-12-16
---
Last updated 2026-12-16.

## Short version

BrickSub is a static site: no accounts, no sign-in, no backend database, no comment box. Reading an article needs no personal details and nothing you type into a page is sent to us.

Two Google scripts run on the site — Google Analytics 4 and Google AdSense — plus Cloudflare's cookieless traffic counter. Advertising and analytics cookies are **off by default in the EEA, the UK, Switzerland, Canada, Turkey and Russia**, and on by default elsewhere; either way you can switch them off in **Cookie settings** in the footer, and the choice is remembered in your browser only.

The one thing you can type into this site is an eSIM activation code, in the QR generator article. It is converted to a QR image by JavaScript in your browser: there is no upload, no endpoint, and no request that carries the code anywhere.

## No sign-in data

There are no accounts and no membership. Every page is plain HTML built before publishing, so reading the site needs no sign-up and no personal details.

## What the site loads

- **Google Analytics 4** (measurement ID `G-6VNXQT4Z4Y`): pages read, rough region, device and browser type, the page you arrived from, and clicks on links that leave the site. Loaded by the site's own consent script, only when analytics consent is available.
- **Google AdSense** (publisher ID `ca-pub-6092071115962598`): serves the advertisements marked "Advertisements". The loader is requested asynchronously from every page head, and before it runs the page sets Google's Consent Mode v2 defaults for the visitor's region: nothing granted in the EEA, the UK, Switzerland, Canada, Turkey and Russia; granted elsewhere, including the United States, Japan, Hong Kong, Taiwan, Korea and Australia. Where ads are denied, no advertising cookies are set and no personalised ads are served until you allow them in the consent panel or in Google's own consent message.
- **Google's consent message** (`fundingchoicesmessages.google.com`): the AdSense privacy message that asks visitors in the EEA, the UK and Switzerland about advertising cookies.
- **Cloudflare Web Analytics** (`static.cloudflareinsights.com`): a cookieless page counter used to see whether the site loads at all. It sets no cookie and builds no profile of you across sites.
- **Nothing else.** No fonts, scripts or images are loaded from third parties beyond the four services above.

## What is stored in your browser

Four local values, none of them sent to us:

- `dh_consent_v1` (localStorage): your own choices for analytics and advertising, plus the time you made them. Created only when you use Cookie settings or accept the consent message.
- `noga` (localStorage): a debugging marker that switches analytics and ads off on this site for the rest of the day; it expires by itself at midnight and is only created when a page is opened with `?noga=1`.
- `addebug` (localStorage): a 24-hour advertising debug view, created only when a page is opened with `?addebug=1`.
- A theme preference (localStorage): light or dark, chosen with the toggle in the header.

Clearing your browser data deletes all of them. None of them identifies you to us, because we cannot read them.

## Advertising, and who else sees data

Advertisements are served by Google. Google and its partners may use cookies or device identifiers to choose and measure ads, to limit how often you see one, and to detect invalid traffic. What they may do depends on your region and your consent choice:

- In the EEA, the UK, Switzerland, Canada, Turkey and Russia, advertising and analytics cookies are denied until you allow them.
- Elsewhere they are granted by default; switch them off in Cookie settings and the site tells Google to stop using cookies for ads and analytics, and clears the analytics cookies it set.

You can also control advertising cookies at Google's [Ad Settings](https://adssettings.google.com/) and read Google's own explanation in the [Google Privacy Policy](https://policies.google.com/privacy) and [How Google uses information from sites that use our services](https://policies.google.com/technologies/partner-sites).

## Clicking through to other sites

Articles link to the provider's own pages. Once you follow a link, that site's privacy policy applies, not this one. Clicks on links that leave BrickSub are counted in aggregate analytics (which page, which domain) — never which account or which code you used.

## Children

The site is written for adults and is not directed at children under 13. No account or personal detail is collected from anyone.

## Your choices

- **Withdraw or change consent** at any time: **Cookie settings** in the footer, on every page.
- **Block everything**: an ad or script blocker stops both Google scripts; the articles still work.
- **Regional rights**: if you are in the EEA, the UK or Switzerland you have the rights the GDPR and UK GDPR give you (access, erasure, objection, complaint to your supervisory authority). Because the site keeps no personal data of its own and has no accounts, a request is normally answered by pointing you to Google's controls above, which is where the data actually sits.

## Changes

When what the site loads or stores changes, this page is updated and the date at the top moves. Substantial changes are noted in the article that describes them.

## Contact

Questions about this policy, or about anything the site does with data: **vvotzs@gmail.com**.
