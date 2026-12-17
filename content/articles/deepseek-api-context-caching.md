---
title: 'DeepSeek API Caching: Prefix Layout and Peak Math'
description: DeepSeek's disk cache is on by default, and cached input on deepseek-flash costs 2% of the uncached price. How to order the prompt, read the hit and miss fields, and time jobs off-peak.
date: 2026-12-08
lastmod: 2026-12-08
verified: '2026-12-08'
category: ai
tags:
- AI tools
cover:
  image: '/images/covers/code-html-screen.jpg'
  alt: 'Close-up of HTML markup on a dark screen'
  hidden: false
answer: DeepSeek's disk cache is on by default with no sign-up and no storage fee, and a request only hits it when it fully matches a stored prefix unit, so fixed instructions go first and variables last. Cached input on deepseek-flash costs 2% of the uncached price; confirm with prompt_cache_hit_tokens and prompt_cache_miss_tokens in the response's usage field, and run batch jobs off-peak, where every rate halves. Checked 8 December 2026.
read_note: DeepSeek's official pricing page and Context Caching docs, read 8 Dec 2026; prices are the official USD rates and the cost example is an estimate.
related:
- free-ai-api-credits
aliases:
- /en/guides/deepseek-api-context-caching/
- /guides/deepseek-api-context-caching/
---

DeepSeek's API turns on disk-based context caching for every user by default, with no code change or extra parameter. When the start of a request matches an earlier request and that part is already in the cache, it is billed as a cache hit: on deepseek-flash a hit costs 2% of the miss price. If your bill hasn't dropped, the usual reasons are changing content at the front of the prompt, or ignoring peak hours. Each point below follows DeepSeek's official docs.

## The short answer: fixed content first, variables last

- **On by default**: Caching needs no sign-up or parameter, and the docs mention no write or storage fee. See Step 1.
- **How a hit works**: A later request has to fully match a cache prefix unit already stored; any difference at the start means that unit doesn't count. See Steps 2 and 3.
- **How to confirm**: Read prompt_cache_hit_tokens and prompt_cache_miss_tokens in the response's usage. See Step 4.
- **Add off-peak**: Every rate halves outside peak hours, so run batch jobs then. See Steps 1 and 5.

{{< ad >}}

## Step 1: know the prices and the peak hours

Prices are USD per million tokens, off-peak first with the peak rate in brackets.

- **deepseek-flash**: Cache-hit input $0.003 ($0.006); cache-miss input $0.15 ($0.30); output $0.6 ($1.2). A hit costs 2% of a miss.
- **deepseek-v4-pro**: Cache-hit input $0.022 ($0.044); cache-miss input $0.66 ($1.32); output $1.98 ($3.96). A hit costs about 3.3% of a miss.
- **Peak hours**: Monday to Friday, 01:00–04:00 and 06:00–10:00 UTC, excluding Chinese public holidays.
- **Off-peak**: Every other hour is half price, including weekends and Chinese public holidays in full.

> [!NOTE]
> **Prices change**: DeepSeek reserves the right to adjust prices, so check the pricing page again before launching or running a big batch.

## Step 2: how a prefix unit has to match

The docs say each cached prefix is an independent, complete unit, and a later request only hits if it fully matches one. Units are stored in these cases:

- **Request boundaries**: Each request leaves one unit at the end of the user input and one at the end of the model output. In a multi-turn chat, a second turn that carries the whole first turn and adds to it hits the first turn's unit.
- **Common-prefix detection**: When the system sees several requests starting the same way, it stores that shared start as its own unit.
- **Fixed intervals**: For long inputs or outputs, the system cuts units at fixed token intervals, so a long prefix isn't left uncacheable just because it never reaches an end.

> [!WARNING]
> **Same start, different endings: the first two miss**: In the official example, two requests with the same system prompt and document but different questions both miss; once the shared prefix is detected, the third one hits. Don't budget on "only the first call misses".

## Step 3: how to order the prompt

- **Fixed content first**: Put the role, long rules, output format, examples and any long document you query repeatedly at the very start of messages, word for word the same every time.
- **Variables last**: User IDs, timestamps and this call's question change every time, so put them in the last user message, never at the start of the system prompt.
- **Carry chat history unchanged**: Send earlier messages exactly as they were and append; don't edit the system prompt mid-chat or insert fresh retrieval results into the middle of the history.
- **Keep tool definitions identical**: With Tool Calls, send the same tools in the same order every time (not stated separately in the docs; inferred from the prefix-match rule).

