---
title: 'AWS Free Tier: How to Earn the Extra $100 Credits — Pick 5 of 7 Tasks Safely (2026)'
description: 'AWS added Amplify and DynamoDB tasks to its Free Tier. Pick 5 of 7 to earn the extra $100 safely: cheapest combos, eligibility traps and cleanup.'
date: 2026-12-09T23:50:00+08:00
lastmod: 2026-12-09
verified: '2026-12-09'
category: cloud
tags:
- Cloud
cover:
  image: '/images/covers/data-center-aisle.jpg'
  alt: 'A data centre aisle lined with black server racks'
  hidden: false
answer: AWS gives $100 in credits at sign-up plus up to $100 more for finishing 5 of its 7 Free Tier activities ($20 each), so $200 in total. The cheap five are AWS Budgets, DynamoDB, Lambda, the Bedrock playground and EC2; leaving Amplify and RDS alone keeps the bill at zero. Activating advanced features, joining AWS Organizations or setting up a Control Tower landing zone voids the rest, and the activities have to be finished within 6 months. Checked 9 December 2026.
read_note: AWS What's New (7 December 2026), the Earning additional credits and Choosing a plan docs, the AWS Free Tier FAQs, the Free Tier page and the Budgets, DynamoDB, Lambda, Amplify and RDS pricing pages, all read on 9 December 2026; AWS states 12 months for activity credits in the FAQ and on the RDS pricing page but 6 months in its general answer, so this guide follows the console's expiry date.
related:
- alwaysdata-free-plan
- cloud-free-tier-comparison
aliases:
- /en/guides/aws-free-tier-extra-100-credits/
- /guides/aws-free-tier-extra-100-credits/
---

AWS added two activities to its Free Tier program on 7 December 2026: AWS Amplify and Amazon DynamoDB. On top of the $100 new customers get at sign-up, you can now complete any five of seven activities for $20 each and pick up the extra $100, up to $200 in all. This guide goes in the order that matters: the rules, which five to pick, what voids your eligibility, how to confirm the credits and their expiry date, and what to clean up afterwards.

## The short answer: pick the five that cost least to run

- **What you can get**: $100 at sign-up plus up to $100 from activities (5 x $20), so $200 in total. See Step 1.
- **The cheapest five**: AWS Budgets, DynamoDB, Lambda and the Bedrock playground first, EC2 as the fifth; leave Amplify and RDS alone if you can. See Step 2.
- **Three actions void the rest**: activating advanced features, joining AWS Organizations and setting up an AWS Control Tower landing zone, and the activities have to be finished within 6 months. See Step 3.
- **Expiry and clean-up**: AWS states 12 months from account creation for activity credits, but a Free plan closes at 6 months anyway, so trust the date your console shows; then clean up per the checklist. See Steps 4 and 5.

{{< ad >}}

## Step 1: the rules are a handful of numbers

There is one place to start: the Explore AWS widget on the AWS Console Home dashboard, with the filter set to "Earn AWS credits", lists all seven activities.

- **$20 each**: each completed activity adds $20 in credits, which go against future bills.
- **Capped at $100**: only five of the seven pay out; after that you can still finish the rest for practice, but no more credits arrive.
- **New customers only**: both the Free account plan and the Paid account plan qualify, but anyone who has had an AWS account before does not.
- **Six months to finish**: activities have to be completed within 6 months of opening the account, and each one also carries its own complete-by date in the Explore AWS widget.
- **The credit is not instant**: AWS says it can take up to 30 minutes to appear on the Credits page, so do not refresh straight away.

### What the two new activities involve

- **Amplify**: launch a React, Next.js, Astro or Nuxt app with a managed database and user sign-in, deploying from Git, a zip file or an AI agent.
- **DynamoDB**: create a table and go through the basic settings of a serverless NoSQL database.

## Step 2: which five of the seven to pick

The only criterion is how much the activity itself costs to run and whether it leaves something running afterwards. The order below is our own reading of the pricing pages, cheapest to dearest; the activity names are the official ones.

- **Suggested · Set up a cost budget (AWS Budgets), $20**: budget monitoring is free, the first two action-enabled budgets are free and each later one costs $0.10 a day.
- **Suggested · Create a DynamoDB table (new), $20**: the monthly free tier covers 25 GB of storage, 25 read and 25 write capacity units and roughly 200 million requests, so an idle table costs almost nothing. The free tier counts provisioned capacity; an on-demand table is billed per request instead.
- **Suggested · Create a Lambda web app, $20**: 1 million requests and 400,000 GB-seconds a month are free.
- **Suggested · Try a foundation model in the Bedrock playground, $20**: you pay per token, so a handful of test prompts costs cents.
- **Fifth · Launch an EC2 instance, $20**: billed by the second, and AWS requires you to terminate the instance to earn the credit.
- **Optional · Deploy a full-stack app with Amplify (new), $20**: the Basic plan is $0 a month and pauses when the plan's monthly allowance runs out (that allowance, not these credits), but the activity page warns that service charges may be deducted from your credits.
- **Last · Create an RDS database, $20**: the instance runs by the hour, and accounts created after 15 July 2025 no longer get the old 750 free hours, so the credits cover it.

