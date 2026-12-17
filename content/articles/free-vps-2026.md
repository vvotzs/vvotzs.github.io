---
title: 'Free VPS in 2026: Only Oracle and Google Cloud'
description: In December 2026 only Oracle Always Free and Google Cloud's e2-micro give a free VPS with no end date. AWS and Azure credits expire; unknown hosts bill later.
date: 2026-12-06
lastmod: 2026-12-06
verified: '2026-12-06'
category: cloud
tags:
- Cloud
cover:
  image: '/images/covers/data-center-aisle.jpg'
  alt: 'A data centre aisle lined with black server racks'
  hidden: false
answer: 'Only two free VPS options have no end date in December 2026: Oracle Always Free and Google Cloud''s e2-micro, while AWS and Azure give credits that expire. Oracle''s A1 allowance is now 1,500 OCPU hours and 9,000 GB hours a month — 2 OCPUs and 12 GB for a free tenancy — and an instance left idle for 7 days can be reclaimed. New AWS accounts opened from 15 July 2025 get $100 plus up to $100 for tasks within 6 months, and a public IPv4 adds about $3.60 a month at both AWS and Google. Checked 6 December 2026.'
read_note: ''
related: []
aliases:
- /en/guides/free-vps-2026/
- /guides/free-vps-2026/
---

The short version: as of December 2026, only Oracle Cloud Always Free and Google Cloud's e2-micro give you a VPS that keeps running with no end date. AWS and Azure hand out credit that lasts a few months and then stops the machine. Every figure below was re-checked against the official pages on 6 December 2026, and the parts of older guides that no longer match are called out.

## The short answer: only two never expire

- **Only two are permanent**: Oracle Always Free and Google Cloud's e2-micro. AWS and Azure give credits that expire. See Step 1.
- **Oracle's A1 is no longer 4 cores and 24 GB**: the official page now says 1,500 OCPU hours and 9,000 GB hours a month, which is 2 OCPUs and 12 GB for a free tenancy. Leave it idle for 7 days and it may be reclaimed. See Step 2.
- **New AWS accounts no longer get 12 months**: since 15 July 2025 it is $100 plus up to $100 for tasks, 6 months at most. Accounts opened before that date keep the old rules. See Step 4.
- **The bill hides in the extras**: a public IPv4 costs $0.005 an hour (about $3.60 a month) at both AWS and Google, and Google's free allowance covers one hour a month. See Steps 3 and 4.

{{< ad >}}

## Step 1: what each cloud's "free" actually is

"Free" at these clouds means two different things: an allowance with no end date, small but always on, or credit handed out at sign-up that runs out. Comparing them as if they were the same is how people end up disappointed.

- **Oracle Cloud Always Free**: two 1 GB AMD micro machines plus Arm capacity equal to 2 cores and 12 GB, 200 GB of block storage, 20 GB of object storage and 10 TB of outbound traffic a month, with no end date.
- **Google Cloud Free Tier**: one e2-micro (2 shared vCPUs, 1 GB of memory) with a 30 GB standard disk, in three US regions only, with no end date.
- **AWS**: $100 for a new account plus $100 more for five starter tasks, 6 months at most. When it ends, the account closes itself.
- **Azure**: $200 to spend in 30 days. Move to pay-as-you-go and you keep 750 hours of a B1s machine a month for 12 months.

## Step 2: Oracle, what it gives and what it costs

If you want one machine to keep running something, Oracle is still the first choice, but the free allowance only applies in the region you pick at sign-up.

