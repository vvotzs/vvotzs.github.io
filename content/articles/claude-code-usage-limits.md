---
title: 'Claude Code Usage Limits: 5-Hour and Weekly'
description: Claude Code shares one allowance with Claude chat; Pro and Max have 5-hour and weekly limits. The 5-hour window starts at your first message.
date: 2026-12-07
lastmod: 2026-12-07
verified: '2026-12-07'
category: ai
tags:
- AI tools
cover:
  image: '/images/covers/laptop-code-typing.jpg'
  alt: 'Hands typing code on a laptop at a desk'
  hidden: false
answer: 'Claude Code uses the same allowance as Claude on the web, desktop and mobile, under two limits: a 5-hour window that starts with your first message and resets in full five hours later, and a weekly limit that resets at a fixed day and time assigned to your account. Verified Ultra accounts have no 5-hour limit, and Settings > Usage on claude.ai (or /usage in Claude Code) shows where you stand and when the next reset is. Checked 7 December 2026.'
read_note: Claude Help Center, the claude.com pricing page and the Claude Code docs, read 7 Dec 2026; anything not stated there is marked unverified.
related: []
aliases:
- /en/guides/claude-code-usage-limits/
- /guides/claude-code-usage-limits/
---

Hitting a usage limit halfway through a Claude Code task is the most common interruption for subscribers. Three facts help: Claude Code and Claude chat draw on the same allowance; Pro and Max have both a 5-hour and a weekly limit; and the weekly limit resets at a fixed time assigned to your account, not on a rolling basis from when you started. The details below come from Anthropic's own pages.

## The short answer: one allowance, two limits

- **Shared**: Usage in Claude on the web, desktop and mobile and in Claude Code, IDE extensions included, counts against the same limits.
- **Two limits**: The 5-hour limit starts with your first message and resets in full five hours later (see Step 2); the weekly limit resets at a fixed day and time assigned to your account (see Step 3). Verified Ultra accounts have no 5-hour limit.
- **Where to check**: Settings > Usage on claude.ai shows the current session and the next reset; in Claude Code, use /usage. The four options at the limit are in Step 4.

{{< ad >}}

## Step 1: know which plan you are on

Prices are US web prices from claude.com; in-app prices can differ. Anthropic gives multiples of Pro rather than fixed message counts.

- **Free ($0)**: Limited usage every five hours and every week; the Free plan on the pricing page doesn't include Claude Code.
- **Pro ($20 a month, or $17 a month billed yearly)**: The annual plan is $200 billed up front. It has a 5-hour limit and a weekly limit across all models; Fable is paid with usage credits.
- **Max ($100 a month)**: Five times Pro every five hours and every week, monthly billing only. There's a separate weekly Fable limit (the pricing page says Fable can use up to half your weekly limit).
- **Ultra ($200 a month)**: Ten times Pro every week, monthly billing only; Max 20x is now called Ultra. Verified accounts have no 5-hour limit, and a temporary limit applies until verification; there's also a separate weekly Fable limit.

> [!NOTE]
> **Is your Ultra account verified?**: Anthropic verifies accounts automatically using factors like account and payment history. Open Settings > Usage: if there's no Current session bar, you're verified. Verifying a phone number at checkout is separate and doesn't lift the temporary limit.

## Step 2: how the 5-hour limit works

- **When it starts**: The period starts when you send your first message and resets in full five hours later. If you run out sooner, you wait until it resets.
- **What uses it up**: Anthropic lists conversation length and complexity, the features you use, the model and the effort level; longer attachments and longer conversations mean fewer messages.
- **Switching models doesn't help**: The Claude Code docs say the session and weekly windows are shared across all models, so /model won't restore access after a limit.

## Step 3: the weekly limit resets at a fixed time

The weekly limit covers all models and resets once a week at a fixed time assigned to your account. The day and time don't change with when you start using Claude or when your subscription began, and you get the full allowance each cycle. Settings > Usage shows the next reset.

> [!WARNING]
> **Chat spends the same allowance**: Long chats and tasks on the web reduce what's left for Claude Code that week. Anthropic also reserves the right to adjust limits for capacity, including extra weekly or monthly caps.

## Step 4: what happens at the limit, and your options

