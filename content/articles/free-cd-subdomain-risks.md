---
title: Are Free *.cd Subdomains Safe? International Channel Disruption, Manual Handling & Risks
description: Free .cd names are third-level domains under someone else's paid .cd. With no WHOIS, no DNSSEC and registrars suspending .cd, here is what it really costs you.
date: 2026-12-09T20:42:00+08:00
lastmod: 2026-12-09
verified: '2026-12-09'
category: cloud
tags:
- Cloud
cover:
  image: '/images/covers/network-switch-cables.jpg'
  alt: 'Patch cables plugged into a network switch'
  hidden: false
answer: Free .cd names are third-level domains under someone else's paid .cd — .cd itself is the DR Congo's ccTLD at €50–129 a year — with no WHOIS server, no RDAP and no DNSSEC behind them. When the parent .cd fails to renew, every free subdomain under it fails at once and you hold no contract with the registry. If it has to be free, use a suffix with a real operator such as wwxx.uk or a PSL-listed freedns.my zone; checked 9 December 2026.
read_note: IANA's .cd root record (last updated 4 August 2026), the nic.cd registry notice, the .cd pages at Domeny.tv, InterNetX, EuroDNS, Site.eu and Instra, OquMail's 26 November 2026 guide and the Public Suffix List (8 December 2026 version), all read on 9 December 2026; the state of the domestic dealer channel and how long each free-subdomain operator will last are not published and are marked unverified.
related:
- free-vps-2026
- cloud-free-tier-comparison
aliases:
- /en/guides/free-cd-subdomain-risks/
- /guides/free-cd-subdomain-risks/
---

People search for a free .cd domain because the two letters look like compact disc, or because they assume it works the way .cf and .tk once did. It has no official free tier, and the registry behind it still has no public WHOIS, no RDAP and no automatic registration path. This guide goes in the order that matters: which kind of .cd you can actually get, where the registry is stuck, how a stalled parent takes your name down with it, when it is still usable, and what to use instead.

## The short answer: treat *.cd as a throwaway

- **No official free .cd**: .cd is the paid ccTLD of the DR Congo, €50–129 a year at the registrars still selling it; anything free is a third-level name under someone else's paid domain. See Step 1.
- **The registry only works by hand**: IANA's record carries no WHOIS server and no RDAP, and no DNSSEC; Domeny.tv has stopped .cd and InterNetX renews existing names only. See Step 2.
- **One stalled renewal kills the whole tree**: When the parent .cd cannot renew, every free subdomain under it fails at once, and you hold no contract with the registry. See Step 3.
- **If it must be free, pick a suffix with a real operator**: A name under wwxx.uk or one of freedns.my's PSL-listed zones can go into your own Cloudflare. See Step 5.

{{< ad >}}

## Step 1: work out which kind of .cd you have

There are exactly two kinds in circulation, and only one of them is a domain you control.

- **A paid .cd (second level)**: yourname.cd, sold through registrars. Site.eu lists €50.19 for the first year and €65.29 a year after; Instra lists $76 to register and $78.49 to renew; EuroDNS lists €129 a year.
- **A free name under someone else's .cd (third level)**: DNSHE hands out names under cc.cd, bot.cd and l.cd, and freedns.my resells the same parents; ee.cd and zz.cd exist elsewhere. You get name.cc.cd, and the second-level domain stays with them.
- **No official free route exists**: Nothing in IANA's record or the registry's notice offers a free tier, and no public record of one turned up; the Freenom years gave away .cf, .ga, .gq, .ml and .tk, never .cd.
- **The price gap tells the story**: A real .cd costs dozens of euros a year, so a free platform is paying that renewal itself: the day it stops, your name goes with it.

## Step 2: where the registry is stuck

Three things make .cd unusually hard to keep alive: the public record, the 2017 takeover, and what registrars do about it now.

### The record is missing what you need to check a domain

