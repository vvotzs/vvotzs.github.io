---
title: '[全球]Prior Labs TabPFN-4-Plus免费API：每日500万计算Token，新号首14天月池2000万'
url: priorlabs-tabpfn-free-api
category: ai
link: https://priorlabs.ai/pricing
domain: priorlabs.ai
brand: Prior Labs
value: 每日500万计算Token，月池500万–2000万
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Prior Labs定价页Free档含最新TabPFN-4-Plus（含Thinking）与Python SDK/REST/MCP：每日500万计算Token，新账号前14天月度池2000万，之后每月500万，按UTC重置，超限直接429。
regions: '[全球] priorlabs.ai，注册建Key即可，Free档无需付费'
kyc_level: none
start: ''
end: ''
conditions: 注册Prior Labs账号并建API Key即可；额度按账号计，每日与每月双池，UTC零点与每月1日重置；免费额度用尽不转按量，直接429。
steps:
- 在priorlabs.ai注册账号，进入platform控制台
- 创建API Key，装tabpfn_client或直接调REST
- 调TabPFN-4-Plus（model_version="v4"），Thinking与预测共用Token池
- 在Usage页看每日/每月余量，到70%会收到提醒邮件
risk: 额度按计算量计，大数据集或高n_estimators很快用完；429后只能等重置，没有按量兜底；文档写明账号可能有自定义限额，实际以Usage页为准。
source: Prior Labs定价页（2026-12-06实读：Free档含TabPFN-4-Plus与Thinking、Python SDK/REST/MCP）+ 官方文档docs.priorlabs.ai/api/metering（每日500万、新号前14天月度池2000万、之后500万、UTC重置、429、70%提醒）
last_verified: '2026-12-06'
verified: true
draft: false
title_en: '[Global] Prior Labs TabPFN-4-Plus: 5M free tokens daily (new accounts get 20M for 14 days)'
value_en: 5M compute tokens a day, 5M-20M monthly pool
highlight_en: 'Prior Labs'' Free plan includes the latest TabPFN-4-Plus with Thinking, the Python SDK, REST API and MCP: 5 million compute tokens a day, a 20 million monthly pool for the first 14 days on a new account and 5 million a month after that, resetting on UTC, with HTTP 429 when you exceed either budget.'
regions_en: '[Global] priorlabs.ai, sign up and create an API key; the Free plan needs no payment'
conditions_en: Register a Prior Labs account and create an API key; limits are per account, daily and monthly, resetting at midnight UTC and on the 1st; running out does not switch to paid usage, it returns 429.
risk_en: Tokens measure computation, so large datasets or high n_estimators burn them fast; after a 429 you can only wait for the reset; the docs say accounts may have custom limits, so the Usage page is authoritative.
body_en: 'Prior Labs'' metering docs: predictions and Thinking fits draw on the same daily and monthly token budgets, and TabPFN-4 standard predictions share the pool with Thinking. Defaults are 5,000,000 tokens a day (midnight UTC) and 5,000,000 a month; a new standard account gets a 20,000,000 monthly pool for the first 14 days, then 5,000,000, with tokens already used that month still counting. The estimated cost is reserved up front and the unused part returned, the minimum is 10,000 tokens per operation, and exceeding either remaining budget returns HTTP 429 with the reset time; a warning email goes out at 70%. The Free plan covers TabPFN-4-Plus with Thinking, the Python SDK, REST API and MCP.'
steps_en:
- Register at priorlabs.ai and open the platform console
- Create an API key and install tabpfn_client or call the REST API
- Call TabPFN-4-Plus with model_version="v4"; Thinking shares the same token pool
- Watch daily and monthly usage on the Usage page; a warning email arrives at 70%
source_en: 'Prior Labs pricing page (read 6 December 2026: Free plan includes TabPFN-4-Plus with Thinking, Python SDK, REST API and MCP) plus the official metering docs at docs.priorlabs.ai/api/metering (5M daily, 20M monthly pool for the first 14 days, then 5M, UTC reset, 429, 70% warning)'
brand_en: Prior Labs
---
官方计量文档：预测与Thinking共用同一份每日/每月Token预算，TabPFN-4标准预测与Thinking吃同一个池。默认每日500万计算Token（UTC零点重置）、每月500万；新标准账号前14天月度池2000万，之后回落500万，当月已用继续计入。预估费用先占用预算、结算多退，单次最低1万Token；超出任一剩余预算即返回HTTP 429并注明重置时间，用量到70%发提醒邮件。Free档可用TabPFN-4-Plus（含Thinking）、Python SDK、REST API与MCP。