- **Wrap-up allowance**: If you hit the 5-hour limit mid-response, Claude Code may show "Usage limit reached · wrapping up" and finish the step in progress. The allowance is small, capped and counts toward your weekly limit. On Pro it applies up to once per weekly period; on Max it can apply each time you hit a 5-hour limit. It's rolling out gradually.
- **Turn on usage credits**: Pro, Max and Ultra can turn on usage credits to keep working past the limit at extra cost; /usage-credits in Claude Code opens Settings > Usage on claude.ai.
- **Use the Console API**: Another option Anthropic lists is switching to a Claude Console account and buying API credits at standard API rates. The monthly API credits that come with Max and Ultra can't be used in Claude Code or the Claude apps.
- **Upgrade or wait**: If you hit limits often, consider upgrading (Pro to Max, Max to Ultra), or wait for the reset.

> [!WARNING]
> **Check ANTHROPIC\_API\_KEY**: If the ANTHROPIC\_API\_KEY environment variable is set, Claude Code authenticates with that key and you're billed for API usage instead of using your subscription. To stay within the plan, decline the API credit option and check what's left with /status.

{{< ad >}}

## Step 5: ways to save usage, from the official docs

The Claude Code docs say token use grows with context size; each of these comes from the official docs.

- **Use /clear between tasks**: Start fresh with /clear when you switch to unrelated work, since stale context costs tokens on every later message. Use /rename first so you can come back with /resume.
- **/compact with instructions**: Add what to keep after /compact, such as code samples and API usage, or put compaction instructions in your project's CLAUDE.md.
- **Find the big users with /usage**: On a subscription, /usage shows how much skills, subagents, plugins and MCP servers account for, with suggested changes.
- **Pick the model for the task**: The docs suggest Sonnet for most coding and Opus for complex architecture or multi-step reasoning; switch with /model.
- **Block files with deny rules**: Claude Code has no official .claudeignore. The documented way is a Read rule under permissions.deny in settings.json, such as Read(./.env). It's a permission control first; the docs don't say how much usage it saves (unverified).

## FAQ

- **Does Claude Code share limits with the web app?**: Yes. Web, desktop, mobile and Claude Code, including IDE plugins, all draw on the same allowance, so heavy web use leaves less for coding.
- **When does the 5-hour limit reset?**: It starts at your first message and the full allowance returns five hours later, with the next message starting a new window. Verified Ultra accounts do not have the 5-hour layer.
- **Where do I see the remaining allowance?**: Settings > Usage on claude.ai shows what this window has used and when it resets, and /usage inside Claude Code shows the same. At the limit you either wait or switch to pay-as-you-go API billing.

## Caveats and open questions

- **Exact message counts**: Anthropic doesn't publish message counts or hours per plan, only multiples; specific numbers you see elsewhere aren't official.
- **Limits can change**: Anthropic says it may adjust limits for capacity and doesn't guarantee uninterrupted service; prices and plans can change too.
- **Team and Enterprise**: This page covers individual Pro, Max and Ultra plans; Team and Enterprise have their own help article.

## Related on this site

The monthly API credits on Max and Ultra can't be used in Claude Code but can go to a Console organization; see the entry. For free models beyond your plan, see the free AI API and OpenCode guides.

- [Claude Max/Ultra monthly API credits](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans): Amounts by plan and linking a Console organization.
- [9 APIs, with or without a card](/articles/free-ai-api-credits/): Allowances, card checks and expiry →
- [Built-in, free APIs or local models](/articles/opencode-free-models/): Free allowances and rate limits →

## Sources

- [Use Claude Code with your Pro, Max, or Ultra plan](https://support.claude.com/en/articles/11145838): Shared limits, the wrap-up allowance, options at the limit and ANTHROPIC\_API\_KEY.
- [How do usage and length limits work?](https://support.claude.com/en/articles/11647753): When the 5-hour limit starts, the fixed weekly reset and what affects usage.
- [What is the Pro plan?](https://support.claude.com/en/articles/8325606): Pro pricing, annual billing and limits.
- [What is the Max plan?](https://support.claude.com/en/articles/11049741): Max's 5x usage, weekly Fable limit and monthly billing.
- [What is the Ultra plan?](https://support.claude.com/en/articles/17728952): Ultra's 10x weekly usage, verified accounts and temporary limits.
- [Plans & pricing](https://claude.com/pricing): Prices, the $200 annual plan and what Free includes.
- [Manage costs effectively](https://code.claude.com/docs/en/costs): /usage, /clear, /compact, /model and usage credits.
- [Settings files and precedence](https://code.claude.com/docs/en/settings): Where settings.json lives and a permissions.deny Read example.