- **No WHOIS server and no RDAP base URL**: Both fields read "-" in IANA's .cd record, so there is no standard way to look up a registration.
- **Insecure delegation**: The zone is delegated without DNSSEC, so a hijacked or misrouted answer cannot be proven wrong by the resolver.
- **The manager is still listed as OCPT**: The record was last updated on 4 August 2026 and names the Office Congolais des Postes et Télécommunications, with nic.cd as the website.
- **Old and new names sit side by side**: The technical contact is listed with OCPT, the administrative contact with SCPT, its successor; do not read that as two registries arguing.

### The 2017 takeover left only SCPT able to accept registrations

- The notice on nic.cd says SCPT (formerly OCPT) "is now the only operator authorized to accept registrations and updates for .CD domain names".
- The same notice cancels the contract of CONIC, Webnet Africa and Mikuba over irregularities, and says the registry servers have moved under SCPT's control.
- Registrars are asked to email support to regain accredited access, which is why .cd is still a manual, email-driven process rather than an API.

### What registrars do now

- **Domeny.tv**: Its .cd page still says it is "not possible to process any .cd registrations, renewals or other transactions", with no date for resuming.
- **InterNetX**: Renews existing names only, at €68.08 a year, and states that new registrations and transfers are not available.
- **EuroDNS**: still lists .cd at €129 a year for registration and renewal, with an update and trade fee of €17 and a registration delay of 1–3 days.
- **Site.eu**: €50.19 first year, €65.29 a year after, and restoring an expired .cd costs €274.59.
- **Instra**: $76 to register on a two-day turnaround, with extra information required.
- **Wholesale pulled out in 2017**: OquMail's guide records OpenSRS suspending .cd registrations, transfers and updates that October because it could not guarantee renewals.

## Step 3: how a broken international channel takes you down

A free subdomain is only as alive as the domain above it, and that domain sits on the side of .cd that runs on email and manual tickets.

1. **Renewal can stall out of your hands**: the parent owner renews through a registry that takes requests by hand; if that fails, every name under the domain stops resolving at once.
2. **You cannot check or diagnose it**: with no WHOIS or RDAP you cannot see the domain's status, so you cannot tell whether the registry, the registrar or the DNS host is at fault.
3. **A PSL listing is not safety**: Writing the operator into the Public Suffix List, as DNSHE did for cc.cd, bot.cd and l.cd, buys cookie isolation and certificate quotas, not a renewal.
4. **Reputation comes from the neighbourhood**: Mail filters and sign-up forms judge the parent domain, and a free suffix that shares it inherits whatever spam arrives next door.

> [!WARNING]
> **The cause is management, not the front line**: Fighting continues in eastern DR Congo, but the registry sits in Kinshasa, in the west. .cd's international channel breaks because of the 2017 takeover, contract disputes and a manual process; OpenSRS gave political unrest as its own reason for leaving in 2017.

## Step 4: when it is still usable

- **Fine for**: One-off tests, a tunnel back to a lab machine, a demo you will throw away this week, anything whose loss costs you nothing.
- **Not for**: A real site, an API endpoint, email on your own domain, or anything meant to build search ranking and trust over months.

{{< ad >}}

## Step 5: free, but on steadier ground

If the point is a free name for a project you care about, use a suffix run by an operator that maintains it and is on the Public Suffix List, so Cloudflare accepts it as a domain and NS delegation works.