## Step 4: confirm hits in usage

DeepSeek adds two fields to usage in each response:

- **prompt\_cache\_hit\_tokens**: Input tokens in this request served from cache, billed at the hit rate.
- **prompt\_cache\_miss\_tokens**: Input tokens in this request not served from cache, billed at the miss rate.
- **Hit rate**: Divide hits by hits plus misses. Log both fields; if several requests with the same prefix still show 0 hits, check the prefix for timestamps, IDs or other changing values.

{{< ad >}}

## Step 5: do the maths and pick your hours

An estimate on deepseek-flash: 1,000 requests, each with a 10,000-token fixed prefix, 500 variable tokens and 500 output tokens.

- **Peak, no hits**: 10.5M input tokens × $0.30 = $3.15, plus 0.5M output × $1.2 = $0.60, about $3.75 in total.
- **Off-peak, no hits**: $1.575 input plus $0.30 output, about $1.88; off-peak alone halves the bill.
- **Off-peak, prefix hits from the third call**: 9.98M hit tokens × $0.003 ≈ $0.03, 0.52M miss tokens × $0.15 = $0.078, output $0.30, about $0.41 in total, roughly 89% less than the first case.
- **Where the saving is**: Input falls from $3.15 to about $0.11; output isn't cached, so the higher the hit rate, the more of the bill is output.

> [!NOTE]
> **This is the best case**: Caching is best-effort and DeepSeek doesn't promise 100% hits; real rates depend on prefix length, request frequency and how soon idle caches are cleared. High hit rates in third-party tests come from their own conditions and don't carry over.

## Cold caches and short prompts

- **A cold start always misses**: The first requests for a new prefix pay the miss rate; if every call has different content and ends after one question, caching won't help much.
- **Building takes seconds**: The docs say a cache takes seconds to build, so a burst of concurrent calls with the same prefix may miss at first.
- **Caches are cleared**: Unused caches are removed automatically, usually within a few hours to a few days; come back after a long gap and you may start cold again.
- **Short prompts save little**: When the fixed prefix is short, a hit saves very little; the docs give no minimum length, and the 64-token granularity quoted online isn't in the current docs (unverified).
- **Output isn't cached**: The cache only matches the input prefix; output is generated fresh and still varies with temperature and other settings.

## FAQ

- **Do I need to turn it on or pay extra?**: No. Caching is on for everyone, hits and misses are counted and billed separately in usage, and no write or storage fee is mentioned.
- **Why do I get 0 hits with the same system prompt?**: Usually something in the prefix changes; requests with the same start and different endings miss on the first two calls anyway; or the gap was long enough for the cache to be cleared.
- **When is it cheapest to run?**: Off-peak: outside 01:00–04:00 and 06:00–10:00 UTC on weekdays, plus all weekends and Chinese public holidays, when every rate is half the peak rate.

## Caveats and open questions

- **Official prices rule**: Prices here are the USD rates on the official pricing page on 8 Dec 2026; the Chinese pricing page may quote CNY.
- **Minimum cache length**: The current docs don't give a minimum cacheable length or the token size of the fixed intervals (unverified).
- **DeepSeek on other platforms**: Whether third-party platforms serving DeepSeek models cache, and how they bill it, depends on each platform's own pages.

## Related on BrickSub

To try DeepSeek without paying first, start with the free third-party DeepSeek endpoints we list; allowances and limits are on each entry page.

- [Kado free LLM API: DeepSeek-V4.1-Flash, 2M tokens a day](https://kado.so/docs/products/llm): Permanently $0 with no card, capped per user per day.
- [Fortytwo: DeepSeek V4.1 Flash free](https://platform.fortytwo.network/): $0 calls with 1M context.
- [9 APIs, with or without a card](/articles/free-ai-api-credits/): Allowances, card checks and expiry →

## Sources and references

- [Models & Pricing](https://api-docs.deepseek.com/quick_start/pricing/): Hit, miss and output prices for deepseek-flash and deepseek-v4-pro, and peak hours.
- [Context Caching](https://api-docs.deepseek.com/guides/kv_cache): How prefix units are stored and matched, the usage fields, build time and clearing.

