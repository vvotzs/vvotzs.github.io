---
title: '[全球]Freebuff：广告养活的免费编码代理，每天100Freebucks、免绑卡免Key'
url: freebuff-free-coding-agent
category: ai
link: https://freebuff.com/
domain: freebuff.com
brand: Freebuff
value: 免费（每日 100 Freebucks 额度，约顶 $20/月级编码代理）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Codebuff 团队 11 月 19 日上线的免费编码 agent：终端 / 桌面 / 手机 / 网页都能用，不用 API Key、不用信用卡，模型费用靠终端里的小广告买单，每天 100 Freebucks 次日太平洋时间零点重置
regions: '[全球] 完整模型清单覆盖25+国家；其他地区自动降级为limited mode'
kyc_level: none
start: ''
end: ''
conditions: 每天100 Freebucks，太平洋时间零点重置、不累积；完整模型清单只对25+国家开放，其他地区自动进limited mode（仅DeepSeek V4 Flash、每天6次1小时会话），挂VPN也会触发降级；终端里显示文字广告，官方说明消息、轨迹与文件可能用于广告定向，部分模型会用作训练（选择器有标注）；首次使用需登录一次。
steps:
- 终端执行 npm install -g freebuff（或从 freebuff.com 下桌面版）
- 首次运行登录一次，在 /model 里挑一个不标「训练」的模型
- 让它在小项目里做一件可验证的改代码任务
- 手机端或网页版接手同一线程继续，注意每天额度零点重置
risk: 代价是隐私：官方承认消息、轨迹与文件可能用于广告定向，部分模型会拿数据训练，涉密代码务必挑非训练模型或自带 Key；地区限制会让完整模型不可用；按小时费率烧额度，强模型几小时见底；新上线服务稳定性未知。
source_url: https://dev.to/ovulab/freebuff-try-a-free-ai-coding-agent-with-one-command-4fmo
source: Freebuff 官网（2026-11-20 实抓：$0 forever / no card / 广告承担成本）+ DEV 社区发布说明（2026-11-19，含 100 Freebucks 与地区降级规则）
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] Freebuff: an ad-funded free coding agent with 100 Freebucks a day, no card or API key'
value_en: Free ($0, with 100 Freebucks a day; comparable to a $20/month coding agent)
highlight_en: 'A free coding agent from the Codebuff team, launched on 19 November: terminal, desktop, mobile and web, with no API key and no credit card. Small text ads in the terminal pay for the models, and 100 Freebucks refill at midnight Pacific time.'
regions_en: '[Global] The full model list covers 25+ countries; elsewhere it drops to a limited mode'
conditions_en: 100 Freebucks a day, reset at midnight Pacific without carry-over; the full model list is for 25+ countries only, with others pushed into limited mode (DeepSeek V4 Flash only, six one-hour sessions a day) even behind a VPN; text ads appear in the terminal, the company says messages, traces and files may be used for ad targeting and some models for training (marked in the picker); sign in once to start.
risk_en: 'The price is privacy: the launch material admits messages, traces and files may feed ad targeting and some models train on data, so keep private code on a non-training model or your own key. Region limits can hide the best models, hourly rates drain the allowance quickly, and a brand-new service has no reliability record.'
body_en: The free tier from the Codebuff open-source agent team, launched on 19 November 2026. Its site calls it the 100% free coding agent, $0 forever with unlimited usage, no card and no credit watching, funded by text ads in the terminal. It runs as a CLI (npm install -g freebuff), desktop apps on macOS, Windows and Linux, iOS and Android and on the web, with threads stored in the cloud to continue across devices. Models include DeepSeek v4, MiMo 2.5 Pro, GLM 5.2 and MiniMax M3, Gemini 3.1 Flash Lite finds files and you can bring your own Claude key. The allowance is 100 Freebucks a day, reset at midnight Pacific without rollover, spent at hourly rates that heavy models can burn in a few hours.
steps_en:
- Install with npm install -g freebuff, or download the desktop app from freebuff.com
- Log in once, then open /model and pick a model without the training note
- Give it one verifiable change in a small project
- Continue the same thread from mobile or the web, remembering the daily reset
source_en: 'Freebuff official site (read 2026-11-20: $0 forever, no card, ads pay for models) plus the DEV Community launch write-up (2026-11-19, with the 100 Freebucks and region rules)'
---
Codebuff（开源agent框架）团队的免费档，2026-11-19发布。官网写「The 100% free coding agent，$0 forever, unlimited usage」，明确不用卡、不用盯credits，费用由终端里的文字广告承担。支持CLI（npm install -g freebuff）、macOS/Windows/Linux桌面版、iOS/Android与网页版，线程存在云端可跨设备接着跑。模型提供DeepSeek v4、MiMo 2.5 Pro、GLM 5.2、MiniMax M3，找文件用Gemini 3.1 Flash Lite，也支持BYOK自带Claude Key。免费额度每天100 Freebucks，太平洋时间零点重置、不结转；不同模型按小时费率烧额度，强模型几小时烧完。