- **Allowance**: two E2.1.Micro machines with 1 GB of memory each. Arm A1 gets 1,500 OCPU hours and 9,000 GB hours a month, which is 2 OCPUs and 12 GB for a free tenancy, plus 200 GB of block storage, 20 GB of object storage and 10 TB of outbound traffic a month.
- **Region**: free resources only count in the home region. Anything in another region is billed at normal rates, so a wrong choice at sign-up means a new account or a bill.
- **Capacity**: A1 is often out of stock, and an "out of host capacity" error just means no room. Oracle's advice is to try another availability domain or wait. The instance-grabbing scripts floating around are not in the official docs, so do not bet the account on them.
- **Staying alive**: Oracle calls an instance idle when CPU at the 95th percentile, network and memory are all below 20% over 7 days, and may reclaim it. A machine doing real work rarely qualifies; one that was set up and forgotten often does. The "keep-alive scripts" people share are folklore: the official test is utilisation.
- **Card check**: credit cards and debit cards that work like credit cards only. Cards with a PIN, virtual cards, single-use cards and prepaid cards are refused. Oracle also runs small authorisation holds now and then, usually released in 3 to 5 days.
- **Going over**: if the A1 total is above 2 OCPUs and 12 GB when the trial ends, every A1 instance is disabled and deleted after 30 days unless the account is upgraded to paid.
- **One account**: one free account per person. The sign-up FAQ says an account idle for 30 days may be treated as abandoned; the help docs say it stays active if used within 60 days. Plan for 30.

## Step 3: Google Cloud's 1 GB machine

Google's free machine is small, but the rules are simple. It suits a small service, a bot or a relay.

- **Machine**: one e2-micro, 2 shared vCPUs totalling 0.25 of a core and 1 GB of memory. The limit is by hours per month across all e2-micro instances, not by instance count.
- **Region**: us-west1 (Oregon), us-central1 (Iowa) and us-east1 (South Carolina) only. Visitors in Asia reach it over a Pacific route.
- **Outbound**: 1 GB a month from North America to anywhere except China and Australia. Beyond that it is billed at standard rates. Hong Kong and Japan are not excluded, so the older claim of "not China, Hong Kong or Japan" is wrong.
- **IP charge**: a public IPv4 in use costs $0.005 an hour, about $3.60 a month, and the free allowance is one hour a month. The machine is free, the address is not, and this is the easiest line to miss.
- **Card check**: a billing account is required with a credit card or another payment method, and sign-up places a $0 to $1 hold. Some countries also require bank account verification.
- **Going over**: when the $300 trial for 90 days ends without an upgrade, resources are stopped and deleted after a 30-day grace period. Google also reserves the right to change the free tier with 30 days' notice.

## Step 4: AWS and Azure, credits that expire

Both are time-limited now. When the credit runs out or the period ends, the machine stops, and keeping the data means moving to paid.

- **AWS credit**: $100 at sign-up, plus $20 for each of the five starter tasks: EC2, RDS, Lambda, Bedrock and Budgets. $200 at most.
- **AWS deadline**: the Free plan lasts 6 months or until the credit runs out, whichever comes first. The account is then suspended, the data kept for 90 days, then erased.
- **AWS older accounts**: accounts opened before 15 July 2025 keep the legacy rules, with 12-month trials and the 30+ always-free services.
- **AWS card check**: most new accounts need no payment method; some are asked for one to verify identity.
- **AWS IP charge**: a public IPv4 is $0.005 an hour, idle Elastic IPs included, about $3.60 a month for one address.
- **AWS guardrails**: on the Paid plan you can set a monthly spend limit from $20, with alerts at 50, 75 and 90 percent and a pause at the limit.
- **Azure credit**: $200 to use within 30 days, and the card is not charged while the account is a free account.
- **Azure 12 months**: after moving to pay-as-you-go, 750 hours a month each of B1s, B2pts v2 (Arm) and B2ats v2 (AMD), plus 65+ services that are always free.
- **Azure deadline**: move to pay-as-you-go within 30 days or when the credit runs out, or the account and its services are disabled.
- **Azure card check**: a phone number, a non-prepaid credit or debit card, and a Microsoft or GitHub account. A $1 hold is placed. Hong Kong and Brazil accept credit cards only.
- **Azure overage**: once on pay-as-you-go, anything above the monthly free amounts is billed, including 12-month services that keep running after the year.

{{< ad >}}

## "Free VPS" from unknown hosts: the bill arrives later

Search for a free VPS and most results are this kind: no card, no verification, set up in a minute. The cost comes later.

- **The IP may be burnt**: shared and recycled addresses often sit on spam lists, so mail, sign-ups and verification codes get blocked.
- **The host can read your files**: root belongs to someone else, and keys, databases and logs are within reach.
- **It can vanish**: no contract, no export, and the shutdown arrives by one email, if at all.
- **Keep nothing you cannot lose**: fine as a sandbox, but keep your own copy of anything important.

