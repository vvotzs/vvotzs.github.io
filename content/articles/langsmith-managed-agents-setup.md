---
title: 'LangSmith Managed Agents: Setup & Real Costs'
description: LangSmith Managed Agents is in beta and Plus-only. Here is the Studio and mda CLI setup, plus the real cost of seats, model calls and LSU usage.
date: 2026-12-10T20:10:00+08:00
lastmod: 2026-12-10
verified: '2026-12-10'
category: ai
tags:
- AI tools
cover:
  image: '/images/covers/server-racks-blue.jpg'
  alt: 'Blue-lit server racks with green status lights'
  hidden: false
answer: Managed Agents is in beta and open only on LangSmith Plus and every Enterprise plan — the free Developer plan has no Agent Server. Model calls are yours to pay by default (bring your own key), platform usage is metered in LSU at $1 per LSU, and the free-seat offer for December 2026 upgrades is worded differently in the changelog, the pricing page and the launch post, so trust your own invoice. Checked 10 December 2026.
read_note: LangChain's launch post, the Managed Agents product page and FAQ, the pricing page (Plus card banner), the promo wording in the LangSmith Cloud changelog, and the docs for the CLI, deploy, channels, per-user heartbeat, BYOC and self-hosting, all read on 10 December 2026; anything not walked through end to end is marked unverified.
related:
- free-ai-api-credits
- claude-code-usage-limits
aliases:
- /en/guides/langsmith-managed-agents-setup/
- /guides/langsmith-managed-agents-setup/
---

LangChain launched LangSmith Managed Agents on 9 December 2026. It runs the Deep Agents harness on LangSmith Agent Server with memory, channels, sandboxes, schedules and tracing already wired, and it is in beta. Managed Agents is only open on Plus and Enterprise, and Plus upgrades made between 7 and 31 December include one free seat for the first month. This guide goes in the order that saves money: whether you qualify, the two ways to start, the three layers that bill, and how to keep the bill down. Every number below is from an official page.

## The short answer: who can use it, what is free, what still bills

- **Who can use it**: Managed Agents is open on Plus and on every Enterprise plan. The free Developer plan has no Agent Server. See Step 1.
- **What is free**: the changelog says Plus upgrades from 7 to 31 December 2026 include one free seat for the first month, and the invoice then bills the full seat count prorated from that date; the pricing page and the launch post say something different, "free for new users till end of year". Read both, and trust your own invoice. See Step 4.
- **What still bills**: model calls are yours to pay by default (bring your own key), or you can route them through LLM Gateway. Platform usage is metered in LSU at $1 per LSU. See Step 4.

{{< ad >}}

## Step 1: check that you are on Plus or Enterprise

The product page states it plainly: it is available on the Plus plan and on all Enterprise plans. Here is what each plan covers.

- **Developer**: $0 per seat per month, up to 5,000 base traces a month, one seat, and no Agent Server, so a hosted agent cannot run.
- **Plus**: $39 per seat per month, up to 10,000 base traces a month, unlimited seats, and one Small Agent Server included on serverless hosting at no charge.
- **Enterprise**: custom pricing, and the only plan that can run BYOC or self-hosting.

### Why the free Developer plan cannot run it

Agent Server is the runtime Managed Agents sits on; the product FAQ says Managed Agents builds a complete offering on top of Agent Server. On the pricing page's feature table the Agent Server row gives Developer nothing, while Plus includes one Small serverless Agent Server. So Plus is the cheapest way in, not a free tier.

## Step 2: start in Studio with plain language

Studio needs no code. You describe the agent you want in plain language, and LangSmith Chat drafts its configuration, including instructions, model, connections and channels. You review each step and save to deploy, and every run is traced.

### Three steps to a running agent

1. Sign in at smith.langchain.com and describe the agent in Studio: what it should do, which tools or connections it needs, and where people will talk to it.
2. Review the draft Chat produces: the instructions, the model, the connections and the channels. Change any of them in the same panel.
3. Save to deploy, then test it in LangSmith, in Slack, or through a Gmail or Outlook inbox.

### Channels: Slack, Teams, email and webhooks

- **Slack**: mentions, direct messages and thread replies all start runs.
- **Teams and webhooks**: the product page lists Slack, Teams, or any webhook-driven app; the docs cover Slack and a custom HTTP channel for anything that can post a JSON webhook.
- **Email**: the launch post says you can test in LangSmith, Slack, or by email through a Gmail or Outlook inbox.

### Export from Studio to code

