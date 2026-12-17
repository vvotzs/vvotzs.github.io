---
title: 'alwaysdata Free Plan for Life: 1 GB and 256 MB'
description: alwaysdata's Free plan is a €0 shared host with 1 GB SSD, 256 MB RAM and mail on your own domain, but no root, no commercial use and no always-on services.
date: 2026-12-05
lastmod: 2026-12-05
verified: '2026-12-05'
category: cloud
tags:
- Cloud
cover:
  image: '/images/covers/office-server-racks.jpg'
  alt: 'A keyboard and monitor in front of server racks'
  hidden: false
answer: alwaysdata's Free plan is €0 a month for 1 GB of SSD, 256 MB of RAM, a quarter CPU and mail on your own domain, with no root access and no commercial use. It is one free account per person, no always-on background services, and a profile left unused is suspended and then deleted 30 days later. Quotas as published on alwaysdata's own pricing page, checked 5 December 2026.
read_note: alwaysdata's pricing page, help center and legal notice, read 5 Dec 2026; anything not stated is marked unverified.
related:
- google-workspace-turkey-domain
aliases:
- /en/guides/alwaysdata-free-plan/
- /guides/alwaysdata-free-plan/
---

alwaysdata is a French managed-hosting provider whose pricing page lists a Free plan at 0 € a month, described as ad-free, for personal needs and available for life. It is shared hosting, not a VPS: you get a managed Linux account for sites, databases and domain email, with SSH but no root.

## The short answer: small, steady, rule-bound

- **What you get**: 0 € a month: 1 GB SSD, 256 MB RAM, a quarter CPU and daily backups kept 3 days; sites live on an alwaysdata.net address, email can use your own domain. See Step 1.
- **Who it suits**: Anyone who wants a long-term, no-cost home for a personal site, a learning project or light scripts, and is fine with a European datacenter and small quotas. See Step 3.
- **The big catch**: No profit, no 24/7 background services, one free account per person; stop logging in and the profile is suspended, then deleted 30 days later. See Step 2.

{{< ad >}}

## Step 1: what the Free plan includes

- **1 GB SSD**: Files, email and databases share the 1 GB; backups don't count toward it.
- **256 MB RAM, a quarter CPU**: The pricing page says the CPU share is also for life. Resources are isolated per account, and the platform lends idle accounts' resources to busy ones for a while.
- **Sites and email**: On the Free plan, sites can only use the account's alwaysdata.net address; a custom domain for a site needs a paid plan. Email can use your own domain.
- **Languages**: The docs list PHP, Python, Node.js, Ruby, Go, Java, .NET, Deno, Elixir, Lua and Rust; other interpreters can run as a user program.
- **SSH, but no root**: Every plan includes SSH/SFTP plus a browser-based SSH; all plans are managed, so there's no root.
- **Backups**: Files, databases and email are backed up nightly (Paris time); the Free plan keeps a rolling 3 days, stored in a separate datacenter a few kilometres away, run by another provider.
- **Datacenter**: Servers are in the Paris region of France, mainly in third-party professional datacenters; alwaysdata runs its own network, with native IPv6.

## Step 2: what keeps it free for life

From the help center's suspension page and the legal notice; breaking them can get the account suspended or deleted.

- **Personal, not for profit**: No company website or company email, no ads that could earn money, and no selling goods or services on the site or by email.
- **One free account per person**: Several free accounts aren't allowed, including across different alwaysdata profiles; one account can hold as many sites as you like.
- **No 24/7 services**: No generic programs running 24/7 without user interaction, no resource-heavy apps and no heavy scraping. A site's process starts on the first request and, by default, stops after 30 idle minutes.
- **Log in regularly**: Profiles under a year old must log in every 120 days, 1 to 4 years every 6 months, and 4 years or more once a year; miss it and the profile is suspended until you log in again.
- **Deleted 30 days after suspension**: A suspended profile is deleted automatically after 30 days; the legal notice also says a free account can be suspended or deleted without notice if its legitimacy is disputed.

## Step 3: is it the right fit for you

- **Good for**: A personal static site, blog or portfolio; PHP, Python or Node.js learning projects; practice apps with a small database; light scripts on scheduled tasks (minimum interval 1 minute); and personal email on your own domain.
- **Not for**: Resource-heavy apps, and anything that needs root.
- **Access from mainland China**: The servers are in France; latency and reachability vary by network and are unverified.