- **[wwxx.uk free subdomains](https://dns.wwxx.uk/)**: .wwxx.uk or .kk5.uk, email signup with no card, three per account, NS delegation and DNSSEC, already on the PSL.
- **[FreeDNS permanent free domains](https://freedns.my/)**: 16 zones with free renewal; us.ci and de5.net are on the PSL, and the cc.cd, l.cd and bot.cd zones it resells carry exactly the .cd risk above.
- **[DigitalPlat FreeDomain](https://domain.digitalplat.org/)**: .dpdns.org and .qzz.io at no registration fee, Cloudflare-ready.
- **[is-a.dev](https://is-a.dev/)**: a .is-a.dev name through a GitHub pull request, reviewed by maintainers and usable behind Cloudflare.

## FAQ

- **Is there any official free .cd subdomain?**: No. .cd is a paid ccTLD and neither IANA nor the registry publishes a free tier; what you find free is a third-level name under a domain someone else pays for.
- **Why can't some registrars register or renew .cd?**: IANA's record has no WHOIS or RDAP, and the registry's notice says only SCPT may accept registrations and updates, by email. Domeny.tv has suspended .cd and InterNetX renews existing names only.
- **Can I use a free *.cd for a site or email?**: Not if it needs to last. When the parent .cd fails to renew, every subdomain under it fails together, and a PSL listing does not give you a transfer or an appeal.
- **What should I use instead?**: A free suffix run by an active operator, so it works with Cloudflare and can move with you; the entries in Step 5 are the ones our own checks cover.

## Caveats and open questions

- **No official free tier on record**: We found no public record of a free .cd registration programme, which is not the same as proving none ever existed.
- **The registry is not offline**: SCPT still runs the registry and deals with registrars by email; what breaks is the international, automated channel, not the whole zone.
- **Prices move and exclude VAT**: The four figures are what the pages showed on 9 December 2026, before tax; the renewal price differs from the first year at Instra and Site.eu.
- **Free platforms last as long as their owner**: The cc.cd, l.cd and bot.cd zones depend on DNSHE's own renewals, and no operator promises a term.

## Sources

- [IANA .cd root zone record](https://www.iana.org/domains/root/db/cd): manager OCPT, blank RDAP and WHOIS fields, insecure delegation, last updated 4 August 2026.
- [nic.cd registry notice](https://mail.nic.cd/conic.cd/): SCPT as the only operator authorised to accept .cd registrations, and the cancelled CONIC, Webnet Africa and Mikuba contract.
- [Domeny.tv .cd](https://www.domeny.tv/en/domains/cd): the suspension wording and the absence of any registry timeline.
- [InterNetX .cd knowledge base](https://help.internetx.com/en/tld/cd/): renewals of existing domains only, €68.08 a year, updated 2026-09-10.
- [Site.eu .cd](https://site.eu/buy-cd-domain): €50.19 first year, €65.29 renewal, €274.59 restore, €21.39 change of owner.
- [Instra .cd](https://www.instra.com/en/domain-names/the-democratic-republic-congo/cd-domain-registration/cd): $76 registration, two-day turnaround, extra information required.
- [EuroDNS .cd](https://www.eurodns.com/domain-extensions/cd-domain-registration): €129 registration and renewal, €17 update and trade, 1–3 day registration delay.
- [OquMail: free business email in DR Congo](https://oqumail.com/blog/free-business-email-in-dr-congo): 26 November 2026; the 2017 wholesale suspension and the SCPT notice.
- [Public Suffix List](https://publicsuffix.org/list/public_suffix_list.dat): .cd as a TLD, and the DNSHE private entries for cc.cd, bot.cd and l.cd.
- [Events RDC: une interview sur la gestion du .cd](https://www.eventsrdc.com/la-gestion-du-cd-cest-en-2017-que-sa-gestion-a-quitte-lafrique-du-sud-pour-etre-geree-par-la-scpt-et-depuis-nous-connaissons-des-problemes-mohamad-ibrahim/): a Kinshasa hoster describing the manual, email-only registry after 2017.

## Related on this site

- [wwxx.uk free subdomains: .wwxx.uk or .kk5.uk, Cloudflare-ready](https://dns.wwxx.uk/)
- [FreeDNS permanent free domains: 16 zones with free renewal](https://freedns.my/)
- [DigitalPlat FreeDomain: .dpdns.org and .qzz.io, no registration fee](https://domain.digitalplat.org/)