A Studio agent can be exported as a Python or TypeScript project, which starts from the existing configuration, so you can add custom tools, middleware and channels. The CLI reference points to a separate page on export limitations, so read it before you rely on an export.

## Step 3: deploy with the mda CLI

Use this path when you need custom tools, middleware or channels that only exist in code. The CLI ships inside the `managed-deepagents` Python package.

### Install and scaffold

- **Scaffold**: run `uvx --from managed-deepagents mda init my-agent`. The command declares `managed-deepagents` as a project dependency.
- **Install**: `cd my-agent` then `uv sync`, and check the install with `uv run mda --version`.
- **What you get**: `agent.py`, `instructions.md`, `pyproject.toml`, `.env` and `.gitignore`. The PyPI package always writes a Python project.

### Fill in .env

- **LANGSMITH_API_KEY**: authenticates the deploy. On an interactive terminal `mda deploy` also offers to paste a key or sign in through the browser.
- **Model key**: such as `OPENAI_API_KEY`. If the configured model needs a key and none is in `.env`, the shell or the workspace secrets, the deploy fails before upload.
- **What travels**: non-reserved `.env` entries, such as model keys, MCP tokens and custom tool credentials, are forwarded as hosted deployment secrets. Platform variables such as `LANGSMITH_API_KEY` and `LANGGRAPH_HOST_API_KEY` are not uploaded.

### Deploy

Run `uv run mda deploy`. It compiles the project, syncs `instructions.md` and `skills/` to Context Hub, uploads the source and triggers a hosted build.

- **Default**: a Serverless Agent Server, which scales to zero when idle.
- **Always on**: `uv run mda deploy --agent-server-type dedicated` for a Dedicated Agent Server.
- **Without waiting**: `--no-wait` triggers the build and returns without polling, which also skips schedule reconciliation for that deploy.
- **Region**: `LANGSMITH_ENDPOINT` picks the region and defaults to GCP US; APAC is `https://apac.api.smith.langchain.com`. Set it before the first deploy, because browser sign-in follows it too.

### Files in the project are the features

The launch post puts it simply: a file in the schedules folder provisions a recurring run on deploy, a file in the channels folder connects the agent to Slack or a webhook, and a memory file turns on durable memory.

- **Schedules**: a file in `schedules/` becomes a cron job when the deployment goes live.
- **Heartbeat**: the docs call it a per-user heartbeat, and it is not built in. You add `middleware/heartbeat.py`, which creates one hourly cron for each person who messages the agent in a Slack DM.
- **Channels**: `uv run mda channels init slack` writes a Slack declaration into `channels/`.
- **Memory**: memory is scoped to the user and to the agent, and dreaming reviews recent traces to update it.

### Versions, BYOC and self-hosting

- **BYOC**: use Managed Agents CLI and SDK v0.10 or later, and point `LANGSMITH_ENDPOINT` at the data plane's API URL.
- **Self-hosted**: needs LangSmith v0.18 or later and CLI and SDK v0.11 or later, and rejects Serverless deployments.
- **Licence**: BYOC is only available for customers on the Enterprise plan, and self-hosted LangSmith is an add-on to the Enterprise plan.

## Step 4: the three real cost layers

A $39 seat is the smallest part of the bill. Here is what else can land on a card.

### 1) Plus seats: $39 per seat per month

- **What a seat is**: a distinct user in the organization, and invited users count. Seats bill monthly on the 1st or prorated if added mid-month, with no credit for removed seats. The free month covers one seat only, and LSU usage, including traces over 10,000, is billed during the free month as well.
- **The first-month promo, in both official versions**: the changelog says upgrades from 7 to 31 December 2026 include one free seat for the first month, with the invoice billing one seat fewer until the free month ends and then the full seat count prorated from that date; the Plus card on the pricing page carries a blue banner reading "Free for new users till end of year", and the launch post says free access to LangSmith Plus for all new subscribers through the end of the year.

### 2) Model calls: bring your own key by default

- **Default**: you supply the provider key. OpenAI, Anthropic, Google, Azure and any compatible provider work, and different subagents can use different models.
- **The other route**: LLM Gateway adds automatic provider fallbacks, spend limits and Zero Data Retention from one endpoint, and the pricing page lists buying model access with Gateway Credits.
- **The multiplier**: an hourly heartbeat is 24 model runs a day per person, about 720 a month, and the docs say quiet ticks still run.

### 3) Platform usage: metered in LSU