### Why EC2 is the fifth pick

AWS describes this activity in its own words: "you launch an instance and then terminate (delete) it to receive credits". The instance costs money for every hour it exists, so terminate it as soon as the activity is marked complete, then check for unattached EBS volumes and unassociated Elastic IP addresses, which are billed separately.

### Why Amplify and RDS come last

These two are the ones that leave a bill behind: Amplify needs the app and its backend environment deleted, and RDS needs the instance deleted without retaining automated backups. Now that the list has grown from five activities to seven, filling five slots no longer means taking a heavy database you will not use.

## Step 3: three rules to clear before you start

The first two decide eligibility; the third decides how long the credits last.

### These three actions void the remaining activities

The note in the official documentation is explicit: once you do any of the following, you cannot earn credits from activities any more.

1. Activate advanced features.
2. Join AWS Organizations.
3. Set up an AWS Control Tower landing zone.

### Joining Organizations also ends the Free plan

The Choosing a plan page adds a second consequence: a Free plan automatically upgrades to a Paid plan if you join AWS Organizations, set up an AWS Control Tower landing zone, join the AWS Partner Network or create a Professional Services contract, among a few other cases, and after that anything beyond the free amounts is billed. So these actions do not just cost you the remaining activity credits; they end the free period itself.

### So when do the credits expire?

AWS's own pages give three answers:

- **The Free plan itself**: it ends six months after you open the account, or when the credits run out, whichever comes first; the account then closes, and upgrading to a Paid plan within 90 days restores it with the remaining credits.
- **Activity credits**: the activities section of the Free Tier FAQ says 12 months from the date you create the account, and the RDS pricing page says credits are valid for up to 12 months.
- **The general FAQ answer**: still says six months from account creation.

The short version: on a Free plan the account closes at six months, so the 12 months only matters on a Paid plan account, whether you chose Paid at sign-up or upgraded before the Free plan expired, and the per-credit expiry date in your own console is the one that counts.

{{< ad >}}

## Step 4: confirm the credits and the exact expiry date

Where you look depends on which sign-up you went through:

- **New sign-up experience, October 2026 onwards**: open AWS Settings, then Billing, and click the "Credits remaining" amount in the Current Plan container to see each $100 and $20 credit with its expiry date.
- **Older accounts**: open the AWS Billing and Cost Management console and choose Credits for the same detail.

## Step 5: the clean-up checklist once $100 is in

Once the five $20 credits show on the Credits page, clear out anything you do not want to keep:

- **EC2**: terminate the test instance (Instance state, Terminate) and check Volumes and Elastic IPs for leftovers.
- **DynamoDB and Lambda**: delete test tables (Delete table) and any function you are not debugging, so nothing calls them on a schedule.
- **Amplify and RDS, if you used them**: delete the Amplify app and backend environment, and delete the RDS instance without ticking retained automated backups.
- **Keep AWS Budgets**: the budget from your first activity makes a good guard rail, set to email you at $1 to $5 a month.

## FAQ

- **Can I earn $140 by finishing all seven?**: No. Each activity pays $20 but the total is capped at $100, which is five activities; the rest are practice only.
- **Are the credits valid for 6 months or 12?**: It depends on the plan. A Free plan ends at six months; activity credits are stated as 12 months from account creation, while the general FAQ still says six, so go by the expiry date in your console.
- **Why finish the activities before joining AWS Organizations?**: Joining an organization or setting up a Control Tower landing zone stops any further activity credits immediately, and a Free plan is upgraded to a Paid plan, where usage beyond the free amounts is billed.

## Caveats and open questions

- **AWS does not say the same thing twice**: the activities FAQ and the RDS pricing page say 12 months; the general and advanced-features answers still say six. This guide follows the console rather than picking one.
- **Deadlines live in the console**: each complete-by date appears in the Explore AWS widget, and the documentation publishes no single date.
- **The cost ranking is a ranking, not a quote**: which task to pick is our reading of the pricing pages, not an official order, and what you actually spend depends on region, instance size and plan, so check the pricing pages and your bill.
- **Not available in the China regions**: AWS says Free Tier credits and the plan choice are not offered in China (ZHY) and China (BJS).

## Sources

- [AWS What's New: new Free Tier activities](https://aws.amazon.com/about-aws/whats-new/2026/12/free-tier-credits-amplify-dynamodb/)
- [Earning additional credits](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans-activities.html)
- [Choosing a plan](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html)
- [AWS Free Tier FAQs](https://aws.amazon.com/free/free-tier-faqs/)
- [AWS Free Tier](https://aws.amazon.com/free/)
- [AWS Budgets pricing](https://aws.amazon.com/aws-cost-management/aws-budgets/pricing/)
- [Amazon DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/)
- [AWS Lambda pricing](https://aws.amazon.com/lambda/pricing/)
- [Amazon EC2 On-Demand pricing](https://aws.amazon.com/ec2/pricing/on-demand/)
- [Amazon Bedrock pricing](https://aws.amazon.com/bedrock/pricing/)
- [AWS Amplify pricing](https://aws.amazon.com/amplify/pricing/)
- [Amazon RDS pricing](https://aws.amazon.com/rds/pricing/)