{{< ad >}}

## Step 4: from sign-up to a live site

1. Open alwaysdata's pricing page, click Subscribe under Free, and enter an email and password or continue with Google or Apple.
2. The sign-up page includes a credit-card check; it says you won't be charged and that a card must be validated to continue, to limit abuse. Payments run through PayZen.
3. In the admin panel at admin.alwaysdata.com, add a site under Web → Sites on the account's alwaysdata.net address; pick language versions under Environment or in the site settings.
4. Set up a user under Remote access → SSH/SFTP, then connect with ssh \[account\]@ssh-\[account\].alwaysdata.net to upload code, or use SFTP.
5. Add a database or domain email from the matching menu if you need one; they share the 1 GB with your files.
6. Keep your own copy of anything important: platform backups sit in /home/\[account\]/admin/backup for just 3 days and can be restored under Advanced → Restore a backup.
7. Put your next login deadline in a calendar (every 120 days in the first year) so the profile isn't suspended.

## FAQ

- **What can the free alwaysdata plan host?**: 1 GB of SSD, 256 MB of RAM and a quarter CPU, with the site on an alwaysdata.net address or your own domain plus mail. It is a managed Linux account with SSH but no root.
- **What does free cost me?**: No commercial use, no always-on services and one free account per person. An account that goes unused is suspended after a while and deleted 30 days later, and backups are kept only three days.
- **Can I use it as a VPS?**: No. It is shared hosting, not a VPS: no root, no long-running processes, and the European datacentre latency is what it is. For something that runs all the time, see the free VPS comparison instead.

## Caveats and open questions

> [!WARNING]
> **Free doesn't mean unrestricted**: Signing up means agreeing to French law on digital content; spam, phishing, counterfeit sites or attacks launched from the servers lead to immediate suspension or termination.

- **Going over quota**: The docs describe over-limit behaviour only for Private Cloud; what happens when the Free plan fills its 1 GB or runs out of memory is unverified.
- **Card check**: Whether every sign-up must pass the card check, and which cards pass, is unverified.
- **Webhook-style bots**: Whether a bot that only runs on incoming requests can be hosted long-term as a site isn't addressed in the docs; unverified.
- **Upgrading and downgrading**: Plus starts at 5 € a month paid yearly or 6 € monthly, excluding tax, with 30 days free on the pricing page; moving back to the Free plan triggers no refund.

## Related on this site

- [alwaysdata free hosting for life: 1 GB SSD / 256 MB RAM (personal use)](https://www.alwaysdata.com/en/offers/): Specs, limits and risks.
- [Free VPS in 2026: only Oracle and Google Cloud](/articles/free-vps-2026/)

## Sources

- [Prices as light as air](https://www.alwaysdata.com/en/offers/): Free at 0 € a month for life: 1 GB, 256 MB, a quarter CPU, 3 days of backups.
- [Prices: Public Cloud - Plus plans](https://help.alwaysdata.com/en/docs/admin-billing/billing/public-cloud-prices/): Specs and prices by plan; Free can't be used for profit, sites only on alwaysdata.net, no services.
- [Suspended profile](https://help.alwaysdata.com/en/docs/admin-billing/profile/suspension/): Login deadlines for free accounts and what non-paying customers may not do.
- [Miscellaneous questions](https://help.alwaysdata.com/en/docs/admin-billing/misc/): A suspended profile is deleted after 30 days.
- [Backups](https://help.alwaysdata.com/en/docs/web-hosting/backups/): Daily backups, retention by plan, off-site storage and restores.
- [alwaysdata architecture](https://help.alwaysdata.com/en/docs/technical-specifications/architecture/): Paris-region datacenters, its own network and per-account isolation.
- [SSH](https://help.alwaysdata.com/en/docs/web-hosting/remote-access/ssh/): SSH on every environment; managed plans have no root.
- [Languages](https://help.alwaysdata.com/en/docs/web-hosting/languages/): Supported languages and how versions are chosen.
- [Limits](https://help.alwaysdata.com/en/docs/technical-specifications/limits/): General limits such as idle site stops and a 1-minute minimum for scheduled tasks.
- [Legal notice](https://www.alwaysdata.com/en/terms-and-legal/): Free shared environment: an account can be suspended or deleted without notice if its legitimacy is disputed.