## When free is not enough

The simplest fix is a small VPS at $3 to $5 a month: its own IPv4, no reclaiming because it sat idle, and the data stays in your hands. On a tighter budget, the cloud section of this site always has $10 to $20 a year machines; before buying, check the renewal price and where the server sits.

## FAQ

- **Is there a free VPS without a credit card?**: Not at the big clouds: Oracle, Google and Azure all verify a card. Only AWS skips the payment method for most new accounts, may still ask for one, and gives 6 months. Anything advertised as no card and no verification is an unknown host.
- **Which is best value in 2026?**: On paper, Oracle: 2 OCPUs and 12 GB, 200 GB of storage, 10 TB of outbound. The price is a fixed region, A1 stockouts and a possible reclaim after 7 idle days. For one small 1 GB service, Google is simpler, but budget about $3.60 a month for the public IPv4.
- **Do Minecraft servers and bots fit?**: A Telegram or Discord bot fits on Google's 1 GB. A Minecraft server wants 4 GB or more, so only Oracle's A1 is enough, if you can get the capacity and keep it busy.
- **How does idle reclaim and keep-alive work?**: Oracle only calls it idle when CPU at the 95th percentile, network and memory are all under 20% over 7 days. There is no official keep-alive script; serving real traffic is enough. Google has no such rule, but a stopped machine that keeps a static IP is still billed at $0.005 an hour.
- **What happens when the free traffic runs out?**: Google bills usage above the free limits at standard rates. AWS draws on the credits, then requires an upgrade to the Paid plan. Oracle's free account cannot provision beyond its allowance, and billing starts after an upgrade. The lines that appear out of nowhere are Google's IP charge and small outbound amounts.

## Related entries

- [Oracle Cloud always free: 2 Arm cores and 200 GB](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm): two 1 GB AMD machines plus Arm capacity equal to 2 cores and 12 GB, 200 GB of storage and 10 TB of traffic.
- [Google Cloud always free: one e2-micro and a 30 GB disk](https://docs.cloud.google.com/free/docs/free-cloud-features): the free machine and its three US regions.
- [AWS Free Tier: up to $200 for new accounts](https://aws.amazon.com/start-here/): credits, the 6-month limit and what happens afterwards.
- [Azure free account: $200 for 30 days and 12 months of free VMs](https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account): the credit, the B1s hours and the switch to pay-as-you-go.

## Sources

- [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/): the $300 trial, accepted cards and one account per person.
- [Always Free Resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm): every free allowance, the idle test and the capacity error.
- [Oracle Cloud Infrastructure Free Tier](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm): what happens to an oversized A1 footprint after the trial.
- [What happens when the promotion expires](https://docs.oracle.com/en-us/iaas/Content/GSG/Tasks/signingup_topic-What_Happens_When_the_Promotion_Expires.htm): how long a free account stays active.
- [Google Cloud Free Tier](https://cloud.google.com/free/docs/free-cloud-features): the e2-micro regions, the 30 GB disk and the 1 GB of outbound traffic.
- [Compute Engine machine types](https://docs.cloud.google.com/compute/docs/general-purpose-machines): what an e2-micro actually is.
- [VPC network pricing](https://cloud.google.com/vpc/network-pricing): external IPv4 at $0.005 an hour and the one free hour a month.
- [AWS Free Tier](https://aws.amazon.com/free/): $100 plus $100 for tasks, and the 6-month Free plan.
- [AWS Free Tier FAQs](https://aws.amazon.com/free/free-tier-faqs/): suspension, the 90-day data window and spend limits.
- [AWS Free Tier update announcement](https://aws.amazon.com/blogs/aws/aws-free-tier-update-new-customers-can-get-started-and-explore-aws-with-up-to-200-in-credits/): the 15 July 2025 cut-off and the legacy exception.
- [Amazon VPC pricing](https://aws.amazon.com/vpc/pricing/): public IPv4 at $0.005 an hour, idle addresses included.
- [Create your Azure free account](https://azure.microsoft.com/en-us/free/): the $200 credit, the $1 hold and accepted cards.
- [Explore free Azure services](https://azure.microsoft.com/en-us/pricing/free-services/): the 12-month and always-free service lists.