- **The unit**: 1 LSU is $1, and every metered product converts its own rates into LSU. Base traces 14 days are the cheap tier; extended traces 180 days cost more.
- **Agent Server**: Plus includes one Small serverless server; further capacity bills at 0.0675 LSU per vCPU-hour for runtime compute, 0.0090 per GiB-hour for runtime memory, 0.177 per vCPU-hour for database compute and 0.025 per GiB-hour for database memory.
- **Sandboxes**: Plus includes 8 LSU of sandbox usage a month, then compute at 0.0576 LSU per vCPU-hour, memory at 0.01845 per GiB-hour and storage at 0.000123 per GiB-hour, all billed per second. The 10-sandbox limit sits on the Developer side; the Plus cell states no cap.

### 4) BYOC and self-hosting: Enterprise only

These are not something Plus can switch on. BYOC is generally available on AWS and in beta on GCP and Azure, and both routes need a sales conversation first.

{{< ad >}}

## Step 5: keep the bill from surprising you

- **The end date**: put the day the free month ends in your calendar. The changelog says the invoice bills the full seat count prorated from that date.
- **A spend limit**: set a workspace spend limit in LangSmith billing before the agent does real work.
- **Fewer heartbeats**: the docs suggest a lower cron frequency, or creating the heartbeat only after someone opts in, because every tick is a model call.
- **Evals are set up separately**: `mda init` creates none. Run `uv run mda evals init -i` from the project root when you want Harbor tasks, and let the coding agent write them.
- **Keep .env local**: the scaffold's `.gitignore` already ignores `.env`, `.env.*` and `.mda/`.

## FAQ

- **Can a free Developer account run Managed Agents?**: No. It is open on Plus and Enterprise only, and Developer has no Agent Server.
- **Is Plus completely free until the end of the year?**: The official wording differs. The changelog gives one free seat for the first month and a prorated invoice afterwards; the pricing page and launch post say free for new users through the end of the year. Which one reaches your invoice is unverified, so check the billing page.
- **Does $39 include model costs?**: No. Model calls are yours by default; only LLM Gateway Credits change who bills them.
- **Is the heartbeat a built-in check?**: No. You write the middleware, and it creates an hourly cron per Slack DM user; each tick is a model run.
- **Can it run in my own cloud?**: Yes, with BYOC or self-hosted LangSmith, and both are Enterprise only.

## Caveats and open questions

- **The sign-up flow**: LangSmith's deploy docs list "add a payment card" in the Studio template flow, so a card being needed is a fair reading, but it is not confirmed on the upgrade page.
- **Which promo applies**: whether the first-month seat or the end-of-year wording reaches an actual invoice is unverified; the billing page decides.
- **Mainland China**: no regional limit is stated, and sign-up and payment run through LangSmith Cloud with Google or GitHub login and monthly self-serve billing. Whether an account can be opened and paid for from the mainland is unconfirmed, so this guide does not claim it works there.
- **Beta**: every docs page says Managed Agents is in beta, so features and prices can change.

## Sources

- [Introducing LangSmith Managed Agents](https://www.langchain.com/blog/langsmith-managed-agents): the 9 December 2026 launch post, with Studio, export, schedules and the end-of-year wording.
- [LangSmith Managed Agents](https://www.langchain.com/langsmith/managed-agents): the Plus and Enterprise limit, channels, sandboxes and dreaming.
- [LangSmith pricing](https://www.langchain.com/pricing): the three plans, 1 LSU = $1, Agent Server and sandbox rates, and the Plus banner.
- [LangSmith Cloud changelog](https://docs.langchain.com/langsmith/changelog): the first-month free seat wording.
- [Managed Agents CLI reference](https://docs.langchain.com/langsmith/python/managed-agents-cli): init, evals init -i and the version requirements.
- [Deploy a Managed Agent](https://docs.langchain.com/langsmith/python/managed-agents-deploy): deploy, regions and secrets routing.
- [Run a per-user heartbeat](https://docs.langchain.com/langsmith/python/managed-agents-heartbeats): the hourly cron and the 24 runs a day.
- [Connect Managed Agents to channels](https://docs.langchain.com/langsmith/python/managed-agents-channels): the channels folder, Slack and custom HTTP.
- [BYOC](https://docs.langchain.com/langsmith/byoc) and [self-hosted](https://docs.langchain.com/langsmith/self-hosted): both Enterprise only.

## Related

- [2026 free AI API credits: nine providers with no card or an ID check](/articles/free-ai-api-credits/)
- [Claude Code usage limits: the 5-hour and weekly windows](/articles/claude-code-usage-limits/)
- [LangSmith Managed Agents: one free Plus seat for the first month](https://www.langchain.com/pricing)

