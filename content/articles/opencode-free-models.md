---
title: 'OpenCode Free Models: 13 Built-in and Free APIs'
description: OpenCode ships 13 free models, with OpenRouter, NVIDIA NIM, Groq and local Ollama as backups. Limits by RPM, RPD and TPD, and which free tiers keep your data.
date: 2026-12-04
lastmod: 2026-12-05
verified: '2026-12-04'
category: ai
tags:
- AI tools
cover:
  image: '/images/covers/laptop-code-typing.jpg'
  alt: 'Hands typing code on a laptop at a desk'
  hidden: false
answer: OpenCode ships 13 models marked Free inside the client, all free for a limited time and only inside OpenCode, so they are the easiest thing to start with. For something without an end date, OpenRouter's :free models, NVIDIA NIM, Groq's free plan and the Gemini API free tier are rate-limited, and local Ollama has no cap beyond your hardware. Free models can disappear any day and some keep your data during the free period, so keep company code and secrets off them and hold a paid API in reserve.
read_note: Each provider's official docs, read 4 Dec 2026; items marked as common reports aren't confirmed by the provider, and anything not stated is collected under Caveats and open questions.
related: []
aliases:
- /en/guides/opencode-free-models/
- /guides/opencode-free-models/
---

OpenCode is an open-source AI coding agent for the terminal. It ships a set of limited-time free models and can connect to almost any model provider with /connect. There are three ways to run it for free: the built-in free models, the free tiers of hosted APIs, and models running on your own machine.

## The short answer: built-in first, one free API as backup

- **Easiest**: Install OpenCode and pick a model marked Free in /models. The official table listed 13 on 8 Dec 2026, all free for a limited time and only inside the OpenCode client.
- **Longer-term free**: OpenRouter's :free models, NVIDIA NIM, Groq's Free plan and the Gemini API free tier are rate-limited but have no end date; local Ollama has no cap beyond your hardware.
- **The big catch**: Free models can disappear any day and some keep your data during the free period. Keep company code and secrets off free tiers, and hold a pay-as-you-go API in reserve for work that matters.

{{< ad >}}

## Step 1: read the limit names first, RPM, RPD and TPD

Free tiers almost all limit by these measures, and a coding agent fires many requests per task.

RPM is requests per minute, RPD requests per day, and TPM / TPD tokens per minute / per day. A coding agent sends a stream of requests as it reads files, edits code and calls tools, so a 50-a-day cap can be gone after one or two tasks. Check RPD and TPD first, then RPM.

- **Limited-time free**: OpenCode's built-in Free models and launch promotions: nothing else to sign up for, but they can turn paid or vanish at any time.
- **Standing free tiers**: OpenRouter, NIM, Groq, Gemini, Cloudflare and Zhipu's Flash models: no end date, capped by RPM, RPD, TPD or a daily allowance, and the rules still change.
- **One-off credit**: New-user grants such as Volcengine Ark's: gone once spent, fine for a trial, not for everyday use.
- **Local models**: Ollama runs on your own computer with no request cap; the cost is VRAM, RAM and model size.

## Step 2: seven free routes from global providers

Ordered from easiest to set up; the sign-up notes tag lists what each provider asks for, and anything still unconfirmed is collected under Caveats and open questions.

- **[OpenCode built-in free models](https://opencode.ai/v2/docs/console/models)**: Free allowance: 13 limited-time free models; Limits: OpenCode client only; 7 of them, Big Pickle included, retain data while free; Sign-up notes: Login requirement not stated
- **[OpenRouter :free models](https://openrouter.ai/models?max_price=0)**: Free allowance: $0 on any :free model; Limits: 20 a minute; 50 a day under 10 credits bought, 1,000 a day at 10+; Sign-up notes: Account and API key
- **NVIDIA NIM**: Free allowance: Free prototyping, OpenAI-compatible; Limits: Most models up to 40 a minute, no card; Sign-up notes: No card; phone check not stated
- **Groq Free**: Free allowance: gpt-oss-120b, gpt-oss-20b, qwen3.8-27b; Limits: Each 30 RPM, 1K RPD, 8K TPM, 200K TPD; Sign-up notes: No payment on the Free plan
- **Gemini API free tier**: Free allowance: Gemini 4 Hydrogen, 3.8 Flash and three more; Limits: 4 Carbon/Neon/Argon and 3.1 Pro Preview aren't free; free-tier content helps improve Google products; Sign-up notes: Not offered in China or Hong Kong; some projects need verification
- **Cloudflare Workers AI**: Free allowance: 10,000 Neurons a day; Limits: DeepSeek, GLM and Kimi need a paid plan; Sign-up notes: Cloudflare account
- **Ollama local models**: Free allowance: Unlimited on your own machine; Limits: Bound by your VRAM and RAM; Ollama's cloud models are paid; Sign-up notes: No account for local models

## Step 3: three free offers from China-based providers

Most China-based platforms ask for a phone number and real-name ID checks; DeepSeek isn't free and is listed as a pay-as-you-go reference.

Allowances come from official docs; check each sign-up page for its phone and ID requirements.

- **ModelScope**: Free allowance: Free API-Inference, OpenAI-compatible; Limits: Points per call 0.5/1/2; 200 a day for logging in, 50 more for linking Aliyun (for now); Sign-up notes: Aliyun account link and real-name ID check
- **Zhipu BigModel**: Free allowance: GLM-4.7-Flash (200K) and three more Flash models; Limits: Also GLM-4-Flash-250414, GLM-4.6V-Flash, GLM-4.1V-Thinking-Flash; GLM-5.3-Flash is paid; Sign-up notes: BigModel account
- **Volcengine Ark**: Free allowance: 500k tokens per model for new users; Limits: One-off; activate the model service first; Sign-up notes: Real-name ID check after activation
- **DeepSeek API (paid reference)**: Free allowance: deepseek-flash input (cache miss) $0.15–0.30/M, output $0.6–1.2/M; Limits: Not free; half price off-peak; Sign-up notes: New-user credit and ID check not stated

## Step 4: connect them in OpenCode

1. Built-in free models: open OpenCode, run /models and pick one marked Free.
2. Providers already in the catalog (OpenRouter, Groq, DeepSeek and others): run /connect, choose the provider, enter its API key, then pick a model in /models. OpenRouter also reads OPENROUTER\_API\_KEY from the environment.
3. OpenAI-compatible providers such as NVIDIA NIM (integrate.api.nvidia.com/v1) or ModelScope: add a custom provider under providers in opencode.json with the openai-compatible package, its baseURL and the model IDs.
4. Local Ollama: run ollama serve and pull a model; OpenCode probes 127.0.0.1:11434 and lists it in /models with no account to connect.
5. To hide the built-in free models, set OPENCODE\_DISABLE\_FREE\_MODELS=1.

{{< ad >}}

## Step 5: pick a setup for how you work

- **Easy: built-in free models only**: No other sign-ups; rotate through /models and switch when one is removed or hits its limit. Good for trying OpenCode out.
- **Mixed: built-in, one free API and local**: Use the built-in models day to day, connect one of OpenRouter, Groq or a Zhipu Flash model as backup, and hand small edits to local Ollama to save hosted quota.
- **Quality first: pay-as-you-go, free as backup**: Make a pay-as-you-go API such as DeepSeek the main model and keep free tiers for minor jobs; the bill stays predictable and a vanished free model can't stall you.

## FAQ

- **Which models are free inside OpenCode?**: The official table listed 13 on 8 December 2026, all free for a limited time and only usable inside the OpenCode client — pick the ones marked Free in /models. The newest, SubQ Savant 1.4 Free, has its own daily request limit, and Tinsel Alpha Free is only offered in some regions. Models come and go, so check the list before relying on one.
- **What do I do when the built-in freebies run out?**: Add a permanently free API as a fallback: OpenRouter's :free models, NVIDIA NIM and the Groq free tier are rate-limited by requests or tokens but have no end date. For offline work, run Ollama locally.
- **Can I send company code to a free model?**: Better not. Some models retain data during the free period and your code or keys may feed training. Keep one paid pay-as-you-go API as a backstop for real work and never hand keys to a free tier.

## Caveats and open questions

> [!WARNING]
> **Stay within the rules**: We don't cover getting around rate limits, mass sign-ups or calling the free models from other tools; those can get an account or IP blocked.

- **Free models get pulled**: Every free model in OpenCode's table is marked limited-time; common reports say a given model stops being free after weeks or months.
- **Data retention**: Big Pickle, Tidepool Alpha, Seaglass Alpha, Iceman and Flint 40B retain data while free (Flint 40B for 30 days); Tinsel Alpha keeps data for 30 days and SubQ Savant 1.4 keeps requests for misuse review, though neither is used for training; keep company code, keys and personal data out.
- **403 and 429 errors**: Common reports: some network or data-centre IPs get a 403 on the built-in free models, and per-IP limits bring 429s sooner. Switch to another API or a local model when it happens.
- **Context may be shorter**: Common reports say some free variants have shorter context than the paid ones, so large-repo tasks can get cut off.
- **Not yet confirmed**: Not stated by the providers: whether OpenCode's built-in free models need an OpenCode sign-in, whether NVIDIA NIM asks for a phone check, and DeepSeek's new-user credit and ID check. The shorter-context reports above are also unconfirmed.
- **Negative OpenRouter balance**: OpenRouter says a negative balance returns 402 even on :free models.
- **Gemini and Cloud credit**: Google Cloud's $300 new-user credit can't pay for the Gemini API; usage beyond the free tier is billed separately.

- [Free Token Speed (token-speed-patrol)](https://john-walks-slow.github.io/token-speed-patrol/): A community project that uses GitHub Actions to test free models on OpenRouter, NIM, OpenCode and others on a schedule; not official, and not checked by us.

## Related on this site

- [Free AI API credits in 2026](/articles/free-ai-api-credits/): Nine model and search APIs: allowances, card checks and expiry.
- [Qwen4-Max and Hy4 Flash free endpoints](https://openrouter.ai/qwen/qwen4-max:free): 1M context, $0 API.
- [Flint 1.1 coding model, free](https://openrouter.ai/recursive/flint-v1.1): 262K context, $0 in and out.
- [TokenRouter free model route](https://www.tokenrouter.com/models/): DeepSeek V4.1 Flash and more for $0, no card.
- [WorkBuddy: DeepSeek V4.1 Flash free](https://www.workbuddy.ai/pricing/): Free for two weeks, 1–14 Dec, no credits used.
- [WorkBuddy: Hy4 Flash free](https://www.workbuddy.cn): A 16–30 Nov promotion, now ended; kept for reference.

## Sources

- [Console Models](https://opencode.ai/docs/console/models/): Free model list, limited-time notes, data retention and OPENCODE\_DISABLE\_FREE\_MODELS.
- [Providers](https://opencode.ai/docs/providers/): /connect, /models, custom OpenAI-compatible providers, Ollama discovery and OPENROUTER\_API\_KEY.
- [API Rate Limits](https://openrouter.ai/docs/api-reference/limits): \:free models at 20 a minute, 50 or 1,000 a day, and 402 on a negative balance.
- [Rate Limits](https://console.groq.com/docs/rate-limits): RPM, RPD, TPM and TPD per model on the Free plan.
- [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing): Which models have a free tier and how free-tier content is used.
- [build.nvidia.com FAQ](https://build.nvidia.com/faq): Free prototyping, 40 requests a minute and no card.
- [Workers AI pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/): 10,000 free Neurons a day and models that need a paid plan.
- [API-Inference limits](https://modelscope.cn/docs/model-service/API-Inference/limits): Points per call, daily grants and the Aliyun account link.
- [BigModel pricing](https://docs.bigmodel.cn/cn/guide/start/pricing): Free Flash models and which ones are paid.
- [Ark free inference quota](https://www.volcengine.com/docs/ark/free-inference-quota): 500k tokens per model for new users and how to activate.

