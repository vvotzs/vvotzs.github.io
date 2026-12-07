#!/usr/bin/env python3
"""羊毛情报局 — 界面文案（中英成对维护，构建时按页面语言取一侧）。

界面文案全部以 (中文, English) 成对存放，build_site.py 渲染 `/` 时只取中文、
渲染 `/en/` 时只取英文（经 `bi()` / `ui()`），页面里只有一份 DOM，不再成对内联。
优惠条目本身的英文放在 data/deals_en.json（与 deals.json 用 id 对应）。
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN_DATA = ROOT / "data" / "deals_en.json"

# 界面文案：key -> (中文, English)
U: dict[str, tuple[str, str]] = {
    # 品牌 / 顶栏
    "brand": ("羊毛情报局", "Deal Hunter"),
    "brand_sub": ("全球优惠 · 每日核验", "Global deals · verified daily"),
    "brand_aria": ("羊毛情报局 首页", "Deal Hunter home"),
    # 顶栏右上角：「实操指南 / Guides」胶囊（2026-12-03 换掉 Blogger 徽标与 Sendwave 挂件，
    # 文案与 aria 见文件下方 top_guides / top_guides_aria）
    "search_open": ("搜索优惠、可用地区、类别…", "Search deals, regions, categories…"),
    "search_open_aria": ("搜索优惠、可用地区、类别", "Search deals, regions and categories"),
    "stat_active": ("进行中", "Live"),
    # 顶栏胶囊只数 status=active；7 天内到期的那批单独算在「即将截止」里，
    # 悬停 / 读屏能看到这个口径，三个数字相加才等于全站条目数。
    "stat_active_hint": ("含 {d} 天内即将截止的 {n} 条", "Includes the {n} ending within {d} days"),
    "stat_expiring": ("即将截止", "Ending"),
    "stat_archived": ("已归档", "Archived"),
    # 胶囊组正下方那行 10px 小字：说明站内排序是 AI 综合打分的结果（不另起区块）
    "stat_rank_note": ("排序由 AI 综合打分生成", "Ranked by AI scoring"),
    # 桌面端（≥769）同一句说明改挂在首屏更新时间之后；手机仍用上面那行小字
    "hero_rank_note": ("· AI 综合打分排序", "· AI-ranked"),
    "lang_switch": ("EN", "中文"),
    "lang_switch_aria": ("切换为英文版", "Switch to Chinese"),
    # 首屏
    "hero_h1": ("羊毛情报局•全球免费资源与优惠情报", "Deal Hunter"),
    "hero_tag": ("AI·云·eSIM·海外卡羊毛",
                 "AI, cloud, eSIM & card deals"),
    # 首屏行内的 Telegram 群徽标是纯 SVG 图形（无可见文字），文案只用在 aria-label / title 上
    # （复用下面的 submit_tg_aria），不再需要长短两种可见写法。
    "updated": ("北京时间 {t} 更新", "Updated {t} (UTC+8)"),
    "updated_short": ("{t} 更新", "Updated {t}"),
    # 右侧滑轨（英文控制在 2–5 字母，避免撑宽 38px 的手机滑轨）
    "nav_hot": ("发现", "Trend"),
    "nav_ai": ("AI", "AI"),
    "nav_crypto": ("币", "Coin"),
    "nav_bank": ("卡", "Card"),
    "nav_cloud": ("云", "VPS"),
    "nav_esim": ("eSIM", "eSIM"),
    "nav_software": ("软件", "App"),
    "nav_archive": ("归档", "Old"),
    "nav_top": ("顶部", "Top"),
    "nav_aria": ("分区导航", "Section navigation"),
    # 滑轨正上方的投稿按钮（原生弹窗）
    "nav_submit": ("投稿", "Submit"),
    "nav_submit_aria": ("投稿优惠情报，打开投稿表单", "Submit a deal — open the submission form"),
    # 投稿弹窗（Gmail 写信风格：横线分行，左标签右输入）
    "submit_title": ("投稿/反馈", "Submit/Report"),
    "submit_aria": ("投稿优惠情报", "Submit a deal"),
    # 弹窗顶部的二选一开关：投稿（默认）/ 失效反馈。英文侧同样压在一个胶囊里，不折行。
    "submit_mode_submit": ("投稿", "Submit"),
    "submit_mode_report": ("反馈", "Report"),
    "submit_mode_aria": ("选择提交类型：投稿或反馈", "Choose what to send: a deal or an expired report"),
    "submit_name": ("名称", "Name"),
    "submit_ph_name": ("优惠名称", "Deal name"),
    "submit_link": ("链接", "Link"),
    "submit_ph_link": ("https:// 活动或来源链接", "https:// offer or source link"),
    "submit_region": ("地区", "Region"),
    "submit_ph_region": ("全球/美区/英区/日区/韩区", "Global / US / UK / JP / KR"),
    "submit_ph_notes": ("亮点与门槛说明（选填）…", "Highlights & requirements (optional)…"),
    # 失效反馈模式：占位与错误提示改成「哪条失效了、为什么」，说明框问失效现象。
    "submit_ph_name_report": ("失效的活动名称", "Deal that stopped working"),
    "submit_ph_link_report": ("活动页或站内链接", "Offer page or site link"),
    "submit_ph_notes_report": ("失效情况：页面 404/活动已结束/接口报错…",
                               "What went wrong: 404, campaign ended, API error…"),
    "submit_need_name_report": ("请填写失效的活动名称", "Please name the deal that stopped working"),
    "submit_need_link_report": ("请填写活动页或站内链接", "Please add the offer or site link"),
    "submit_notes_aria": ("亮点与门槛说明", "Highlights and requirements"),
    "submit_notes_aria_report": ("失效情况说明", "What went wrong"),
    "submit_tg": ("交流群", "Group"),
    "submit_tg_aria": ("加入 Telegram 交流群", "Join the Telegram group"),
    "submit_send": ("提交", "Send"),
    "submit_need_name": ("请填写优惠名称", "Please add a deal name"),
    "submit_need_link": ("请填写活动或来源链接", "Please add an offer or source link"),
    "submit_failed": ("没发出去，检查网络再试一次", "Couldn't send — check your connection and try again"),
    "submit_wait": ("刚提交过，请等几秒再试", "Just sent — please wait a few seconds"),
    "submit_success": ("已收到！核验后会尽快收录 ✨", "Received! We'll verify and list it soon."),
    "submit_success_report": ("已收到反馈，我们会尽快核实 ✨", "Report received — we'll verify it shortly."),
    "submit_again": ("再投一条", "Submit another"),
    # 热榜 tab / 分区标题与说明
    "tab_fresh": ("最新收录", "New"),
    "tab_rank": ("高价值榜", "Top"),
    "tab_closing": ("即将截止", "Closing"),
    "tab_lottery": ("抽奖", "Prizes"),
    "tab_fresh_long": ("最新收录", "New"),
    "tab_rank_long": ("高价值榜", "Top value"),
    "tab_closing_long": ("即将截止", "Closing soon"),
    "tab_lottery_long": ("抽奖/高上限", "Lotteries"),
    "hot_aria": ("热榜", "Leaderboards"),
    "mod_fresh": ("最新收录", "Just added"),
    "mod_fresh_desc": ("最近 {h} 小时最新收录、且仍在进行的优惠，按收录时间倒序。点一条即可跳到分类里的完整详情。",
                       "Added in the last {h} hours and still live, newest first. Tap one to jump to its full details."),
    "mod_rank": ("高价值榜", "Top value"),
    "mod_rank_desc": ("按可预期到手金额排序（抽奖类按期望值折算），先挑最值钱的。",
                      "Ranked by expected cash value (lotteries by expected value, not the headline cap)."),
    "mod_closing": ("即将截止", "Closing soon"),
    # 「即将截止」的口径说明：tab 上的 ⓘ 点开就是这个（也留在分区头里给搜索引擎与读屏）。
    "closing_info": ("{d} 天内到期的排最前，不足 {n} 条时用 {w} 天内的补足；tab 上那颗小日历里的数字就是这批用到的窗口天数（这批约 {w} 天）；顶栏数字只数 {d} 天内。",
                     "{d}-day deals come first, filled to {n} from the {w}-day window; the number in the little calendar at the tab is the window this batch used (about {w} days); the top-bar number counts {d}-day deals only."),
    # tab 上迷你日历里印的窗口天数：{d} 或 {w}（中英文同一个写法，不带单位）。
    "closing_badge_d": ("{d}", "{d}"),
    "closing_badge_w": ("{w}", "{w}"),
    "closing_info_aria": ("即将截止的排序与计数口径（这批用到 {n} 天窗口）",
                          "How closing-soon deals are ranked (this batch uses the {n}-day window)"),
    "mod_lottery": ("抽奖/高上限", "Lotteries & high caps"),
    "mod_lottery_desc": ("上限很高、到手看运气的抽奖与阶梯任务，按上限金额排序，别按上限做预算。",
                         "High headline caps where the payout is luck-based; ranked by cap — don't budget on it."),
    "mod_ai": ("AI 工具大全", "AI Tools & Credits"),
    "mod_ai_desc": ("ChatGPT、Gemini、Claude、Copilot、Cursor 等免费额度与限时赠送，含学生专属。",
                    "Free tiers, credits and student plans for ChatGPT, Gemini, Claude, Copilot, Cursor and more."),
    "mod_crypto": ("Crypto 空投与积分", "Crypto Airdrops & Points"),
    "mod_crypto_desc": ("交易所新人奖励、任务空投与积分计划；奖励多为返佣券或代币，注意可提现条件。",
                        "Exchange sign-up rewards, quest airdrops and points programs; most pay in fee vouchers or tokens — check withdrawal terms."),
    "mod_bank": ("海外银行·U卡·跨境汇款", "Global Banks, Cards & Transfers"),
    "mod_bank_desc": ("开户奖励、虚拟卡返现、可双向叠加的邀请奖励（Wise/Sendwave/Taptap Send/Remitly 等）。",
                      "Account bonuses, virtual-card cashback and two-sided referral rewards (Wise / Sendwave / Taptap Send / Remitly)."),
    "mod_cloud": ("全球 VPS · 云 · 域名", "Global VPS, Cloud & Domains"),
    "mod_cloud_desc": ("永久免费实例、新人体验金、VPS 折扣与免费域名，部署前先看清到期、回收与绑卡验证规则。",
                       "Always-free instances, trial credits, VPS deals and free domains; check expiry, reclamation and card-verification rules first."),
    "mod_esim": ("全球 eSIM 指南", "Global eSIM Guide"),
    "mod_esim_desc": ("免费试用与首单折扣，每条都标出可用国家或地区与注册限制——先试网，再买大套餐。",
                      "Free trials and first-order discounts, each with its usable countries and sign-up limits — test the network before buying a big plan."),
    "mod_software": ("软件与数字服务", "Software & Digital Services"),
    "mod_software_desc": ("学生免费计划、开发者礼包、订阅折扣与其他数字服务优惠。",
                          "Student plans, developer packs, subscription deals and other digital services."),
    "mod_archive": ("怀旧小屋·已结束活动", "Nostalgia Corner · Ended offers"),
    "mod_archive_desc": ("已过期活动全部保留供查档，可按截止时间翻看历史优惠。",
                         "Every expired offer is kept for reference, latest end date first."),
    "mod_empty": ("该分类暂无符合条件的优惠", "No offers match here yet"),
    # 首页每个分类只内联前 25 条，其余走分类目录页；锚文本里带分类名（头部关键词），
    # 既是给读者的去路，也是给分类页的一条站内锚文本。英文页不得出现中文。
    # 2026-12-02 同行排版 + 当晚二次调整：句尾不再带「·」（Zov：中间那个点删掉），
    # 前缀与「分类名 →」之间只靠空格分隔；手机端两者各占一行、各自居中。
    "see_all_pre": ("查看全部 {n} 条", "View all {n}"),
    "see_all_aria": ("打开分类页：{name}", "Open the {name} category page"),
    # 板块全库条数超过首页内联上限时，把「没展开的条数」直接写进同一颗胶囊：
    # 「还有 56 条没展开 · 查看全部 80 条 →」。窄屏要单行，所以这句不带分类名（分类名留在 aria 里）。
    "see_all_n": ("查看全部 {n} 条 →", "View all {n} →"),
    # 归档区超过内联上限时的一句说明（当前只有 4 条过期活动，平时不出现）
    "pager_prev": ("上一页", "Previous page"),
    "pager_next": ("下一页", "Next page"),
    # 卡片
    "see_official": ("见官方活动页", "See the official offer page"),
    "detail_open": ("详情", "Details"),
    "detail_expand": ("展开详情", "Expand details"),
    "detail_collapse": ("收起详情", "Collapse details"),
    "go_full": ("原文", "Source"),
    "go_short": ("原文", "Source"),
    "go_aria": ("原文链接", "Open the source link"),
    "go_official_full": ("官网", "Official"),
    "go_official_short": ("官网", "Official"),
    "go_official_aria": ("官网活动页", "Open the official offer page"),
    "actual_value": ("实际价值", "Actual value"),
    # 勾号不再用字符：改由 3D 蓝盾 SVG 承担（见 build_site.icon3d），文字只留语义
    "verified": ("已核验", "Verified"),
    "unverified": ("待核实", "Unverified"),
    "f_what": ("优惠内容", "What you get"),
    "cf_full": ("全文", "Full"),
    "cf_foot": ("羊毛情报局", "Deal Hunter"),
    "f_conditions": ("参与条件", "Conditions"),
    "f_regions": ("适用地区", "Regions"),
    "f_period": ("开始及截止时间", "Starts & ends"),
    "f_steps": ("参与步骤", "Steps"),
    "dp_how": ("怎么参与", "How to join"),
    "dp_req": ("前提条件", "Requirements"),
    "dp_elig_aria": ("参与资格", "Eligibility"),
    "f_link": ("官方活动链接", "Official link"),
    # 「官方活动链接」那一行：网址本身改成点按复制（2026-11-23），这三个是它的无障碍名与吐司文案
    "url_copy_aria": ("点按复制官方活动链接", "Tap to copy the official link"),
    "copy_done": ("已复制链接", "Link copied"),
    "copy_manual": ("请长按网址复制", "Press and hold the link to copy"),
    "f_source": ("来源", "Source"),
    "f_last_verified": ("最后验证", "Last verified"),
    "f_added": ("收录", "Added"),
    "not_announced": ("官方未公布", "Not announced"),
    "ongoing_not_announced": ("长期/官方未公布", "Ongoing / not announced"),
    "ongoing": ("长期有效", "Ongoing"),
    # 展开卡 / 详情页的「开始至截止」三列块：中列连词、右列无截止日期时的两种说明
    "pd_to": ("至", "to"),
    "pd_ongoing": ("长期", "Ongoing"),
    "pd_tbd": ("未公布", "TBD"),
    "ended_word": ("已结束", "Ended"),
    "ends_today": ("今天截止", "Ends today"),
    "ends_tomorrow": ("明天截止", "Ends tomorrow"),
    # 搜索与筛选
    "modal_title": ("搜索与筛选", "Search & filter"),
    "modal_aria": ("搜索与筛选", "Search and filter"),
    "close": ("关闭", "Close"),
    "search_field_aria": ("搜索优惠", "Search deals"),
    "search_ph": ("搜活动、品牌、国家，如 eSIM",
                  "Search offers, brands or countries"),
    "f_time": ("时间", "Time"),
    "time_all": ("全部", "All"),
    "time_24h": ("24h", "24h"),
    "time_48h": ("48h", "48h"),
    "time_7d": ("7天", "7d"),
    "time_past": ("7天前", "Older"),
    "f_sort": ("排序", "Sort"),
    "sort_value": ("价值", "Value"),
    "sort_new": ("最新", "New"),
    "sort_end": ("截止", "Ending"),
    "f_cat": ("类别", "Type"),
    "all": ("全部", "All"),
    "cat_ai": ("AI", "AI"),
    "cat_crypto": ("币", "Crypto"),
    "cat_bank": ("银行卡", "Banks"),
    "cat_cloud": ("云", "Cloud"),
    "cat_esim": ("eSIM", "eSIM"),
    "cat_software": ("软件", "Software"),
    "f_cost": ("门槛", "Entry"),
    "f_verify": ("核验", "Status"),
    "match_before": ("匹配 ", ""),
    "match_after": (" 条", ""),
    "match_after_en": ("", " matching"),
    "reset": ("重置", "Reset"),
    "done": ("完成", "Done"),
    # 搜索索引没拉下来时的轻提示 + 重试（断网 / 404 后不会永久锁死）
    "idx_fail": ("搜索索引没加载出来，先只搜本页卡片",
                 "Search index did not load — searching this page only"),
    "idx_retry": ("重试", "Retry"),
    # 单条独立详情页（/d/<id>/ 与 /en/d/<id>/）
    "dp_back": ("首页", "Home"),
    "dp_back_aria": ("返回羊毛情报局首页", "Back to the Deal Hunter home page"),
    "dp_crumb_aria": ("面包屑", "Breadcrumb"),
    "dp_crumb_home": ("首页", "Home"),
    "dp_switch_aria": ("查看这一条的英文版", "Read this deal in English"),
    # 合规页（about / privacy / disclosure）用「这一页」而不是「这一条」
    "page_switch_aria": ("查看这一页的英文版", "Read this page in English"),
    "page_switch_aria_zh": ("查看这一页的中文版", "Read this page in Chinese"),
    "dp_switch_aria_zh": ("查看这一条的中文版", "Read this deal in Chinese"),
    "dp_switch": ("EN", "中文"),
    "dp_status_active": ("进行中", "Live"),
    "dp_status_soon": ("即将截止", "Ending soon"),
    "dp_status_expired": ("已结束 · 归档", "Ended · archived"),
    "dp_archived": (
        "已归档：活动已于{d}结束，本页内容仅作查档参考，官方入口可能已失效。",
        "Archived: this offer ended on {d}. Details are kept for reference and the official page may no longer work.",
    ),
    "dp_facts_status": ("状态", "Status"),
    "dp_facts_deadline": ("截止时间", "Deadline"),
    "dp_facts_period": ("活动时间", "Period"),
    "dp_facts_check": ("核验状态", "Verification"),
    "dp_facts_cost": ("参与门槛", "Requirement"),
    "dp_facts_value": ("实际价值", "Actual value"),
    "dp_highlight": ("亮点", "Highlight"),
    "dp_copy_link": ("复制链接", "Copy link"),
    "dp_unconfirmed": ("未确认", "Unconfirmed"),
    "dp_from": ("{d} 起", "From {d}"),
    "dp_risk": ("风险提示", "Watch out"),
    "dp_content": ("优惠内容", "What you get"),
    "dp_eligibility": ("参与资格", "Eligibility"),
    "dp_source_block": ("来源与核验", "Source & verification"),
    "dp_official": ("前往官方活动页", "Open the official offer"),
    "dp_source_post": ("来源原帖", "Source post"),
    "dp_more": ("相关推荐", "Related deals"),
    "dp_more_all": ("查看全部优惠", "Browse all deals"),
    "dp_permalink": ("详情页", "Detail page"),
    # 首页 220 个「详情页 ↗」链向不同条目，读屏 / 搜索却念成同一句：
    # 给每条带上标题做 aria-label，可见文字保持简洁不变。
    "dp_permalink_aria": ("{t} · 详情页", "{t} · detail page"),
    "dp_link_aria": ("在新标签页打开", "opens in a new tab"),
    "dp_related_aria": ("相关推荐", "Related deals"),
    # 分类目录页（/category/<slug>/ 与 /en/category/<slug>/）
    "cat_count": ("{n} 条进行中的优惠", "{n} live offers"),
    "cat_sort_note": ("分区内按 AI 综合打分排序", "Ranked by AI scoring within each section"),
    "cat_other": ("浏览其他分类", "Browse other categories"),
    "cat_aria": ("分类目录", "Category contents"),
    "cat_all_home": ("首页看全部优惠", "All deals on the home page"),
    "cat_empty": ("该分类暂无进行中的优惠", "No live offers in this category yet"),
    "cat_archive_note": ("该分类另有 {n} 条已结束活动，仍保留在归档里可随时回查。",
                         "{n} ended offers from this category are kept in the archive."),
    "cat_archive_link": ("查看归档", "Open the archive"),
    "cat_open": ("查看该分类全部优惠", "Browse this category"),
    "cat_switch_aria": ("查看这一分类的英文版", "Read this category in English"),
    "cat_switch_aria_zh": ("查看这一分类的中文版", "Read this category in Chinese"),
    # 分类页 2026-12-01 增量：H2 子主题分区 + 底部 FAQ + 最近收录
    "cat_faq_h2": ("常见问题", "Frequently asked questions"),
    "cat_latest_h2": ("最近收录", "Latest additions"),
    "cat_latest_note": ("最近更新的几条，按收录时间排；完整历史在归档页。",
                        "The newest entries by the date we added them; the full history lives in the archive."),
    "cat_jump": ("跳到", "Jump to"),
    # 常青指南页 /guides/<slug>/（2026-12-03 起）：与分类页同一套外壳与胶囊语言
    "gd_crumb": ("2026 免费 eSIM 盘点", "Free eSIM trials 2026"),
    "gd_switch_aria": ("查看这份指南的英文版", "Read this guide in English"),
    "gd_switch_aria_zh": ("查看这份指南的中文版", "Read this guide in Chinese"),
    "gd_updated": ("最后核验 {d}", "Last verified {d}"),
    "gd_count": ("{n} 条在效免费 eSIM", "{n} live free eSIM offers"),
    "gd_detail": ("站内详情页", "Detail page"),
    "gd_cn": ("大陆可用", "CN OK"),
    "gd_cn_no": ("不可用", "No"),
    "gd_cn_ended": ("12/4 起停用", "Off from 4 Dec"),
    "gd_note_label": ("提醒", "Watch out"),
    "gd_cta_cat": ("看全部 eSIM 优惠", "All eSIM deals"),
    "gd_cta_archive": ("已结束的免费 eSIM", "Ended free eSIMs"),
    "gd_cta_home": ("回首页", "Home"),
    "gd_toc": ("本文目录", "Contents"),
    "gd_src_label": ("来源：", "Sources: "),
    # 指南汇总页 /guides/ 与 /en/guides/（2026-12-03 新增）：全部常青指南的父级页面
    "gi_crumb": ("实操指南", "Guides"),
    "gi_kicker": ("常青指南 · 2026", "EVERGREEN GUIDES · 2026"),
    "gi_title": (
        "实操指南与避坑攻略：AI 额度、云服务、eSIM 与返现怎么领 · 羊毛情报局",
        "Verified Guides: AI Credits, Free Cloud Tiers, eSIM & Cashback · Deal Hunter",
    ),
    # 2026-12-05 用户：描述覆盖现有全部专题（AI、云与托管、eSIM 流量、汇款返现、软件限免）
    "gi_desc": (
        "羊毛情报局的全部实操指南：AI 订阅与免费 API 额度、AWS 等云服务与终身免费托管、"
        "免费 eSIM 与流量、汇款与充值返现、软件限免。每篇按官方页面核验，写清额度、门槛、失败原因与替代方案。",
        "Every Deal Hunter playbook: AI subscriptions and free API credits, free cloud tiers and hosting, "
        "free eSIM data, remittance and top-up cashback, and software giveaways, each checked against official pages.",
    ),
    "gi_h1": ("实操指南与避坑攻略", "Verified Guides & Playbooks"),
    "gi_lead": (
        "挑一篇你手上正要做的，点进去照做即可。",
        "Pick the one you need and follow along.",
    ),
    "gi_count": ("{n} 篇实操指南 · 逐条核验", "{n} playbooks, each verified line by line"),
    "gi_read": ("阅读全文", "Read the guide"),
    "gi_aria": ("实操指南列表", "Guide list"),
    "gi_note": (
        "金额、门槛与规则随时会变：每篇正文都写了最后核验日，动手前再看一眼官方页面。",
        "Amounts, limits and rules move: every guide carries the date it was last verified, so check "
        "the official page once more before you act.",
    ),
    "gi_cta_home": ("回首页看全部优惠", "Back to live offers"),
    "gi_cta_archive": ("怀旧小屋·已结束", "Archive · Ended offers"),
    "gi_switch_aria": ("查看指南汇总页的英文版", "Read the guides index in English"),
    "gi_switch_aria_zh": ("查看指南汇总页的中文版", "Read the guides index in Chinese"),
    # 顶栏右上角的「实操指南」胶囊（2026-12-03 换掉 Blogger 徽标）
    "top_guides": ("实操指南", "Guides"),
    # 手机端顶栏只放这颗短胶囊（顶栏一行放不下「实操指南」四个字 + 站名 + 搜索 + 两颗统计胶囊）
    "top_guides_short": ("指南", "Guides"),
    "top_guides_aria": (
        "打开实操指南汇总页：全部常青攻略",
        "Open the guides: all evergreen playbooks",
    ),
    # 归档列表页（/archive/ 与 /en/archive/）：全部已结束条目按截止时间倒序
    "archive_title": ("怀旧小屋·已结束活动：历史优惠、开户奖励与免费额度查档",
                      "Nostalgia Corner · Ended offers: past bonuses, credits and freebies"),
    "archive_desc": (
        "羊毛情报局归档页：全部已结束的活动按截止时间倒序排列，含免费 AI 额度、Crypto 空投、"
        "海外银行开户奖励、跨境汇款、免费 VPS 与 eSIM 流量。点进任意一条可看参与门槛、适用地区与"
        "领取步骤；每条都保留独立详情页，当年发出去的链接仍能打开，长期供查档。",
        "Every ended offer on Deal Hunter, newest deadlines first: free AI credits, crypto airdrops, "
        "bank bonuses, VPS and eSIM data, each with its own detail page.",
    ),
    "archive_h1": ("怀旧小屋·已结束活动", "Nostalgia Corner · Ended offers"),
    "archive_lead": (
        "全部已结束的优惠按截止时间倒序排在下面，共 {n} 条。点进任意一条即可查看完整门槛、适用地区与"
        "替代方案；每条都有独立详情页，当年发出去的链接仍能打开。",
        "Every ended offer below, newest deadline first — {n} in total. Open any entry for its full "
        "requirements, regions and alternatives; each keeps its own detail page, so older links still work.",
    ),
    "archive_count": ("{n} 条已结束的活动", "{n} ended offers"),
    "archive_sort_note": ("按截止 / 归档时间倒序", "Newest endings first"),
    "archive_aria": ("归档列表", "Archive list"),
    "archive_switch_aria": ("查看归档页的英文版", "Read the archive in English"),
    "archive_switch_aria_zh": ("查看归档页的中文版", "Read the archive in Chinese"),
    "archive_home_link": ("回首页看正在进行中的优惠", "Back to live offers on the home page"),
    # 首页归档区底部的「查看全部」链接（/archive/ 上线后不再是一句死说明）
    "archive_see_all": ("查看全部 {n} 条归档 →", "View all {n} archived →"),
    "archive_see_all_aria": ("打开归档页：全部 {n} 条已结束活动",
                             "Open the archive: all {n} ended offers"),
    # 已归档详情页顶部的「替代优惠」模块
    "alt_head": ("该活动已结束，推荐查看同类最新替代优惠",
                 "This offer has ended — check out active alternatives in the same category"),
    "alt_aria": ("同类替代优惠", "Alternative offers in the same category"),
    "dp_deadline_left": ("{d}截止 · 剩{n}天", "Ends {d} · {n} days left"),
    "dp_deadline_only": ("{d}截止", "Ends {d}"),
    "dp_deadline_ended": ("已于{d}结束", "Ended {d}"),
    # 页脚
    "foot_brand": ("羊毛情报局©{y}", "Deal Hunter © {y}"),
    "foot_updated": ("更新 {t}", "Updated {t}"),
    "foot_top": ("回到顶部 ↑", "Back to top ↑"),
    # 页脚只加这三个词，不做免责长句（Jun 的偏好：页脚保持紧凑）
    "legal_about": ("关于", "About"),
    "legal_privacy": ("隐私", "Privacy"),
    "legal_disclosure": ("披露", "Disclosure"),
    "legal_aria": ("站点信息", "Site information"),
    "legal_updated": ("最后更新 {d}", "Last updated {d}"),
    "legal_nav_aria": ("站点信息页面", "Site information pages"),
    # 页脚 Cookie 设置按钮（点开同意面板）与推广 / 返佣小标
    "cookie_settings": ("Cookie 设置", "Cookie Settings"),
    "cookie_settings_aria": ("打开 Cookie 设置，管理统计与广告同意", "Open Cookie Settings to manage analytics and ads consent"),
    "aff_badge": ("aff", "aff"),
    "aff_badge_full": ("aff 链接", "Affiliate link"),
    "aff_note": (
        "本条目含 aff 链接；通过它注册或下单不会增加你的费用。",
        "This entry contains an affiliate link. Using it costs you nothing extra.",
    ),
}

# 参与门槛：数据里存中文原值（筛选按钮 data-value 也用它），展示时按语言取标签
COST_EN = {
    "真正免费": "Free",
    "免费试用": "Free trial",
    "需要充值": "Deposit req.",
    "需要交易量": "Volume req.",
    "需要邀请条件": "Referral req.",
}

# 类别标签（详情面板徽标 / 搜索索引）
CAT_EN = {
    "ai": ("AI Tools & Credits", "AI tools credits artificial intelligence free tiers"),
    "crypto": ("Crypto Airdrops & Points", "Crypto airdrops points tokens cryptocurrency"),
    "bank": ("Global Banks, Cards & Transfers", "bank card remittance transfer overseas global"),
    "cloud": ("Global VPS, Cloud & Domains", "cloud VPS hosting server credits free domain domains"),
    "esim": ("Global eSIM Guide", "eSIM data plan roaming guide"),
    "software": ("Software & Digital Services", "software digital services student"),
}

# 分类目录页文案：每个分类一份独立标题 / 导语 / meta description（中英各一）。
# 英文元数据只用于 /en/category/<slug>/，不得出现中文（check_en_pages 会扫）。
# desc 就是那一页的 meta description：中文≥120 字、英文≥120 字符，各自独立不靠拼接。
CATEGORY_PAGE: dict[str, dict[str, tuple[str, str]]] = {
    "ai": {
        "h1": ("AI 工具免费额度与优惠大全", "Free AI Credits and AI Tool Deals"),
        "title": ("AI 工具免费额度与优惠大全：ChatGPT、Claude、Cursor 免费 Credits · 羊毛情报局",
                  "Free AI credits & AI tool deals: ChatGPT, Claude, Cursor · Deal Hunter"),
        "lead": (
            "AI 工具大全收录 ChatGPT、Gemini、Claude、Cursor、Copilot 等 AI 工具与智能代理的免费额度、学生优惠"
            "和限时折扣，逐条核验后收录，标清实际到手价值、可用地区与截止时间。",
            "AI Tools & Credits collects free tiers, student plans and limited-time discounts for ChatGPT, Gemini, "
            "Claude, Cursor, Copilot and other AI tools and agents — each one verified, with expected value, "
            "region and deadline.",
        ),
        "desc": (
            "AI 工具大全：ChatGPT、Gemini、Claude、Cursor、Copilot 等 AI 工具与智能代理的免费额度、学生优惠和"
            "限时折扣，逐条核验后收录，标清实际到手价值、可用地区与截止时间，"
            "涵盖 API 额度、订阅减免与新品首发活动。",
            "AI Tools & Credits: free tiers, student plans and discounts for ChatGPT, Gemini, Claude, Cursor and "
            "Copilot, each verified with value and deadline.",
        ),
    },
    "bank": {
        # 2026-12-03：bank 定成业务小节（2026-12-04 起 5 节：开户奖励（含券商）/ 钱包与支付 /
        # 跨境汇款 / 积分返现 / 更多），H1、title、lead、desc 里把「券商与投资」「数字钱包」
        # 一起写进去；句式仍是「关键词 + · 羊毛情报局」，不再出现「优惠大全」。
        "h1": ("海外银行开户奖励、券商与投资、数字钱包与 Cashback 返利 · 跨境汇款",
               "Bank Bonuses, Brokerage, Digital Wallets and Card Cashback · Transfers"),
        "title": ("海外银行开户奖励、券商投资、数字钱包返利与跨境汇款 · 羊毛情报局",
                  "Bank Bonuses, Brokerage, Wallets & Cashback · Deal Hunter"),
        "lead": (
            "海外银行·U卡·跨境汇款收录开户奖励、券商与投资账户开户礼、数字钱包与虚拟卡（U 卡）返现、"
            "返利平台与信用卡开卡礼，以及 Wise、Remitly、Taptap Send、Sendwave 等汇款通道，"
            "写清入金门槛、留存期与到账时间。",
            "Global Banks, Cards & Transfers collects account bonuses, brokerage and investing bonuses, "
            "digital wallet and virtual-card cashback, cashback portals, credit card sign-up offers and "
            "transfer routes such as Wise, Remitly, Taptap Send and Sendwave — with deposit thresholds, "
            "holding periods and payout timing.",
        ),
        "desc": (
            "海外银行·U卡·跨境汇款：开户奖励、券商与投资账户开户礼、数字钱包与虚拟卡（U 卡）返现、"
            "返利平台与信用卡开卡礼、跨境汇款首笔优惠，含 Wise、Remitly、Taptap Send、Sendwave 等通道，"
            "写清入金门槛、留存期与到账时间。每条都注明是否需要美国/英国/德国等区服身份与税号。",
            "Global Banks, Cards & Transfers: account bonuses, brokerage bonuses, digital wallet and card "
            "cashback, cashback portals and credit card offers, plus transfer deals — with deposit thresholds "
            "and payout timing for each region.",
        ),
    },
    "crypto": {
        "h1": ("Crypto 空投、交易所新人奖励与积分计划大全",
               "Crypto Airdrops, Exchange Bonuses and Points Programs"),
        "title": ("Crypto 空投与交易所新人奖励大全：任务空投、积分计划、交易赛 · 羊毛情报局",
                  "Crypto airdrops, exchange bonuses and points · Deal Hunter"),
        "lead": (
            "Crypto 空投与积分收录交易所新人奖励、任务空投与积分计划，含 KYC 门槛、交易量要求与代币解锁规则；"
            "奖励多为返佣券或代币，到手金额不等于现金。",
            "Crypto Airdrops & Points collects exchange sign-up rewards, quest airdrops and points programs, "
            "with KYC steps, volume requirements and token unlock rules — most payouts arrive as fee vouchers "
            "or tokens, not cash.",
        ),
        "desc": (
            "Crypto 空投与积分：交易所新人奖励、任务空投与积分计划，含 KYC 门槛、交易量要求与代币解锁规则；奖励多为"
            "返佣券或代币，到手金额不等于现金。每条标出充值、交易量与可提现条件，并注明区服与身份限制；"
            "加密资产波动大，请按可预期到手价值而不是宣传上限判断。",
            "Crypto Airdrops & Points: exchange sign-up rewards, quest airdrops and points programs, with KYC "
            "steps, volume requirements and what can be withdrawn.",
        ),
    },
    "cloud": {
        "h1": ("免费 VPS、永久免费云服务器与免费域名优惠大全",
               "Free VPS, Always-Free Cloud and Domain Deals"),
        "title": ("免费 VPS、云服务与免费域名优惠大全：体验金、VPS 折扣、免费域名 · 羊毛情报局",
                  "Free VPS, cloud and domain deals: trials & hosting · Deal Hunter"),
        "lead": (
            "全球 VPS · 云 · 域名收录永久免费实例、新人体验金、VPS 与主机折扣、二手转让、免费域名与 DNS，覆盖 Oracle、"
            "AWS、GCP、Azure、Hetzner、Cloudflare、Cloudflare Registrar、Namecheap 等主流云、主机与域名商，"
            "写清配额、续费、到期与回收规则。",
            "Global VPS, Cloud & Domains collects always-free instances, trial credits, free domains and starter "
            "site bundles, VPS and hosting deals and second-hand transfers from Oracle, AWS, GCP, Azure, Hetzner, Cloudflare, "
            "Namecheap and more — with quotas, renewal, expiry and reclamation rules spelled out.",
        ),
        "desc": (
            "全球 VPS · 云 · 域名：永久免费实例、新人体验金、VPS 与主机折扣、免费域名与 DNS，覆盖 Oracle、AWS、"
            "GCP、Azure、Hetzner、Cloudflare、Namecheap 等主流云、主机与域名商，写清配额、续费、到期与回收规则。"
            "免费额度与免费域名通常需要绑卡或卡验证，并有闲置回收、流量上限或续费差额，避免试用结束后被扣费。",
            "Free VPS, cloud and domain deals: always-free instances, trial credits, free domains and hosting "
            "from Oracle, AWS, GCP, Azure, Hetzner and Cloudflare.",
        ),
    },
    "esim": {
        "h1": ("免费 eSIM 流量与首单折扣大全",
               "Free eSIM Data and First-Order Discounts"),
        "title": ("免费 eSIM 流量与首单折扣大全：Airalo、Holafly、Nomad、Saily 覆盖国家 · 羊毛情报局",
                  "Free eSIM data: Airalo, Holafly, Nomad, Saily · Deal Hunter"),
        "lead": (
            "全球 eSIM 指南收录免费试用流量与首单折扣，覆盖 Airalo、Holafly、Nomad、Saily、Ubigi 等，"
            "逐条标出可用国家或地区、流量额度与注册限制。",
            "Global eSIM Guide collects free trial data and first-order discounts from Airalo, Holafly, Nomad, "
            "Saily, Ubigi and others, each labelled with usable countries, data allowance and sign-up limits.",
        ),
        "desc": (
            "全球 eSIM 指南：免费试用流量与首单折扣，覆盖 Airalo、Holafly、Nomad、Saily、Ubigi 等，逐条标出可用"
            "国家或地区、流量额度与注册限制。多数免费流量要求新用户身份或绑定支付方式，建议先领小额试用测一下"
            "当地网速再决定。",
            "Global eSIM Guide: free trial data and first-order discounts from Airalo, Holafly, Nomad, Saily and "
            "Ubigi, with usable countries and sign-up limits.",
        ),
    },
    "software": {
        "h1": ("学生免费软件、开发者礼包与订阅折扣大全",
               "Student Software, Developer Packs and Subscription Deals"),
        "title": ("学生免费软件与开发者礼包大全：JetBrains、Notion、Figma 学生认证 · 羊毛情报局",
                  "Student software, developer packs and subscription deals · Deal Hunter"),
        "lead": (
            "软件与数字服务收录学生免费计划、开发者礼包、订阅折扣与其他数字服务优惠，覆盖 JetBrains、"
            "Notion、Figma、GitHub 等常用工具，写清资格审核与续期方式。",
            "Software & Digital Services collects student plans, developer packs, subscription deals "
            "and other digital services from JetBrains, Notion, Figma, GitHub and more, with eligibility checks "
            "and renewal rules.",
        ),
        "desc": (
            "软件与数字服务：学生免费计划、开发者礼包、订阅折扣与其他数字服务优惠，覆盖 JetBrains、Notion、"
            "Figma、GitHub 等常用工具，写清资格审核与续期方式。学生与教育优惠通常需要校园邮箱或学籍证明，"
            "审核通过后按年续期；商业授权与团队席位另作标注。",
            "Software & Digital Services: student plans, developer packs and subscription discounts for JetBrains, "
            "Notion, Figma, GitHub and more, with renewal rules.",
        ),
    },
}

# ---------------------------------- 分类页 H2 子主题分区 + 底部 FAQ（2026-12-01 增量 SEO）
# 为什么要加：6 个分类页原来只有一块扁平 <ul class="cat-list">，H1 是品类名，底部没有问答，
# 「学生免费」「免绑卡」「无 SSN」「永久免费实例」「黑五主机」这类长尾词在整个页面上
# 没有一个落点。现在：列表按子主题拆成 H2 小节（卡片还是同一个 a.cat-card，样式未动），
# 底部补 4 条该分类专属 FAQ（同时输出 FAQPage 结构化数据）与「最近收录」。
#
# 结构约定：顺序即渲染顺序；一条优惠只进第一个命中的小节，没命中的落到 "more"；
# key 与 build_site.py 的 SECT_RULES 一一对应（free/ending/deposit/euicc 用数据字段判定）。
CAT_SECTIONS: dict[str, list[dict[str, object]]] = {
    "ai": [
        # 2026-12-04 Jun 定稿重分节：学生与科研 / 免费 GPU / AI 编程与建站工具 / 模型 API 与 Token /
        # AI 应用与会员权益 / 更多。判定只看标题与品牌（build_site.ai_section，学生→GPU→编程→API→应用兜底）；
        # 原 free（免费额度）与 deposit（需要充值）两节删除，锚点 #sec-free / #sec-deposit 站内无链接。
        # 「更多」只挂指南文章（CAT_GUIDE_SLUGS），不收优惠条目。
        {
            "key": "student",
            "h2": ("学生与科研计划：校园认证与研究者额度", "Student and research programs"),
            "lead": (
                "凭学校邮箱、在读证明或科研身份可领的 AI 订阅与额度；认证有效期与毕业后是否失效写在每张卡片里。",
                "AI subscriptions and credits you can claim with a school email, proof of enrolment or a research "
                "role; how long verification lasts and what happens after graduation is on each card.",
            ),
        },
        # 2026-12-04 Zov：免费 GPU 算力从云分类挪来（Kaggle / Colab / Modal / Lightning / 魔搭 / HF ZeroGPU）。
        {
            "key": "gpu",
            "h2": ("免费 GPU 算力：Notebook 配额与云端显卡", "Free GPU compute: notebooks and cloud GPUs"),
            "lead": (
                "免费可用的云端显卡：Notebook 周配额、每月算力额度与共享 GPU，留意排队、单次时长与是否绑卡。",
                "Free cloud GPUs — weekly notebook quotas, monthly compute credits and shared GPUs; mind queues, "
                "session limits and card requirements.",
            ),
        },
        {
            "key": "coding",
            "h2": ("AI 编程与建站工具：编码助手、代理与零代码建站", "AI coding and app builders"),
            "lead": (
                "AI 编程助手、编码代理与建站平台的免费档、试用和额度，适合先在自己的项目里跑一遍，再决定要不要订阅；"
                "学生版放在上面的「学生与科研」。",
                "Free tiers, trials and credits for AI coding assistants, coding agents and app builders — try "
                "them on your own project before subscribing; student editions sit under Students above.",
            ),
        },
        {
            "key": "api",
            "h2": ("模型 API 与 Token 额度", "Model APIs and token credits"),
            "lead": (
                "注册就送或限时 $0 调用的大模型、语音与搜索 API 额度，以及订阅附赠的 API 额度；"
                "卡片上标明是否需要绑卡、会不会转按量计费。",
                "Free or time-limited $0 credits for model, speech and search APIs, plus API credits bundled with "
                "subscriptions; each card notes whether a card is required and whether usage rolls into billing.",
            ),
        },
        {
            "key": "apps",
            "h2": ("AI 应用与会员权益：个人代理、创作工具与捆绑会员", "AI apps and plan perks"),
            "lead": (
                "面向个人的 AI 应用、代理与会员：免费档、试用，以及随订阅、设备或手机套餐附送的权益；"
                "要付费或要邀请的，卡片上会标出门槛。",
                "AI apps, agents and memberships for individuals — free tiers, trials and perks bundled with "
                "subscriptions, devices or phone plans; anything that needs payment or an invite is flagged on the card.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "免费 AI 额度的长期指南；已结束的活动在归档里可随时回查。",
                "Evergreen guides on free AI credits; ended deals live in the archive.",
            ),
        },
    ],
    "esim": [
        # 2026-12-04 Jun 定稿重分节：免费流量 / 长期保号 / 会员与折扣 / 按目的地 / 更多。
        # 撤掉 china（大陆可用，绿色标注仍挂在卡片上）与 euicc（写卡兼容，实测仍写在卡片里）两节；
        # 新增 keep（长期保号，锚点 #sec-keep）；deposit 改作「会员赠送与首单折扣」（锚点不变）；
        # destinations 改作「按目的地：当地运营商套餐」。判定见 build_site.esim_section。
        {
            "key": "free",
            "h2": ("免费试用流量：0 元领卡", "Free trial data: zero-cost eSIMs"),
            "lead": (
                "新用户注册就能领的免费流量，多数不需要当场充值；留意是否需要绑定支付方式、是否需要首单消费。",
                "Trial data you can claim as a new user, usually without paying up front — watch for a required "
                "payment method or a first purchase.",
            ),
        },
        {
            "key": "keep",
            "h2": ("长期保号：低月租号码卡与带号 eSIM", "Keep a number: low-cost SIMs and eSIMs with a number"),
            "lead": (
                "0 月租或每年几十元就能留住的真实号码：预付保号卡与带号码的 eSIM，写清保号动作、收短信是否收费与实名要求。",
                "Real numbers you can keep for little or nothing a year — prepaid SIMs and eSIMs that come with a "
                "number, with the keep-alive action, SMS charges and ID checks spelled out.",
            ),
        },
        {
            "key": "deposit",
            "h2": ("会员赠送与首单折扣：联名 eSIM、首单码与邀请", "Member perks and first-order discounts"),
            "lead": (
                "随机票、会员等级、银行卡或保单附赠的 eSIM，以及旅行 eSIM 的首单码和邀请码；先确认自己是否符合资格。",
                "eSIMs bundled with flights, loyalty tiers, bank cards or insurance, plus first-order and referral "
                "codes for travel eSIMs — check you qualify first.",
            ),
        },
        {
            "key": "destinations",
            "h2": ("按目的地：当地运营商套餐", "By destination: local carrier plans"),
            "lead": (
                "各地运营商自家的套餐、转网礼与充值赠送，多数要求当地身份或住址；卡片角标就是适用地区。",
                "Local carriers' own plans, switching bonuses and top-up gifts, most of which need a local ID or "
                "address; the tag on each card shows where it applies.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "免费 eSIM 与返现的长期指南；已结束的活动在归档里可随时回查。",
                "Evergreen guides on free eSIMs and cashback; ended deals live in the archive.",
            ),
        },
    ],
    "bank": [
        # 2026-12-04 重分节：5 节（开户奖励 / 钱包与支付 / 跨境汇款 / 积分返现 / 更多）。
        # 原「券商与投资」并进开户奖励（锚点 #sec-brokerage 删除）；「更多」只挂指南文章
        # （CAT_GUIDE_SLUGS），优惠条目一律归进前 4 节，判不准的用 SECT_PIN 点名。
        {
            "key": "signup",
            "h2": ("开户奖励（Checking / Savings / 券商）", "Account sign-up bonuses"),
            "lead": (
                "开美国或其他地区银行账户拿的现金或礼券奖励，少数是新户加息、免月费；券商开户送股或送现金也在这里。"
                "多数要求入金一笔、留存 60–90 天并完成若干笔刷卡，券商另看持仓留存期；"
                "卡片上的金额是按最低门槛估算的到手值。",
                "Cash or gift-card bonuses for opening a US or overseas bank account, plus a few new-customer rate "
                "boosts and fee waivers; free shares or cash for opening a brokerage account sit here too. Most "
                "require a deposit, a 60–90 day balance and a few card transactions, and brokers add a holding "
                "period — the amount shown is the realistic payout.",
            ),
        },
        {
            # 2026-12-03 Zov：第 3 节从「虚拟卡与 U 卡返现」扩成「数字钱包与支付」，
            # 把数字钱包 / BNPL / 移动支付（PayPal、Klarna、Clearpay、Satispay、手机八达通）
            # 和原来的 U 卡、虚拟卡放在同一节；key 仍叫 ucard，锚点 #sec-ucard 不变。
            "key": "ucard",
            "h2": ("数字钱包与支付（U 卡 / 虚拟卡 / 先买后付）", "Digital wallets, virtual cards and payments"),
            "lead": (
                "U 卡、虚拟卡与数字钱包的返现、免手续费与开卡礼，含先买后付与移动支付的新客奖励，"
                "以及是否需要当地身份与实名要求。",
                "Cashback, fee waivers and opening gifts on virtual cards, digital wallets, buy-now-pay-later "
                "and mobile payments, with their identity and verification requirements.",
            ),
        },
        {
            "key": "remit",
            # 2026-12-03 Zov：去掉「与邀请奖励」——这一节讲的是汇款通道本身
            # （首笔免费、汇率、到账时间），不再用 referral 当标题。
            "h2": ("跨境汇款与转账（Wise / Remitly / Sendwave）", "Cross-border transfers"),
            "lead": (
                "首笔免手续费、汇率与到账时间的差别；注意汇款金额下限、到账时间与地区限制。",
                "First-transfer fee waivers, exchange rates and delivery times — mind the amount minimum, "
                "payout time and regional limits.",
            ),
        },
        {
            "key": "cashback",
            "h2": ("积分返现与信用卡奖励", "Points, cashback and credit card rewards"),
            "lead": (
                "以信用卡为主：开卡礼刷满消费门槛换现金、积分或里程，以及持卡消费返现（含境外消费返现活动）；"
                "也收 Quidco 这类返利网的新会员奖励和推荐奖励。到账方式与年费写在每条卡片里。",
                "Mostly credit cards: sign-up bonuses paid in cash, points or miles once you hit the spend, plus "
                "cashback on everyday and overseas card spending; also new-member bonuses from cashback sites "
                "such as Quidco, and referral rewards. Payout method and annual fee sit on each card.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "开户、汇款与返现的长期指南；已结束的优惠见归档。",
                "Evergreen guides on accounts, transfers and cashback; ended deals live in the archive.",
            ),
        },
    ],
    "cloud": [
        # 2026-12-04 Zov 重分节：只按业务 6 节（永久免费 / 体验金与试用 / VPS 折扣 / VPS 二手 /
        # 免费域名与 DNS / 更多）；免费 GPU 条目整体挪到 AI 分类的「免费 GPU 算力」。
        # 「更多」留给指南文章（CAT_GUIDE_SLUGS），优惠条目一律归进前 5 节。
        {
            "key": "always",
            "h2": ("长期免费套餐：云资源、容器与虚拟主机", "Long-term free tiers: cloud, containers and hosting"),
            "lead": (
                "不设期限的免费额度：Oracle、Cloudflare 与各家免费容器、面板机、虚拟主机，写清配额、闲置回收与是否绑卡。",
                "Free tiers with no end date — Oracle, Cloudflare and free containers, panels and web hosting, "
                "with quotas, idle reclamation and card rules spelled out.",
            ),
        },
        {
            "key": "credits",
            "h2": ("新客体验金与试用", "New-account credits and trials"),
            "lead": (
                "注册送的美元额度与限时免费期（Google Cloud、Azure、Vultr 等），注意有效期与是否需绑卡验证。",
                "Sign-up credits and time-limited free periods (Google Cloud, Azure, Vultr and more) — mind the "
                "validity window and card verification.",
            ),
        },
        {
            "key": "hosting",
            "h2": ("VPS 与主机折扣", "VPS and hosting deals"),
            "lead": (
                "商家 VPS、独服与虚拟主机的年付特价与折扣码，按机房、线路与续费价对比，别只看首年价。",
                "Merchant VPS, dedicated and web hosting discounts and promo codes, compared by location, route "
                "and renewal price — not just the first-year figure.",
            ),
        },
        {
            "key": "resale",
            "h2": ("VPS 二手转让", "Second-hand VPS transfers"),
            "lead": (
                "社区卖家转让的在用 VPS：按剩余价值与续费价核算，交易走平台中介，留意改邮、push 费与商家清退风险。",
                "In-use VPS resold by community members — check remaining value and renewal price, use an "
                "escrow, and mind email-change, push fees and provider termination risk.",
            ),
        },
        {
            "key": "domain",
            "h2": ("免费域名与 DNS", "Free domains and DNS"),
            "lead": (
                "免费或首年低价域名、可接 Cloudflare 的二级域与免费 DNS / DDNS 托管；先看续费价与能否转出。",
                "Free or cheap first-year domains, Cloudflare-ready subdomains and free DNS / DDNS hosting — "
                "check renewal price and transfer rules first.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "云与主机的长期指南；已结束的活动在归档里可随时回查。",
                "Evergreen guides on cloud and hosting; ended deals live in the archive.",
            ),
        },
    ],
    "crypto": [
        # 2026-12-04 重分节：交易所奖励 / 限时活动 / 空投积分 / U 卡 / 更多（U 卡当天从空投节拆出）。
        # 判定只看标题与品牌（build_site.crypto_section）；「更多」只挂指南文章，不收优惠条目。
        {
            "key": "exchange",
            "h2": ("交易所新人奖励", "Exchange sign-up rewards"),
            "lead": (
                "注册、KYC、入金或完成一笔交易后发的手续费券、USDT 券或代币，写清 KYC 等级、交易量门槛与可提现条件。",
                "Fee vouchers, USDT vouchers or tokens for signing up, passing KYC, depositing or trading once, "
                "with KYC level, volume thresholds and withdrawal rules stated.",
            ),
        },
        {
            "key": "trading",
            "h2": ("限时活动：交易赛、黑客松与悬赏", "Limited-time contests, hackathons and bounties"),
            "lead": (
                "模拟盘交易赛、链上黑客松、代理比赛与开发悬赏：多数免费参加，但奖金集中在头部，"
                "写清是否要钱包、KYC、发奖币种与参与成本。",
                "Paper-trading contests, on-chain hackathons, agent competitions and dev bounties — most are free "
                "to enter, but prizes concentrate at the top; wallet, KYC, payout token and entry cost are stated.",
            ),
        },
        {
            "key": "airdrop",
            "h2": ("空投、积分与免费算力", "Airdrops, points and free mining"),
            "lead": (
                "积分计划、空投与免费试挖：写清是否要持币、交互或绑卡，以及积分怎么兑换；"
                "云挖矿与算力的产量随全网难度和币价浮动，卡片上的估值不是保底收益。",
                "Points programs, airdrops and free trial mining, with whether you must hold tokens, interact "
                "or add a card, and how points convert — cloud-mining output moves with network difficulty and "
                "coin price, so the estimate on each card is not a guaranteed return.",
            ),
        },
        {
            # 2026-12-04 从「空投、积分与 U 卡」拆出（锚点 #sec-airdrop 留给空投积分）。
            "key": "cards",
            "h2": ("U 卡与用币消费", "Crypto cards and spending with crypto"),
            "lead": (
                "加密 U 卡的消费返现与开卡条件，以及用币买礼品卡的折扣；返现币种、月度上限与支持地区写在每张卡片里。",
                "Cashback and eligibility on crypto cards, plus discounts on gift cards bought with crypto; payout "
                "token, monthly caps and supported countries sit on each card.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "本区的长期指南与说明；已结束的活动在归档里可随时回查。",
                "Evergreen guides for this section; ended deals live in the archive.",
            ),
        },
    ],
    "software": [
        # 2026-12-04 Jun 定稿重分节：学生计划 / 开发者礼包 / 订阅折扣 / skill与开源 / 免费与限免 / 更多。
        # 判定见 build_site.software_section（学生→开发者→订阅→Skill 与开源→免费）；新增 oss（锚点 #sec-oss）。
        # 「更多」只挂指南文章，软件区暂无指南，0 条时只留 FAQ 与最近收录。
        {
            "key": "student",
            "h2": ("学生与教育计划：校园认证与青年会员", "Student and education plans"),
            "lead": (
                "凭校园邮箱、学籍证明或年龄资格免费或半价拿到的软件与会员（JetBrains、GitHub、Notion、Amazon Prime 等），"
                "含认证渠道、续期频率与毕业后的价格。",
                "Software and memberships that are free or half price with a campus email, proof of enrolment or an "
                "age check (JetBrains, GitHub, Notion, Amazon Prime and more), with how verification, renewal and "
                "post-graduation pricing work.",
            ),
        },
        {
            "key": "developer",
            "h2": ("开发者与初创礼包：免费 API 与平台额度", "Developer and startup packs"),
            "lead": (
                "开发者计划、初创扶持与免费 API 额度：看清配额、是否绑卡，以及初创计划对成立年限与融资额的要求。",
                "Developer programs, startup packages and free API quotas — check the limits, whether a card is "
                "required and the age and funding caps on startup programs.",
            ),
        },
        {
            "key": "subscription",
            "h2": ("订阅折扣与会员优惠", "Subscription discounts and memberships"),
            "lead": (
                "订阅优惠码、返利网返现与会员赠送，标出续费价与取消窗口，避免第二年按原价续订。",
                "Promo codes, cashback-site offers and membership perks, with renewal pricing and cancellation "
                "windows so the second year does not renew at full price.",
            ),
        },
        {
            "key": "oss",
            "h2": ("Skill 与开源软件：Agent Skills、提示词库与 GitHub 开源", "Agent skills and open-source software"),
            "lead": (
                "写明开源许可证的软件，以及给 AI 编码代理用的 Skill、提示词库与案例库；卡片上标出许可证、Stars 与自部署要求。",
                "Software with a stated open-source licence, plus skills, prompt libraries and use-case collections "
                "for AI coding agents; each card notes the licence, stars and self-hosting needs.",
            ),
        },
        {
            "key": "free",
            "h2": ("免费软件与限时免费", "Free software and limited-time giveaways"),
            "lead": (
                "不用付钱的闭源软件与工具，以及限时免费、圣诞日历这类赠品；写清功能限制、商用许可与领取截止。",
                "Closed-source software and tools that cost nothing, plus limited-time giveaways and advent "
                "calendars, with feature limits, commercial-use terms and claim deadlines.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "本区的长期指南与说明；已结束的活动在归档里可随时回查。",
                "Evergreen guides for this section; ended deals live in the archive.",
            ),
        },
    ],
}

# 底部 FAQ：每个分类 4 条，都是该分类真正会被问到的长尾问题（不是通用模板），
# 同时作为 FAQPage 结构化数据输出（Google / 智能摘要都可能直接引用）。
# 写的是官方口径与实操经验，不承诺结果；涉及税务、风控的条目明确写「按官方条款」或「不构成建议」。
CAT_FAQ: dict[str, list[dict[str, tuple[str, str]]]] = {
    "ai": [
        {
            "q": ("免费 AI 额度会自动扣费吗？", "Will free AI credits charge my card automatically?"),
            "a": (
                "注册赠送的额度本身不收费，但不少平台在领取弹窗里默认勾选「用完转按量付费」，不手动取消的话，"
                "额度用尽后就会从绑定的卡上扣钱。本站每条都会写清这个勾选默认开还是关、在哪里取消；"
                "拿不准就先不绑卡，用完再换一家。",
                "The sign-up credits themselves are free, but many platforms tick “switch to pay-as-you-go when "
                "credits run out” by default — if you do not untick it, the card on file gets charged once the "
                "credits are gone. Each card notes whether that box is on and where to turn it off.",
            ),
        },
        {
            "q": ("学生优惠怎么认证，需要准备什么？", "How is a student discount verified?"),
            "a": (
                "常见三条路：学校邮箱（.edu / .edu.cn）收验证信、上传学生证或在读证明、走 SheerID 这类第三方审核"
                "（可能还要课程表截图）。认证一般一年有效，毕业或邮箱失效后权益会被收回，续期时重新认证一次即可。",
                "Usually one of three ways: a school email (.edu / .edu.cn), a student card or enrolment letter, or "
                "a third-party check such as SheerID that may ask for a timetable screenshot. Verification lasts "
                "about a year and lapses after graduation, at which point you simply re-verify.",
            ),
        },
        {
            "q": ("同一个工具可以重复注册领多次额度吗？", "Can I register twice to claim credits again?"),
            "a": (
                "多数平台按手机号、设备指纹或支付方式限制一人一号，重复注册容易被判定滥用，已领额度一起收回。"
                "这条信息我们写在卡片的「参与条件」和「风险」里；没写的地方按官方条款理解，别赌风控。",
                "Most platforms limit one account per person by phone number, device fingerprint or payment method. "
                "Duplicate sign-ups are commonly treated as abuse and the credits are clawed back — our cards "
                "state this under requirements and risks.",
            ),
        },
        {
            "q": ("免费额度的有效期一般是多久？", "How long do free credits last?"),
            "a": (
                "常见 30 天、90 天、领取后 N 天，也有按自然月重置的。过期未用完不会顺延，部分平台的额度还会"
                "随账号闲置被清零；卡片上的「开始及截止时间」就是官方给的期限。",
                "Commonly 30 days, 90 days or N days from claiming, sometimes reset monthly. Unused credits do not "
                "roll over, and some platforms wipe them when the account goes idle — the period shown on each "
                "card is the official one.",
            ),
        },
    ],
    "esim": [
        {
            "q": ("免费 eSIM 流量要绑卡吗？", "Do free eSIM plans need a card?"),
            "a": (
                "看平台：一部分完全不需要支付方式，只用邮箱注册就能领；另一部分要求在结账页填卡，但把首单价格"
                "设成 0。绑卡的注意试用结束后是否自动续费，不想续就提前在后台取消自动续订。",
                "It depends: some need only an email, others ask for a card at checkout with the first order "
                "priced at zero. If you did enter a card, check whether the trial auto-renews and cancel it in "
                "your account before the trial ends.",
            ),
        },
        {
            "q": ("eSIM 能在中国大陆用吗？", "Do these eSIMs work in mainland China?"),
            "a": (
                "能不能用取决于这张卡覆盖的国家清单和落地网络：标注「中国大陆」的可以直连，只有「亚洲 / 全球」"
                "套餐的通常漫游到境内运营商并限速或加价。卡片里「适用地区」写的是官方覆盖清单。",
                "It depends on the coverage list and the network it lands on: plans that list mainland China "
                "connect directly, while Asia/global plans usually roam onto a local carrier with throttling or a "
                "surcharge. The regions field on each card mirrors the official coverage list.",
            ),
        },
        {
            "q": ("手机不支持 eSIM 怎么办？", "What if my phone does not support eSIM?"),
            "a": (
                "可以买一张实体 eUICC 卡（可写卡），把 eSIM 配置文件写进去插到普通卡槽；但并非所有运营商都允许，"
                "标注「会被拒」或「需 EID 白名单」的写进去也会激活失败，先看卡片里的兼容性一栏。",
                "You can use a physical eUICC card and write the profile onto it, but not every operator allows "
                "this: profiles marked blocked or requiring an EID whitelist will fail to activate. Check the "
                "compatibility line on each card first.",
            ),
        },
        {
            "q": ("免费流量用完会自动扣费吗？", "Will I be charged when the free data runs out?"),
            "a": (
                "按量套餐用完后多数会直接断网或降速，不会扣钱；预付费套餐余额不足就停卡。只有绑了「自动续订」"
                "或后付费账户的才会继续计费，取消路径写在卡片的风险一栏。",
                "Most pay-as-you-go plans simply stop or throttle; prepaid plans stop when the balance runs out. "
                "Only auto-renew subscriptions or postpaid accounts keep charging, and the cancellation path is "
                "noted under risks.",
            ),
        },
    ],
    "bank": [
        {
            "q": ("没有美国 SSN 能开这些账户吗？", "Can I open these accounts without a US SSN?"),
            "a": (
                "能，但要挑：标注「无 SSN / 无需 ITIN」的可以用护照加地址证明开，其余多数要求 SSN 或 ITIN。"
                "「参与条件」一栏写了具体要什么；别拿别人的 SSN 去试，风控查出来账户会被冻结。",
                "Yes, but only the ones marked as needing no SSN or ITIN — those open with a passport and proof "
                "of address. Everything else requires a SSN or ITIN. Never use someone else's SSN: risk checks "
                "freeze the account.",
            ),
        },
        {
            "q": ("开户奖励要交税吗？", "Are sign-up bonuses taxable?"),
            "a": (
                "美国银行的开户奖励通常按利息（1099-INT）申报，非居民一般填 W-8BEN 并按美国预扣税处理；"
                "具体以银行表单与你所在地区的税务规定为准，卡片里写的是官方口径，不构成税务建议。",
                "US banks usually report account bonuses as interest (form 1099-INT); non-residents typically "
                "file W-8BEN and face US withholding. Follow the bank's forms and your own jurisdiction's rules — "
                "our notes are the official terms, not tax advice.",
            ),
        },
        {
            "q": ("奖励什么时候到账，会被追回吗？", "When is the bonus paid, and can it be clawed back?"),
            "a": (
                "多数在达标后 30–90 天入账；早期关户、留存期不足或没完成刷卡次数会被 clawback 收回。"
                "倒推时间：截止日 + 达标周期 + 到账周期，别在最后一周才开户。",
                "Usually 30–90 days after you qualify. Closing early, dropping below the balance or missing the "
                "required transactions triggers a clawback. Add the qualifying period and payout period to the "
                "deadline before you start.",
            ),
        },
        {
            "q": ("汇款类优惠能叠加吗？", "Can remittance offers be stacked?"),
            "a": (
                "同一笔汇款一般只能用一次优惠码；但「新用户首笔免费」和「邀请返现」在部分平台可以叠加。"
                "卡片里写了能不能叠加、以及奖励由哪一方出。",
                "Usually one promo code per transfer, though a first-transfer waiver and a referral reward do "
                "stack on some platforms. Each card says whether it stacks and who funds the reward.",
            ),
        },
    ],
    "cloud": [
        {
            "q": ("永久免费实例真的不会扣费吗？", "Are always-free instances really free?"),
            "a": (
                "不绑卡的计划不会扣费，但资源有配额（CPU、内存、流量）；绑卡验证的计划在超出限额后按量计费。"
                "我们标注了是否绑卡、配额多少、闲置多久回收，长期跑服务建议先设预算告警。",
                "Plans that need no card cannot charge you, but they come with quotas (CPU, memory, traffic). "
                "Plans that verify a card bill you for anything above the allowance — set a budget alert if you "
                "run a service on one.",
            ),
        },
        {
            "q": ("体验金到期没用完怎么办？", "What happens to unused trial credits?"),
            "a": (
                "过期即作废，不能结转也不能提现；多数还要在有效期内产生一笔消费才会激活后续额度。"
                "按官方有效期倒排使用计划最稳。",
                "They expire and cannot be carried over or withdrawn; many programs also require a billed usage "
                "before later credits unlock. Plan backwards from the expiry date.",
            ),
        },
        {
            "q": ("促销价的 VPS 续费会涨价吗？", "Will promo VPS prices rise at renewal?"),
            "a": (
                "会，很多「首年 $X」只锁第一年，续费按原价。卡片里同时写了首年价和续费价，"
                "按「三年总价 ÷ 36」比较更接近真实成本。",
                "Often yes: many “first year $X” offers only lock year one. Our cards list both the first-year "
                "and renewal prices — compare three-year total divided by 36 for the real cost.",
            ),
        },
        {
            "q": ("免费域名有什么坑？", "What is the catch with free domains?"),
            "a": (
                "免费域名常见限制是：只给二级域名、不能转出、注册商保留收回权，部分还要求挂广告或年检续期。"
                "要长期用的主站别押在免费域名上。",
                "Typical limits: subdomain only, no transfer out, the registrar may reclaim it, and some require "
                "ads or annual re-verification. Do not build a long-term main site on a free domain.",
            ),
        },
    ],
    "crypto": [
        {
            "q": ("交易所新人奖励能直接提现吗？", "Can exchange sign-up rewards be withdrawn?"),
            "a": (
                "多数是返佣券、体验金或需要完成交易量才解锁的代币，不是现金。卡片里的「实际价值」写的是"
                "可预期到手金额，宣传页写的上限只作参考。",
                "Mostly they arrive as fee vouchers, trial funds or tokens that unlock only after a volume "
                "target — not cash. The expected value on our cards is the realistic outcome; headline figures "
                "are just that.",
            ),
        },
        {
            "q": ("空投积分一定换得到代币吗？", "Do points always convert to tokens?"),
            "a": (
                "不一定。积分计划要等官方公布兑换比例与快照时间，项目方也可能改规则或延期。"
                "按投入的时间与 gas 成本评估，把它当彩票而不是收入。",
                "No. The conversion ratio and snapshot date come from the project, which may also change the "
                "rules or postpone. Weigh the time and gas you spend — treat it as a lottery ticket, not income.",
            ),
        },
        {
            "q": ("参加交易赛要自己出钱吗？", "Do trading competitions cost real money?"),
            "a": (
                "模拟盘比赛不需要真钱，只报名拿虚拟资金；真实交易赛要自己交易，亏损自理，奖金多为返佣券。"
                "卡片里写清了是模拟盘还是真金。",
                "Paper-trading contests need no real money — you sign up and trade virtual funds. Live contests "
                "use your own money, losses included, and usually pay in fee vouchers. Each card marks which "
                "kind it is.",
            ),
        },
        {
            "q": ("KYC 会不会泄露信息？", "Is KYC risky for my data?"),
            "a": (
                "正规交易所的 KYC 走第三方（如 Sumsub），资料只提交给平台；别把证件照片发给任何「代办」或"
                "群里的客服。地区限制严格的平台还会抽查居住证明。",
                "Licensed exchanges run KYC through providers such as Sumsub and only the platform receives the "
                "documents. Never send ID photos to “agents” or self-appointed support accounts; strict platforms "
                "also spot-check proof of residence.",
            ),
        },
    ],
    "software": [
        {
            "q": ("学生包毕业后还能用吗？", "Do student plans survive graduation?"),
            "a": (
                "认证通常一年一审，毕业后校园邮箱失效就续不上；已下载的永久授权（如 JetBrains 学生 License）"
                "仍可用，但升级与续订要转商业授权。",
                "Verification is re-checked roughly yearly, so it lapses when the campus email does. Perpetual "
                "licences you already hold (such as the JetBrains student licence) keep working, but upgrades and "
                "renewals need a commercial licence.",
            ),
        },
        {
            "q": ("免费的开发工具可以商用吗？", "Can free developer tools be used commercially?"),
            "a": (
                "看 License：个人版 / 社区版一般允许商用但有功能或人数限制；学生包与开源赞助得到的授权"
                "多数禁止商业使用，团队用要买商业席位。",
                "Read the licence: personal and community editions usually allow commercial use with feature or "
                "seat limits, while student and open-source grants often do not — a team needs commercial seats.",
            ),
        },
        {
            "q": ("促销折扣续费会恢复原价吗？", "Will promo discounts renew at full price?"),
            "a": (
                "多数会。订阅类优惠通常只作用于首年或首个计费周期，续费按标价；下单前在结账页确认续费价格，"
                "必要时到期前取消。",
                "Usually yes. Subscription discounts generally apply to the first year or billing cycle only. "
                "Check the renewal price at checkout and cancel before it ends if it no longer suits you.",
            ),
        },
        {
            "q": ("需要绑卡才能领的免费额度怎么取消？", "How do I cancel a free plan that needed a card?"),
            "a": (
                "先确认平台是否默认开启自动续订，领取后在账号设置的 Billing 里关掉；取消不影响已经领取的额度，"
                "只影响到期后的自动扣费。",
                "Check whether auto-renew is on by default, then turn it off under the account's billing settings. "
                "Cancelling does not take back the allowance you already claimed, only the future charge.",
            ),
        },
    ],
}

# ---------------------------------- 常青指南页：2026 免费 eSIM 盘点（/guides/free-esim-trials/）
# 2026-12-03 Zov 拍板：标题带年份、URL 不带年份（常青）；内容全部以 data/deals.json
# 的在效条目为准，每家都直链 /d/<id>/ 详情页，改数据时这里的事实要一起回核。
# 每条只写「核心额度 + 真实门槛/代价」，不抄第三方旧口径；三处提醒见 caveats。
# （原在字典内）分类页「更多...」顶部的入口卡文案（2026-12-03）：内容跟着指南走，卡片不另写一份。
GUIDE_FREE_ESIM: dict = {
    "slug": "free-esim-trials",
    "topic": ("eSIM 流量", "eSIM data"),
    "h1": (
        "2026 免费 eSIM 盘点：常青免费流量怎么领、代价是什么",
        "Best Free eSIM Trials in 2026: What You Get and What It Costs",
    ),
    "seo_title": (
        "2026 免费 eSIM 盘点：常青免费流量怎么领、真实门槛与大陆可用清单 · 羊毛情报局",
        "Free eSIM Trials (Dec 2026): No Credit Card & Verified Picks",
    ),
    "desc": (
        "免费 eSIM 越送越少、规则越改越勤。本页只收还在线的常青免费档，按新人零门槛试用、看广告换流量、会员与银行卡"
        "捆绑、近期变动四类拆开，逐家写清额度、真实门槛与大陆可用情况，并附一眼看懂的选择对比表、三条提醒与每家的"
        "最后核验日期，规则一变就跟着回核。",
        "Free eSIM trials keep shrinking. Sign-up trials, ad-for-data, card bundles and recent changes, with real l"
        "imits, mainland coverage and a comparison table.",
    ),
    "kicker": ("常青指南 · 2026", "Evergreen guide · 2026"),
    "lead": (
        "免费 eSIM 越送越少、规则越改越勤：有人把 500MB 砍到 250MB，有人直接停掉 26 个目的地。这一页只收还在线的常"
        "青免费档，逐家写清能领多少、要付出什么、什么时候会变。",
        "Free eSIM allowances keep shrinking: one brand halved its gift data, another just switched off 26 destinat"
        "ions. This page keeps only evergreen offers that are still live, with what you get, what it really costs a"
        "nd what may change.",
    ),
    "read_note": (
        "官方页面与本站核验记录；同品牌只列最值得领的一档。",
        "Official pages and our own checks; where a brand has several tiers, only the most useful one is listed.",
    ),
    "card": {
        "icon": "esim",
        "kicker": ("2026 免费 eSIM 盘点", "2026 FREE ESIM GUIDE"),
        "title": ("常青免费流量怎么领、代价是什么", "What you get and what it costs"),
        "desc": (
            "零门槛试用 / 广告签到 / 会员与银行卡捆绑 / 近期变动，逐家写清额度与门槛 →",
            "Sign-up trials, ads, card and member bundles, recent changes, with allowances and limits →",
        ),
    },
    "jump_aria": ("指南目录", "Guide sections"),
    "sections": [
        {
            "key": "zero",
            "short": ("零门槛", "No strings"),
            "h2": ("新人零门槛试用", "New-user trials with no strings"),
            "lead": (
                "不用绑卡、不用先买东西，多数只要一个邮箱。代价是额度小、限一次，以及用完就想充钱的惯性。",
                "No card and nothing to buy first, usually just an email address. The cost is a small allowance, on"
                "e claim per user, and the pull to top up once it runs out.",
            ),
            "items": [
                {
                    "id": "roamless-free-trial-500mb",
                    "value": ("$1.25 ≈ 500MB", "$1.25 = 500MB"),
                    "gate": (
                        "装卡激活即到账，不绑卡、不过期；500MB 按目的地单价折算。",
                        "Credit on activation, no card; 500MB is the best case.",
                    ),
                },
                {
                    "id": "nomad-trial-esim",
                    "value": ("1GB / 3 天", "1GB / 3 days"),
                    "gate": (
                        "76 国免绑卡、可开热点，能提前 15 天装；领了就没首购折扣。",
                        "76 destinations, no card, hotspot; no first-purchase discount.",
                    ),
                },
                {
                    "id": "eskimo-free-esim",
                    "value": ("250MB · 不过期", "250MB, no expiry"),
                    "gate": (
                        "注册时填码 FREE250MB，126 国通用；额度已从 500MB 砍到 250MB。",
                        "Code FREE250MB at sign-up; now 250MB, not 500MB.",
                    ),
                },
                {
                    "id": "gigsky-free-esim",
                    "value": ("100MB / 7 天", "100MB / 7 days"),
                    "gate": (
                        "125 国免绑卡，一人一次；100MB 只够验证能不能联网。",
                        "125 countries, no card; 100MB only proves the line works.",
                    ),
                },
                {
                    "id": "povnomad-free-try-esim",
                    "value": ("100MB / 7 天", "100MB / 7 days"),
                    "gate": (
                        "只填邮箱 €0 领，含中国内地；2027-01-01 起改收 €1.49。",
                        "Email only, EUR 0, mainland China; EUR 1.49 from 1 Jan 2027.",
                    ),
                },
                {
                    "id": "redbull-mobile-free-esim",
                    "value": ("1.1GB · 约 1 年", "1.1GB, about a year"),
                    "gate": (
                        "注册送 100MB，再填 TRAVELDEALZ 领 1GB；码随时可能失效。",
                        "100MB sign-up plus TRAVELDEALZ; code may expire.",
                    ),
                },
                {
                    "id": "gohub-free-trial-esim",
                    "value": ("300MB / 1 天", "300MB / 1 day"),
                    "gate": (
                        "新用户 App 内直领，亚洲 12 国含内地；1 天从落地联网起算。",
                        "In-app claim, 12 Asian countries; 1 day from arrival.",
                    ),
                },
                {
                    "id": "privjet-free-esim-1gb-74",
                    "value": ("1GB / 7 天", "1GB / 7 days"),
                    "gate": (
                        "App 内领，手机号要真实号验号、不收虚拟号；每国每天限量。",
                        "Real number needed to verify; daily quotas run out fast.",
                    ),
                },
                {
                    "id": "jetfi-mgm-free-esim",
                    "brand": ("JetFi", "JetFi"),
                    "value": ("1GB / 24 小时", "1GB / 24 hours"),
                    "gate": (
                        "邮箱注册（别用 Google）填邀请码，12-31 前兑换；流量按目的地 300MB–1GB。",
                        "Email sign-up (not Google) with a code by 31 Dec; 300MB-1GB.",
                    ),
                },
            ],
        },
        {
            "key": "ads",
            "short": ("广告/签到", "Ads"),
            "h2": ("看广告与签到换流量", "Ads and check-ins instead of money"),
            "lead": (
                "不要钱也不要卡，但要你每天回来看广告、打卡或签到。额度小、限速，适合落地应急与验证网络。",
                "No money and no card, but you come back daily to watch an ad, check in or tap a reward. Allowances"
                " are small and throttled, which suits an emergency or a network test.",
            ),
            "items": [
                {
                    "id": "firsty-free-esim-global",
                    "value": ("360MB / 天", "360MB a day"),
                    "gate": (
                        "看广告每支 20MB、日限 18 支限速 1Mbps；12-04 起内地等 26 地停用。",
                        "20MB per ad, 18 a day at 1Mbps; China stops 4 Dec.",
                    ),
                },
                {
                    "id": "instabridge-free-esim-us",
                    "value": ("首月 1GB 或每月 3GB", "1GB first month or 3GB a month"),
                    "gate": (
                        "可能分到美国号（每月 1,000 分钟与短信）或纯流量，之后靠广告；要美国地址与卡验卡。",
                        "US number or data only, then ads; US address + card.",
                    ),
                },
                {
                    "id": "roam-app-quest-free-esim",
                    "value": ("≈700MB 一次", "About 700MB once"),
                    "gate": (
                        "注册 500 + 打卡 100 + 广告 100MB，180+ 国；任务额度随时可调。",
                        "500MB sign-up plus check-in and ad rewards; caps can change.",
                    ),
                },
                {
                    "id": "airnova-checkin-esim-balance",
                    "value": ("签到攒余额", "Check-in credit"),
                    "gate": (
                        "每天签到攒余额抵套餐，87 国含内地；额度和门槛未公开、不能提现。",
                        "Daily check-in credit for 87 destinations; not cashable.",
                    ),
                },
            ],
        },
        {
            "key": "bundle",
            "short": ("会员/卡", "Bundles"),
            "h2": ("会员与银行卡捆绑权益", "Bundled with a card, a ticket or a membership"),
            "lead": (
                "这类「免费」挂在你已经有的东西上：一张 Visa 卡、一个会员等级，或者先买一张 eSIM。",
                "These free offers hang on something you already hold: a Visa card, a membership tier, or an eSIM y"
                "ou buy first.",
            ),
            "items": [
                {
                    "id": "plaza-premium-smart-traveller-free-1gb",
                    "brand": ("环亚通 Smart Traveller", "Plaza Premium Smart Traveller"),
                    "value": ("1GB 全球", "1GB global"),
                    "gate": (
                        "免费注册贵宾室会员后在 App 横幅领；12-31 前激活，覆盖国未公示。",
                        "Free lounge membership, claim in-app by 31 Dec.",
                    ),
                },
                {
                    "id": "kolet-virgin-atlantic-free-esim",
                    "brand": ("Kolet × 维珍航空", "Kolet x Virgin Atlantic"),
                    "value": ("1GB / 约 2 天", "1GB, about 2 days"),
                    "gate": (
                        "从维珍合作页进，邮箱注册＋手机验号领 1GB；同一设备只能领一次。",
                        "Email sign-up, phone check; one per device.",
                    ),
                },
                {
                    "id": "holafly-always-on-1gb-monthly",
                    "value": ("每月 1GB", "1GB a month"),
                    "gate": (
                        "先买任一 eSIM 并保留安装，到期后每 30 天送 1GB；不能热点、删卡即失效。",
                        "Buy any eSIM, keep it installed; no hotspot, no rollover.",
                    ),
                },
                {
                    "id": "gigsky-visa-complimentary-data",
                    "value": ("1–3GB / 15 天", "1-3GB / 15 days"),
                    "gate": (
                        "App 内用本人 Visa 验资格，按发卡地和等级给量；须新用户、每卡一次。",
                        "Verify your Visa in-app; tier by country, once per card.",
                    ),
                },
                {
                    "id": "flexiroam-mastercard-gdr-3gb",
                    "brand": ("FlexiRoam × Mastercard", "FlexiRoam x Mastercard"),
                    "value": ("3GB / 15 天", "3GB / 15 days"),
                    "gate": (
                        "gdr.flexiroam.com 验卡（$1 预授权）领 3GB，每年一次。",
                        "Card check ($1 hold) then 3GB in-app; once a year.",
                    ),
                },
                {
                    "id": "travelgoogoo-visa-free-esim-apac",
                    "brand": ("Travelgoogoo × Visa", "Travelgoogoo x Visa"),
                    "value": ("1–2GB 全球", "1-2GB global"),
                    "gate": (
                        "亚太发行的 Visa 输 16 位卡号过 $1 验卡，按等级 1–2GB；欧美卡无效。",
                        "Asia-Pacific Visa plus $1 check; 1-2GB by tier.",
                    ),
                },
                {
                    "id": "trip-com-member-free-esim",
                    "value": ("1GB/3天起", "From 1GB / 3 days"),
                    "gate": (
                        "白金 1GB、钻石 3GB、黑钻 8×3GB，只在 App 下单时套用；不含大陆。",
                        "Platinum 1GB, Diamond 3GB, Black Diamond 8x3GB; no China.",
                    ),
                },
                {
                    "id": "klook-rewards-free-esim",
                    "value": ("500MB–3GB 券", "500MB-3GB voucher"),
                    "gate": (
                        "注册得 500MB/1 天，黄金白金 2×1GB、2×3GB；券只能抵买 eSIM。",
                        "500MB at sign-up, 2x1GB or 2x3GB by tier; purchase only.",
                    ),
                },
                {
                    "id": "opera-android-free-esim-3gb",
                    "value": ("3GB / 3 天", "3GB / 3 days"),
                    "gate": (
                        "Opera 安卓头像 → eSIM → Claim now，落地连网才计时；限 11 个市场。",
                        "Avatar, eSIM, Claim now; 11 markets, from arrival.",
                    ),
                },
                {
                    "id": "jetpac-eterna-free-esim",
                    "value": ("每年 4×100MB", "4x100MB a year"),
                    "gate": (
                        "领一次长期有效，每两个月再得 100MB；限 10 国当地号注册，纯数据。",
                        "Claim once, 4x100MB a year; 10 countries, local number.",
                    ),
                },
            ],
        },
        {
            "key": "changes",
            "short": ("近期变动", "Changes"),
            "h2": ("特殊规则与近期变动", "Special rules and recent changes"),
            "lead": (
                "免费档最容易被悄悄改掉。下面都是这一轮核验里发现的变化，出发前值得再看一眼。",
                "Free tiers are the first thing to change quietly. These are the differences found in this round of"
                " checks, worth a second look before you travel.",
            ),
            "changes": [
                {
                    "when": "2026-12-04",
                    "label": ("生效", "Takes effect"),
                    "id": "firsty-free-esim-global",
                    "text": (
                        "Firsty Free 在中国内地、埃及、沙特、阿联酋等 26 地停用，看广告不再给流量、已攒的也连不上；"
                        "港澳不在调整内。20MB/条、日限 18 条、1Mbps、余额上限 200MB 不变。",
                        "Firsty Free stops working in mainland China, Egypt, Saudi Arabia, the UAE and 22 other des"
                        "tinations: ads no longer earn data and banked data will not connect there. Hong Kong and M"
                        "acau are not part of the change. The 20MB per ad, 18 ads a day, 1Mbps and 200MB cap stay a"
                        "s they are.",
                    ),
                },
                {
                    "when": "2026-05-06",
                    "label": ("已结束", "Ended"),
                    "id": "sim-local-free-trial-500mb",
                    "text": (
                        "Sim Local 公告免费试用结束，官网与 App 都没有领取入口；网传区域码 EXPERTASIA 2026-12-03 结"
                        "账实测已失效。",
                        "Sim Local announced the end of its free trial, and neither the site nor the app has a clai"
                        "m entry any more; the circulating EXPERTASIA code failed at checkout on 3 Dec 2026.",
                    ),
                },
                {
                    "when": "2026-11-27",
                    "label": ("已结束", "Ended"),
                    "id": "airhub-free-trial-200mb",
                    "text": (
                        "Airhub 的 200MB/3 天免费试用到期下线，条目已归档，只作查档。",
                        "Airhub's 200MB for 3 days trial went offline and the entry is archived for reference only.",
                    ),
                },
                {
                    "when": "2027-01-01",
                    "label": ("改价", "Price change"),
                    "id": "povnomad-free-try-esim",
                    "text": (
                        "POVNOMAD 试用从 €0 改为 €1.49，想免费领要在 2026-12-31 前下单。",
                        "POVNOMAD's trial moves from EUR 0 to EUR 1.49, so place the order before 31 Dec 2026 to ge"
                        "t it free.",
                    ),
                },
                {
                    "when": "2026-12-01",
                    "label": ("口径变", "Changed"),
                    "id": "redbull-mobile-free-esim",
                    "text": (
                        "Red Bull MOBILE 改为纯数据产品，不再配奥地利号段，收不到任何验证码。",
                        "Red Bull MOBILE is now data-only with no Austrian number, so it cannot receive any verific"
                        "ation code.",
                    ),
                },
                {
                    "when": "2026-12-01",
                    "label": ("降档", "Downgraded"),
                    "id": "gigsky-visa-complimentary-data",
                    "text": (
                        "GigSky×Visa 的 U.S. Bank Altitude Connect 档从 5GB/15 天降回通用 1GB/15 天。",
                        "The GigSky x Visa tier for U.S. Bank Altitude Connect fell from 5GB for 15 days back to th"
                        "e standard 1GB for 15 days.",
                    ),
                },
                {
                    "when": "2026-11-26",
                    "label": ("降档", "Downgraded"),
                    "id": "eskimo-free-esim",
                    "text": (
                        "Eskimo 官方免费档从 500MB 降到 250MB，旧码 FREE500MB 已从官方页撤下。",
                        "Eskimo cut its official free allowance from 500MB to 250MB and removed the old FREE500MB c"
                        "ode from its page.",
                    ),
                },
            ],
        },
        {
            "key": "xmas",
            "type": "prose",
            "short": ("圣诞抽奖", "Christmas draw"),
            "h2": ("限时：2026 圣诞的 eSIM 抽奖", "Limited time: the 2026 Christmas eSIM draw"),
            "lead": (
                "榜单之外还有一个靠运气的限时活动，单独写成一篇，不混进常青免费档。",
                "One limited-time option sits outside this list because it depends on luck; it has its own page.",
            ),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "povnomad-advent-calendar",
                            "kicker": ("限时活动", "LIMITED TIME"),
                            "title": (
                                "POVNOMAD 2026 圣诞 eSIM 抽奖：参与地区、中奖率与兑奖期限",
                                "POVNOMAD's 2026 Christmas eSIM draw: countries, odds and deadlines",
                            ),
                            "desc": (
                                "444 张旅行 eSIM，只限 37 个居住国，12/24 截止 →",
                                "444 travel eSIMs, 37 residence countries, ends 24 Dec →",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "table": {
        "key": "pick",
        "short": ("怎么选", "Pick"),
        "h2": ("一眼看懂怎么选", "Which one to pick"),
        "lead": (
            "同一档额度下，先看门槛再比流量：不用绑卡的优先，能开热点的加分，只有几天有效期的只当落地应急。",
            "At the same allowance, compare the strings before the gigabytes: no-card offers first, hotspot support"
            " is a bonus, and anything valid for a few days is for arrival day only.",
        ),
        "caption": (
            "按门槛从易到难排；「大陆」列按站内判据：允许在线开卡且漫游清单含中国内地。",
            "Ordered from the easiest claim to the most conditional; the Mainland column follows our rule: online a"
            "ctivation allowed and mainland China in the roaming list.",
        ),
        "head": (
            ("品牌", "Brand"),
            ("额度", "Allowance"),
            ("门槛 / 代价", "Strings attached"),
            ("大陆", "Mainland"),
            ("有效期", "Validity"),
        ),
        "rows": [
            {
                "id": "roamless-free-trial-500mb",
                "value": ("$1.25≈500MB", "$1.25 = 500MB"),
                "gate": ("激活即到账，不绑卡", "Credits on activation, no card"),
                "life": ("不过期", "No expiry"),
            },
            {
                "id": "nomad-trial-esim",
                "value": ("1GB", "1GB"),
                "gate": ("免绑卡，可热点", "No card, hotspot"),
                "life": ("3 天", "3 days"),
            },
            {
                "id": "eskimo-free-esim",
                "value": ("250MB", "250MB"),
                "gate": ("填码 FREE250MB", "Code FREE250MB"),
                "life": ("不过期", "No expiry"),
            },
            {
                "id": "gigsky-free-esim",
                "value": ("100MB", "100MB"),
                "gate": ("免绑卡，一人一次", "No card, once"),
                "life": ("7 天", "7 days"),
            },
            {
                "id": "povnomad-free-try-esim",
                "value": ("100MB", "100MB"),
                "gate": ("只填邮箱，含中国内地", "Email only, includes China"),
                "life": ("7 天", "7 days"),
            },
            {
                "id": "redbull-mobile-free-esim",
                "value": ("1.1GB", "1.1GB"),
                "gate": ("社区码 TRAVELDEALZ", "Code TRAVELDEALZ"),
                "life": ("约 1 年", "About a year"),
            },
            {
                "id": "gohub-free-trial-esim",
                "value": ("300MB", "300MB"),
                "gate": ("App 内领，免绑卡", "In-app claim, no card"),
                "life": ("1 天", "1 day"),
            },
            {
                "id": "privjet-free-esim-1gb-74",
                "value": ("1GB", "1GB"),
                "gate": ("WhatsApp 验号，免绑卡", "WhatsApp check, no card"),
                "life": ("7 天", "7 days"),
            },
            {
                "id": "jetfi-mgm-free-esim",
                "brand": ("JetFi", "JetFi"),
                "value": ("1GB", "1GB"),
                "gate": ("邮箱注册填邀请码", "Email sign-up, invite code"),
                "life": ("24 小时", "24 hours"),
            },
            {
                "id": "firsty-free-esim-global",
                "value": ("360MB/天", "360MB/day"),
                "gate": ("看广告，限速 1Mbps", "Ads, 1Mbps"),
                "life": ("余额 7 天", "Bank 7 days"),
            },
            {
                "id": "instabridge-free-esim-us",
                "value": ("首月 1GB", "1GB first month"),
                "gate": ("美国地址+验卡，号码不保证", "US address, card check, number not guaranteed"),
                "life": ("按账期", "Per cycle"),
            },
            {
                "id": "roam-app-quest-free-esim",
                "value": ("≈700MB", "About 700MB"),
                "gate": ("注册+打卡+广告", "Sign-up, check-in, ad"),
                "life": ("不过期", "No expiry"),
            },
            {
                "id": "airnova-checkin-esim-balance",
                "value": ("签到余额", "Check-in credit"),
                "gate": ("签到，细则未公开", "Check-ins, rules unpublished"),
                "life": ("按套餐", "Per plan"),
            },
            {
                "id": "plaza-premium-smart-traveller-free-1gb",
                "brand": ("环亚通 Smart Traveller", "Plaza Premium Smart Traveller"),
                "value": ("1GB", "1GB"),
                "gate": ("免费注册会员", "Free membership"),
                "life": ("一次性", "One-off"),
            },
            {
                "id": "kolet-virgin-atlantic-free-esim",
                "brand": ("Kolet × 维珍航空", "Kolet x Virgin Atlantic"),
                "value": ("1GB", "1GB"),
                "gate": ("邮箱注册+手机验证", "Email plus phone check"),
                "life": ("约 2 天", "About 2 days"),
            },
            {
                "id": "holafly-always-on-1gb-monthly",
                "value": ("1GB/月", "1GB/month"),
                "gate": ("先买任一 eSIM", "Buy any eSIM first"),
                "life": ("每 30 天", "Every 30 days"),
            },
            {
                "id": "gigsky-visa-complimentary-data",
                "value": ("1–3GB", "1-3GB"),
                "gate": ("合格 Visa 卡", "Qualifying Visa"),
                "life": ("15 天", "15 days"),
            },
            {
                "id": "flexiroam-mastercard-gdr-3gb",
                "brand": ("FlexiRoam × Mastercard", "FlexiRoam x Mastercard"),
                "value": ("3GB", "3GB"),
                "gate": ("合格万事达卡", "Qualifying Mastercard"),
                "life": ("15 天", "15 days"),
            },
            {
                "id": "travelgoogoo-visa-free-esim-apac",
                "brand": ("Travelgoogoo × Visa", "Travelgoogoo x Visa"),
                "value": ("1–2GB", "1-2GB"),
                "gate": ("亚太发行 Visa 卡", "Asia-Pacific Visa"),
                "life": ("365 天", "365 days"),
            },
            {
                "id": "trip-com-member-free-esim",
                "value": ("1GB/3天起", "From 1GB/3d"),
                "gate": ("白金及以上会员", "Platinum or above"),
                "life": ("3–5 天", "3-5 days"),
            },
            {
                "id": "klook-rewards-free-esim",
                "value": ("500MB–3GB", "500MB-3GB"),
                "gate": ("注册/等级券，需买 eSIM", "Tier voucher, with purchase"),
                "life": ("1–7 天", "1-7 days"),
            },
            {
                "id": "opera-android-free-esim-3gb",
                "value": ("3GB", "3GB"),
                "gate": ("11 个市场专属", "11 markets only"),
                "life": ("3 天", "3 days"),
            },
            {
                "id": "jetpac-eterna-free-esim",
                "value": ("100MB×4/年", "100MB x4/year"),
                "gate": ("10 国手机号接码", "Local number in 10 countries"),
                "life": ("长期", "Long-term"),
            },
        ],
    },
    "caveats": {
        "key": "checks",
        "short": ("提醒", "Checks"),
        "h2": ("提醒与待核实", "Caveats and open questions"),
        "items": [
            {
                "icon": "info",
                "t": ("纯数据，没有号码", "Data only, no number"),
                "b": (
                    "除 Instabridge 可能分到 +1 美国号外，上面这些免费档都是纯流量：收不到银行、微信、Telegram 的登"
                    "录验证码。需要号码就另配一张保号卡，别拿旅行 eSIM 当主号。",
                    "Apart from Instabridge, which may come with a +1 US number, every free offer here is data-only"
                    ": no bank, WeChat or Telegram verification codes. Keep a separate number if you need one and d"
                    "o not use a travel eSIM as your main line.",
                ),
            },
            {
                "icon": "esim",
                "t": ("云开与大陆漫游门槛", "Cloud activation and mainland roaming"),
                "b": (
                    "站内「大陆可用」的判据只有两条：允许在线开卡（云开），且漫游清单含中国内地。可用不等于能翻墙，"
                    "多数官网没说明数据是否绕开本地网络限制；国行手机多数不支持 eSIM，要写进实体 eUICC 卡。",
                    "Our mainland-China mark needs two things: the brand allows online activation and its roaming l"
                    "ist includes mainland China. Working there does not mean it bypasses local network restriction"
                    "s, most sites do not say, and most China-market phones need a physical eUICC card to hold the "
                    "profile.",
                ),
            },
            {
                "icon": "warn",
                "t": ("非货币代价", "The non-cash cost"),
                "b": (
                    "限一次、限速 1Mbps、每天看广告、余额 7 天过期、领了试用就没有首购折扣，这些都是成本。免费档还"
                    "随时可能改名单，Firsty 的 26 地停用就是最近的例子，出发前回官网再核一次。",
                    "One claim per user, a 1Mbps cap, daily ads, data that expires in 7 days and losing the first-p"
                    "urchase discount are all costs. Free tiers also change their lists without notice, as Firsty j"
                    "ust did in 26 places, so recheck the official page before you travel.",
                ),
            },
        ],
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 常青指南页：Wise Wisetag（2026-12-03）
# 与免费 eSIM 盘点同一套 /guides/<slug>/ 基础设施，但内容是「怎么操作」而不是榜单：
# layout=prose 走 build_site.py 的 render_prose_guide_page()，正文由 blocks 拼出来——
# 段落 / 三行结论 / 编号步骤 / 客服对话原文 / 提醒卡 / 要点卡 / 站内链接卡。
# 事实来源：Wise Help Centre「What's a Wisetag and how do I use it?」与「How do I edit my
# personal details?」，加上 2026-12-03 三张 Chat with Wise Support 实测截图（Xz1 提供）。
GUIDE_WISE_WISETAG: dict = {
    "slug": "change-wise-wisetag",
    "topic": ("银行与汇款", "Banking"),
    "layout": "prose",
    "cat": "bank",
    "icon": "bank",
    "verified": "2026-12-03",
    "h1": (
        "Wise App 如何找客服修改 Wisetag：只能重生成、不能自定义，改了就回不去",
        "How to Change Your Wisetag: Ask Wise Support for a New One",
    ),
    "seo_title": (
        "Wise Wisetag 怎么改：找客服重生成 + 中文名解法（2026 实测） · 羊毛情报局",
        "How to Change Your Wisetag in Wise (2026 Walkthrough)",
    ),
    "desc": (
        "Wisetag 不能自定义，但可以在 Wise App 内找客服重新生成：按名、姓或短名加随机数字三选一，改完永久不可逆。中"
        "文姓名账号会拿到随机字母，解法是在同一段对话里先请客服把姓名改成拉丁字符；附客服原话、操作路径与改前要算清"
        "的连带影响。",
        "Wise won't customise your @Wisetag, but support can regenerate it from your name plus a random number — pe"
        "rmanently. Here's how, and the Chinese-name fix.",
    ),
    "kicker": ("Wise 实操 · 2026 实测", "WISE HOW-TO · TESTED 2026"),
    "crumb": ("Wise Wisetag 怎么改", "Change your Wisetag"),
    "lead": (
        "Wisetag 就是别人在 Wise 里给你打钱时用的 @ 标签。不少人都想把它改成自己写得顺的样子——官方的答案是：不能自"
        "定义，但可以请客服重新生成一个，代价是旧的永久作废。",
        "Your Wisetag is the @handle other Wise users type to send you money. You can't choose what it says, but su"
        "pport can generate a new one from your first name, last name or a shortened name, plus a random number — a"
        "nd the change is permanent.",
    ),
    "read_note": (
        "Wise Help Centre 的 Wisetag 与个人资料帮助页，加 2026-12-03 三次客服对话截图；客服口径随地区与账户状态变化"
        "。",
        "The Wise Help Centre pages on Wisetags and personal details, plus three support chats from 3 Dec 2026; sup"
        "port wording varies by region and account status.",
    ),
    "meta_note": ("官方帮助中心 + 三次客服对话", "Official help pages + three support chats"),
    "jump_aria": ("本页目录", "On this page"),
    "card": {
        "icon": "bank",
        "kicker": ("Wise 实操指南", "WISE HOW-TO"),
        "title": ("Wisetag 改不了？找客服重生成", "Wisetag stuck? Ask support to remake it"),
        "desc": (
            "三选一格式、不可逆的代价、中文名先改拉丁字母 →",
            "Three formats, a permanent change, the Chinese-name fix →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：能改，但只有一种改法", "The short answer: yes, but only one way"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("能不能自定义", "Custom handle?"),
                            "v": (
                                "不能。官方原话是 “We don't offer custom Wisetags”：@ 后面的名字不能自己写。",
                                "No. Wise's own wording is “We don't offer custom Wisetags” — you can't type the na"
                                "me after the @.",
                            ),
                        },
                        {
                            "k": ("那怎么改", "So how?"),
                            "v": (
                                "在 App 内联系客服，发一句 “I would like to change my Wisetag.”，客服会按名、姓或短"
                                "名，加一串随机数字重新生成。",
                                "Message support in the app with “I would like to change my Wisetag.” They regenera"
                                "te it from your first name, last name or a shortened name, plus a random number.",
                            ),
                        },
                        {
                            "k": ("代价", "The catch"),
                            "v": (
                                "永久不可逆。客服原话：“This change is permanent, and you won't be able to restore "
                                "your previous Wisetag.”",
                                "It's permanent. Support's wording: “This change is permanent, and you won't be abl"
                                "e to restore your previous Wisetag.”",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "steps",
            "short": ("操作步骤", "Steps"),
            "h2": ("在 App 里找客服：5 步", "Finding support in the app: five steps"),
            "lead": (
                "iPhone 与安卓都在 Wise App 里操作，不用发邮件。",
                "On iPhone and Android this all happens in the Wise app — no email needed.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "打开 Wise App，点底部 Payments，在 Payment Tools 里能看到自己的 @Wisetag；也可以点"
                                "左上角头像/首字母，顺手确认 Wisetag 处于开启状态。",
                                "Open the Wise app, tap Payments at the bottom and find your @Wisetag under Payment"
                                " Tools. Your picture or initials top-left show it too — check the toggle is on whi"
                                "le you're there.",
                            ),
                        },
                        {
                            "text": (
                                "点左上角头像打开账户菜单，选 Help（帮助与支持），滑到底部点 Contact us。",
                                "Tap your picture top-left to open the account menu, choose Help, scroll to the bot"
                                "tom and tap Contact us.",
                            ),
                        },
                        {
                            "text": (
                                "在支持页选 Chat with Wise Support，等机器人把你转给人工客服。",
                                "Pick Chat with Wise Support and wait for the bot to hand you to a person.",
                            ),
                        },
                        {
                            "text": ("直接发这一句，不用解释原因。", "Send this line — no explanation needed."),
                            "say": ("I would like to change my Wisetag.", "I would like to change my Wisetag."),
                        },
                        {
                            "text": (
                                "按客服提示选名、姓或短名，确认「永久不可逆」后等它改完，回来在 Payments → Payment "
                                "Tools 看新标签。",
                                "Pick first name, last name or the shortened name when asked, confirm that it's per"
                                "manent, then check Payments → Payment Tools for the new tag.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("改完先把新标签发出去", "Send the new tag out first"),
                    "text": (
                        "新标签会同时出现在 Payment Tools 和你的资料页。旧的 @ 已经作废，把新链接或二维码重新发给要"
                        "给你打钱的人，别等对方打不进来才发现。",
                        "The new tag shows up in Payment Tools and on your profile. The old one is gone, so re-send"
                        " the new link or QR code to anyone who pays you — don't wait for a failed transfer to noti"
                        "ce.",
                    ),
                },
            ],
        },
        {
            "key": "chinese",
            "short": ("中文名坑", "Chinese names"),
            "h2": (
                "中文姓名账号：先请客服改拉丁字母，再重生成",
                "Chinese-name accounts: switch to Latin letters first",
            ),
            "lead": (
                "这是实测里唯一卡住的一步，官方帮助页没有写。",
                "This is the one step that stalls in testing, and the help pages don't mention it.",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "如果 Wise 账号的姓名是中文字符，按名或姓生成的 Wisetag 不会是拼音，而是一串随机字母加数字"
                        "。客服在实测对话里的解释与解法，原文如下：",
                        "If the name on your Wise account is in Chinese characters, a first-name or last-name Wiset"
                        "ag comes out as random letters and numbers, not pinyin. Here is what support said in our t"
                        "est chat, verbatim:",
                    ),
                },
                {
                    "t": "quote",
                    "caption": ("Chat with Wise Support · 2026-12-03", "Chat with Wise Support · 3 Dec 2026"),
                    "msgs": [
                        {
                            "who": "me",
                            "en": "I would like to change my Wisetag.",
                            "zh": "我想改一下我的 Wisetag。",
                        },
                        {
                            "who": "them",
                            "en": (
                                "You can't customize your Wisetag, but you can update it on your personal account. "
                                "The new Wisetag will be generated from your first name, last name, or a shortened "
                                "version of your name, plus a random number."
                            ),
                            "zh": (
                                "Wisetag 不能自定义，但个人账户可以更新。新的 Wisetag 会从你的名、姓或名字的缩写生"
                                "成，再加一个随机数字。"
                            ),
                        },
                        {
                            "who": "them",
                            "en": "This change is permanent, and you won't be able to restore your previous Wisetag.",
                            "zh": "这个更改是永久的，旧的 Wisetag 无法恢复。",
                        },
                        {
                            "who": "them",
                            "en": (
                                "It seems that because your name is in Chinese character so the system shows random"
                                " latter and number instead."
                            ),
                            "zh": "看起来是因为你的姓名是中文字符，所以系统给出来的是随机字母加数字。",
                        },
                        {
                            "who": "them",
                            "en": (
                                "There is a solution for this matter, is to change your name from chinese character"
                                " to latin character. If you want I can assist you to change it into latin characte"
                                "r."
                            ),
                            "zh": "这个问题有解法：把姓名从中文字符改成拉丁字符。需要的话我可以帮你改。",
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": (
                        "所以顺序很重要：先在同一段对话里把姓名改成与证件一致的拉丁写法，再让客服重生成 Wisetag。反"
                        "过来做，你只会再拿到一串随机字母。",
                        "So the order matters: get the name changed to the Latin spelling on your ID first, in the "
                        "same chat, then ask for the Wisetag. The other way round just earns you another string of "
                        "random letters.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "回客服一句并给出与护照一致的写法（例如 ZHANG SAN）：",
                                "Reply with the spelling exactly as printed on your passport, e.g. ZHANG SAN:",
                            ),
                            "say": (
                                "Could you also change my name from Chinese characters to Latin characters?",
                                "Could you also change my name from Chinese characters to Latin characters?",
                            ),
                        },
                        {
                            "text": (
                                "按客服要求上传证件。Wise 的法定姓名不能自己在 App 里改（字段是灰的），官方流程是由"
                                "客服核对改名文件与新证件；证件还没验证过的，只交新证件即可。",
                                "Upload whatever ID they ask for. A legal name can't be edited in the app — the fie"
                                "ld is greyed out — so Wise handles it after checking your documents: a name-change"
                                " document plus your new ID, or just the new ID if it hasn't been verified yet.",
                            ),
                        },
                        {
                            "text": (
                                "名字改好后，再请客服按名或姓生成 Wisetag。",
                                "Once the name is updated, ask them to generate the Wisetag from your first or last"
                                " name.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("拉丁写法必须与证件一致", "Spell it exactly as on your ID"),
                    "text": (
                        "Wise 用法定姓名做实名核验、发卡、开税票和收款。为了标签好读而写一个和护照对不上的名字，之"
                        "后的验证和收款核对都可能被卡；不确定就照护照资料页抄，字母一个都别改。",
                        "Wise uses your legal name for verification, your card, tax invoices and payments. A pretti"
                        "er spelling that doesn't match your passport will trip up verification and incoming transf"
                        "ers later; copy it from the passport data page and don't change a single letter.",
                    ),
                },
            ],
        },
        {
            "key": "before",
            "short": ("改前算账", "Before you confirm"),
            "h2": ("按下确认之前，先算清这几笔账", "Before you confirm, weigh these costs"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("只能三选一", "Three formats only"),
                            "text": (
                                "名、姓、短名，各配一个随机数字。不能挑数字、不能加符号，也不保证比现在的短。",
                                "First name, last name or a shortened name, each with a random number. No picking t"
                                "he digits, no symbols, and no promise it gets shorter.",
                            ),
                        },
                        {
                            "b": ("个人账户适用", "Personal accounts"),
                            "text": (
                                "客服原话限定 personal account。企业账户的 Wisetag 不一定走同一套流程，先问清楚。",
                                "Support's wording covers personal accounts. Business accounts may not follow the s"
                                "ame process, so ask before you start.",
                            ),
                        },
                        {
                            "b": ("姓名一动，全账户跟着动", "A name change follows you"),
                            "text": (
                                "Wise 卡、税票、转账收款人看到的都是法定姓名；改名可能触发重新核验，跨境收款方核对"
                                "也会看到新写法。",
                                "Your Wise card, tax invoices and the name payers see all use the legal name; chang"
                                "ing it can trigger re-verification.",
                            ),
                        },
                        {
                            "b": ("只是别人搜不到你？先看开关", "Can't be found? Check the toggle"),
                            "text": (
                                "Wisetag 默认可被发现，但可能被自己关掉。先在资料页确认它是开启状态，不一定要改标签"
                                "。",
                                "Wisetags are discoverable by default but can be switched off. Make sure yours is o"
                                "n before blaming the tag.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关：开户邀请与更多银行优惠", "Related: the Wise invite and more banking deals"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "wise-invite",
                            "kicker": ("详情页", "Detail page"),
                            "title": (
                                "Wise 邀请开户：免费实体卡或 £500 免手续费",
                                "Wise invite: free card or £500 fee-free transfer",
                            ),
                            "desc": (
                                "英区/欧区新人二选一，含居留证明抽查的风险提示。",
                                "UK and EEA newcomers pick one, with the residency-check risk spelled out.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部银行/汇款优惠", "All banking deals"),
        "deal": ("Wise 邀请详情", "Wise invite details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 常青指南页：2026 免费 AI API 额度（2026-12-03）
# 第三份指南，与免费 eSIM 盘点同一套榜单式版式（表格 + 分组卡片），但：
#   · cat=ai，面包屑 / 底部 CTA / 图标都指向 AI 专题，不再写死 eSIM；
#   · 对比表多一列「地区」（全球 / 中国区），不搬 eSIM 的「大陆可用」绿章；
#   · 多了两个 prose 小节：$0 组合用法（段落 + 要点 + 提醒）与 3 条 FAQ（结论表，不出 FAQPage）；
#   · 没有 caveats 节（三条提醒改写成 FAQ，避免和卡片里的「提醒」重复）。
# 九条全部取自 data/deals.json 与 data/deals_en.json 的在效条目，逐条直链 /d/<id>/；
# 改动任何一家的额度或有效期时，这里的 value / gate / note 要一起回核。
# OpenRouter 的 20 次/分钟、50 次/天（UTC 0 点重置，买过 $10 额度后升到 1,000 次/天）
# 取自官方 limits 文档，数据里只写了「有速率限制」，故正文用官方数字。
# （原在字典内）分类页「更多...」顶部的入口卡文案（2026-12-03）：与指南同一口径，卡片不另写一份。
GUIDE_FREE_AI_API: dict = {
    "slug": "free-ai-api-credits",
    "topic": ("AI 额度", "AI credits"),
    "cat": "ai",
    "icon": "ai",
    "published": "2026-12-03",
    "h1": (
        "2026 免费 AI API 额度盘点：9 家模型与搜索 API 的真实门槛与代价",
        "Free AI API Credits in 2026: Nine Model and Search APIs, Real Limits",
    ),
    "seo_title": (
        "2026 免费 AI API 额度盘点：9 家免卡与实名大模型 API 门槛 · 羊毛情报局",
        "Free AI API Credits (Dec 2026): 9 No-Card & Card Picks",
    ),
    "desc": (
        "免费 AI API 额度越送越少。本页只收最近一次核验仍在线的 9 个常青额度，按免绑卡 5 家与需卡或中国区实名 4 家"
        "拆开，逐家写清能领多少、要不要绑卡、多久过期，附首屏对比表、$0 搭 AI Agent 的组合用法与三条 FAQ，每家都标"
        "注最后核验日期。",
        "Nine free AI API credits still live at our latest check, split into no-card and card-or-ID tiers, with real l"
        "imits, expiry dates and a $0 agent stack.",
    ),
    "kicker": ("常青指南 · 2026", "EVERGREEN GUIDE · 2026"),
    "lead": (
        "AI 平台送额度的活动一波接一波，但多数是「一次性、要绑卡、几周就过期」。这一页只收最近一次核验仍在线的 9 个"
        "常青 API 额度，把你真正要付的代价写清楚。",
        "AI platforms keep handing out credits, but most are one-off, card-gated or gone within weeks. This page ke"
        "eps only the nine evergreen API allowances still live at our latest check (date above), with the strings "
        "attached spelled out.",
    ),
    "read_note": (
        "官方页面与本站核验记录；同品牌只列最值得领的一档。",
        "Official pages and our own checks; where a brand has several tiers, only the most useful one is listed.",
    ),
    "crumb": ("2026 免费 AI API 额度", "Free AI API credits 2026"),
    "count_note": ("{n} 条在效 API 额度 · {b} 个平台", "{n} live API allowances from {b} platforms"),
    "card": {
        "icon": "ai",
        "kicker": ("2026 免费 AI API 额度", "2026 FREE AI API CREDITS"),
        "title": ("9 家模型与搜索 API：免卡 5 家、需卡或实名 4 家", "9 APIs, with or without a card"),
        "desc": (
            "逐家写清额度、绑卡与有效期，附 $0 搭 Agent 组合用法 →",
            "Allowances, card checks and expiry, plus a $0 agent stack →",
        ),
    },
    "jump_aria": ("指南目录", "Guide sections"),
    "table": {
        "key": "pick",
        "short": ("怎么选", "Pick"),
        "h2": ("一眼看懂：9 个额度怎么排", "All nine at a glance"),
        "lead": (
            "先看要不要绑卡，再看有效期：免卡、每月重置的排前面；一次性或要实名的，按你能不能在窗口内用完来选。",
            "Check the strings before the dollar value: no-card and monthly-resetting first, one-off or ID-gated of"
            "fers only if you can use them inside the window.",
        ),
        "caption": (
            "按门槛从易到难排；「地区」列写官方可注册范围，中国区两条要大陆手机号或微信小程序账号。",
            "Ordered from the easiest claim to the most conditional; the Region column follows the official sign-up"
            " scope, and the two China offers need a mainland number or a WeChat mini-program account.",
        ),
        "region": True,
        "head": [
            ("品牌", "Brand"),
            ("额度", "Allowance"),
            ("门槛 / 代价", "Strings attached"),
            ("地区", "Region"),
            ("有效期", "Validity"),
        ],
        "rows": [
            {
                "id": "nebius-builder-program-credits",
                "value": ("$125 组合", "$125 bundle"),
                "gate": ("免费入会，双重邮箱验证", "Free to join, double opt-in"),
                "region": ("全球", "Global"),
                "life": ("90 天", "90 days"),
            },
            {
                "id": "e2b-hobby-100-sandbox-credits",
                "value": ("$100 沙盒", "$100 sandbox"),
                "gate": ("免绑卡，10 并发", "No card, 10 concurrent"),
                "region": ("全球", "Global"),
                "life": ("一次性", "One-off"),
            },
            {
                "id": "gladia-50-eur-credit",
                "value": ("€50（≈312 小时）", "€50 (about 312 h)"),
                "gate": ("免绑卡，默认开模型训练", "No card, training opt-in"),
                "region": ("全球", "Global"),
                "life": ("1 年", "1 year"),
            },
            {
                "id": "openrouter-qwen4-max-free",
                "value": ("$0 多模型", "$0 models"),
                "gate": ("建 Key 即用，20 次/分", "API key, 20 req/min"),
                "region": ("全球", "Global"),
                "life": ("每日限额", "Daily cap"),
            },
            {
                "id": "exa-api-40-credits-codes",
                "value": ("每月 $10＋$40 码", "$10/mo + $40 codes"),
                "gate": ("两个 $20 码可叠", "Two $20 codes stack"),
                "region": ("全球", "Global"),
                "life": ("每月重置", "Resets monthly"),
            },
            {
                "id": "isaacus-100-api-credits",
                "value": ("$100", "$100"),
                "gate": ("需绑卡才发额度", "Card required"),
                "region": ("全球", "Global"),
                "life": ("2 个月", "2 months"),
            },
            {
                "id": "firmable-dev-250-credit",
                "value": ("$250（1,000 credits）", "$250 (1,000 credits)"),
                "gate": ("发布周内新建开发者号", "Launch-week account"),
                "region": ("全球", "Global"),
                "life": ("用完为止", "Until used up"),
            },
            {
                "id": "iflytek-spark-x26-1b-free-tokens",
                "brand": ("讯飞星火", "iFlytek"),
                "value": ("10 亿 Tokens", "1B tokens"),
                "gate": ("大陆手机号＋实名", "Mainland phone + ID"),
                "region": ("中国区", "China only"),
                "life": ("31 天", "31 days"),
            },
            {
                "id": "tencent-cloudbase-miniprogram-ai-pack",
                "brand": ("腾讯云开发 CloudBase", "Tencent CloudBase"),
                "value": ("10 亿 Token＋10 万张图", "1B tokens + 100k images"),
                "gate": ("微信小程序号，限小程序端", "WeChat mini-program account"),
                "region": ("中国区", "China only"),
                "life": ("6 个月", "6 months"),
            },
        ],
    },
    "sections": [
        {
            "key": "nocard",
            "short": ("免卡 5 家", "No card"),
            "h2": ("免绑卡就能领的 5 家", "Five you can claim without a card"),
            "lead": (
                (
                    "这 5 家只要邮箱或 GitHub 登录，不填卡号也不会产生扣费；代价是额度一次性、有有效期，或者每天限"
                    "次数。"
                ),
                "An email or GitHub login is all these five need, and with no card there is no surprise charge. The"
                " cost is a one-off allowance, a hard expiry date, or a daily request cap.",
            ),
            "items": [
                {
                    "id": "nebius-builder-program-credits",
                    "value": ("$125 组合", "$125 bundle"),
                    "gate": (
                        "官网免费入会，填姓名邮箱公司与项目＋邮箱双验；只承诺 $25＋$25。",
                        "Free join with name, email, company; only $25 plus $25.",
                    ),
                },
                {
                    "id": "e2b-hobby-100-sandbox-credits",
                    "value": ("$100 一次性", "$100 one-off"),
                    "gate": (
                        "邮箱或 GitHub 开 Hobby 免绑卡；是 Agent 跑代码的沙盒，单次 1 小时。",
                        "Email or GitHub, no card; agent sandboxes, 1 hour, no VPS.",
                    ),
                },
                {
                    "id": "gladia-50-eur-credit",
                    "value": ("€50（≈312 小时）", "€50 (about 312 h)"),
                    "gate": (
                        "邮箱或 Google 注册即到账，约 312 小时异步转写；音频默认拿去训练，先关再传。",
                        "Email or Google; ~312 hours async; audio trains by default.",
                    ),
                },
                {
                    "id": "openrouter-qwen4-max-free",
                    "value": ("$0 多模型", "$0 models"),
                    "gate": (
                        "Google/GitHub 登录建 Key，模型名带 :free 就能调；20 次/分、每天 50 次。",
                        "Create a key, call :free models; 20 a minute, 50 a day.",
                    ),
                },
                {
                    "id": "exa-api-40-credits-codes",
                    "value": ("每月 $10＋$40 码", "$10/mo + $40 codes"),
                    "gate": (
                        "Billing 里兑 EXA20FREEBUFF、EXA20FIRESHIP 各 $20；社区码可能随时失效。",
                        "Redeem EXA20FREEBUFF and EXA20FIRESHIP; codes can expire.",
                    ),
                },
            ],
        },
        {
            "key": "card",
            "short": ("需卡/实名", "Card/ID"),
            "h2": ("要绑卡或中国区实名的 4 家", "Four that need a card or a Chinese ID"),
            "lead": (
                "这 4 家额度更大，但要么填卡号才发放，要么要大陆手机号与实名、微信小程序账号；先把账单页和弹窗勾选"
                "看清楚再领。",
                "These four are bigger, but each asks for something first: a payment method before credit is grante"
                "d, a mainland phone with real-name verification, or a WeChat mini-program account. Read the billin"
                "g page and the pop-up checkboxes before you claim.",
            ),
            "items": [
                {
                    "id": "isaacus-100-api-credits",
                    "value": ("$100", "$100"),
                    "gate": (
                        "注册后加上付款方式立刻到账、不扣费，2 个月内用完；只适合英文法律语料。",
                        "Add a payment method, no charge; English legal text only.",
                    ),
                },
                {
                    "id": "firmable-dev-250-credit",
                    "value": ("$250（1,000 credits）", "$250 (1,000 credits)"),
                    "gate": (
                        "发布周内新建开发者账号即得 $250；官方无截止日，之后注册只有 $100。",
                        "Launch-week accounts get $250; no end date, later $100.",
                    ),
                },
                {
                    "id": "iflytek-spark-x26-1b-free-tokens",
                    "brand": ("讯飞星火", "iFlytek"),
                    "value": ("10 亿 Tokens", "1B tokens"),
                    "gate": (
                        "大陆号注册＋实名，在模型广场领取，31 天有效；弹窗默认勾了按量计费。",
                        "Mainland number and real-name; untick auto billing.",
                    ),
                },
                {
                    "id": "tencent-cloudbase-miniprogram-ai-pack",
                    "brand": ("腾讯云开发 CloudBase", "Tencent CloudBase"),
                    "value": ("10 亿 Token＋10 万张图", "1B tokens + 100k images"),
                    "gate": (
                        "管理员报名，一账号一次、12-31 截止；只抵小程序与云函数。",
                        "Admins sign up by 31 Dec; mini-program calls only.",
                    ),
                },
            ],
        },
        {
            "key": "stack",
            "type": "prose",
            "short": ("$0 组合", "$0 stack"),
            "h2": ("$0 搭一个 AI Agent：四块额度怎么拼", "Building an agent for $0: which four to combine"),
            "lead": (
                "上面 9 家不必全领。把「想、搜、跑、听」四件事分别用免费额度顶上，一个能自己查资料、写代码、转写录"
                "音的 Agent 就能零成本跑起来。",
                "You do not need all nine. Give the agent a brain, a search tool, a place to run code and a way to "
                "hear audio, and it runs all year at no cost.",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "四家全部免绑卡：OpenRouter 当大脑，Exa 负责查资料，E2B 给它一个能跑代码的沙盒，Gladia 处理"
                        "录音与会议音频。一年下来账单是 $0，唯一的成本是你的时间。",
                        "All four need no card: OpenRouter is the brain, Exa supplies search, E2B gives it a sandbo"
                        "x to run code in, and Gladia handles audio. The bill for a year is $0; the only cost is yo"
                        "ur time.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("大脑：OpenRouter 的 :free 路由", "Brain: OpenRouter's :free router"),
                            "text": (
                                "Qwen4-Max、Hy4 Flash、Ling 3.2 Flash 轮着用，每天 50 次够跑通流程；1M 上下文能把整"
                                "篇文档塞进去。",
                                "Rotate Qwen4-Max, Hy4 Flash and Ling 3.2 Flash; 50 calls a day is enough to build "
                                "and test a workflow, and 1M context swallows a whole document.",
                            ),
                        },
                        {
                            "b": ("检索：Exa 的 Search 与 Contents", "Search: Exa's Search and Contents"),
                            "text": (
                                "按语义找人、找公司、找原文，Lite 搜索约 $4/千次；每月 $10 加两个 $20 码，够一个小"
                                "型 Agent 跑几个月。",
                                "Find people, companies and source pages by meaning, with Lite search around $4 per"
                                " thousand calls; $10 a month plus two $20 codes covers months of light use.",
                            ),
                        },
                        {
                            "b": ("手脚：E2B 沙盒", "Hands: the E2B sandbox"),
                            "text": (
                                "要让 Agent 真执行代码，就给它一个最长 1 小时、10 并发的沙盒；$100 按秒计费，跑几百"
                                "次小任务也够。",
                                "When the agent must actually run code, give it a sandbox good for an hour at a tim"
                                "e with 10 in parallel; $100 billed per second covers hundreds of small runs.",
                            ),
                        },
                        {
                            "b": ("耳朵：Gladia 转写", "Ears: Gladia transcription"),
                            "text": (
                                "会议录音、播客、视频字幕都能转，€50 约 312 小时，100+ 语种并带说话人分离。",
                                "Meetings, podcasts and video subtitles all transcribe; €50 is about 312 hours, acr"
                                "oss 100+ languages with speaker diarization.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("一次性额度当试跑预算", "Treat one-off credits as a trial budget"),
                    "text": (
                        "Nebius、E2B、Gladia 都是一次性额度，用完就停；长期跑要靠每月重置的 Exa 与每天重置的 OpenRo"
                        "uter 免费次数。真要上线接客，再换付费端点，别把业务压在没有 SLA 的免费档上。",
                        "Nebius, E2B and Gladia are one-off allowances that simply stop when spent; long runs lean "
                        "on Exa's monthly reset and OpenRouter's daily free calls. Once real users depend on it, mo"
                        "ve to a paid endpoint rather than sitting on a free tier with no SLA.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "opencode-free-models",
                            "kicker": ("常青指南", "Guide"),
                            "title": (
                                "OpenCode 免费模型与免费 API 限额对照",
                                "OpenCode free models and free LLM APIs",
                            ),
                            "desc": (
                                "内置限免、免费 API 与本地模型的额度、RPM/RPD 与接入步骤。",
                                "Built-in free models, free APIs and local models: limits and setup.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "faq",
            "type": "prose",
            "short": ("FAQ", "FAQ"),
            "h2": ("常见问题", "FAQ"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("这些额度会自动续期或扣费吗？", "Do these credits renew or charge me?"),
                            "v": (
                                "免绑卡那 5 家不会产生账单：Nebius 90 天、E2B 一次性、Gladia 一年，到期就是停用；Ex"
                                "a 的 $10 每月 1 日重置，OpenRouter 的免费次数按 UTC 每天重置。真正会扣钱的只有两条"
                                "：Isaacus 要先绑卡才发额度，讯飞星火的领取弹窗默认勾选「用完转按量计费」，不取消就"
                                "会按量扣费。",
                                "The five no-card offers cannot bill you: Nebius lasts 90 days, E2B is one-off, Gladia a year, and wh"
                                "en they end the API just stops.\n\nExa's $10 resets on the first of each month and OpenRouter's free c"
                                "alls reset every UTC day. Only two can charge you: Isaacus needs a card before credit is granted, an"
                                "d iFlytek's claim dialog ticks pay-as-you-go by default.",
                            ),
                        },
                        {
                            "k": (
                                "为什么网上流传的额度和你们写的不一样？",
                                "Why do other sites quote different limits?",
                            ),
                            "v": (
                                "免费额度改得比想象中勤：E2B 早前流传 20 个并发，官方定价页现在是 10；OpenRouter 的"
                                "免费模型几乎每周增减；讯飞的 10 亿 Tokens 只有 31 天有效期。本站每条都标了最后核验"
                                "日期，改数据时这份指南一起回核；数字对不上，以官方定价页当天的说法为准。",
                                "Free allowances change faster than posts do: E2B was widely quoted at 20 concurrent sandboxes and it"
                                "s pricing page now says 10, OpenRouter adds and drops free models almost weekly, and the iFlytek bil"
                                "lion tokens last 31 days.\n\nEvery entry here carries its last-checked date and this guide is rechecke"
                                "d with the data; when a number disagrees, the official pricing page that day wins.",
                            ),
                        },
                        {
                            "k": ("中国区那两条普通人能领吗？", "Can I claim the two China offers?"),
                            "v": (
                                "讯飞星火要大陆手机号与身份证实名，一个号领一次；腾讯云开发那条要一个微信小程序账号"
                                "（个人主体也能注册），报名后额度只在小程序端与云函数/云托管抵扣，不能当通用大模型 "
                                "API 用。没有这两样就别为它折腾。",
                                "iFlytek needs a mainland phone number plus real-name verification, once per accoun"
                                "t; the Tencent offer needs a WeChat mini-program account, which individuals can re"
                                "gister, and the credit only applies inside mini-program, cloud-function and cloud-"
                                "run calls, never as a general LLM API. Without those two, skip them.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "cat": ("看全部 AI 工具与额度", "All AI deals"),
        "archive": ("已结束的 AI 额度", "Ended AI credits"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 常青指南页：美区 TopCashback × Lyca Mobile（2026-12-03）
# Xz1 通过助理发来参考文章（lengchuan.cn 2026-10-26）并请 Zov 拍板「全做」，按站内文章式指南的
# 版式重写这一单。数字全部回核官方页面：TopCashback 美区 Lyca Mobile 商家页（$32、Online Purchase –
# First Purchase Only、One transaction per member、空购物车、100 天内 Missing Cash Back、返现不超过
# 订单金额）与 Lyca 官网 $33 High Data Plan（18GB、$7.50/30 天、促销价锁 6 个月、结算加 5% 监管费、
# 折扣价要求开启 Auto-Renewal）。邀请链接是 Xz1 的（trzosv），按站规 rel="sponsored noopener
# noreferrer" 并写明推广披露；datePublished 写真实首发日 2026-12-03（原先回填的 11-28 已改回）。
GUIDE_TOPCASHBACK_LYCA_US: dict = {
    "slug": "topcashback-lyca-mobile-us",
    "topic": ("返现与返利", "Cashback"),
    "layout": "prose",
    "cat": "esim",
    "icon": "esim",
    "published": "2026-12-03",
    "verified": "2026-11-29",
    "h1": (
        "美区 TopCashback × Lyca Mobile：$7.50 的 18GB 套餐，$32 返现怎么拿到手",
        "TopCashback US × Lyca Mobile: Claim $32 Back on a $7.50 18GB Plan",
    ),
    "seo_title": (
        "TopCashback 美区返现：Lyca Mobile 18GB $7.50 套餐拿 $32 返现（实操） · 羊毛情报局",
        "TopCashback US: $32 Back on a $7.50 18GB Lyca Plan (2026)",
    ),
    "desc": (
        "TopCashback 美区把 Lyca Mobile 的佣金全额返给会员：18GB 套餐 $7.50/30 天、促销价锁 6 个月，商家页显示 $32 "
        "返现，扣掉首月等于净赚约 $24。这一页按「注册 → 点对那档套餐 → 关自动续费 → 等追踪 → 100 天内申诉」拆成能照"
        "做的步骤，并把 One transaction per member、First Purchase Only、空购物车、5% 监管费与优惠码限制逐条写清；"
        "金额与规则随时会变，下单前以官方页面为准。",
        "TopCashback US pays $32 back on Lyca's 18GB plan at $7.50 per 30 days: sign up, pick that plan, stop renew"
        "al, track it and claim within 100 days.",
    ),
    "kicker": ("TopCashback 实操 · 美区", "TOPCASHBACK HOW-TO · US"),
    "crumb": ("美区 TopCashback × Lyca 返现", "TopCashback US × Lyca Mobile"),
    "lead": (
        "TopCashback 的模式很直接：商家付给它的佣金，它全额返给会员，所以一笔便宜套餐配上高比例返现，就能倒赚。Lyca"
        " Mobile 是美区最好上手的例子之一——18GB 套餐 $7.50/30 天、促销价锁 6 个月，TopCashback 商家页显示 $32 返现"
        "，扣掉首月仍有约 $24 的余量。金额随活动浮动，动手前请再看一眼页面。",
        "TopCashback passes the whole merchant commission back to members, so a cheap plan plus a high cashba"
        "ck rate can turn a profit.\n\nLyca Mobile is one of the easiest US examples: an 18GB plan at $7.50 per"
        " 30 days with the promo price held for six months, and $32 of cashback on the merchant page, leaving"
        " about $24 after the first month. Amounts move with each campaign, so check the page again before yo"
        "u buy.",
    ),
    "read_note": (
        "TopCashback 美区 Lyca Mobile 商家页与 Lyca 官网套餐页；返现能否追踪、能否通过审核由平台与商家决定。",
        "The TopCashback US Lyca Mobile merchant page and Lyca's own plan page; whether cashback tracks and is appr"
        "oved is up to the platform and the merchant.",
    ),
    "meta_note": ("TopCashback 与 Lyca 页面", "TopCashback and Lyca pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Lyca Mobile 返现", "Lyca Mobile cashback"),
    "card": {
        "icon": "esim",
        "kicker": ("美区返现攻略", "US CASHBACK GUIDE"),
        "title": ("Lyca 18GB $7.50：$32 返现怎么拿", "Lyca 18GB at $7.50: claim $32 back"),
        "desc": (
            "注册 → 点对套餐 → 关续费 → 等追踪，四步照做 →",
            "Sign up, pick the right plan, stop renewal, wait for tracking →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：付 $7.50，返 $32，净约 $24", "The short answer: pay $7.50, get $32 back"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("这一单要付多少", "What you pay"),
                            "v": (
                                "$7.50 是 18GB 套餐的首月价，Lyca 官网把它标成「促销价锁 6 个月」；美区站点结算会另"
                                "加 5% 监管费，实际扣款约 $7.88。",
                                "$7.50 is the first month of the 18GB plan, which Lyca labels a promo price held fo"
                                "r six months; the US checkout adds a 5% regulatory recovery fee, so about $7.88 le"
                                "aves your card.",
                            ),
                        },
                        {
                            "k": ("能返多少", "What comes back"),
                            "v": (
                                "商家页显示 $32；2026-10 的参考文章记的是 $32.32，同一条活动金额会随档期调整。",
                                "The merchant page shows $32; the October 2026 write-up recorded $32.32, and the fi"
                                "gure moves with each campaign.",
                            ),
                        },
                        {
                            "k": ("净收益", "Net result"),
                            "v": (
                                "约 $24（$32 − $7.88）。前提是返现正常追踪、商家审核通过；退款或没追踪上，就等于白"
                                "付一个月。",
                                "About $24 ($32 minus $7.88), provided the cashback tracks and is approved. A refun"
                                "d or a missed track leaves you paying for a month you didn't need.",
                            ),
                        },
                        {
                            "k": ("适合谁", "Who it suits"),
                            "v": (
                                "需要一个美国号码收验证码、或者短期要多一点美国流量的人。卡对你没用，只为返现下单并"
                                "不划算。",
                                "Anyone who needs a US number for verification texts or a chunk of US data for a fe"
                                "w months. If the SIM is useless to you, cashback alone isn't a reason to order.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "signup",
            "short": ("注册 TCB", "Sign up"),
            "h2": ("第一步：注册 TopCashback 美区", "Step one: open a TopCashback US account"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "TopCashback 靠品牌合作与推广位赚钱，所以「返现比套餐还贵」不是漏洞，而是它招揽会员的方式——"
                        "也正因为如此，金额会被随时调。",
                        "TopCashback earns from brand partnerships and promotions, so cashback worth more than the "
                        "plan isn't a loophole; it's how the site recruits members, and why the numbers keep moving"
                        ".",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "先关掉广告拦截（AdGuard、uBlock、Brave Shields 都算），或直接开一个干净的无痕窗口"
                                "。返现靠 Cookie 认来源，被拦掉了就追踪不到。",
                                "Turn off ad blockers first — AdGuard, uBlock, Brave Shields all count — or use a c"
                                "lean incognito window. Cashback is tracked by cookie, and a blocked one never regi"
                                "sters.",
                            ),
                        },
                        {
                            "text": (
                                "用邀请链接注册美区账号：邮箱、密码、验证邮箱。美区账号只处理美元单，和英区账号不通"
                                "用。",
                                "Register the US account through an invite link: email, password, confirm the email"
                                ". A US account only handles US orders and doesn't work on the UK site.",
                            ),
                        },
                        {
                            "text": (
                                "注册完搜 Lyca Mobile，确认商家页上能看到 $32 和那条 18GB 促销；看不到就先别下单。",
                                "Then search Lyca Mobile and confirm the merchant page shows $32 and the 18GB promo"
                                ". If it doesn't, don't order yet.",
                            ),
                        },
                    ],
                },
                {
                    "t": "sponsor",
                    "label": (
                        "通过邀请链接注册 TopCashback 美区",
                        "Sign up at TopCashback US with the invite link",
                    ),
                    "href": "https://www.topcashback.com/ref/trzosv",
                    "note": (
                        "邀请链接：通过它注册，邀请人可能获得一笔奖励；你拿到的返现金额与下单价格不变。",
                        "Referral link: the inviter may earn a reward when you join through it; your cashback and t"
                        "he price you pay are unchanged.",
                    ),
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("追踪到账 ≠ 能提现", "Tracked is not paid"),
                    "text": (
                        "下单后返现通常 7 天内出现在账号里，但要等退货期结束、商家确认后才变成可提现。提现方式与门"
                        "槛在账号的 Cash Out 页面。",
                        "Cashback usually appears in your account within seven days, but it only becomes withdrawab"
                        "le once the returns window closes and the merchant confirms. Payout methods and minimums s"
                        "it on the Cash Out page in your account.",
                    ),
                },
            ],
        },
        {
            "key": "plan",
            "short": ("点对套餐", "Find the plan"),
            "h2": ("第二步：在商家页里点对那档 18GB", "Step two: find the 18GB plan inside the merchant page"),
            "lead": (
                "全程最容易错的一步：别点页面顶部那颗大按钮。",
                "The step people get wrong: don't press the big button at the top.",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "Lyca 商家页顶部是一颗很大的 Get Cash Back 按钮，点它直接落到 Lyca 首页——买到哪一档全看首页"
                        "当时怎么排，很容易变成 5GB 或无限量档，返现资格就和这条活动对不上。正确做法是往下滑到「Lyc"
                        "a Mobile promotions」，点 “18GB Data Plan for $7.50/Month for 6 Months” 这一条，从它进购买"
                        "流程。",
                        "At the top of the Lyca merchant page is a big Get Cash Back button that drops you on Lyca's homepage"
                        ", where the plan you end up with is whatever the homepage happens to show — often the 5GB or unlimit"
                        "ed tier, which doesn't match this offer.\n\nInstead, scroll to the Lyca Mobile promotions block and st"
                        "art the purchase from the “18GB Data Plan for $7.50/Month for 6 Months” link.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "确认购物车是空的：TopCashback 条款要求从空购物车开始下单，否则返现可能不认。",
                                "Start from an empty cart: TopCashback's terms require it, or the cashback may not "
                                "count.",
                            ),
                        },
                        {
                            "text": (
                                "从促销位进 Lyca，选 18GB（官网标题是 $33 High Data Plan，18GB、$7.50/30 天）；结算"
                                "时选 eSIM，二维码发邮箱，不用等邮寄。",
                                "Enter Lyca from that link and pick 18GB — Lyca titles it the $33 High Data Plan at"
                                " $7.50 per 30 days. Choose eSIM at checkout and the QR code arrives by email inste"
                                "ad of waiting for post.",
                            ),
                        },
                        {
                            "text": (
                                "填邮编、姓名、邮箱与收货地址，验证邮箱后付款；结算页会多一行 5% 监管费，首月实付约"
                                " $7.88。",
                                "Enter a zip code, name, email and address, verify the email and pay; checkout adds"
                                " a 5% regulatory recovery fee, so the first month comes to about $7.88.",
                            ),
                        },
                        {
                            "text": (
                                "别用商家页之外找到的优惠码：条款明确排除未在 TopCashback 展示的 code，用了可能整单"
                                "没有返现。",
                                "Don't add a coupon found elsewhere: codes not shown on the TopCashback page are ex"
                                "cluded, and one can cost you the entire cashback.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("促销价挂在自动续费上", "The promo price rides on auto-renewal"),
                    "text": (
                        "Lyca 的套餐条款写明：要享受折扣价必须开启 Auto-Renewal，折扣只覆盖首月与页面标明的续订次数"
                        "；一旦关掉续费，后续月份恢复原价。返现只认这一单，所以只买首月的人不必为它留着续费。",
                        "Lyca's plan terms say the discounted price requires auto-renewal to stay switched on and c"
                        "overs the first 30 days plus the renewals listed on the page; switch it off and later mont"
                        "hs revert to the full price. Cashback only looks at this one order, so a single month does"
                        "n't need renewal left on.",
                    ),
                },
            ],
        },
        {
            "key": "renew",
            "short": ("关续费", "Stop renewal"),
            "h2": ("第三步：买完马上关掉自动续费", "Step three: switch off auto-renewal straight away"),
            "lead": (
                "返现和续费是两件事，关续费不影响这一单的返现。",
                "Cashback and renewal are separate; turning one off leaves the other alone.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "收到订单确认与 eSIM 二维码后，登录 Lyca 账户（My Lyca）。",
                                "Once the order confirmation and the eSIM QR code arrive, sign in to My Lyca.",
                            ),
                        },
                        {
                            "text": (
                                "在套餐设置里把 Auto-Renew 关掉，按提示确认「到期后不续订」；页面若只给客服入口，就"
                                "发消息写明只买首月、不要续费。",
                                "Switch Auto-Renew off in the plan settings and confirm it ends at expiry. If the a"
                                "ccount only offers support, message them that you want the first month only.",
                            ),
                        },
                        {
                            "text": (
                                "把关闭成功的页面截图，和订单确认邮件放在一起，申诉时会用到。",
                                "Screenshot the confirmation and keep it with the order email; a claim may need it.",
                            ),
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": (
                        "只买首月最省：18GB 对一张备用卡不算小，用不上就只付首月。要长期用也行，6 个月 $45 减 $32 "
                        "返现约 $13，折合每月约 $2.2——前提是你真的用得上那些流量。",
                        "One month is usually enough: 18GB is a lot for a backup line, so if you won't use it, pay "
                        "the first month and stop. Keeping it isn't crazy either — six months at $45 minus $32 is a"
                        "bout $13, roughly $2.20 a month — if you actually use the data.",
                    ),
                },
            ],
        },
        {
            "key": "track",
            "short": ("等追踪", "Tracking"),
            "h2": ("第四步：等追踪，100 天内可以申诉", "Step four: wait for tracking, with 100 days to claim"),
            "lead": (
                "没自动出现不等于没了，但申诉有窗口。",
                "Missing cashback isn't lost cashback, but the window closes.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "下单后看 TopCashback 的 Earnings / Cash Back activity，确认这笔已经 tracked。",
                                "Check Earnings and Cash Back activity in TopCashback to see the order tracked.",
                            ),
                        },
                        {
                            "text": (
                                "状态会停在 pending：要等商家确认（常与退货期挂钩）才变 payable，别把 pending 当到"
                                "账。",
                                "It then sits at pending until the merchant confirms, which usually waits on the re"
                                "turns window; pending is not paid.",
                            ),
                        },
                        {
                            "text": (
                                "完全没出现就提交 Missing Cash Back Claim：条款给的窗口是下单后 100 天内，附订单号"
                                "、下单时间、金额与确认邮件截图。",
                                "If nothing appears, file a Missing Cash Back Claim within the 100 days the terms a"
                                "llow, with the order number, time, amount and a screenshot of the confirmation.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("退款、换套餐、乱用码都会被拒", "Refunds and stray coupons void it"),
                    "text": (
                        "退款、改套餐或用了未经 TopCashback 展示的优惠码，返现会被拒。参考文章的评论区里就有人反馈"
                        "下单后被退款。",
                        "Refunded orders, plan changes and orders using a coupon TopCashback doesn't list get rejec"
                        "ted — readers of the original write-up reported refunds after ordering.",
                    ),
                },
            ],
        },
        {
            "key": "caution",
            "short": ("硬规则", "Rules"),
            "h2": ("这一单的四条硬规则", "Four rules this order runs into"),
            "lead": (
                "都写在商家页的 Cash Back terms 里，逐条对上再下单。",
                "All four sit in the merchant page's cash back terms; check each before ordering.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("一位会员一单：", "One transaction per member: "),
                            "text": (
                                "One transaction per member。参与过同一活动早期场次的账号不一定还有资格，平台没写明"
                                "会不会追溯旧单；没参与过的账号最稳。",
                                "One transaction per member. Accounts that joined an earlier round may not qualify "
                                "again, and the page doesn't say whether old orders count; an account that never to"
                                "ok part is the safe case.",
                            ),
                        },
                        {
                            "b": ("只认线上首单：", "Online first purchase only: "),
                            "text": (
                                "Online Purchase – First Purchase Only。门店、电话下单、非首单都不算。",
                                "Online Purchase – First Purchase Only: in-store, phone orders and repeat purchases"
                                " don't count.",
                            ),
                        },
                        {
                            "b": ("返现不超过订单金额：", "Cashback is capped at the order: "),
                            "text": (
                                "条款原文是 cash back cannot exceed the total purchase amount，所以最多也就抵掉这一"
                                "单。",
                                "The wording is that cash back cannot exceed the total purchase amount, so the payo"
                                "ut can't be worth more than this one order.",
                            ),
                        },
                        {
                            "b": ("订单与优惠码限制：", "Order and coupon limits: "),
                            "text": (
                                "$0 订单不给返现；只能用 TopCashback 页面上展示的优惠码；返现按商品价格算，不含税费"
                                "与运费。",
                                "A $0 order earns nothing, only coupons shown on the TopCashback page are allowed, "
                                "and cashback covers the item price without tax or shipping.",
                            ),
                        },
                        {
                            "b": ("60 天不用即失效：", "Unused for 60 days: "),
                            "text": (
                                "Lyca 的号码连续 60 天不用会失效。",
                                "Lyca's SIM and number expire after 60 days of no use.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "next",
            "short": ("接着看", "Next"),
            "jump": False,
            "h2": ("接着看：英区那条返现线", "Next: the UK cashback route"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "topcashback-lebara-uk-esim",
                            "kicker": ("英区攻略", "UK GUIDE"),
                            "title": (
                                "英区 TopCashback × Lebara：两单 £1.48 拿回 £26",
                                "TopCashback UK × Lebara: £26 back on two £1.48 orders",
                            ),
                            "desc": (
                                "Uswitch 与 Confused.com 两个渠道，附 eSIM 激活与关续费 →",
                                "Two comparison routes, plus eSIM activation and stopping renewal →",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看 eSIM 专题全部在效优惠", "All live eSIM deals"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 常青指南页：英区 TopCashback × Lebara eSIM（2026-12-03）
# 参考文章 lengchuan.cn 2026-08-17（两车：Uswitch £12.6 / Confused £17），按站内版式重写并回核当前口径：
#   · TopCashback 英区 Uswitch Mobile：SIM Only Purchase £12；Confused.com Sim Only：SIM Purchase £14
#     （8 月那篇写 £12.6 / £17，已下调；两家都写明同一会员账户 18 个月只算一笔、只认新客、只认线上）；
#   · Lebara 5GB：Uswitch 报价显示前 4 个月 £1.48、之后 £4.95，1 个月合约、无信用检查；
#   · eSIM 目前只给「用 iPhone Air / iPhone Duo 入网的新客」开，购买页选 Yes 拿 eSIM 二维码。
# 邀请链接是 Xz1 的英区链接（aisuvx）；激活流程与 APN 沿用参考文章的实测写法。
GUIDE_TOPCASHBACK_LEBARA_UK: dict = {
    "slug": "topcashback-lebara-uk-esim",
    "topic": ("返现与返利", "Cashback"),
    "layout": "prose",
    "cat": "esim",
    "icon": "esim",
    "published": "2026-12-03",
    "verified": "2026-11-29",
    "h1": (
        "英区 TopCashback × Lebara：£1.48 的 5GB 套餐，两单拿回 £26 返现",
        "TopCashback UK × Lebara: Two £1.48 Orders, £26 Back",
    ),
    "seo_title": (
        "TopCashback 英区返现：Lebara £1.48 套餐两单拿 £26 与 eSIM 激活（实操） · 羊毛情报局",
        "TopCashback UK: £26 Back on Two £1.48 Lebara eSIM Plans",
    ),
    "desc": (
        "英区 TopCashback 上 Lebara 5GB 套餐 £1.48/月：走 Uswitch Mobile 返 £12、Confused.com 返 £14，两单各付 £1.4"
        "8，合计返 £26。这一页把「关拦截开无痕 → 两个渠道各下一单 → 选 iPhone Air 拿 eSIM → 国内模拟英国激活（WiFi "
        "Calling、5588、APN uk.lebara.mobi）→ MyLebara 关自动续费 → 追踪与 100 天申诉」整条链路写清，并列出 18 个月"
        "一笔、只认新客、新人 £10 只能 BACS 提现这些坑。",
        "Lebara's £1.48 5GB plan earns £12 via Uswitch and £14 via Confused.com on TopCashback UK: two orders, the "
        "eSIM, activation steps and stopping renewal.",
    ),
    "kicker": ("TopCashback 实操 · 英区", "TOPCASHBACK HOW-TO · UK"),
    "crumb": ("英区 TopCashback × Lebara 返现", "TopCashback UK × Lebara"),
    "lead": (
        "英区这单的性价比更高：Lebara 的 5GB 套餐优惠价 £1.48/月，TopCashback 上 Uswitch Mobile 与 Confused.com 两"
        "个比价渠道各给一笔 SIM 返现，两家返现加起来 £26，成本只有两份 £1.48。真正难的不是下单，是别掉追踪、把 eSIM"
        " 激活、再把自动续费关掉。",
        "The UK version pays better: Lebara's 5GB plan runs at £1.48 a month on promo, and TopCashback's two compar"
        "ison routes pay £12 from Uswitch Mobile and £14 from Confused.com. £26 back for two £1.48 orders. The hard"
        " parts aren't ordering — they're keeping the tracking, activating the eSIM and stopping the renewal, in th"
        "at order.",
    ),
    "read_note": (
        "TopCashback 英区两个商家页与 Uswitch 的 Lebara 报价；eSIM 激活与 APN 来自参考文章与公开实测，Lebara 官方仍"
        "要求在英国境内激活。",
        "The two TopCashback UK merchant pages and the Uswitch Lebara listing; activation steps and APN follow the "
        "original write-up and public tests, while Lebara still asks for activation inside the UK.",
    ),
    "meta_note": ("TopCashback 英区与 Uswitch 页面", "TopCashback UK and Uswitch pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Lebara UK 返现", "Lebara UK cashback"),
    "card": {
        "icon": "esim",
        "kicker": ("英区返现攻略", "UK CASHBACK GUIDE"),
        "title": ("Lebara £1.48：两单拿回 £26", "Lebara at £1.48: £26 back on two orders"),
        "desc": (
            "Uswitch 与 Confused.com 各一单，附激活与关续费 →",
            "One order on each route, plus activation and renewal →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：花 £2.96，返 £26", "The short answer: spend £2.96, get £26 back"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("两单各付多少", "What each order costs"),
                            "v": (
                                "£1.48 是 Lebara 5GB 套餐的优惠月价：Uswitch 现在标「前 4 个月 £1.48，之后 £4.95」"
                                "（早前是前 3 个月，随活动变）。两单各付 £1.48，共 £2.96。",
                                "£1.48 is the promo monthly price of Lebara's 5GB plan: Uswitch currently shows the"
                                " first four months at £1.48 and £4.95 after that (three months in earlier rounds)."
                                " Two orders come to £2.96.",
                            ),
                        },
                        {
                            "k": ("能返多少", "What comes back"),
                            "v": (
                                "Uswitch Mobile 的 SIM Only 返 £12，Confused.com Sim Only 返 £14。8 月那篇写的 £12."
                                "6 与 £17 已经下调；两笔独立，合计 £26。",
                                "Uswitch Mobile pays £12 for a SIM-only purchase and Confused.com Sim Only £14. The"
                                " August figures of £12.60 and £17 have come down; together they make £26.",
                            ),
                        },
                        {
                            "k": ("新人奖励", "New-member bonus"),
                            "v": (
                                "走邀请链接注册、账上攒到 £10 返现后通常另有一笔新人奖励（口径常见 £10），但它一般"
                                "只能 BACS 提到英国银行账户，没有英国卡就提不出来。",
                                "Joining through an invite link and reaching £10 of tracked cashback usually brings"
                                " a bonus (commonly £10), but it typically pays by BACS to a UK bank account, so it"
                                "'s unreachable without one.",
                            ),
                        },
                        {
                            "k": ("净收益", "Net result"),
                            "v": (
                                "约 £23（£26 − £2.96）；新人奖励能提现的话上限约 £33。前提是两单都追踪成功、被商家"
                                "确认。",
                                "About £23 (£26 minus £2.96), up to roughly £33 if the bonus can be withdrawn, prov"
                                "ided both orders track and are approved.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "prep",
            "short": ("操作六步", "Six steps"),
            "h2": (
                "第一步：关拦截、开无痕、注册英区",
                "Step one: block nothing, browse clean, join the UK site",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "TopCashback 靠 Cookie 与跳转记住「这笔单是我带来的」。广告拦截插件、Brave 的 Shields、以及"
                        "一部分隐私扩展会把这段链路掐断，之后再申诉很麻烦。所以先做一个干净环境：关掉所有拦截插件，"
                        "或者开一个没装插件的无痕窗口，全程别中途换窗口。",
                        "TopCashback records that an order came from it through cookies and redirects. Ad blockers,"
                        " Brave Shields and some privacy extensions break that chain, and claims afterwards are pai"
                        "nful. Start clean: switch every blocker off, or open an incognito window with none install"
                        "ed, and stay in it.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "用邀请链接注册英区账号（邮箱、密码、验证邮箱），登录后确认账号里能看到 Earnings 页"
                                "。",
                                "Register the UK account through an invite link, confirm the email, then check the "
                                "Earnings page is there.",
                            ),
                        },
                        {
                            "text": (
                                "分别搜 Uswitch Mobile 与 Confused.com Sim Only，确认两个商家页都还挂着 SIM 返现。",
                                "Search Uswitch Mobile and Confused.com Sim Only and confirm both merchant pages st"
                                "ill offer SIM cashback.",
                            ),
                        },
                    ],
                },
                {
                    "t": "sponsor",
                    "label": (
                        "通过邀请链接注册 TopCashback 英区",
                        "Sign up at TopCashback UK with the invite link",
                    ),
                    "href": "https://www.topcashback.co.uk/ref/aisuvx",
                    "note": (
                        "邀请链接：通过它注册，邀请人可能获得一笔奖励；你拿到的返现金额与下单价格不变。",
                        "Referral link: the inviter may earn a reward when you join through it; your cashback and t"
                        "he price you pay are unchanged.",
                    ),
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("两单要两个邮箱", "Two orders, two emails"),
                    "text": (
                        "Lebara 用邮箱识别账户，同一个邮箱下第二单会被当成老客户，拿不到新客价也拿不到返现。第二单"
                        "换一个没用过的邮箱（Gmail 加号别名通常也算同一个邮箱，别用）。",
                        "Lebara identifies accounts by email, so a second order on the same address counts as an ex"
                        "isting customer and loses both the price and the cashback. Use a fresh address for the sec"
                        "ond order — plus-aliases often count as the same mailbox, so avoid them.",
                    ),
                },
            ],
        },
        {
            "key": "routes",
            "short": ("两条渠道", "Two routes"),
            "h2": ("第二步：两条渠道各下一单", "Step two: one order on each route"),
            "lead": (
                "Uswitch 与 Confused.com 是两家不同的比价站，返现各自独立。",
                "Uswitch and Confused.com are different comparison sites, each paying its own cashback.",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": ("先做 Uswitch 这单：", "Start with Uswitch:"),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "TCB 搜 Uswitch Mobile，进商家页点 Get Cashback（SIM Only Purchase £12）。",
                                "Search Uswitch Mobile on TopCashback and press Get Cashback for the £12 SIM-only o"
                                "ffer.",
                            ),
                        },
                        {
                            "text": (
                                "选 Compare SIM only deals，找到 Lebara Mobile 的 5GB、£1.48/月 档。",
                                "Choose Compare SIM only deals and find Lebara Mobile's 5GB plan at £1.48 a month.",
                            ),
                        },
                        {
                            "text": (
                                "点 Buy now → Continue 跳到 Lebara 购买页；填写与付款见下一节。",
                                "Press Buy now then Continue to reach Lebara's checkout; the form and payment are i"
                                "n the next section.",
                            ),
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": ("再做 Confused.com 这单：", "Then the Confused.com order:"),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "TCB 搜 Confused.com，进 Sim Only 商家页点 Get Cashback（£14）。",
                                "Search Confused.com on TopCashback and press Get Cashback for £14 on the Sim Only "
                                "page.",
                            ),
                        },
                        {
                            "text": (
                                "选 Compare SIM only deals，同样挑 Lebara 5GB £1.48 档。",
                                "Choose Compare SIM only deals and pick the same Lebara 5GB plan at £1.48.",
                            ),
                        },
                        {
                            "text": (
                                "用一个没用过的邮箱下单，别和第一单共用。",
                                "Order with an email you haven't used, not the one from the first order.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "esim",
            "jump": False,
            "short": ("拿 eSIM", "Get the eSIM"),
            "h2": ("第三步：选 iPhone Air 拿 eSIM", "Step three: pick the iPhone Air option for an eSIM"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "进 Lebara 购买页后会问到：Are you purchasing this Plan for iPhone Air?（iPhone Air 只支持 "
                        "eSIM）。选 Yes，走的就是 eSIM，二维码发到邮箱，不用等实体卡邮寄。",
                        "Lebara's checkout asks whether the plan is for an iPhone Air, a phone that only takes eSIM"
                        ". Answer yes and the QR code arrives by email instead of a plastic SIM in the post.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "填邮箱（收验证码与二维码用）、名、姓、密码。",
                                "Enter the email for the code and QR code, then first name, last name and a passwor"
                                "d.",
                            ),
                        },
                        {
                            "text": (
                                "地址填一个真实存在的英国邮编（比价站会用它核对覆盖），门牌号写到能过校验即可。",
                                "Use a real UK postcode — the comparison site checks coverage with it — and any hou"
                                "se number that passes the form.",
                            ),
                        },
                        {
                            "text": (
                                "付款：英区 PayPal 或银行卡（AMEX / Mastercard / Visa）付 £1.48，成功后等邮件里的 e"
                                "SIM 二维码。",
                                "Pay £1.48 by UK PayPal or card (Amex, Mastercard, Visa) and wait for the eSIM QR c"
                                "ode by email.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("官方写的是「在英国激活」", "Officially: activate in the UK"),
                    "text": (
                        "Lebara 官方口径是新 eSIM 要在英国境内激活。有人在境内直接扫码也成功了（2026-11 的公开实测"
                        "），但这属于灰区：失败就走退款，或者找在英国的人帮忙激活。别把重要号码押在这张卡上。",
                        "Lebara's official line is that a new eSIM has to be activated in the UK. Some users report"
                        " activating from abroad (a public test in November 2026), but that's a grey area: if it fa"
                        "ils, refund it or have someone in the UK activate it. Don't put an important number on thi"
                        "s line.",
                    ),
                },
            ],
        },
        {
            "key": "activate",
            "jump": False,
            "short": ("激活", "Activate"),
            "h2": ("第四步：在国内模拟英国本地激活", "Step four: mimic a UK activation from abroad"),
            "lead": (
                "顺序很重要：先飞行模式，再连英国 IP，再开 WiFi Calling。",
                "The order matters: airplane mode first, then a UK IP, then Wi-Fi Calling.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "扫码添加 eSIM，然后打开飞行模式、关闭定位。",
                                "Add the eSIM from the QR code, then switch on airplane mode and turn location off.",
                            ),
                        },
                        {
                            "text": (
                                "连一个英国原生 IP 的 WiFi（英国家宽或英国手机热点都行，别用机房节点）。",
                                "Connect to Wi-Fi with a UK IP — a UK home line or a UK phone hotspot; avoid datace"
                                "ntre VPN nodes.",
                            ),
                        },
                        {
                            "text": (
                                (
                                    "在系统设置里给这张卡打开 WiFi Calling，等状态栏出现 WiFi Call 或 Lebara WiFi C"
                                    "all。"
                                ),
                                "Turn on Wi-Fi Calling for that line in system settings and wait for WiFi Call or L"
                                "ebara WiFi Call in the status bar.",
                            ),
                        },
                        {
                            "text": (
                                "拨 5588，听到语音提示后挂断，初始化就完成了。",
                                "Dial 5588, listen for the recorded message and hang up; that completes initialisat"
                                "ion.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("漫游没数据就手填 APN", "No data while roaming? Set the APN"),
                    "text": (
                        "在 APN 里手动加一条：名称 uk.lebara.mobi、用户名 wap、密码 wap。填完重启一次，数据与短信验"
                        "证码都靠它。",
                        "Add an APN by hand: name uk.lebara.mobi, username wap, password wap. Restart once afterwar"
                        "ds; data and verification texts depend on it.",
                    ),
                },
            ],
        },
        {
            "key": "renew",
            "jump": False,
            "short": ("关续费", "Stop renewal"),
            "h2": ("第五步：进 MyLebara 关掉自动续费", "Step five: stop auto-renewal in MyLebara"),
            "lead": (
                "£1.48 只在前几个月，之后是 £4.95，不用就一直扣；关掉续费不影响这一单的返现。",
                "£1.48 lasts a few months, then £4.95 keeps charging until you stop it — switching renewal off does"
                "n't touch this order's cashback.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "登录 MyLebara（邮箱 + 购买时设的密码），绑定这张卡的号码。",
                                "Sign in to MyLebara with the email and password you set, and link the number.",
                            ),
                        },
                        {
                            "text": (
                                "在 Your Plans 旁点 Manage，把 Automatic renewal 的开关关掉。",
                                "Next to Your Plans press Manage and switch Automatic renewal off.",
                            ),
                        },
                        {
                            "text": (
                                "弹出 You are about to cancel your plan 时选 Cancel Plan，并截图留档。",
                                "When it asks whether you're about to cancel the plan, choose Cancel Plan and keep "
                                "a screenshot.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "track",
            "jump": False,
            "short": ("追踪", "Tracking"),
            "h2": ("第六步：追踪、90 天验证期与申诉", "Step six: tracking, the 90-day check and claims"),
            "lead": (
                "两家渠道都要过验证期，别看到 pending 就以为到账。",
                "Both routes sit through a validation period; pending is not paid.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "下单后回 TCB 的 Earnings 看是否 tracked：两单应各出现一条（Uswitch £12、Confused £"
                                "14）。",
                                "Back on TopCashback's Earnings page, check both orders tracked — £12 from Uswitch "
                                "and £14 from Confused.",
                            ),
                        },
                        {
                            "text": (
                                "状态会停在 pending：条款写明要过 90 天验证期才推进，商家确认后才 payable。",
                                "They stay at pending: the terms give a 90-day validation period before the merchan"
                                "t confirms and the cashback becomes payable.",
                            ),
                        },
                        {
                            "text": (
                                "没追踪就提 Missing Cashback Claim，窗口是下单后 100 天内。",
                                "If nothing tracks, file a Missing Cashback Claim within 100 days of the order.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("硬规则", "Rules"),
            "h2": ("这一单的四条硬规则", "Four rules this order runs into"),
            "lead": (
                "条款都在 TCB 商家页底部，逐条对上再下单。",
                "The terms sit at the bottom of each merchant page; check them before ordering.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("只认新客：", "New customers only: "),
                            "text": (
                                "两个渠道都排除「已经是该运营商客户」的订单；手里已有 Lebara 号码的，这一单不算。",
                                "Both routes exclude anyone already with the carrier, so an existing Lebara number "
                                "doesn't qualify.",
                            ),
                        },
                        {
                            "b": ("18 个月一笔：", "One per 18 months: "),
                            "text": (
                                "同一会员账户、同一渠道 18 个月内只算一笔，重复下单没有第二笔返现。",
                                "One transaction per member account on each route every 18 months; a repeat order e"
                                "arns nothing.",
                            ),
                        },
                        {
                            "b": ("只认线上：", "Online only: "),
                            "text": (
                                "电话下单、线下门店与套餐升级都不算，必须是点过返现链接后在线完成的单。",
                                "Phone orders, shops and plan upgrades don't count; the order has to be completed o"
                                "nline after clicking through the cashback link.",
                            ),
                        },
                        {
                            "b": ("返现按商品价算：", "Cashback covers the item price: "),
                            "text": (
                                "不含增值税、运费与其他费用；用了未经 TCB 展示的优惠码可能整单作废。",
                                "Not VAT, delivery or other fees, and a coupon TopCashback doesn't list can void th"
                                "e order.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "next",
            "jump": False,
            "short": ("接着看", "Next"),
            "h2": ("接着看：美区那条线与长期保号", "Next: the US route and keeping the number"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "topcashback-lyca-mobile-us",
                            "kicker": ("美区攻略", "US GUIDE"),
                            "title": (
                                "美区 TopCashback × Lyca：$7.50 套餐返 $32",
                                "TopCashback US × Lyca: $32 back on a $7.50 plan",
                            ),
                            "desc": (
                                "同一种玩法换到美区，18GB 与 100 天申诉 →",
                                "The same play in the US, with 18GB and a 100-day claim window →",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "lebara-uk-payg-esim",
                            "kicker": ("站内条目", "On the site"),
                            "title": (
                                "Lebara 英国预付 eSIM：0 月租、90 天一次付费动作保号",
                                "Lebara UK prepaid eSIM: no monthly fee, one paid action per 90 days",
                            ),
                            "desc": (
                                "不想靠 £4.95 月租养号，走这条 →",
                                "If £4.95 a month is too much just to keep a number, take this route →",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看 eSIM 专题全部在效优惠", "All live eSIM deals"),
        "deal": ("Lebara 保号详情", "Lebara number-keeping details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 常青指南页：Google Workspace 土区买域名（2026-12-04）
# 文章式指南（layout=prose），结构是本站自己的：三行结论 → 值不值与门槛 → 精简步骤 →
# 续费与退款规则 → 注意事项 → 来源。规则类事实只取 Google Workspace 帮助中心
# 「Purchase a domain when you sign up for Google services」「Manage domain registration renewals」
# （均 2026-12-02 更新）与 Squarespace 帮助页；操作细节标为「常见反馈」。
# 价格口径：.com ₺75.00 TRY/年来自维护者本人实购账单与社区多处报价；2026-12-04 走土区注册流程到
# 选域名页（未建号、未付款）时 .app 显示 ₺85.00 TRY/年。不写任何生成或虚构注册信息的做法。
GUIDE_WORKSPACE_TR_DOMAIN: dict = {
    "slug": "google-workspace-turkey-domain",
    "topic": ("域名与云", "Domains & cloud"),
    "layout": "prose",
    "cat": "cloud",
    "icon": "cloud",
    "published": "2026-12-04",
    "verified": "2026-12-04",
    "h1": (
        "Google Workspace 土区买域名：.com 约 ₺75/年，先把续费与取消规则看懂",
        "Buying a Cheap Domain Through Google Workspace in Türkiye",
    ),
    "seo_title": (
        "Workspace 土区买域名：.com ₺75/年 · 羊毛情报局",
        "Google Workspace Türkiye Domain: .com for ₺75 a Year",
    ),
    "desc": (
        "注册 Google Workspace 时把地区选为土耳其，可用 TRY 价格买到 Squarespace 注册的域名，.com 常见为 ₺75/年。这"
        "页先讲值不值与门槛，再给精简步骤，并按官方帮助页写清只能逐年续费、15 天内须验证联系信息。",
        "Pick Türkiye as your Google Workspace region and a .com via Squarespace often costs ₺75 a year. What it ta"
        "kes, the steps, and Google's renewal rules.",
    ),
    "kicker": ("域名实操 · 土区计价", "DOMAIN HOW-TO · TÜRKIYE PRICING"),
    "crumb": ("Workspace 土区买域名", "Workspace Türkiye domain"),
    "lead": (
        "Google Workspace 注册流程里有一个「获取新的自定义域名」选项，域名由 Squarespace 注册、Google 代收费，价格"
        "跟着你选的国家走。地区选土耳其时按 TRY 计价，.com 常见是一年 ₺75，比多数注册商的首年价还低。它不是免费域名"
        "，而是一份每年要续的订阅。",
        "Google Workspace sign-up offers to register a new domain for you: Squarespace is the registrar, Google bil"
        "ls it, and the price follows the country you pick. With Türkiye selected it is priced in lira, and a .com "
        "often comes to ₺75 a year — cheaper than most registrars' first-year price. It is not a free domain but a "
        "yearly subscription.",
    ),
    "read_note": (
        "Google Workspace 帮助中心两篇域名页（2026-12-02 更新）与 Squarespace 帮助页；价格来自实购账单与社区报价，2"
        "026-12-04 复核选域名页；标「常见反馈」的未经官方确认。",
        "Two Google Workspace Help pages on domains (updated 2 Dec 2026) and a Squarespace Help article; prices fro"
        "m a real invoice and community reports, with the domain-search step rechecked on 4 Dec 2026; items marked "
        "as common reports aren't confirmed by Google.",
    ),
    "meta_note": ("官方帮助页 + 复核注册流程", "Official help pages + sign-up flow recheck"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Google Workspace 域名注册", "Google Workspace domain registration"),
    "card": {
        "icon": "cloud",
        "kicker": ("域名实操指南", "DOMAIN HOW-TO"),
        "title": ("Workspace 土区买域名：.com 约 ₺75/年", "Workspace Türkiye: a .com for about ₺75/yr"),
        "desc": (
            "值不值、门槛、精简步骤与官方续费退款规则 →",
            "Who it suits, the steps, and Google's renewal and refund rules →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：便宜，但它是年费订阅", "The short answer: cheap, but it's a yearly bill"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("多少钱", "Price"),
                            "v": (
                                ".com 社区报价与实购账单均为 ₺75.00 TRY/年（约合人民币 10–11 元，随汇率浮动）；2026"
                                "-12-04 复核时 .app 显示 ₺85.00 TRY/年。价格会变，下单以结账页为准。",
                                "A .com is ₺75.00 TRY a year in community reports and on a real invoice; on 4 Dec 2"
                                "026 a .app showed ₺85.00 TRY a year. Prices change — go by the checkout page.",
                            ),
                        },
                        {
                            "k": ("适合谁", "Who it suits"),
                            "v": (
                                "想要一个常规后缀的长期域名做邮箱、博客或接 Cloudflare，能用真实信息完成注册、手上"
                                "有能付 TRY 的 Visa/Mastercard 的人。",
                                "Anyone who wants a mainstream domain to keep for email, a blog or Cloudflare, can "
                                "register with genuine details, and has a Visa or Mastercard that pays in lira.",
                            ),
                        },
                        {
                            "k": ("最大的坑", "The big catch"),
                            "v": (
                                "Workspace 试用结束会按月扣费，记得只取消 Workspace、保留域名订阅；ICANN 联系信息 1"
                                "5 天内不验证，域名会被暂停。",
                                "The Workspace trial turns into a monthly charge, so cancel Workspace but keep the "
                                "domain subscription; and skip the ICANN contact check for 15 days and the domain i"
                                "s suspended.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "worth",
            "short": ("值不值", "Worth it?"),
            "h2": ("值不值，门槛在哪", "Is it worth it, and what it takes"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "域名在 Squarespace 名下，Google 负责扣费与续费，DNS、转出、改 NS 都在 Squarespace 后台做，"
                        "和在普通注册商买的域名没有本质区别。差别在于：你得先开一个 Google Workspace 账号，地区一旦"
                        "选定不能再改，续费也只能一年一年来。",
                        "The domain sits with Squarespace as registrar while Google handles billing and renewal; DN"
                        "S, transfers and nameservers are all managed in Squarespace, much like a domain from any o"
                        "ther registrar. The differences: you need a Google Workspace account first, the country ca"
                        "n't be changed once chosen, and renewal goes one year at a time.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("真实可验证的注册信息", "Genuine, verifiable details"),
                            "text": (
                                "选域名后要填企业与注册人信息（土耳其格式的地址栏，电话预填 +90），这些交给 ICANN "
                                "登记，联系邮箱还要在 15 天内验证。填不出真实信息就别做这一单。",
                                "After choosing a domain you fill in business and registrant details — Turkish-form"
                                "at address fields and a phone number prefilled with +90. They go to ICANN, and the"
                                " contact email must be verified within 15 days. If you can't give genuine details,"
                                " skip this one.",
                            ),
                        },
                        {
                            "b": ("一张能付 TRY 的卡", "A card that pays in lira"),
                            "text": (
                                "常见反馈：实体 Visa/Mastercard 较顺，部分虚拟卡会被拒。",
                                "Common reports: physical Visa and Mastercard cards go through more easily; some vi"
                                "rtual cards are declined.",
                            ),
                        },
                        {
                            "b": ("一个能收验证码的手机号", "A phone that gets the code"),
                            "text": (
                                "注册时要手机验证。常见反馈：网络环境不理想时这一步容易失败。",
                                "Sign-up includes phone verification. Common reports say this step often fails on a"
                                " poor network connection.",
                            ),
                        },
                        {
                            "b": ("只能新注册", "New registrations only"),
                            "text": (
                                "这个入口是买一个新域名，已经在别处的域名不能转进来享受这个价格。",
                                "This route registers a new domain; a domain you already hold elsewhere can't be tr"
                                "ansferred in at this price.",
                            ),
                        },
                        {
                            "b": ("中国大陆用户", "Mainland China"),
                            "text": (
                                "注册流程、手机验证与后续管理能否顺利完成，因网络与卡而异，动手前请自行复核。",
                                "Whether sign-up, phone verification and later management work depends on your netw"
                                "ork and card; recheck before you start.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "steps",
            "short": ("步骤", "Steps"),
            "h2": ("精简步骤：从注册到只留域名", "The steps: from sign-up to domain only"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "打开 Google Workspace 注册页开始免费试用，员工数可选「只有你」，地区选土耳其（Türk"
                                "iye）。地区决定计价币种，注册后不能更改；IP 与所选国家不一致时页面会出红字提示。",
                                "Start a Google Workspace free trial, set the team size to just you and the region "
                                "to Türkiye. The region sets the billing currency and can't be changed after sign-u"
                                "p; a red notice appears if your IP suggests another country.",
                            ),
                        },
                        {
                            "text": (
                                "到域名这一步选「获取新的自定义域名」，搜索想要的名字，确认价格列写的是 TRY/年。同"
                                "名常用后缀显示 Unavailable 时换个名字或后缀再查。",
                                "At the domain step choose to get a new custom domain, search a name and check the "
                                "price column reads TRY per year. If a name shows Unavailable, try another name or "
                                "extension.",
                            ),
                        },
                        {
                            "text": (
                                "填写企业与注册人信息（WHOIS 隐私默认开启），再设置管理员账号并完成手机验证。",
                                "Enter the business and registrant details (WHOIS privacy is on by default), then s"
                                "et up the admin account and pass phone verification.",
                            ),
                        },
                        {
                            "text": (
                                "付款。官方写明注册时立即扣满一年的域名费；域名费与对应税费可能分在不同月份扣。",
                                "Pay. Google charges the full one-year registration right away; the fee and the tax"
                                " on it may land in different months.",
                            ),
                        },
                        {
                            "text": (
                                "打开注册邮箱，点 ICANN 联系信息验证邮件，15 天内完成。",
                                "Open the sign-up inbox and confirm the ICANN contact-verification email within 15 "
                                "days.",
                            ),
                        },
                        {
                            "text": (
                                "进管理控制台「结算 → 订阅」：取消 Workspace 商务版订阅，保留「域名注册」订阅，需要"
                                "长期持有就把它设为自动续订。",
                                "In the Admin console go to Billing → Subscriptions: cancel the Workspace plan, kee"
                                "p the Domain Registration subscription, and set it to auto-renew if you want to ke"
                                "ep the domain.",
                            ),
                        },
                        {
                            "text": (
                                "要改 DNS 或 NS（比如托管到 Cloudflare），去 Squarespace 登录页点 Continue with Goo"
                                "gle，用这个 Workspace 账号登录，在域名后台修改。",
                                "To change DNS or nameservers (to Cloudflare, say), sign in at Squarespace with Con"
                                "tinue with Google using the Workspace account and edit them in the domains dashboa"
                                "rd.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("取消 Workspace 不会连带取消域名", "Cancelling Workspace keeps the domain"),
                    "text": (
                        "Squarespace 帮助页写明：通过 Google 取消 Workspace 账号不会自动取消域名，域名继续由 Google"
                        " 扣费续费。常见反馈：Workspace 订阅取消后不能在同一账号加回。",
                        "Squarespace's help page says cancelling the Google Workspace account doesn't cancel the do"
                        "main; Google keeps billing it. Common reports add that a cancelled Workspace plan can't be"
                        " added back to the same account.",
                    ),
                },
            ],
        },
        {
            "key": "renewal",
            "short": ("续费退款", "Renewal & refunds"),
            "h2": ("续费、取消与退款：官方怎么写", "Renewal, cancellation and refunds: Google's rules"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("只能逐年续", "One year at a time"),
                            "text": (
                                "不能一次付多年，也不能在年度续订日之前提前续；要长期持有就在管理控制台开自动续订，"
                                "并保证付款方式有效。",
                                "You can't pay for several years at once or renew before the annual date. To keep t"
                                "he domain, turn on auto-renew in the Admin console and keep the payment method val"
                                "id.",
                            ),
                        },
                        {
                            "b": ("自动续订的时间", "When auto-renew runs"),
                            "text": (
                                "自动续订在实际续订日前 7 天进行，续费在下个月初从主付款方式扣。",
                                "Auto-renew runs 7 days before the renewal date, and the charge hits the primary pa"
                                "yment method at the start of the following month.",
                            ),
                        },
                        {
                            "b": ("关掉就回不来", "Off means off"),
                            "text": (
                                "在 Workspace 里取消域名自动续订后，不能再加回这个账号；之后想续要找域名注册商。",
                                "Once you cancel domain auto-renewal in Workspace you can't add it back to the acco"
                                "unt; renewing after that goes through the registrar.",
                            ),
                        },
                        {
                            "b": ("15 天验证", "15-day verification"),
                            "text": (
                                "购买后 15 天内不确认联系信息，注册商必须暂停域名，暂停期间 Gmail 无法收发这个域名"
                                "的邮件。",
                                "If the contact details aren't confirmed within 15 days, the registrar must suspend"
                                " the domain, and Gmail can't send or receive mail for it.",
                            ),
                        },
                        {
                            "b": ("退款很窄", "Refunds are narrow"),
                            "text": (
                                "官方写明 All sales are final。自动续订后续订日已过，不退；只有在到期前 7 天内取消"
                                "订阅、且已被扣续费，才可能联系支持申请退款。.com/.net 这类通用后缀注册后 5 天内取"
                                "消，域名会被释放给他人注册。",
                                "Google says all sales are final. Once an auto-renewal date passes there's no refun"
                                "d; only if you cancel within the 7 days before expiry after being charged might su"
                                "pport refund it. Cancel a generic TLD such as .com or .net within 5 days of regist"
                                "ering and it is released for others to register.",
                            ),
                        },
                        {
                            "b": ("可以转出", "You can transfer out"),
                            "text": (
                                "想换注册商可以转出，但要在到期续订日之前完成。",
                                "You can move the domain to another registrar, but finish before the renewal date.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("注意事项", "Watch-outs"),
            "h2": ("动手前的几条提醒", "Before you start"),
            "blocks": [
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("不要用虚假身份信息", "Don't use false identity details"),
                    "text": (
                        "注册人信息要交给 ICANN 登记，联系方式必须真实可验证。信息对不上，域名可能被暂停，所有权争"
                        "议时也难以证明域名是你的。本站不提供编造信息或绕过风控的方法。",
                        "Registrant details go to ICANN and the contact details must be genuine and verifiable. Mis"
                        "matched details can get the domain suspended and make ownership hard to prove in a dispute"
                        ". We don't cover making up details or getting around risk checks.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("不是免费域名", "Not a free domain"),
                            "text": (
                                "它是每年续费的订阅，算账时按年费算；续费价以当年账单为准，汇率也会让人民币成本上下"
                                "浮动。",
                                "It's a yearly subscription, so budget it as one; the renewal price is whatever tha"
                                "t year's invoice says, and exchange rates move the cost in your own currency.",
                            ),
                        },
                        {
                            "b": ("记下试用结束日", "Note the trial end date"),
                            "text": (
                                "Workspace 试用 14 天后按月扣费。没取消就会多付一个月的套餐费。",
                                "The Workspace trial runs 14 days, then bills monthly; forget to cancel and you pay"
                                " for a month of the plan.",
                            ),
                        },
                        {
                            "b": ("多人共管", "Shared admin"),
                            "text": (
                                "常见反馈：可在管理控制台给其他账号授权管理；同一个账号也能在 Squarespace 看到这个"
                                "域名。",
                                "Common reports: you can grant other accounts admin access in the Admin console, an"
                                "d the same account sees the domain in Squarespace.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": (
                                "https://knowledge.workspace.google.com/admin/domains/purchase-a-domain-when-you-si"
                                "gn-up-for-google-services"
                            ),
                            "kicker": ("Google 官方帮助", "Google Workspace Help"),
                            "title": (
                                "Purchase a domain when you sign up for Google services",
                                "Purchase a domain when you sign up for Google services",
                            ),
                            "desc": (
                                "注册商、一次扣一年、15 天 ICANN 验证、5 天释放与 All sales are final。",
                                "Registrar, one-year charge, 15-day ICANN check, 5-day release, all sales final.",
                            ),
                        },
                        {
                            "href": (
                                "https://knowledge.workspace.google.com/admin/domains/manage-domain-registration-re"
                                "newals"
                            ),
                            "kicker": ("Google 官方帮助", "Google Workspace Help"),
                            "title": ("Manage domain registration renewals", "Manage domain registration renewals"),
                            "desc": (
                                "自动续订、不能多年付、关闭后不能加回与 7 天退款口径。",
                                "Auto-renew, no multi-year payment, no re-adding, and the 7-day refund rule.",
                            ),
                        },
                        {
                            "href": (
                                "https://support.squarespace.com/hc/en-us/articles/24615057474061-Where-do-I-update"
                                "-a-Squarespace-domain-I-registered-through-Google-Workspace"
                            ),
                            "kicker": ("Squarespace Domains", "Squarespace Domains"),
                            "title": (
                                "Where do I update a Squarespace domain I registered through Google Workspace?",
                                "Where do I update a Squarespace domain I registered through Google Workspace?",
                            ),
                            "desc": (
                                "哪些事在 Google 做、哪些在 Squarespace 做，以及取消 Workspace 不会取消域名。",
                                "What Google handles, what Squarespace handles, and why cancelling Workspace keeps "
                                "the domain.",
                            ),
                        },
                        {
                            "href": "https://blog.zrf.me/p/Google-Workspace-Domains/",
                            "kicker": ("社区参考", "Community post"),
                            "title": (
                                "blog.zrf.me 的注册与续费记录",
                                "A sign-up and renewal write-up on blog.zrf.me",
                            ),
                            "desc": (
                                "第二年续费账单仍为 75.00 TRY 的个人记录，仅作价格参考。",
                                "One person's record of a second-year renewal still at 75.00 TRY; price reference o"
                                "nly.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部云与域名优惠", "All cloud and domain deals"),
        "deal": ("相关详情", "Related details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 常青指南页：OpenCode 免费模型与免费 API（2026-12-04）
# 文章式指南（layout=prose），新增 table 内容块（两张对照表：海外平台 7 家、国内平台 4 家）。
# 额度与限制只取官方页面（2026-12-04 实读）：OpenCode Console Models（11 款限时免费模型、
# OPENCODE_DISABLE_FREE_MODELS、免费期数据留存）、OpenCode Providers（/connect、/models、Ollama
# 自动发现、OPENROUTER_API_KEY）、OpenRouter limits、build.nvidia.com FAQ、Groq rate limits、
# Gemini API pricing 与 available regions、Cloudflare Workers AI pricing、Ollama pricing、
# 魔搭 API-Inference limits、智谱 BigModel 定价、火山方舟免费推理额度、DeepSeek 定价。
# 社区帖只取结构与常见坑，标「常见反馈」；不写测速数字，不写任何绕过限制的方法。
# 第 4 列：中文「大陆可用」，英文「Sign-up notes」（英文页不写大陆可用口径）。
# 详情页 opencode-zen-free-models 仍写 12 款（含 Beam Free），官方表 12-04 只剩 11 款，待维护者确认后再改数据。
GUIDE_OPENCODE_FREE: dict = {
    "slug": "opencode-free-models",
    "topic": ("AI 编程", "AI coding"),
    "layout": "prose",
    "cat": "ai",
    "icon": "ai",
    "published": "2026-12-04",
    "verified": "2026-12-04",
    "h1": (
        "OpenCode 免费模型怎么用：内置限免、免费 API 与本地模型的限额对照",
        "Free Models in OpenCode: Built-in Freebies, Free APIs and Local Models",
    ),
    "seo_title": (
        "OpenCode 免费模型与免费 API 限额对照 · 羊毛情报局",
        "OpenCode Free Models and Free LLM APIs: Limits Compared",
    ),
    "desc": (
        "OpenCode 自带 11 款限时免费模型，也能接 OpenRouter、NVIDIA NIM、Groq、Gemini、魔搭、智谱等免费 API 或本地 "
        "Ollama。这页按官方页面列出各家免费额度、RPM/RPD 限制与门槛，附 OpenCode 接入步骤、三种搭配与注意事项。",
        "OpenCode ships 11 limited-time free models and can use free APIs like OpenRouter, NVIDIA NIM, Groq and Gem"
        "ini, or local Ollama. Limits, setup and caveats.",
    ),
    "kicker": ("AI 编程 · 免费模型", "AI CODING · FREE MODELS"),
    "crumb": ("OpenCode 免费模型", "OpenCode free models"),
    "lead": (
        "OpenCode 是开源的终端 AI 编程代理，自带一批限时免费模型，也能用 /connect 接入任何一家模型平台。免费的路子"
        "大致三条：客户端内置的限免模型、各平台的免费 API 档、以及在自己电脑上跑的本地模型。",
        "OpenCode is an open-source AI coding agent for the terminal. It ships a set of limited-time free models an"
        "d can connect to almost any model provider with /connect. There are three ways to run it for free: the bui"
        "lt-in free models, the free tiers of hosted APIs, and models running on your own machine.",
    ),
    "read_note": (
        "各平台官方文档，2026-12-04 读取；标「常见反馈」的未经官方确认，未写明的汇总在「提醒与待核实」。",
        "Each provider's official docs, read 4 Dec 2026; items marked as common reports aren't confirmed by the pro"
        "vider, and anything not stated is collected under Caveats and open questions.",
    ),
    "meta_note": ("各平台官方文档", "Official provider docs"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("OpenCode 免费模型", "OpenCode free models"),
    "card": {
        "icon": "ai",
        "kicker": ("OpenCode 免费模型指南", "OPENCODE FREE MODELS"),
        "title": ("内置限免、免费 API 与本地模型怎么选", "Built-in, free APIs or local models"),
        "desc": (
            "11 家平台的免费额度与 RPM/RPD 限制，附接入步骤 →",
            "Free allowances and rate limits across 11 providers, plus setup →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": (
                "先说结论：先用内置限免，再接一家免费 API 兜底",
                "The short answer: built-in first, one free API as backup",
            ),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("最省事", "Easiest"),
                            "v": (
                                "装好 OpenCode 后在 /models 里直接选带 Free 的模型，官方表 2026-12-04 共 11 款，全"
                                "部限时免费、只能在 OpenCode 客户端里用。",
                                "Install OpenCode and pick a model marked Free in /models. The official table liste"
                                "d 11 on 4 Dec 2026, all free for a limited time and only inside the OpenCode clien"
                                "t.",
                            ),
                        },
                        {
                            "k": ("长期免费", "Longer-term free"),
                            "v": (
                                "OpenRouter 的 :free 模型、NVIDIA NIM、Groq Free、Gemini API 免费档按次数或 token "
                                "限流但没有到期日；本地 Ollama 不限量，只看你的电脑。",
                                "OpenRouter's :free models, NVIDIA NIM, Groq's Free plan and the Gemini API free ti"
                                "er are rate-limited but have no end date; local Ollama has no cap beyond your hard"
                                "ware.",
                            ),
                        },
                        {
                            "k": ("最大的坑", "The big catch"),
                            "v": (
                                "限免模型随时下架，部分模型免费期会留存数据；别把公司代码或密钥交给免费档，关键任务"
                                "留一家付费按量 API 作后备。",
                                "Free models can disappear any day and some keep your data during the free period. "
                                "Keep company code and secrets off free tiers, and hold a pay-as-you-go API in rese"
                                "rve for work that matters.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "limits",
            "short": ("读懂限额", "Limits"),
            "h2": ("先读懂限额：RPM、RPD 与 TPD", "Reading the limits: RPM, RPD and TPD"),
            "lead": (
                "免费档几乎都按这几种口径限流，编程代理一次任务会连发很多请求。",
                "Free tiers almost all limit by these measures, and a coding agent fires many requests per task.",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "RPM 是每分钟请求数，RPD 是每天请求数，TPM / TPD 是每分钟 / 每天 token 数。编程代理读文件、"
                        "改代码、跑工具时会连续发请求，每天 50 次的额度可能一两个任务就用完；看免费档时先看 RPD 与 "
                        "TPD，再看 RPM。",
                        "RPM is requests per minute, RPD requests per day, and TPM / TPD tokens per minute / per da"
                        "y. A coding agent sends a stream of requests as it reads files, edits code and calls tools"
                        ", so a 50-a-day cap can be gone after one or two tasks. Check RPD and TPD first, then RPM.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("限时免费", "Limited-time free"),
                            "text": (
                                "OpenCode 内置的 Free 模型、各家的新模型首发限免：不用注册别的平台，但随时可能转收"
                                "费或下架。",
                                "OpenCode's built-in Free models and launch promotions: nothing else to sign up for"
                                ", but they can turn paid or vanish at any time.",
                            ),
                        },
                        {
                            "b": ("长期免费档", "Standing free tiers"),
                            "text": (
                                "OpenRouter、NIM、Groq、Gemini、Cloudflare、智谱 Flash 等：没有到期日，靠 RPM / RPD"
                                " / TPD 或每日额度限流，规则也会调整。",
                                "OpenRouter, NIM, Groq, Gemini, Cloudflare and Zhipu's Flash models: no end date, c"
                                "apped by RPM, RPD, TPD or a daily allowance, and the rules still change.",
                            ),
                        },
                        {
                            "b": ("一次性额度", "One-off credit"),
                            "text": (
                                "火山方舟这类新用户赠送：用完即止，适合试跑，不适合长期当主力。",
                                "New-user grants such as Volcengine Ark's: gone once spent, fine for a trial, not f"
                                "or everyday use.",
                            ),
                        },
                        {
                            "b": ("本地模型", "Local models"),
                            "text": (
                                "Ollama 在自己电脑上跑，不限次数，代价是显存、内存和模型大小。",
                                "Ollama runs on your own computer with no request cap; the cost is VRAM, RAM and mo"
                                "del size.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "global",
            "short": ("海外平台", "Global"),
            "h2": ("海外平台：7 条免费路子对照", "Global providers: seven free options"),
            "blocks": [
                {
                    "t": "table",
                    "key": "global",
                    "caption": (
                        "按上手难度排；「大陆可用」列只写官方写明的情况，标 — 的为官方未写明，汇总在「提醒与待核实」。",
                        "Ordered from easiest to set up; the sign-up notes column lists what each provider asks for"
                        ", and anything we haven't confirmed is collected under Caveats and open questions.",
                    ),
                    "head": [
                        ("平台", "Provider"),
                        ("免费内容", "Free allowance"),
                        ("限制", "Limits"),
                        ("大陆可用", "Sign-up notes"),
                        ("来源", "Source"),
                    ],
                    "rows": [
                        {
                            "id": "opencode-zen-free-models",
                            "name": ("OpenCode 内置免费模型", "OpenCode built-in free models"),
                            "value": ("11 款限时免费模型", "11 limited-time free models"),
                            "gate": (
                                "只能在 OpenCode 客户端内用；Big Pickle 等 5 款免费期留存数据",
                                "OpenCode client only; 5 of them, Big Pickle included, retain data while free",
                            ),
                            "region": ("—", "Login requirement not stated"),
                            "src": [
                                {
                                    "href": "https://opencode.ai/docs/console/models/",
                                    "label": ("OpenCode 文档", "OpenCode docs"),
                                },
                            ],
                        },
                        {
                            "id": "openrouter-qwen4-max-free",
                            "name": ("OpenRouter :free 模型", "OpenRouter :free models"),
                            "value": ("模型名带 :free 即 $0", "$0 on any :free model"),
                            "gate": (
                                "20 次/分；买过不足 10 credits 每天 50 次，满 10 credits 每天 1,000 次",
                                "20 a minute; 50 a day under 10 credits bought, 1,000 a day at 10+",
                            ),
                            "region": ("—", "Account and API key"),
                            "src": [
                                {
                                    "href": "https://openrouter.ai/docs/api-reference/limits",
                                    "label": ("OpenRouter 限额", "OpenRouter limits"),
                                },
                            ],
                        },
                        {
                            "name": ("NVIDIA NIM", "NVIDIA NIM"),
                            "value": ("免费原型调用，OpenAI 兼容", "Free prototyping, OpenAI-compatible"),
                            "gate": ("多数模型最高 40 次/分，免绑卡", "Most models up to 40 a minute, no card"),
                            "region": ("—", "No card; phone check not stated"),
                            "src": [
                                {
                                    "href": "https://build.nvidia.com/faq",
                                    "label": ("NVIDIA FAQ", "NVIDIA FAQ"),
                                },
                            ],
                        },
                        {
                            "name": ("Groq Free", "Groq Free"),
                            "value": (
                                "gpt-oss-120b、gpt-oss-20b、qwen3.8-27b",
                                "gpt-oss-120b, gpt-oss-20b, qwen3.8-27b",
                            ),
                            "gate": (
                                "每款 30 次/分、1K 次/天、8K TPM、200K TPD",
                                "Each 30 RPM, 1K RPD, 8K TPM, 200K TPD",
                            ),
                            "region": ("—", "No payment on the Free plan"),
                            "src": [
                                {
                                    "href": "https://console.groq.com/docs/rate-limits",
                                    "label": ("Groq 限额", "Groq rate limits"),
                                },
                            ],
                        },
                        {
                            "name": ("Gemini API 免费档", "Gemini API free tier"),
                            "value": (
                                "Gemini 4 Hydrogen、3.8 Flash 等 5 款",
                                "Gemini 4 Hydrogen, 3.8 Flash and three more",
                            ),
                            "gate": (
                                "4 Carbon/Neon/Argon 与 3.1 Pro Preview 不免费；免费档内容会用于改进 Google 产品",
                                "4 Carbon/Neon/Argon and 3.1 Pro Preview aren't free; free-tier content helps impro"
                                "ve Google products",
                            ),
                            "region": (
                                "不支持（官方地区表不含中国大陆与香港）",
                                "Not offered in China or Hong Kong; some projects need verification",
                            ),
                            "src": [
                                {
                                    "href": "https://ai.google.dev/gemini-api/docs/pricing",
                                    "label": ("定价", "Pricing"),
                                },
                                {
                                    "href": "https://ai.google.dev/gemini-api/docs/available-regions",
                                    "label": ("地区", "Regions"),
                                },
                            ],
                        },
                        {
                            "name": ("Cloudflare Workers AI", "Cloudflare Workers AI"),
                            "value": ("每天 10,000 Neurons", "10,000 Neurons a day"),
                            "gate": (
                                "DeepSeek、GLM、Kimi 等模型要付费计划",
                                "DeepSeek, GLM and Kimi need a paid plan",
                            ),
                            "region": ("—", "Cloudflare account"),
                            "src": [
                                {
                                    "href": "https://developers.cloudflare.com/workers-ai/platform/pricing/",
                                    "label": ("Cloudflare 定价", "Cloudflare pricing"),
                                },
                            ],
                        },
                        {
                            "name": ("Ollama 本地模型", "Ollama local models"),
                            "value": ("本机运行不限次数", "Unlimited on your own machine"),
                            "gate": (
                                "取决于显存与内存；Ollama 云端模型收费",
                                "Bound by your VRAM and RAM; Ollama's cloud models are paid",
                            ),
                            "region": ("本地运行", "No account for local models"),
                            "src": [
                                {
                                    "href": "https://ollama.com/pricing",
                                    "label": ("Ollama 定价", "Ollama pricing"),
                                },
                            ],
                        },
                    ],
                },
            ],
        },
        {
            "key": "china",
            "short": ("国内平台", "China"),
            "h2": (
                "国内平台：3 家免费额度与 1 个付费参考",
                "China-based providers: three free options and one paid reference",
            ),
            "lead": (
                "国内平台多数要手机号与实名；DeepSeek 不免费，列出来作按量付费的参照。",
                "Most China-based platforms ask for a phone number and real-name ID checks; DeepSeek isn't free and"
                " is listed as a pay-as-you-go reference.",
            ),
            "blocks": [
                {
                    "t": "table",
                    "key": "china",
                    "caption": (
                        "额度取自官方文档；实名与手机号要求以注册页为准。",
                        "Allowances come from official docs; check each sign-up page for its phone and ID requireme"
                        "nts.",
                    ),
                    "head": [
                        ("平台", "Provider"),
                        ("免费内容", "Free allowance"),
                        ("限制", "Limits"),
                        ("大陆可用", "Sign-up notes"),
                        ("来源", "Source"),
                    ],
                    "rows": [
                        {
                            "name": ("魔搭 ModelScope", "ModelScope"),
                            "value": (
                                "API-Inference 免费调用，OpenAI 兼容",
                                "Free API-Inference, OpenAI-compatible",
                            ),
                            "gate": (
                                "按魔粒计，每次 0.5/1/2；每日登录 200 魔粒，绑阿里云短期再加 50",
                                "Points per call 0.5/1/2; 200 a day for logging in, 50 more for linking Aliyun (for"
                                " now)",
                            ),
                            "region": ("可用；需绑阿里云账号并实名", "Aliyun account link and real-name ID check"),
                            "src": [
                                {
                                    "href": "https://modelscope.cn/docs/model-service/API-Inference/limits",
                                    "label": ("魔搭文档", "ModelScope docs"),
                                },
                            ],
                        },
                        {
                            "name": ("智谱 BigModel", "Zhipu BigModel"),
                            "value": (
                                "GLM-4.7-Flash（200K）等 4 款 Flash 免费",
                                "GLM-4.7-Flash (200K) and three more Flash models",
                            ),
                            "gate": (
                                "另含 GLM-4-Flash-250414、GLM-4.6V-Flash、GLM-4.1V-Thinking-Flash；GLM-5.3-Flash 收"
                                "费",
                                "Also GLM-4-Flash-250414, GLM-4.6V-Flash, GLM-4.1V-Thinking-Flash; GLM-5.3-Flash is"
                                " paid",
                            ),
                            "region": ("可用", "BigModel account"),
                            "src": [
                                {
                                    "href": "https://docs.bigmodel.cn/cn/guide/start/pricing",
                                    "label": ("智谱定价", "Zhipu pricing"),
                                },
                            ],
                        },
                        {
                            "name": ("火山方舟", "Volcengine Ark"),
                            "value": ("新用户每个模型 50 万 tokens", "500k tokens per model for new users"),
                            "gate": ("一次性额度；要先开通模型服务", "One-off; activate the model service first"),
                            "region": ("可用；需实名", "Real-name ID check after activation"),
                            "src": [
                                {
                                    "href": "https://www.volcengine.com/docs/ark/free-inference-quota",
                                    "label": ("方舟文档", "Ark docs"),
                                },
                            ],
                        },
                        {
                            "name": ("DeepSeek API（付费参考）", "DeepSeek API (paid reference)"),
                            "value": (
                                "deepseek-flash 输入（未命中缓存）$0.15–0.30/M，输出 $0.6–1.2/M",
                                "deepseek-flash input (cache miss) $0.15–0.30/M, output $0.6–1.2/M",
                            ),
                            "gate": ("不免费；错峰时段半价", "Not free; half price off-peak"),
                            "region": (
                                "可用；新用户赠额与实名要求未写明",
                                "New-user credit and ID check not stated",
                            ),
                            "src": [
                                {
                                    "href": "https://api-docs.deepseek.com/quick_start/pricing",
                                    "label": ("DeepSeek 定价", "DeepSeek pricing"),
                                },
                            ],
                        },
                    ],
                },
            ],
        },
        {
            "key": "connect",
            "short": ("接入", "Setup"),
            "h2": ("在 OpenCode 里接入", "Connecting them in OpenCode"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "内置免费模型：打开 OpenCode，运行 /models，选名称带 Free 的模型即可。",
                                "Built-in free models: open OpenCode, run /models and pick one marked Free.",
                            ),
                        },
                        {
                            "text": (
                                "目录里已有的平台（OpenRouter、Groq、DeepSeek 等）：运行 /connect，选平台、填 API K"
                                "ey，再用 /models 选模型。OpenRouter 也可以把 OPENROUTER_API_KEY 设为环境变量。",
                                "Providers already in the catalog (OpenRouter, Groq, DeepSeek and others): run /con"
                                "nect, choose the provider, enter its API key, then pick a model in /models. OpenRo"
                                "uter also reads OPENROUTER_API_KEY from the environment.",
                            ),
                        },
                        {
                            "text": (
                                "OpenAI 兼容的平台（如 NVIDIA NIM 的 integrate.api.nvidia.com/v1、魔搭）：在 openco"
                                "de.json 的 providers 里加一个自定义平台，package 用 openai-compatible，填 baseURL "
                                "与模型 ID。",
                                "OpenAI-compatible providers such as NVIDIA NIM (integrate.api.nvidia.com/v1) or Mo"
                                "delScope: add a custom provider under providers in opencode.json with the openai-c"
                                "ompatible package, its baseURL and the model IDs.",
                            ),
                        },
                        {
                            "text": (
                                "本地 Ollama：先 ollama serve 并 pull 一个模型，OpenCode 会自动探测 127.0.0.1:11434"
                                "，模型直接出现在 /models，不用连接账号。",
                                "Local Ollama: run ollama serve and pull a model; OpenCode probes 127.0.0.1:11434 a"
                                "nd lists it in /models with no account to connect.",
                            ),
                        },
                        {
                            "text": (
                                "不想看到内置免费模型：设置环境变量 OPENCODE_DISABLE_FREE_MODELS=1。",
                                "To hide the built-in free models, set OPENCODE_DISABLE_FREE_MODELS=1.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "setups",
            "short": ("三种搭配", "Setups"),
            "h2": ("三种搭配：省事、混合、看重质量", "Three setups: easy, mixed, quality first"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("省事：只用内置免费模型", "Easy: built-in free models only"),
                            "text": (
                                "不注册任何平台，/models 里换着用；某款下架或报额度用尽就换下一款。适合先试 OpenCod"
                                "e 好不好用。",
                                "No other sign-ups; rotate through /models and switch when one is removed or hits i"
                                "ts limit. Good for trying OpenCode out.",
                            ),
                        },
                        {
                            "b": (
                                "混合：内置免费 + 一家免费 API + 本地",
                                "Mixed: built-in, one free API and local",
                            ),
                            "text": (
                                "日常用内置免费模型，再接 OpenRouter、Groq 或智谱 Flash 其中一家兜底；简单的改名、"
                                "补注释交给本地 Ollama，省下在线额度。",
                                "Use the built-in models day to day, connect one of OpenRouter, Groq or a Zhipu Fla"
                                "sh model as backup, and hand small edits to local Ollama to save hosted quota.",
                            ),
                        },
                        {
                            "b": (
                                "看重质量：付费按量为主、免费为辅",
                                "Quality first: pay-as-you-go, free as backup",
                            ),
                            "text": (
                                "主力接 DeepSeek 这类按量付费 API，免费档只跑不重要的任务；账单可控、可用性有保障，"
                                "也不用担心免费模型突然下架。",
                                "Make a pay-as-you-go API such as DeepSeek the main model and keep free tiers for m"
                                "inor jobs; the bill stays predictable and a vanished free model can't stall you.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("注意", "Watch-outs"),
            "h2": ("动手前的几条提醒", "Before you start"),
            "blocks": [
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("按规则用，不要绕限制", "Stay within the rules"),
                    "text": (
                        "本站不提供绕过限流、批量注册或从第三方直连免费模型的方法，这类做法可能导致账号或 IP 被封。",
                        "We don't cover getting around rate limits, mass sign-ups or calling the free models from o"
                        "ther tools; those can get an account or IP blocked.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("限免会下架", "Free models get pulled"),
                            "text": (
                                "官方表里的免费模型全部标注限时，常见反馈是某款会在几周到几个月后停止免费。",
                                "Every free model in OpenCode's table is marked limited-time; common reports say a "
                                "given model stops being free after weeks or months.",
                            ),
                        },
                        {
                            "b": ("数据留存", "Data retention"),
                            "text": (
                                "Big Pickle、Tidepool Alpha、Seaglass Alpha、Iceman 与 Flint 40B 免费期会留存数据（"
                                "Flint 40B 保留 30 天）；别发公司代码、密钥和个人信息。",
                                "Big Pickle, Tidepool Alpha, Seaglass Alpha, Iceman and Flint 40B retain data while"
                                " free (Flint 40B for 30 days); keep company code, keys and personal data out.",
                            ),
                        },
                        {
                            "b": ("403 与 429", "403 and 429 errors"),
                            "text": (
                                "常见反馈：部分网络或机房 IP 调用内置免费模型会返回 403，额度按 IP 计时会更快遇到 4"
                                "29；遇到就换一家 API 或本地模型。",
                                "Common reports: some network or data-centre IPs get a 403 on the built-in free mod"
                                "els, and per-IP limits bring 429s sooner. Switch to another API or a local model w"
                                "hen it happens.",
                            ),
                        },
                        {
                            "b": ("上下文可能更短", "Context may be shorter"),
                            "text": (
                                "常见反馈：部分免费模型的上下文比付费版短，大仓库任务容易被截断。",
                                "Common reports say some free variants have shorter context than the paid ones, so "
                                "large-repo tasks can get cut off.",
                            ),
                        },
                        {
                            "b": ("待核实", "Not yet confirmed"),
                            "text": (
                                "官方没有写明的几项：OpenCode 内置免费模型、OpenRouter、NVIDIA NIM、Groq、Cloudflar"
                                "e Workers AI 在中国大陆能否使用；内置免费模型是否需要登录 OpenCode 账号；DeepSeek "
                                "新用户赠额与实名要求；以及上面「上下文可能更短」一条。",
                                "Not stated by the providers: whether OpenCode's built-in free models need an OpenC"
                                "ode sign-in, whether NVIDIA NIM asks for a phone check, and DeepSeek's new-user cr"
                                "edit and ID check. The shorter-context reports above are also unconfirmed.",
                            ),
                        },
                        {
                            "b": ("OpenRouter 余额为负", "Negative OpenRouter balance"),
                            "text": (
                                "官方写明账户余额为负时，连 :free 模型也会返回 402。",
                                "OpenRouter says a negative balance returns 402 even on :free models.",
                            ),
                        },
                        {
                            "b": ("Gemini 额度不能用 Cloud 赠金抵", "Gemini and Cloud credit"),
                            "text": (
                                "Google Cloud 的 $300 新用户赠金不能支付 Gemini API；超出免费档要单独付费。",
                                "Google Cloud's $300 new-user credit can't pay for the Gemini API; usage beyond the"
                                " free tier is billed separately.",
                            ),
                        },
                    ],
                },
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://john-walks-slow.github.io/token-speed-patrol/",
                            "kicker": ("第三方开源看板", "Third-party open-source dashboard"),
                            "title": (
                                "Free Token Speed（token-speed-patrol）",
                                "Free Token Speed (token-speed-patrol)",
                            ),
                            "desc": (
                                "社区开发者用 GitHub Actions 定时测 OpenRouter、NIM、OpenCode 等免费模型的响应与成"
                                "功率；非官方数据，本站未核验。",
                                "A community project that uses GitHub Actions to test free models on OpenRouter, NI"
                                "M, OpenCode and others on a schedule; not official, and not checked by us.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://opencode.ai/docs/console/models/",
                            "kicker": ("OpenCode 官方文档", "OpenCode docs"),
                            "title": ("Console Models", "Console Models"),
                            "desc": (
                                "免费模型清单、限时说明、数据留存与 OPENCODE_DISABLE_FREE_MODELS。",
                                "Free model list, limited-time notes, data retention and OPENCODE_DISABLE_FREE_MODE"
                                "LS.",
                            ),
                        },
                        {
                            "href": "https://opencode.ai/docs/providers/",
                            "kicker": ("OpenCode 官方文档", "OpenCode docs"),
                            "title": ("Providers", "Providers"),
                            "desc": (
                                "/connect、/models、自定义 OpenAI 兼容平台、Ollama 自动发现与 OPENROUTER_API_KEY。",
                                "/connect, /models, custom OpenAI-compatible providers, Ollama discovery and OPENRO"
                                "UTER_API_KEY.",
                            ),
                        },
                        {
                            "href": "https://openrouter.ai/docs/api-reference/limits",
                            "kicker": ("OpenRouter 官方文档", "OpenRouter docs"),
                            "title": ("API Rate Limits", "API Rate Limits"),
                            "desc": (
                                ":free 模型 20 次/分、每天 50 或 1,000 次与余额为负返回 402。",
                                ":free models at 20 a minute, 50 or 1,000 a day, and 402 on a negative balance.",
                            ),
                        },
                        {
                            "href": "https://console.groq.com/docs/rate-limits",
                            "kicker": ("Groq 官方文档", "Groq docs"),
                            "title": ("Rate Limits", "Rate Limits"),
                            "desc": (
                                "Free 计划各模型的 RPM、RPD、TPM 与 TPD。",
                                "RPM, RPD, TPM and TPD per model on the Free plan.",
                            ),
                        },
                        {
                            "href": "https://ai.google.dev/gemini-api/docs/pricing",
                            "kicker": ("Google 官方文档", "Google docs"),
                            "title": ("Gemini API pricing", "Gemini API pricing"),
                            "desc": (
                                "哪些模型有免费档，以及免费档内容的使用方式。",
                                "Which models have a free tier and how free-tier content is used.",
                            ),
                        },
                        {
                            "href": "https://build.nvidia.com/faq",
                            "kicker": ("NVIDIA 官方", "NVIDIA"),
                            "title": ("build.nvidia.com FAQ", "build.nvidia.com FAQ"),
                            "desc": (
                                "免费原型调用、40 次/分与免绑卡。",
                                "Free prototyping, 40 requests a minute and no card.",
                            ),
                        },
                        {
                            "href": "https://developers.cloudflare.com/workers-ai/platform/pricing/",
                            "kicker": ("Cloudflare 官方文档", "Cloudflare docs"),
                            "title": ("Workers AI pricing", "Workers AI pricing"),
                            "desc": (
                                "每天 10,000 Neurons 免费与需付费计划的模型。",
                                "10,000 free Neurons a day and models that need a paid plan.",
                            ),
                        },
                        {
                            "href": "https://modelscope.cn/docs/model-service/API-Inference/limits",
                            "kicker": ("魔搭官方文档", "ModelScope docs"),
                            "title": ("API-Inference 使用限制", "API-Inference limits"),
                            "desc": (
                                "魔粒计费、每日发放与阿里云账号绑定要求。",
                                "Points per call, daily grants and the Aliyun account link.",
                            ),
                        },
                        {
                            "href": "https://docs.bigmodel.cn/cn/guide/start/pricing",
                            "kicker": ("智谱官方文档", "Zhipu docs"),
                            "title": ("BigModel 定价", "BigModel pricing"),
                            "desc": (
                                "免费 Flash 模型清单与收费模型。",
                                "Free Flash models and which ones are paid.",
                            ),
                        },
                        {
                            "href": "https://www.volcengine.com/docs/ark/free-inference-quota",
                            "kicker": ("火山引擎官方文档", "Volcengine docs"),
                            "title": ("方舟免费推理额度", "Ark free inference quota"),
                            "desc": (
                                "新用户每个模型 50 万 tokens 与开通要求。",
                                "500k tokens per model for new users and how to activate.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关：免费额度与限免模型", "Related: free credits and free models"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "free-ai-api-credits",
                            "kicker": ("常青指南", "Guide"),
                            "title": ("2026 免费 AI API 额度盘点", "Free AI API credits in 2026"),
                            "desc": (
                                "9 家模型与搜索 API 的额度、绑卡与有效期。",
                                "Nine model and search APIs: allowances, card checks and expiry.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "openrouter-qwen4-max-free",
                            "kicker": ("OpenRouter", "OpenRouter"),
                            "title": ("Qwen4-Max / Hy4 Flash 免费端点", "Qwen4-Max and Hy4 Flash free endpoints"),
                            "desc": ("100 万上下文，$0 API。", "1M context, $0 API."),
                        },
                        {
                            "kind": "deal",
                            "id": "openrouter-flint-v1-1-free",
                            "kicker": ("OpenRouter", "OpenRouter"),
                            "title": ("Flint 1.1 编程模型免费", "Flint 1.1 coding model, free"),
                            "desc": ("262K 上下文，输入输出 $0。", "262K context, $0 in and out."),
                        },
                        {
                            "kind": "deal",
                            "id": "tokenrouter-free-model-route",
                            "kicker": ("TokenRouter", "TokenRouter"),
                            "title": ("TokenRouter 免费模型路由", "TokenRouter free model route"),
                            "desc": (
                                "DeepSeek V4.1 Flash 等免费模型，免绑卡。",
                                "DeepSeek V4.1 Flash and more for $0, no card.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "workbuddy-deepseek-v41-flash-free",
                            "kicker": ("WorkBuddy", "WorkBuddy"),
                            "title": (
                                "WorkBuddy 国际版 DeepSeek V4.1 Flash 限免",
                                "WorkBuddy: DeepSeek V4.1 Flash free",
                            ),
                            "desc": (
                                "12/1–12/14 限免两周，不扣积分。",
                                "Free for two weeks, 1–14 Dec, no credits used.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "workbuddy-hy4-flash-free-nov2026",
                            "kicker": ("WorkBuddy · 已结束", "WorkBuddy · ended"),
                            "title": ("WorkBuddy 混元 Hy4 Flash 限免", "WorkBuddy: Hy4 Flash free"),
                            "desc": (
                                "11/16–11/30 的限免活动，已结束，留作参考。",
                                "A 16–30 Nov promotion, now ended; kept for reference.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 AI 工具与额度", "All AI deals"),
        "deal": ("OpenRouter 免费模型详情", "OpenRouter free models"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 合规页面（AdSense）
# /about/ /privacy/ /disclosure/ 各一中一英，纯静态生成：面包屑、canonical、hreflang、
# 一段 WebPage + BreadcrumbList 结构化数据。页脚只放一行「关于 · 隐私 · 披露」文字链接，
# 不往页脚里塞免责长句（Jun 的要求：页脚保持紧凑、不撑高）。
# 文案里的事实（纯静态无后端、无自有推广链接、投稿字段）跟实现一致，改实现时同步改这里。
LEGAL_UPDATED = "2026-12-03"
# 单页可以带 "updated": "YYYY-MM-DD" 覆盖这里（现只有隐私页 2026-12-06：加入 AdSense 披露）；
# 其余合规页仍显示各自真正的最后更新日。

LEGAL_PAGES: dict[str, dict[str, dict]] = {
    "about": {
        "zh": {
            "title": "关于羊毛情报局 · 人工核验的全球优惠情报",
            "desc": (
                "羊毛情报局是一个人工核验的全球优惠情报站，覆盖 AI 工具大全、Crypto 空投与积分、"
                "海外银行·U卡·跨境汇款、全球 VPS 与云资源、全球 eSIM 指南、软件与数字服务六大分区，"
                "每条写明价值、门槛、地区与截止时间，主按钮直达官方活动页。"
                "过期活动会留在归档页，方便对照往年力度。"
            ),
            "h1": "关于羊毛情报局",
            "lead": "一个人工核验的全球优惠情报站：只收录能追到官方条款的活动。",
            "sections": [
                ("这是什么", [
                    "羊毛情报局是一个人工核验的全球优惠情报站，覆盖六大分区：AI 工具大全、Crypto 空投与积分、"
                    "海外银行·U卡·跨境汇款、全球 VPS 与云资源、全球 eSIM 指南、软件与数字服务。",
                    "每条都写明可预期到手价值、参与门槛、可用地区与截止时间，主按钮直接指向官方活动页；"
                    "有社区原帖作为最早情报来源时，另给一个「原文链接」指过去。",
                ]),
                ("怎么核验", [
                    "先追到活动官网的条款页，核对金额、资格、截止时间、发放与追回条件；再读社区实测"
                    "（美卡论坛、NodeSeek、Linux.do、r/beermoneyuk、OzBargain、X 等），确认活动是否已经失效、"
                    "有没有隐藏门槛或风控砍单。",
                    "两边对不上时以官方条款为准，差异写进「风险」一栏；确实核不到的部分标为待核实，不写成确定事实。",
                ]),
                ("更新频率", [
                    "站点每 3 小时自动巡检一轮：发现新活动、回溯官网核验、把 7 天内即将截止的条目单独标出。"
                    "过期活动不会被删掉，而是移入归档页并保留历史记录，旧链接继续可访问。",
                ]),
                ("投稿与纠错", [
                    "发现新活动，或发现某条写错了、链接失效了，都可以写信到 vvotzs@gmail.com，"
                    "或点首页右下角的「投稿」按钮提交。",
                    "投稿会先回溯官网核验，通过后才收录，并在「来源」里注明来自投稿。投稿只需要名称、链接，"
                    "以及可选的地区与说明，不需要提供任何账号信息。",
                ]),
            ],
        },
        "en": {
            "title": "About Deal Hunter · verified global deals",
            "desc": (
                "Deal Hunter is a hand-checked directory of global deals, each with its value, requirements, "
                "region and deadline and a link to the official page."
            ),
            "h1": "About Deal Hunter",
            "lead": "A hand-checked directory of global deals: only offers we can trace to official terms.",
            "sections": [
                ("What this is", [
                    "Deal Hunter is a hand-checked directory of global deals in six sections: AI Tools & Credits, "
                    "Crypto Airdrops & Points, Global Banks, Cards & Transfers, Global VPS & Cloud, Global eSIM "
                    "Guide, and Software & Digital Services.",
                    "Every entry lists the expected value, the requirements, the regions it works in and the "
                    "deadline, and its main button goes to the official offer page. Where a community thread "
                    "broke the news first, a second link points to that original post.",
                ]),
                ("How we check", [
                    "We start from the brand's own terms page and verify the amount, eligibility, end date, "
                    "payout and clawback rules, then read community reports (US Card Forum, NodeSeek, Linux.do, "
                    "r/beermoneyuk, OzBargain, X) to see whether the offer is already dead, has a hidden catch, "
                    "or gets declined on risk checks.",
                    "Where the two disagree, the official terms win and the difference goes into the risk note. "
                    "Anything we cannot confirm is marked unverified instead of being stated as fact.",
                ]),
                ("Update cadence", [
                    "The site re-checks every 3 hours: new offers are found and verified against the official "
                    "page, and entries ending within 7 days are flagged separately. Expired offers are moved to "
                    "the archive rather than deleted, so their links keep working.",
                ]),
                ("Submissions and corrections", [
                    "If you spot a new offer, or an entry that is wrong or has a dead link, write to "
                    "vvotzs@gmail.com or use the Submit button on the home page.",
                    "Every submission is checked against the official page before it is listed, and the source "
                    "line says it came from a reader. All we need is a name, a link, and optionally the region "
                    "and a short note; no account details.",
                ]),
            ],
        },
    },
    "privacy": {
        "zh": {
            "title": "隐私政策 · 羊毛情报局",
            "updated": "2026-12-06",
            "desc": (
                "羊毛情报局是纯静态站点，没有账号也没有后端数据库。本页说明本站使用的 Cookie 与本地存储、"
                "Google Analytics 4 统计、Google AdSense 广告与同意方式、GDPR 与 CCPA/CPRA 权利，以及如何联系我们。"
            ),
            "h1": "隐私政策",
            "lead": "本页是纯静态站点：没有账号、没有后端存储；统计用 Google Analytics 4，广告用 Google AdSense，"
                    "在你允许「统计」「广告」之前都不做个性化追踪。",
            "sections": [
                ("本站不收集登录信息", [
                    "羊毛情报局是纯静态站点：没有账号、没有登录，也没有后端数据库。所有页面在发布前就构建成 HTML，"
                    "浏览本站不需要注册，也不需要提交任何个人信息。",
                ]),
                ("当前实际使用的存储", [
                    "截至本页标注的更新日期，本站加载两类第三方脚本：Google Analytics 4（统计，衡量 ID G-6VNXQT4Z4Y）"
                    "与 Google AdSense（广告，发布商 ID ca-pub-6092071115962598）。两者都由 Google 提供；AdSense 的 "
                    "loader 在每页 <head> 异步加载，但页面会在它之前先把 Consent Mode v2 的默认值设为全部 denied"
                    "（ad_storage、ad_user_data、ad_personalization、analytics_storage），所以在你允许「广告」之前，"
                    "它不会写入广告 Cookie，也不会投放个性化广告。",
                    "浏览器里还会用到四处本地存储，都属于必要项或只用于去重：一是标签页级别的 sessionStorage"
                    "（键名 ydj_last_sent），只记录投稿按钮 5 秒防重复的发送时间，关闭标签页即清除；二是本站域名下的 "
                    "localStorage，键名 dh_consent_v1 保存页脚「Cookie 设置」里必要项、统计与广告三个开关的状态和"
                    "同意时间；键名 dh_vid 保存一个随机生成的 32 位访客编号，只用于赞 / 踩去重，不含任何个人信息；"
                    "键名 dh_votes 保存你在本机对各条优惠投过的赞 / 踩，避免重复提交。",
                    "这四处只存在于你的浏览器里，清除浏览器数据即可一并删除。点「赞 / 踩」或提交投稿时，浏览器会把"
                    "随机访客编号、条目编号与投票选项，或投稿表单里的名称、链接、地区与说明，直接 POST 到我们的"
                    "Google Apps Script Web App（script.google.com），由它记录票数或用 Gmail 发到我们的邮箱；"
                    "本站没有自己的服务器，也不接收这些数据。",
                ]),
                ("统计：Google Analytics 4", [
                    "本站用 Google Analytics 4（衡量 ID G-6VNXQT4Z4Y，由 Google LLC 提供）了解有多少人读站、"
                    "哪些活动与页面真的有人点。它记录页面浏览、滚动深度、站内搜索这类事件；你点开官方活动外链或"
                    "分类导航时，另外上报一个点击事件，带上该条优惠的编号、所属分类和链接地址（不含姓名、邮箱或任何账号信息）。",
                    "GA4 会在你的浏览器里写入 _ga 与 _ga_6VNXQT4Z4Y 两份 Cookie（默认保留最长两年），用来区分新老访客与来源渠道；"
                    "它不记录完整 IP 地址，只用于粗略地区统计。这些数据由 Google 按其隐私政策处理，"
                    "详见 policies.google.com/privacy。",
                    "欧盟、欧洲经济区、英国与瑞士的访客，只有在你点开页脚「Cookie 设置」并允许「统计」之后才会加载；"
                    "其他地区默认加载，你也可以在任何时候关掉「统计」。不想被统计还可以安装 Google 官方的停用浏览器插件"
                    "（tools.google.com/dlpage/gaoptout），关掉不影响你阅读本站任何内容。",
                ]),
                ("Cookie 设置与同意", [
                    "页脚的「Cookie 设置」可以随时打开同意面板：选择「仅必要」，或分别允许统计与广告，之后随时回来修改。"
                    "面板固定悬浮在页面底部，不占用正文空间。",
                    "在你同意之前，需要同意的地区不会加载 GA4；撤回同意后，GA4 会立即停止写入 Cookie 并清掉已写入的"
                    "_ga Cookie，下次刷新页面也不再加载。同意「广告」后，Consent Mode 会把广告相关的四项更新为 granted；"
                    "撤回后立即恢复 denied。",
                    "用浏览器隐私模式或禁用本地存储时，本站照常可以阅读，只是同意选择不会跨页面保存（这类环境里"
                    "默认只加载必要项，不加载统计）。",
                ]),
                ("广告：Google AdSense", [
                    "本站已接入 Google AdSense（发布商 ID ca-pub-6092071115962598），由 Google 的 "
                    "pagead2.googlesyndication.com 脚本加载。页面启动时以 Consent Mode v2 全部 denied 为默认："
                    "在你允许「广告」之前，Google 不使用广告 Cookie，也不按你的跨站浏览行为做个性化投放，"
                    "只会按页面内容请求非个性化广告。",
                    "允许「广告」后，Google 及其合作伙伴可能通过 Cookie 或类似技术，根据你此前对本站或其他网站的访问"
                    "投放个性化广告，并收集页面、来源、设备类型与大致地区这类数据；这些数据由 Google 按自己的政策处理，"
                    "详见 policies.google.com/technologies/ads 与 policies.google.com/privacy。",
                    "你可以在 Google 广告设置（google.com/settings/ads）停用个性化广告，也可以在页脚「Cookie 设置」里"
                    "撤回同意；这不会影响你阅读本站内容。",
                ]),
                ("处理的合法依据（GDPR）", [
                    "对 EU/EEA/UK 用户，我们按《通用数据保护条例》（GDPR）第 6 条处理数据：必要存储与站点安全运行"
                    "属于提供你请求的服务所必需、以及我们的正当利益（第 6(1)(b)、6(1)(f) 条）；统计与广告基于你的"
                    "同意（第 6(1)(a) 条），可以随时撤回，撤回不影响撤回前处理的合法性；投稿信息用于核验活动与必要"
                    "联系，属于第 6(1)(b)、6(1)(f) 条。",
                ]),
                ("你在 GDPR 下的权利", [
                    "你可以要求访问我们持有的与你有关的个人数据、要求更正或删除、限制或反对处理、以机器可读格式取得"
                    "副本（数据可携），并可以随时撤回同意。本站不做用户画像，也不做会产生法律效果的自动化决策。",
                    "如果认为我们的处理违反 GDPR，你可以向所在地的监管机构申诉：英国为信息专员办公室（ICO），"
                    "EU/EEA 为你所在成员国的数据保护机构。",
                    "行使上述权利请写信到 vvotzs@gmail.com 并说明请求内容；我们会在收到后一个月内答复，复杂请求最多"
                    "再延长两个月并告知原因。行使权利不收费。",
                ]),
                ("加州居民（CCPA/CPRA）", [
                    "本站不出售个人信息。广告默认按非个性化方式投放；只有你主动允许「广告」后，Google 才可能把广告数据"
                    "用于个性化（跨情境行为广告），你可以随时在「Cookie 设置」撤回，或在 Google 广告设置里停用个性化广告。"
                    "过去 12 个月本站没有出售个人信息，也没有在默认设置下共享；页面不建立用户账号，不收集加州法律定义的"
                    "敏感个人信息，也不掌握客户名单或支付信息。",
                    "加州居民有权：知情（我们收集的信息类别、来源与用途）、要求删除、要求更正、选择退出出售或共享、"
                    "限制敏感个人信息的使用，以及不因行使这些权利而受到歧视。由于本站不出售个人信息，个性化广告也需要你"
                    "主动允许并可随时撤回，无需另行提供「Do Not Sell or Share My Personal Information」入口；"
                    "如你仍希望提出请求，直接写信即可。",
                    "提出请求请写信到 vvotzs@gmail.com，标题写「CCPA request」，说明你想要知情、删除还是更正；"
                    "我们会在 45 天内答复，必要时再延长 45 天并说明原因。你也可以委托授权代理人提出请求，需要提供"
                    "书面授权。本站不面向 16 岁以下用户，也不会有意收集儿童的个人信息。",
                ]),
                ("投稿信息", [
                    "通过投稿表单或邮件投稿时，我们只会收到你填写的名称、链接、地区、说明，以及发件邮箱。这些信息"
                    "仅用于核验活动和必要时联系你，不会公开你的邮箱，也不会用于广告画像；投稿记录保留到核验完成并"
                    "归档后 24 个月，你可以随时来信要求提前删除。",
                    "赞 / 踩只发送随机访客编号、条目编号、投票选项与来源语言，不发送姓名、邮箱或账号信息。",
                ]),
                ("托管与跨境传输", [
                    "本站由 GitHub Pages 托管（GitHub, Inc.，美国）。访问时 GitHub 会按自己的日志政策处理 IP 地址、"
                    "请求时间等技术数据，这部分不受本站控制，详见 GitHub 隐私声明（docs.github.com/site-policy）。"
                    "统计、广告与投稿 / 投票接口由 Google LLC（美国）提供，数据按 Google 的隐私政策处理。"
                    "如果这构成向美国传输数据，依据是提供你请求的页面所必需，或你对统计、广告的同意。",
                ]),
                ("外部链接", [
                    "站内链接指向品牌官网或社区原帖，这些网站的隐私做法由它们自己负责，请查看各自的隐私政策。",
                ]),
                ("政策更新", [
                    "本页顶部的日期是最后更新时间。如果以后改变统计或广告的接入方式、或改变处理方式，我们会先更新本页并"
                    "调整同意设置，重大变更会在页首注明。",
                ]),
                ("联系", [
                    "隐私相关的问题、访问或删除请求，请写信到 vvotzs@gmail.com。",
                ]),
            ],
        },
        "en": {
            "title": "Privacy policy · Deal Hunter",
            "updated": "2026-12-06",
            "desc": (
                "Deal Hunter is a static site with no accounts. It covers cookies and storage, Google "
                "Analytics 4, Google AdSense, GDPR and CCPA rights, and consent choices."
            ),
            "h1": "Privacy policy",
            "lead": "A static site with no accounts and no server-side storage. Analytics is Google Analytics 4 and ads are Google AdSense; neither is personalised until you allow it.",
            "sections": [
                ("No sign-in data", [
                    "Deal Hunter is a static site: there are no accounts, no sign-in and no backend database. Every page "
                    "is built as plain HTML before publishing, so reading the site needs no sign-up and no personal details.",
                ]),
                ("What we actually store", [
                    "As of the update date shown on this page, the site loads two third-party scripts: Google "
                    "Analytics 4 (measurement ID G-6VNXQT4Z4Y) and Google AdSense (publisher ID "
                    "ca-pub-6092071115962598). Both come from Google. The AdSense loader is loaded asynchronously in "
                    "every page head, but the page sets Consent Mode v2 defaults to denied for ad_storage, "
                    "ad_user_data, ad_personalization and analytics_storage before it runs, so until you allow ads it "
                    "sets no advertising cookies and serves no personalised ads.",
                    "Four local values are used too, all necessary or only for de-duplication: a tab-level "
                    "sessionStorage entry (key ydj_last_sent) that only records when you last sent a submission, so "
                    "the button ignores double taps for 5 seconds and expires when the tab closes; and three "
                    "localStorage entries on this site: dh_consent_v1 holds your Cookie Settings switches for "
                    "analytics and ads plus the time you chose; dh_vid holds a random 32-character visitor ID used "
                    "only to de-duplicate votes and containing no personal details; dh_votes remembers which offers "
                    "you voted on in this browser so a vote is not sent twice.",
                    "Those four values stay in your browser and clearing browser data deletes them. When you vote or "
                    "send a submission, the browser POSTs either the random visitor ID, the offer ID and your vote, "
                    "or the name, link, region and note you typed, straight to our Google Apps Script web app "
                    "(script.google.com), which records the vote or emails it to us through Gmail; the site has no "
                    "server of its own and never receives that data.",
                ]),
                ("Analytics: Google Analytics 4", [
                    "The site uses Google Analytics 4 (measurement ID G-6VNXQT4Z4Y, provided by Google LLC) to see how "
                    "many people read the site and which offers and pages actually get opened. It records anonymous "
                    "events such as page views, scroll depth and site search; when you open an official offer link or a "
                    "category link, a click event is sent with that deal's ID, its category and the link address, and "
                    "nothing else: no name, email or account details.",
                    "GA4 writes two cookies in your browser, _ga and _ga_6VNXQT4Z4Y (kept for up to two years "
                    "by default), to tell new visitors from returning ones and show which channel brought them. It does not record "
                    "your full IP address, which is used only for rough region statistics. Google processes this data "
                    "under its own privacy policy, see policies.google.com/privacy.",
                    "For visitors in the EU, EEA, UK and Switzerland, GA4 loads only after you open Cookie Settings in "
                    "the footer and allow Analytics; everywhere else it loads by default, and you can switch Analytics "
                    "off at any time. To opt out of Analytics altogether you can also install Google's browser add-on "
                    "(tools.google.com/dlpage/gaoptout); either way the site stays readable.",
                ]),
                ("Cookie settings and consent", [
                    "Cookie Settings in the footer opens the consent panel at any time: choose Essential only, or allow "
                    "analytics and ads separately, and change it whenever you like. The panel floats over the bottom of "
                    "the page and takes no space in the layout.",
                    "Before you agree, GA4 does not load in regions that require consent; after you withdraw consent "
                    "it stops writing cookies immediately, deletes the _ga cookie it set, and is not loaded on the next "
                    "page load. Allowing ads updates the four ad signals in Consent Mode to granted; withdrawing them "
                    "sets them back to denied immediately.",
                    "With private browsing or storage disabled the site still reads normally; your choice is just not "
                    "kept between pages, and in that case only necessary storage is used and analytics is not loaded.",
                ]),
                ("Advertising: Google AdSense", [
                    "Google AdSense runs on the site (publisher ID ca-pub-6092071115962598), loaded from Google's "
                    "pagead2.googlesyndication.com script. Pages start with Consent Mode v2 set to denied: until you "
                    "allow ads, Google sets no advertising cookies and does not personalise ads from your browsing "
                    "across sites; it only requests non-personalised ads for the page content.",
                    "After you allow ads, Google and its partners may use cookies or similar technologies to serve ads "
                    "based on your earlier visits to this or other websites, and may collect data such as page, "
                    "referrer, device type and rough region; Google processes that under its own policies, see "
                    "policies.google.com/technologies/ads and policies.google.com/privacy.",
                    "You can turn off personalised advertising in Google Ads Settings (google.com/settings/ads), or "
                    "withdraw consent in Cookie Settings. Either way the site stays readable.",
                ]),
                ("Legal bases (GDPR)", [
                    "For users in the EU/EEA/UK we process data under Article 6 of the General Data Protection Regulation: "
                    "necessary storage and keeping the site secure are needed to provide the pages you ask for and rest "
                    "on our legitimate interests (Art. 6(1)(b) and 6(1)(f)); analytics and advertising rest on your "
                    "consent (Art. 6(1)(a)), which you can withdraw at any time without affecting processing that "
                    "already happened; submission details are used to verify an offer and reply if needed, under "
                    "Art. 6(1)(b) and 6(1)(f).",
                ]),
                ("Your rights under the GDPR", [
                    "You can ask for access to the personal data we hold about you, ask us to correct or delete it, "
                    "restrict or object to processing, receive a portable copy, and withdraw consent at any time. We do "
                    "not profile readers or make automated decisions with legal effects.",
                    "If you believe our processing breaks the GDPR, you can complain to your local supervisory "
                    "authority: the Information Commissioner's Office (ICO) in the UK, or the data protection authority "
                    "of your EU/EEA member state.",
                    "To exercise these rights, write to vvotzs@gmail.com with what you want. We answer within one month "
                    "of receiving the request, and for complex requests may extend that by up to two further months "
                    "with an explanation. Exercising your rights is free.",
                ]),
                ("California residents (CCPA/CPRA)", [
                    "We do not sell personal information. Ads are non-personalised by default; only after you allow ads "
                    "may Google use ad data for personalisation (cross-context behavioural advertising), and you can "
                    "withdraw at any time in Cookie Settings or turn off personalised ads in Google Ads Settings. We "
                    "have not sold personal information in the past 12 months and do not share it under the default "
                    "settings. The site has no user accounts, collects no sensitive personal information as defined by "
                    "California law, and holds no customer lists or payment details.",
                    "California residents have the right to know (the categories of information collected, their sources "
                    "and purposes), to delete, to correct, to opt out of sale or sharing, to limit the use of sensitive "
                    "personal information, and not to be discriminated against for exercising these rights. Because we "
                    "do not sell personal information, and sharing for personalised ads needs your opt-in and can be "
                    "withdrawn, a separate Do Not Sell or Share My Personal Information link is not required; you can "
                    "still send a request by email.",
                    "To make a request, write to vvotzs@gmail.com with the subject CCPA request and say whether you want "
                    "to know, delete or correct. We answer within 45 days, and may extend once by a further 45 days with "
                    "an explanation. You may use an authorised agent with written permission. The site is not directed "
                    "at children under 16 and we do not knowingly collect their personal information.",
                ]),
                ("Submissions", [
                    "When you submit an offer through the form or by email, we receive only the name, link, region and "
                    "note you enter, plus your sending address. That is used to verify the offer and to reply if "
                    "needed; your address is never published and never used for ad profiling. Submission records are "
                    "kept for 24 months after verification and archiving, and you can ask us to delete them sooner.",
                    "Votes send only the random visitor ID, the offer ID, your vote and the source language; no name, "
                    "email or account details.",
                ]),
                ("Hosting and international transfers", [
                    "The site is hosted on GitHub Pages (GitHub, Inc., United States). GitHub processes technical data "
                    "such as IP address and request time under its own logging policy, which is outside our control; see "
                    "the GitHub Privacy Statement (docs.github.com/site-policy). Where that amounts to a transfer to the "
                    "United States, it rests on providing the pages you requested or on your consent for analytics and "
                    "ads. Analytics, ads and the submission and vote endpoints are provided by Google LLC (United "
                    "States) and processed under Google's privacy policy.",
                ]),
                ("External links", [
                    "Links here point to brand sites or community posts. Their privacy practices are their own; please "
                    "read their policies.",
                ]),
                ("Changes to this policy", [
                    "The date at the top of this page is the last update. If the way analytics or ads are loaded, "
                    "or our processing, changes, we will update this page and the consent settings first, and note "
                    "material changes at the top.",
                ]),
                ("Contact", [
                    "Privacy questions, access or deletion requests: vvotzs@gmail.com.",
                ]),
            ],
        },
    },
    "disclosure": {
        "zh": {
            "title": "链接与收录披露 · 羊毛情报局",
            "desc": (
                "羊毛情报局的链接与收录规则：主链接指向官方活动页，部分活动或产品链接可能包含 aff/返佣链接，"
                "一律标注「aff」并加 rel=sponsored，不增加你的任何费用；未标注的链接没有报酬关系，"
                "所有金额、资格、截止时间与发放条件都以品牌官网条款为准。"
            ),
            "h1": "链接与收录披露",
            "lead": "主链接指向官方活动页；带 aff 或返佣的链接一律标注「aff」并加 rel=sponsored，不增加你的费用。",
            "sections": [
                ("收录与链接", [
                    "站内条目的主链接是官方活动页。如果活动最早来自社区（论坛、Reddit、X 等），会额外给一个"
                    "「原文链接」指向那条原帖，方便你核对信息出处。",
                ]),
                ("aff 与返佣链接", [
                    "部分活动或产品链接可能包含 aff 或返佣链接（Affiliate / Partner links）。通过这类链接注册、下单"
                    "或充值，品牌方可能向我们支付一笔佣金；这不会增加你的任何费用，也不改变活动本身的价格、额度、"
                    "资格或条款。",
                    "所有 aff 链接都会在条目里明确标注「aff」，并带上 rel=\"sponsored noopener\"；"
                    "没有标注的链接，代表我们与品牌方没有报酬关系。",
                ]),
                ("编辑独立性", [
                    "是否收录、怎么写、价值与风险怎么判断，只看活动能否核到官方条款，与是否有佣金无关。佣金不会让"
                    "已失效、门槛不清或条款有问题的活动进入站内，也不会让风险提示变轻。",
                ]),
                ("邀请与推荐码", [
                    "他人在社区分享的邀请码、推荐链接（例如某位投稿人自己的推荐码）不会被当作本站的「原文链接」"
                    "使用，条目只链官方页面；投稿里的推荐码不会被采用。",
                ]),
                ("金额与条款", [
                    "所有金额、资格、截止时间与发放条件都以品牌官网的条款为准。我们尽力核验，但不构成任何承诺，"
                    "活动可能随时调整或提前结束。",
                ]),
                ("纠错", [
                    "发现条目有误或链接失效，来信 vvotzs@gmail.com。",
                ]),
            ],
        },
        "en": {
            "title": "Links and listing disclosure · Deal Hunter",
            "desc": (
                "How Deal Hunter links offers: the main link goes to the official page, affiliate links are "
                "labelled and marked sponsored, at no extra cost to you."
            ),
            "h1": "Links and listing disclosure",
            "lead": "The main link goes to the official offer page; affiliate or partner links are always labelled and marked sponsored, at no extra cost to you.",
            "sections": [
                ("Linking", [
                    "The main link on every entry is the official offer page. If the offer first appeared in a "
                    "community thread (a forum, Reddit, X), a second link points to that original post so you can "
                    "check where the information came from.",
                ]),
                ("Affiliate and partner links", [
                    "Some offer or product links may be affiliate or partner links. If you sign up, buy or top up "
                    "through one of them, the brand may pay us a commission; that adds nothing to your cost and does "
                    "not change the price, amount, eligibility or terms of the offer itself.",
                    "Every affiliate link is labelled aff in the entry and marked rel=\"sponsored noopener\". "
                    "A link without that label means we are paid nothing by the brand.",
                ]),
                ("Editorial independence", [
                    "Whether an offer is listed, how it is described and how its value and risks are judged depend only "
                    "on whether it can be verified against official terms, never on whether it pays. A commission does "
                    "not get an expired, unclear or flawed offer listed, and does not soften a risk note.",
                ]),
                ("Invite and referral codes", [
                    "Invite codes and referral links shared by other people, such as a submitter's own code, are never "
                    "used as the source link, and codes inside submissions are not adopted. Entries link to the "
                    "official page.",
                ]),
                ("Amounts and terms", [
                    "Amounts, eligibility, deadlines and payout conditions follow the brand's own terms. We check them "
                    "carefully but promise nothing, and an offer can change or end early.",
                ]),
                ("Corrections", [
                    "Spotted an error or a dead link? Write to vvotzs@gmail.com.",
                ]),
            ],
        },
    },
}

# 页脚那一行极简文字链接的顺序：(页面 slug, 文案 key)
LEGAL_LINKS = (("about", "legal_about"), ("privacy", "legal_privacy"), ("disclosure", "legal_disclosure"))

_MON = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def short_date_en(value: date | None) -> str:
    return f"{_MON[value.month - 1]} {value.day}" if value else ""


def upair(key: str, **fmt) -> tuple[str, str]:
    """带占位符的界面文案对，供需要 (中文, English) 两段的渲染函数使用。"""
    zh, en = U[key]
    return (zh.format(**fmt), en.format(**fmt)) if fmt else (zh, en)


# 英文页里的全角标点：译文难免从中文站点抄来「（ ）」「；」「，」，在英文页上很扎眼，
# 读英文数据时统一换成半角（只换标点，不动数字与字母）。check_en_pages() 会在构建产物上
# 复核一遍，漏网的立刻停下构建。
_FW_PUNCT = str.maketrans({
    "（": "(", "）": ")", "【": "[", "】": "]", "《": '"', "》": '"',
    "「": '"', "」": '"', "『": '"', "』": '"',
    "，": ",", "。": ".", "、": ",", "：": ":", "；": ";",
    "！": "!", "？": "?", "“": '"', "”": '"', "‘": "'", "’": "'",
    "　": " ", "％": "%", "＋": "+", "－": "-", "／": "/", "～": "~",
    "￥": "¥",
})


def _ascii_punct(value: object) -> object:
    if isinstance(value, str):
        return value.translate(_FW_PUNCT)
    if isinstance(value, list):
        return [_ascii_punct(v) for v in value]
    if isinstance(value, dict):
        return {k: _ascii_punct(v) for k, v in value.items()}
    return value


def ascii_punct(value: object) -> object:
    """英文页用：全角标点换成半角（数字与字母不动）。"""
    return _ascii_punct(value)


def load_en() -> dict:
    """读 data/deals_en.json：{id: {title, brand_en, highlight, regions, value, content, ...}}"""
    if not EN_DATA.exists():
        return {}
    try:
        data = json.loads(EN_DATA.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        # 文件坏了就停在构建前说清楚，不要让 traceback 混在一堆页面输出里
        raise SystemExit(f"data/deals_en.json 不是合法 JSON（{exc}）：修好后再构建") from exc
    if not isinstance(data, dict):
        raise SystemExit("data/deals_en.json 顶层必须是 {id: {...}} 对象")
    return {key: _ascii_punct(item) for key, item in data.items()}


def save_en(data: dict) -> None:
    EN_DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- 常青指南页：Maya 邀请注册 ₱50 × DITO（2026-12-05）
# Jun 2026-12-05 01:59 指令：写一篇 Maya 新户走邀请拿 ₱50 的文章，挂指南页、关联 DITO 详情页，
# 并写上站长本人的邀请码 @zhangjun（推广，页面上必须可见标注）。逻辑：DITO +63 号可以注册 Maya，
# 新户 ₱50 券又能回头给 DITO 充值。规则只取 maya.ph/refer（2026-12-05 实读，活动期 2026-11-01
# 至 12-31）与 Maya 帮助中心「Can I upgrade my Maya account without a PhilSys ID?」（外国护照）；
# 截图为站长本人 2026-06 那一期收到的 ₱50 新户券，券码与流水号已遮盖。
GUIDE_MAYA_REFERRAL_DITO: dict = {
    "slug": "maya-referral-dito",
    "topic": ("银行与汇款", "Banking"),
    "layout": "prose",
    "cat": "bank",
    "icon": "bank",
    "published": "2026-12-05",
    "verified": "2026-12-05",
    "h1": (
        "Maya 邀请注册送 ₱50：用 DITO 号开户，再拿去充 DITO 话费",
        "Maya's ₱50 Sign-Up Bonus With a DITO Number",
    ),
    "seo_title": (
        "Maya 邀请注册送 ₱50，回充 DITO 话费 · 羊毛情报局",
        "Maya Referral ₱50 Voucher With a DITO +63 Number",
    ),
    "desc": (
        "菲律宾钱包 Maya 新户填邀请码注册、护照升级并完成一笔 ₱100 首笔交易，可得 ₱50 券。用 DITO 的 +63 号就能注册"
        "，首笔交易本身就能是给自己的 DITO 充值。这页写清官方门槛、步骤与券的有效期。",
        "New Maya users who sign up with an invite code, upgrade with a passport and make a ₱100 first transaction "
        "get a ₱50 voucher. A DITO +63 number works, and that first transaction can be DITO load.",
    ),
    "kicker": ("钱包实操 · 菲律宾", "WALLET HOW-TO · PHILIPPINES"),
    "crumb": ("Maya 邀请 ₱50 × DITO", "Maya ₱50 × DITO"),
    "lead": (
        "Maya 是菲律宾的电子钱包，注册要一个能收短信的菲律宾手机号，外国人升级账户用护照。DITO 的 eSIM 正好给你一个"
        " +63 号，而 Maya 新户填邀请码、完成升级和第一笔交易，会拿到一张 ₱50 券。第一笔交易可以直接是在 Maya 里给自"
        "己的 DITO 号充值，到账的 ₱50 下次再充回 DITO，保号钱就省了一截。",
        "Maya is a Philippine e-wallet: sign-up needs a Philippine number that receives SMS, and foreigners u"
        "pgrade with a passport.\n\nA DITO eSIM gives you that +63 number, and a new Maya user who enters an in"
        "vite code, upgrades and makes a first transaction gets a ₱50 voucher. That first transaction can be "
        "load for your own DITO number, and the ₱50 can top up DITO again later.",
    ),
    "read_note": (
        "Maya 官方推荐页 maya.ph/refer（活动期 2026-11-01 至 12-31）与帮助中心，2026-12-05 读取；截图为 2026 年 6 "
        "月那一期的新户券。",
        "Maya's official referral page, maya.ph/refer (promo runs 1 Nov to 31 Dec 2026), and Help Center, read 5 De"
        "c 2026; the screenshot is a new-user voucher from the June 2026 round.",
    ),
    "meta_note": ("官方推荐页 + 帮助中心", "Official referral page + Help Center"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Maya 邀请注册奖励", "Maya referral reward"),
    "card": {
        "icon": "bank",
        "kicker": ("钱包实操指南", "WALLET HOW-TO"),
        "title": ("Maya 邀请注册送 ₱50，回充 DITO", "Maya's ₱50 sign-up voucher, back into DITO"),
        "desc": (
            "DITO 号注册、护照升级、首笔 ₱100 交易与券的有效期 →",
            "Sign up with DITO, upgrade with a passport, first ₱100 transaction →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：₱50 要先花 ₱100", "The short answer: spend ₱100 to get ₱50"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("能拿多少", "What you get"),
                            "v": (
                                "新户一张 ₱50 Maya 券，领取后进钱包余额；收到后 60 天内不领会过期。",
                                "One ₱50 Maya voucher for the new user; claimed, it goes into your wallet balance, "
                                "and it expires if unclaimed 60 days after it arrives.",
                            ),
                        },
                        {
                            "k": ("门槛", "What it takes"),
                            "v": (
                                "注册时填邀请码、用护照完成账户升级、做一笔合格的首笔交易（给自己充话费或流量至少 ₱"
                                "100）。",
                                "Enter an invite code at sign-up, upgrade the account with a passport, and make a q"
                                "ualifying first transaction, such as at least ₱100 of load for your own number.",
                            ),
                        },
                        {
                            "k": ("和 DITO 的关系", "Where DITO fits"),
                            "v": (
                                "DITO 的 +63 号可以用来注册 Maya；Maya 商店里 DITO 充值算合格交易，到账的 ₱50 也能"
                                "再给 DITO 充值。",
                                "A DITO +63 number can register Maya; DITO load in the Maya shop counts as a qualif"
                                "ying transaction, and the ₱50 can go back into DITO load.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "code",
            "short": ("邀请码", "Invite code"),
            "h2": ("邀请码：@zhangjun", "Invite code: @zhangjun"),
            "lead": (
                "注册页「Invite Code」一栏填它，新户的 ₱50 才会记上。",
                "Put it in the Invite Code field at sign-up so the new-user ₱50 is tracked.",
            ),
            "blocks": [
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("aff", "aff"),
                    "text": (
                        "@zhangjun 是我的 Maya 用户名。用它注册并完成条件，你拿 ₱50，我也会拿到 Maya 给推荐人的奖励"
                        "。填任何一个有效邀请码都能拿到这 ₱50，不想用这个就换别人的。",
                        "@zhangjun is my Maya username. Sign up with it and complete the steps, and you get ₱50 whi"
                        "le I get Maya's referrer reward. Any valid invite code gets you the same ₱50, so use someo"
                        "ne else's if you prefer.",
                    ),
                },
                {
                    "t": "img",
                    "src": "/assets/guides/maya-referral-voucher.webp",
                    "w": 640,
                    "h": 638,
                    "alt": (
                        "Maya 交易记录：收到 Maya 发放的 ₱50，备注 P50 Gift Voucher New User",
                        "Maya transaction: ₱50 received from Maya, noted P50 Gift Voucher New User",
                    ),
                    "caption": (
                        "2026 年 6 月那一期收到的 ₱50 新户券（券码与流水号已遮盖）。",
                        "The site owner's ₱50 new-user voucher from the June 2026 round (code and reference ID hidd"
                        "en).",
                    ),
                },
            ],
        },
        {
            "key": "steps",
            "short": ("步骤", "Steps"),
            "h2": ("步骤：从 DITO 号到 ₱50 到账", "The steps: from DITO number to ₱50"),
            "lead": (
                "升级和首笔交易不分先后，但都要在注册后完成。",
                "Upgrade and the first transaction can go in either order, but both come after sign-up.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "先有一个能收短信的菲律宾号。DITO eSIM 可全程线上开，₱99 拿 +63 号，详见本站 DITO "
                                "条目。",
                                "Get a Philippine number that receives SMS. A DITO eSIM can be set up entirely onli"
                                "ne for ₱99; see our DITO entry.",
                            ),
                        },
                        {
                            "text": (
                                "从应用商店装 Maya，用 DITO 号注册、收短信验证码，在填邀请码那一步输入 @zhangjun。",
                                "Install Maya from your app store, register with the DITO number, confirm the SMS c"
                                "ode, and enter @zhangjun at the invite-code step.",
                            ),
                        },
                        {
                            "text": (
                                "升级账户：证件选外国护照（Foreign Passport），再录一段视频自拍，姓名与生日要和护照"
                                "一致。",
                                "Upgrade the account: choose Foreign Passport as the ID, record the video selfie, a"
                                "nd keep your name and date of birth exactly as on the passport.",
                            ),
                        },
                        {
                            "text": (
                                "往钱包里充值至少 ₱100，在 Shop 里给自己的 DITO 号买 ₱100 以上的话费或流量，作为首"
                                "笔交易。",
                                "Cash in at least ₱100, then buy ₱100 or more of load or data for your own DITO num"
                                "ber in Shop as your first transaction.",
                            ),
                        },
                        {
                            "text": (
                                "等券到账：官方写最迟在注册当月之后 30 天内发放。到账后在首页 Vouchers 里点 Claim，"
                                "₱50 进余额，下次给 DITO 充值时就能用。",
                                "Wait for the voucher, which Maya says arrives within 30 days after your sign-up mo"
                                "nth. Tap Claim under Vouchers on the home screen; the ₱50 lands in your balance fo"
                                "r the next DITO top-up.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "rules",
            "short": ("官方规则", "Rules"),
            "h2": ("官方规则：哪些交易算数", "Maya's rules: what counts"),
            "lead": (
                "以下取自 maya.ph/refer 的活动细则，当前一期为 2026-11-01 至 12-31。",
                "From the mechanics on maya.ph/refer; the current round runs 1 Nov to 31 Dec 2026.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("合格的首笔交易", "Qualifying first transactions"),
                            "text": (
                                "任选一种：Shop 里给自己充值话费或流量满 ₱100（DITO、Globe、TM、Smart、TNT、PLDT）"
                                "；Bills Pay 满 ₱100；存入 Maya Savings 满 ₱500；Maya QR、Maya 号码付款或 Maya 卡消"
                                "费满 ₱100。",
                                "Any one of: ₱100 of self-load or data in Shop (DITO, Globe, TM, Smart, TNT, PLDT);"
                                " ₱100 via Bills Pay; ₱500 into Maya Savings; or ₱100 via Maya QR, a Maya number pa"
                                "yment or a Maya card.",
                            ),
                        },
                        {
                            "b": ("充值必须给自己", "Load must be for yourself"),
                            "text": (
                                "Shop 买的话费与流量要充到自己的号，送人的不算。",
                                "Load and data bought in Shop must go to your own number; gifts don't count.",
                            ),
                        },
                        {
                            "b": ("一人一号一机", "One person, one number, one phone"),
                            "text": (
                                "只认用 Maya App 注册、手机号和设备都唯一的新账户；同一部手机注册多个账户会失去资格"
                                "，已经是 Maya 用户的不算新户。",
                                "Only new accounts made in the Maya app with a unique number and device qualify. Se"
                                "veral accounts on one phone disqualify you, and existing Maya users don't count.",
                            ),
                        },
                        {
                            "b": ("券的时间", "Voucher timing"),
                            "text": (
                                "注册当月之后 30 天内发券，收到后 60 天内不领就过期。",
                                "Vouchers arrive within 30 days after the sign-up month and expire 60 days after th"
                                "ey arrive if not claimed.",
                            ),
                        },
                        {
                            "b": ("交易撤销会收回", "Reversals claw it back"),
                            "text": (
                                "首笔交易被取消或拒付，Maya 可以收回已发的奖励。",
                                "If the first transaction is cancelled or declined, Maya can take the reward back.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("注意事项", "Watch-outs"),
            "h2": ("动手前的几条提醒", "Before you start"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("先要能往钱包里充 ₱100", "You need ₱100 in the wallet first"),
                            "text": (
                                "首笔交易要先有余额，充值方式以 App 里的 Cash In 为准；人不在菲律宾时能用哪些渠道，"
                                "官方没写，本站未核实。",
                                "The first transaction needs a balance, so check Cash In in the app for ways to fun"
                                "d it. Maya doesn't say which channels work from outside the Philippines, and we ha"
                                "ven't checked.",
                            ),
                        },
                        {
                            "b": ("护照升级可能要等审核", "Passport upgrades can be reviewed"),
                            "text": (
                                "帮助中心把外国护照列为可用证件，但能否一次通过由 Maya 审核决定。",
                                "Maya's Help Center lists a foreign passport as an accepted ID, but approval is up "
                                "to Maya's review.",
                            ),
                        },
                        {
                            "b": ("号码要一直能收短信", "Keep the number alive"),
                            "text": (
                                "Maya 的账号就是这个手机号，DITO 号停用后登录和找回都会出问题，记得按时充值保号。",
                                "Your Maya account is that phone number; if the DITO line lapses, logging in and re"
                                "covering the account get hard, so keep it topped up.",
                            ),
                        },
                        {
                            "b": ("活动按期更新", "The promo is renewed by period"),
                            "text": (
                                "当前一期到 2026-12-31，之后的金额与门槛以新一期细则为准。",
                                "This round ends 31 Dec 2026; later rounds may change the amount and the rules.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://www.maya.ph/refer",
                            "kicker": ("Maya 官方", "Maya"),
                            "title": ("Member Get Member（Refer & Earn）", "Member Get Member (Refer & Earn)"),
                            "desc": (
                                "活动期、新户 ₱50、合格交易清单、发券与过期时间。",
                                "Promo period, the new-user ₱50, qualifying transactions, voucher timing.",
                            ),
                        },
                        {
                            "href": "https://support.maya.ph/s/article/Can-I-upgrade-my-Maya-account-without-a-PhilSys-ID",
                            "kicker": ("Maya 帮助中心", "Maya Help Center"),
                            "title": (
                                "Can I upgrade my Maya account without a PhilSys ID?",
                                "Can I upgrade my Maya account without a PhilSys ID?",
                            ),
                            "desc": (
                                "升级可用证件清单，含外国护照（Foreign Passport）。",
                                "Accepted upgrade IDs, including a foreign passport.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("相关条目", "Related"),
            "h2": ("相关条目与指南", "Related"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "dito-esim-cloud-number-63",
                            "kicker": ("eSIM 条目", "eSIM entry"),
                            "title": ("DITO 云开 eSIM：₱99 拿 +63 实体号码", "DITO eSIM: a real +63 number for ₱99"),
                            "desc": (
                                "开卡、护照实名与每年小额充值保号。",
                                "Setup, passport registration and small yearly top-ups to keep it.",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "sendwave-uk-maya-first-transfer",
                            "kicker": ("汇款实操指南", "Remittance how-to"),
                            "title": (
                                "Sendwave 英区首汇送 £10，汇到 Maya",
                                "Sendwave UK: a £10 credit on your first send to Maya",
                            ),
                            "desc": (
                                "有了 Maya 之后，从英区汇 £10，到账约 £20。",
                                "Once you have Maya, send £10 from the UK and about £20 arrives.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部银行/汇款优惠", "All banking deals"),
        "deal": ("DITO eSIM 详情", "DITO eSIM details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}


# ---------------------------------------------------------------- 常青指南页：英区 Sendwave 首汇 £10 → Maya（2026-12-05）
# Jun 2026-12-05 02:05 指令：新人英区 Sendwave 汇款到菲律宾 Maya，满 £10 得 £10 奖励（汇 £10 + £0.99 手续费，
# Maya 到账约合 £20），挂指南页、关联 Maya 指南页下方与 bank 专题「更多」；02:07 补邀请码 JZHANG（推广，须可见标注）。
# 机制取 Sendwave 英区官方 Promo Code 与 Referral Code 条款（2026-12-05 实读）；£10 金额与 £0.99 手续费官方未公示，
# 来自站长本人首汇截图（10.00 GBP + Credit 10.00 GBP、手续费 0.99 GBP、1 GBP = 82.57 PHP、到账 1,652 PHP）。
GUIDE_SENDWAVE_UK_MAYA: dict = {
    "slug": "sendwave-uk-maya-first-transfer",
    "topic": ("银行与汇款", "Banking"),
    "layout": "prose",
    "cat": "bank",
    "icon": "bank",
    "published": "2026-12-05",
    "verified": "2026-12-05",
    "h1": (
        "英区 Sendwave 新人首汇送 £10：汇 £10 到 Maya，到账按 £20 算",
        "Sendwave UK First Transfer: Send £10 to Maya, £20 Arrives",
    ),
    "seo_title": ("Sendwave 英区首汇送 £10，汇到 Maya · 羊毛情报局", "Sendwave UK £10 First-Transfer Credit to Maya"),
    "desc": (
        "英区 Sendwave 新用户在首笔汇款前填邀请码，首笔汇 £10 到菲律宾 Maya 钱包时会加上 £10 抵扣，实付 £10.99，May"
        "a 按 £20 收到比索。这页写清官方条款、步骤与门槛。",
        "New Sendwave UK users who enter an invite code before their first transfer get a £10 credit added: send £1"
        "0 to a Maya wallet, pay £10.99, and £20 worth of pesos arrives. Terms, steps and catches.",
    ),
    "kicker": ("汇款实操 · 英区 → 菲律宾", "REMITTANCE HOW-TO · UK → PHILIPPINES"),
    "crumb": ("Sendwave 英区首汇 £10", "Sendwave UK £10"),
    "lead": (
        "Sendwave 是英国 FCA 监管的汇款 App（主体 WorldRemit Ltd）。新用户在第一笔汇款前填好邀请码，官方条款写明促"
        "销额度会加在首笔汇款的金额上。实测从英区汇 £10 到菲律宾 Maya：多加了 £10，手续费 £0.99，Maya 收到 1,652 比"
        "索，约等于 £20。没有 Maya 的先看本站 Maya 开户指南。",
        "Sendwave is an FCA-regulated remittance app (WorldRemit Ltd). Enter an invite code before your first"
        " transfer and, per its terms, the promotional credit is added to the amount sent.\n\nOur own test from"
        " the UK to a Philippine Maya wallet: £10 sent plus a £10 credit, a £0.99 fee, and 1,652 pesos receiv"
        "ed — about £20. No Maya yet? Start with our Maya guide.",
    ),
    "read_note": (
        "Sendwave 英区 Promo Code 与 Referral Code 条款，2026-12-05 读取；£10、£0.99 与到账数来自首汇截图，官方未公"
        "示固定金额；标「常见反馈」的未经官方确认。",
        "Sendwave UK's Promo Code and Referral Code terms, read 5 Dec 2026; the £10, the £0.99 fee and the amount r"
        "eceived come from a first-transfer screenshot, as Sendwave publishes no fixed amount; items marked as comm"
        "on reports aren't confirmed by Sendwave.",
    ),
    "meta_note": ("官方条款 + 首汇截图", "Official terms + a first-transfer screenshot"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Sendwave 英区新用户首汇奖励", "Sendwave UK new-user first-transfer credit"),
    "card": {
        "icon": "bank",
        "kicker": ("汇款实操指南", "REMITTANCE HOW-TO"),
        "title": ("Sendwave 英区首汇送 £10，汇到 Maya", "Sendwave UK: a £10 credit on your first send to Maya"),
        "desc": (
            "填码、汇 £10 到 Maya、到账约 £20 与官方条款 →",
            "Enter a code, send £10 to Maya, about £20 arrives →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：实付 £10.99，到账约 £20", "The short answer: pay £10.99, about £20 arrives"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("能拿多少", "What you get"),
                            "v": (
                                "首笔汇款加 £10 抵扣（实测），直接算进汇出金额；金额以填码后 App 显示为准。",
                                "A £10 credit on the first transfer (our own test), added straight to the amount se"
                                "nt; the app shows the exact amount once the code is entered.",
                            ),
                        },
                        {
                            "k": ("门槛", "What it takes"),
                            "v": (
                                "从没在 Sendwave 完成过交易的新用户，首笔汇款前填码；常见反馈要英国手机号、英国卡和"
                                "护照。",
                                "A new user who has never completed a Sendwave transaction, code entered before the"
                                " first transfer; common reports say you need a UK number, a UK card and a passport"
                                ".",
                            ),
                        },
                        {
                            "k": ("钱去哪", "Where it lands"),
                            "v": (
                                "收款选菲律宾 Maya 钱包，到账是比索；之后可以在 Maya 里给 DITO 充值或日常消费。",
                                "Pick a Philippine Maya wallet as the recipient and it arrives in pesos, ready for "
                                "DITO load or everyday spending in Maya.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "code",
            "short": ("邀请码", "Invite code"),
            "h2": ("邀请码：JZHANG", "Invite code: JZHANG"),
            "lead": (
                "一定要在第一笔汇款之前填，汇完再填不补。",
                "Enter it before your first transfer; it can't be added afterwards.",
            ),
            "blocks": [
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("aff", "aff"),
                    "text": (
                        "JZHANG 是我的 Sendwave 邀请码。你用它完成首笔有效汇款，我也会拿到 Sendwave 给推荐人的转账"
                        "抵扣。填别人的有效邀请码同样能拿到首汇奖励。",
                        "JZHANG is my Sendwave referral code. When you complete your first valid transfer with it, "
                        "I get Sendwave's referrer credit. Anyone else's valid code gets you the same first-transfe"
                        "r reward.",
                    ),
                },
                {
                    "t": "img",
                    "src": "/assets/guides/sendwave-uk-maya-first-transfer.webp",
                    "w": 640,
                    "h": 813,
                    "alt": (
                        "Sendwave 汇款明细：汇款 10.00 GBP、Credit +10.00 GBP、手续费 0.99 GBP、汇率 1 GBP = 82.57 "
                        "PHP、到账 1,652 PHP",
                        "Sendwave transfer details: 10.00 GBP sent, credit +10.00 GBP, fee 0.99 GBP, 1 GBP = 82.57 "
                        "PHP, 1,652 PHP received",
                    ),
                    "caption": (
                        "首笔汇款：汇 £10 加 £10 抵扣，手续费 £0.99，按 82.57 的汇率到账 1,652 比索。",
                        "The site owner's first transfer: £10 plus a £10 credit, a £0.99 fee, and 1,652 pesos at 82"
                        ".57.",
                    ),
                },
            ],
        },
        {
            "key": "steps",
            "short": ("步骤", "Steps"),
            "h2": ("步骤：注册、填码、汇到 Maya", "The steps: sign up, enter the code, send to Maya"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "先有一个已注册的 Maya 钱包，记下注册用的姓名与 +63 手机号。",
                                "Have a registered Maya wallet ready, with the name and +63 number it was opened wi"
                                "th.",
                            ),
                        },
                        {
                            "text": (
                                "下载 Sendwave，按英区注册并完成身份验证（常见反馈：英国手机号加护照即可）。",
                                "Install Sendwave, sign up for the UK and complete verification (common reports: a "
                                "UK number and a passport are enough).",
                            ),
                        },
                        {
                            "text": (
                                "点左上角头像→ Enter promo code，输入 JZHANG，确认奖励已显示。",
                                "Tap the profile icon → Enter promo code, type JZHANG and check the reward shows.",
                            ),
                        },
                        {
                            "text": (
                                "添加收款人：国家选菲律宾，收款方式选 Maya，填 Maya 的姓名与 +63 号码。",
                                "Add a recipient: Philippines, Maya as the payout method, with the Maya name and +6"
                                "3 number.",
                            ),
                        },
                        {
                            "text": (
                                "汇款金额填 £10，用英国卡付款，核对页会显示 Credit +£10 与手续费，确认后提交。",
                                "Enter £10, pay with a UK card, check that the summary shows the +£10 credit and th"
                                "e fee, then confirm.",
                            ),
                        },
                        {
                            "text": (
                                "预计几分钟内到 Maya，到账金额按汇款加抵扣的合计换算成比索。",
                                "It should reach Maya within minutes, converted to pesos on the sent amount plus th"
                                "e credit.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "rules",
            "short": ("官方规则", "Rules"),
            "h2": ("官方条款怎么写", "What Sendwave's terms say"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("加在首笔汇款上", "Added to the first transfer"),
                            "text": (
                                "促销额度加在第一笔合格汇款的汇出金额上，自动生效；交易取消时额度退回账户，可用于以"
                                "后的汇款。",
                                "The credit is added to the amount sent on the first qualifying transfer and applie"
                                "s automatically; if the transfer is cancelled, the credit goes back to the account"
                                " for later use.",
                            ),
                        },
                        {
                            "b": ("只给新用户，一人一次", "New users only, once per person"),
                            "text": (
                                "只限从未在 Sendwave 完成过交易的新用户，邀请码必须在首笔交易前填。",
                                "Only for users who've never completed a Sendwave transaction, and the code must go"
                                " in before the first one.",
                            ),
                        },
                        {
                            "b": ("可能有通道与金额限制", "Corridor and amount limits"),
                            "text": (
                                "Sendwave 可按汇出国与收款国限制使用，设置最低汇款额、要求汇款不少于抵扣额，或给活"
                                "动设预算与截止日。",
                                "Sendwave can restrict use by sending and receiving country, set a minimum send, re"
                                "quire the transfer to be at least the credit, or cap the promo with a budget or en"
                                "d date.",
                            ),
                        },
                        {
                            "b": ("不能提现，不能叠加", "No cash-out, no stacking"),
                            "text": (
                                "额度不能兑现、不能转让，也不和其他优惠同时使用；Sendwave 可以先要求 KYC，发现滥用"
                                "会收回。",
                                "Credits can't be cashed out, transferred or combined with other offers; Sendwave m"
                                "ay ask for KYC first and can reclaim credits it finds abused.",
                            ),
                        },
                        {
                            "b": ("推荐人额度 12 个月有效", "Referrer credit lasts 12 months"),
                            "text": (
                                "推荐人拿到的额度自发放起 12 个月内可用于后续汇款。",
                                "The referrer's credit can be used on transfers for 12 months after it's issued.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("注意事项", "Watch-outs"),
            "h2": ("动手前的几条提醒", "Before you start"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("£10 不是官方固定金额", "£10 isn't a published amount"),
                            "text": (
                                "官方条款只写「App 显示的金额」，£10 是实测；填码后先看核对页上的 Credit 再付款。",
                                "The terms only say the amount shown in the app; £10 is our own result, so check th"
                                "e Credit line on the summary before paying.",
                            ),
                        },
                        {
                            "b": ("手续费看当时报价", "Check the fee on the day"),
                            "text": (
                                "实测 £10 一笔收 £0.99；官方写手续费按币种、金额与付款方式浮动，以付款页为准。",
                                "Our £10 transfer cost £0.99; Sendwave says the fee depends on currency, amount and"
                                " payment method, so the checkout page decides.",
                            ),
                        },
                        {
                            "b": ("卡和号码要对得上", "Card and number should match"),
                            "text": (
                                "常见反馈：英国号只能付英镑、只能绑英国卡，地区混用会绑不上卡或拿不到英镑奖励。",
                                "Common reports: a UK number pays in pounds with a UK card only; mixing regions blo"
                                "cks the card or the pound reward.",
                            ),
                        },
                        {
                            "b": ("收款人信息别填错", "Get the recipient right"),
                            "text": (
                                "官方提示汇错账户没有自动撤回，只能由合作方联系收款方追回，填 Maya 姓名与号码时要核"
                                "对。",
                                "Sendwave warns there's no automatic recall for a wrong account, so double-check th"
                                "e Maya name and number.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://www.sendwave.com/en-gb/terms-and-conditions/promo-code-promotion",
                            "kicker": ("Sendwave 官方条款", "Sendwave terms"),
                            "title": ("Promo Code Terms and Conditions", "Promo Code Terms and Conditions"),
                            "desc": (
                                "额度加在首笔汇款上、新用户一人一次、通道与最低金额限制。",
                                "Credit added to the first transfer, new users once each, corridor and minimum limi"
                                "ts.",
                            ),
                        },
                        {
                            "href": "https://www.sendwave.com/en-gb/terms-and-conditions/referral-program",
                            "kicker": ("Sendwave 官方条款", "Sendwave terms"),
                            "title": ("Referral Code Terms and Conditions", "Referral Code Terms and Conditions"),
                            "desc": (
                                "首笔交易前填码、KYC、推荐人额度 12 个月有效。",
                                "Code before the first transaction, KYC, referrer credit valid 12 months.",
                            ),
                        },
                        {
                            "href": "https://www.sendwave.com/en-gb/countries/philippines",
                            "kicker": ("Sendwave 官方", "Sendwave"),
                            "title": (
                                "Send money to the Philippines from the UK",
                                "Send money to the Philippines from the UK",
                            ),
                            "desc": (
                                "英区汇菲律宾的收款方式、计价与汇错账户的处理。",
                                "Payout options, pricing and what happens with a wrong account.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("相关", "Related"),
            "h2": ("相关指南与条目", "Related"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "maya-referral-dito",
                            "kicker": ("钱包实操指南", "Wallet how-to"),
                            "title": (
                                "Maya 邀请注册送 ₱50，回充 DITO",
                                "Maya's ₱50 sign-up voucher, back into DITO",
                            ),
                            "desc": (
                                "用 DITO 号注册 Maya、护照升级与 ₱50 新户券。",
                                "Register Maya with a DITO number, upgrade with a passport, get ₱50.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "sendwave-referral",
                            "kicker": ("银行条目", "Banking entry"),
                            "title": (
                                "Sendwave 邀请：双方各得转账抵扣",
                                "Sendwave referral: credit for both sides",
                            ),
                            "desc": (
                                "各地区通道的邀请奖励与条件。",
                                "Referral rewards and conditions by corridor.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部银行/汇款优惠", "All banking deals"),
        "deal": ("Sendwave 邀请详情", "Sendwave referral details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 常青指南页：alwaysdata 终身免费托管（2026-12-05）
# 文章式指南（layout=prose），结构照 Workspace 土区域名指南：结论 → 免费档有什么 → 「终身」的前提 →
# 适合 / 不适合 → 精简步骤 → 待核实与提醒 → 来源。事实只取 alwaysdata 官方页面（2026-12-05 实读）：
# 价目页 /en/offers/、帮助中心 Public Cloud 价格表（Free 脚注：不能营利、站点只能用 alwaysdata.net 地址、
# 不能跑服务）、Suspended profile（免费账户登录期限、非付费客户禁止事项）、Misc（暂停 30 天后删除）、
# Architecture（法国巴黎、Equinix）、Backups（每日备份、Free 留 3 天、异地机房、不占配额）、SSH（无 root）、
# Languages、Limits、Sites misc（闲置 30 分钟停站）、Legal notice（免费账户可不经通知暂停或删除）、
# 注册页（信用卡验证一栏，写明不扣费）。超额后果、验卡是否人人必填等官方未写清的写「待核实」。
# 不写站长实测，不放推广 / 邀请链接。
GUIDE_ALWAYSDATA_FREE: dict = {
    "slug": "alwaysdata-free-plan",
    "topic": ("免费主机", "Free hosting"),
    "layout": "prose",
    "cat": "cloud",
    "icon": "cloud",
    "published": "2026-12-05",
    "verified": "2026-12-05",
    "h1": (
        "alwaysdata 终身免费托管：1GB 空间、256MB 内存能做什么，规则先看清",
        "alwaysdata's Free-for-Life Plan: What 1 GB and 256 MB Get You",
    ),
    "seo_title": (
        "alwaysdata 终身免费托管：1GB/256MB · 羊毛情报局",
        "alwaysdata Free Plan for Life: 1 GB Disk, 256 MB RAM",
    ),
    "desc": (
        "alwaysdata 的 Free 档写明面向个人、无广告、终身可用：0 €/月，1GB SSD、256MB 内存、¼ CPU、3 天备份，机房在"
        "法国巴黎。这页按官方帮助页写清不能营利、站点只能用 alwaysdata.net 地址、不能跑常驻服务、要定期登录，再给注"
        "册步骤。",
        "alwaysdata's Free plan is ad-free and for life, for personal use: 1 GB SSD, 256 MB RAM, 3-day backups in P"
        "aris. Its rules, and how to sign up.",
    ),
    "kicker": ("主机实操 · 终身免费", "HOSTING HOW-TO · FREE FOR LIFE"),
    "crumb": ("alwaysdata 终身免费托管", "alwaysdata free plan"),
    "lead": (
        "alwaysdata 是一家法国的托管云服务商，价目页上的 Free 档标着 0 €/月，写明面向个人需求、无广告、终身可用。它"
        "是共享托管，不是 VPS：给的是一个受管的 Linux 账号，能放站点、数据库和域名邮箱，也能 SSH 登录，但没有 root"
        "。",
        "alwaysdata is a French managed-hosting provider whose pricing page lists a Free plan at 0 € a month, descr"
        "ibed as ad-free, for personal needs and available for life. It is shared hosting, not a VPS: you get a man"
        "aged Linux account for sites, databases and domain email, with SSH but no root.",
    ),
    "read_note": (
        "alwaysdata 价目页、帮助中心与法律声明，2026-12-05 读取；未写明的标待核实。",
        "alwaysdata's pricing page, help center and legal notice, read 5 Dec 2026; anything not stated is marked un"
        "verified.",
    ),
    "meta_note": ("alwaysdata 官方页面", "alwaysdata official pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("alwaysdata 免费托管套餐", "alwaysdata Free hosting plan"),
    "card": {
        "icon": "cloud",
        "kicker": ("主机实操指南", "HOSTING HOW-TO"),
        "title": ("alwaysdata 终身免费托管：1GB/256MB", "alwaysdata free for life: 1 GB / 256 MB"),
        "desc": (
            "能做什么、个人用途规则、注册与备份 →",
            "What it runs, the personal-use rules, sign-up and backups →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": (
                "先说结论：小而稳的个人空间，规则比配额更要紧",
                "The short answer: small, steady, rule-bound",
            ),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("给什么", "What you get"),
                            "v": (
                                "0 €/月：1GB SSD、256MB 内存、¼ CPU，每日备份留 3 天；站点挂在 alwaysdata.net 地址"
                                "上，邮件可用自有域名。",
                                "0 € a month: 1 GB SSD, 256 MB RAM, a quarter CPU and daily backups kept 3 days; si"
                                "tes live on an alwaysdata.net address, email can use your own domain.",
                            ),
                        },
                        {
                            "k": ("适合谁", "Who it suits"),
                            "v": (
                                "想要一个长期不花钱的地方放个人小站、学习项目或轻量脚本，能接受欧洲机房和较小配额的"
                                "人。",
                                "Anyone who wants a long-term, no-cost home for a personal site, a learning project"
                                " or light scripts, and is fine with a European datacenter and small quotas.",
                            ),
                        },
                        {
                            "k": ("最大的坑", "The big catch"),
                            "v": (
                                "不能营利、不能跑 24/7 常驻服务、一人只能有一个免费账户；长期不登录后台会被暂停，暂"
                                "停 30 天后自动删除。",
                                "No profit, no 24/7 background services, one free account per person; stop logging "
                                "in and the profile is suspended, then deleted 30 days later.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "included",
            "short": ("有什么", "What's included"),
            "h2": ("免费档里有什么", "What the Free plan includes"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("1GB SSD", "1 GB SSD"),
                            "text": (
                                "文件、邮件和数据库共用这 1GB；备份不计入配额。",
                                "Files, email and databases share the 1 GB; backups don't count toward it.",
                            ),
                        },
                        {
                            "b": ("256MB 内存、¼ CPU", "256 MB RAM, a quarter CPU"),
                            "text": (
                                "价目页写明 CPU 同样终身免费。资源按账号隔离，平台会把空闲账号的资源临时匀"
                                "给正在高峰的账号。",
                                "The pricing page says the CPU share is also for life. Resources are isolated per a"
                                "ccount, and the platform lends idle accounts' resources to busy ones for a while.",
                            ),
                        },
                        {
                            "b": ("站点与邮件", "Sites and email"),
                            "text": (
                                "免费档的站点只能建在账号自带的 alwaysdata.net 地址上，要绑自己的域名做站点得换付费"
                                "档；邮件可以用自有域名。",
                                "On the Free plan, sites can only use the account's alwaysdata.net address; a custo"
                                "m domain for a site needs a paid plan. Email can use your own domain.",
                            ),
                        },
                        {
                            "b": ("语言", "Languages"),
                            "text": (
                                "官方列出 PHP、Python、Node.js、Ruby、Go、Java、.NET、Deno、Elixir、Lua、Rust，其他"
                                "解释器可走 user program 自己跑。",
                                "The docs list PHP, Python, Node.js, Ruby, Go, Java, .NET, Deno, Elixir, Lua and Ru"
                                "st; other interpreters can run as a user program.",
                            ),
                        },
                        {
                            "b": ("SSH，但没有 root", "SSH, but no root"),
                            "text": (
                                "所有套餐都给 SSH/SFTP，也有网页版 SSH；全部是托管环境，不提供 root。",
                                "Every plan includes SSH/SFTP plus a browser-based SSH; all plans are managed, so t"
                                "here's no root.",
                            ),
                        },
                        {
                            "b": ("备份", "Backups"),
                            "text": (
                                "文件、数据库和邮件每天夜间（巴黎时间）备份，免费档滚动保留 3 天，存放在另一家服务"
                                "商运营、相隔数公里的独立机房。",
                                "Files, databases and email are backed up nightly (Paris time); the Free plan keeps"
                                " a rolling 3 days, stored in a separate datacenter a few kilometres away, run by a"
                                "nother provider.",
                            ),
                        },
                        {
                            "b": ("机房", "Datacenter"),
                            "text": (
                                "服务器在法国巴黎地区，主要放在第三方专业机房；alwaysdata 运营自己的网络，原生支持 IPv6。",
                                "Servers are in the Paris region of France, mainly in third-party professional data"
                                "centers; alwaysdata runs its own network, with native IPv6.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "rules",
            "short": ("终身的前提", "The rules"),
            "h2": ("「终身免费」的前提", "What keeps it free for life"),
            "lead": (
                "这些规则来自帮助中心的账户暂停页与法律声明，违反可能被暂停或删除。",
                "From the help center's suspension page and the legal notice; breaking them can get the account sus"
                "pended or deleted.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("只限个人、不能营利", "Personal, not for profit"),
                            "text": (
                                "不能托管公司网站或公司邮箱，不能放可能带来收益的广告，也不能在站内或通过邮件直接卖"
                                "商品或服务。",
                                "No company website or company email, no ads that could earn money, and no selling "
                                "goods or services on the site or by email.",
                            ),
                        },
                        {
                            "b": ("一人一个免费账户", "One free account per person"),
                            "text": (
                                "不允许开多个免费账户，在不同的 alwaysdata 资料下各开一个也不行；一个账户里站点数量"
                                "不按个数限制。",
                                "Several free accounts aren't allowed, including across different alwaysdata profil"
                                "es; one account can hold as many sites as you like.",
                            ),
                        },
                        {
                            "b": ("不跑常驻服务", "No 24/7 services"),
                            "text": (
                                "不能托管无人交互、24/7 运行的通用程序，也不能跑高耗资源的应用或从服务器大量抓取。"
                                "站点进程收到请求才启动，默认闲置 30 分钟后停止。",
                                "No generic programs running 24/7 without user interaction, no resource-heavy apps "
                                "and no heavy scraping. A site's process starts on the first request and, by defaul"
                                "t, stops after 30 idle minutes.",
                            ),
                        },
                        {
                            "b": ("定期登录后台", "Log in regularly"),
                            "text": (
                                "注册不满 1 年的每 120 天至少登录一次，1–4 年的每 6 个月一次，4 年以上每年一次；超"
                                "期会被自动暂停，重新登录即恢复。",
                                "Profiles under a year old must log in every 120 days, 1 to 4 years every 6 months,"
                                " and 4 years or more once a year; miss it and the profile is suspended until you l"
                                "og in again.",
                            ),
                        },
                        {
                            "b": ("暂停 30 天后删除", "Deleted 30 days after suspension"),
                            "text": (
                                "资料被暂停后 30 天会自动删除；法律声明还写明，账号合法性有疑问时可不经通知暂停或删"
                                "除免费账户。",
                                "A suspended profile is deleted automatically after 30 days; the legal notice also "
                                "says a free account can be suspended or deleted without notice if its legitimacy i"
                                "s disputed.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "fit",
            "short": ("适不适合", "Good fit?"),
            "h2": ("适合做什么，不适合做什么", "What it's good for, and what it isn't"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("适合", "Good for"),
                            "text": (
                                "个人静态页、博客或作品集，PHP / Python / Node.js 学习项目，带小数据库的练手应用，"
                                "按分钟级定时任务跑的轻量脚本（定时任务最短间隔 1 分钟），以及用自有域名收发的个人"
                                "邮箱。",
                                "A personal static site, blog or portfolio; PHP, Python or Node.js learning project"
                                "s; practice apps with a small database; light scripts on scheduled tasks (minimum "
                                "interval 1 minute); and personal email on your own domain.",
                            ),
                        },
                        {
                            "b": ("不适合", "Not for"),
                            "text": (
                                "流量或资源吃得多的应用，以及需要 root 权限的场景。",
                                "Resource-heavy apps, and anything that needs root.",
                            ),
                        },
                        {
                            "b": ("中国大陆访问", "Access from mainland China"),
                            "text": (
                                "机房在法国，访问延迟和可达性因网络而异，待核实。",
                                "The servers are in France; latency and reachability vary by network and are unveri"
                                "fied.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "steps",
            "short": ("步骤", "Steps"),
            "h2": ("精简步骤：从注册到站点上线", "The steps: from sign-up to a live site"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "打开 alwaysdata 价目页，在 Free 档点 Subscribe，填邮箱和密码，或用 Google / Apple "
                                "账号继续。",
                                "Open alwaysdata's pricing page, click Subscribe under Free, and enter an email and"
                                " password or continue with Google or Apple.",
                            ),
                        },
                        {
                            "text": (
                                "注册页有一栏信用卡验证，页面写明不会扣费，提示为了限制滥用需要先验证一张卡才能继续"
                                "；支付服务商为 PayZen。",
                                "The sign-up page includes a credit-card check; it says you won't be charged and th"
                                "at a card must be validated to continue, to limit abuse. Payments run through PayZ"
                                "en.",
                            ),
                        },
                        {
                            "text": (
                                "进管理后台 admin.alwaysdata.com，在 Web → Sites 添加站点，地址用账号自带的 alwaysd"
                                "ata.net；语言版本在 Environment 或站点设置里选。",
                                "In the admin panel at admin.alwaysdata.com, add a site under Web → Sites on the ac"
                                "count's alwaysdata.net address; pick language versions under Environment or in the"
                                " site settings.",
                            ),
                        },
                        {
                            "text": (
                                "在 Remote access → SSH/SFTP 设好用户后，用 ssh [账号]@ssh-[账号].alwaysdata.net 登"
                                "录上传代码；也可用 SFTP。",
                                "Set up a user under Remote access → SSH/SFTP, then connect with ssh [account]@ssh-"
                                "[account].alwaysdata.net to upload code, or use SFTP.",
                            ),
                        },
                        {
                            "text": (
                                "需要数据库或域名邮箱就在后台对应菜单添加；记得它们和文件共用 1GB。",
                                "Add a database or domain email from the matching menu if you need one; they share "
                                "the 1 GB with your files.",
                            ),
                        },
                        {
                            "text": (
                                "重要数据自己另存一份：平台备份在 /home/[账号]/admin/backup，只留 3 天，可在 Advanc"
                                "ed → Restore a backup 里恢复。",
                                "Keep your own copy of anything important: platform backups sit in /home/[account]/"
                                "admin/backup for just 3 days and can be restored under Advanced → Restore a backup"
                                ".",
                            ),
                        },
                        {
                            "text": (
                                "在日历里记下下次登录后台的期限（首年每 120 天一次），避免被自动暂停。",
                                "Put your next login deadline in a calendar (every 120 days in the first year) so t"
                                "he profile isn't suspended.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("待核实", "Unverified"),
            "h2": ("动手前的提醒与待核实", "Before you start, and what's unverified"),
            "blocks": [
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("免费不等于不受约束", "Free doesn't mean unrestricted"),
                    "text": (
                        "注册即同意遵守法国关于数字内容的法律；发垃圾邮件、钓鱼、仿冒站点或从服务器发起入侵，会被立"
                        "即暂停或终止。",
                        "Signing up means agreeing to French law on digital content; spam, phishing, counterfeit si"
                        "tes or attacks launched from the servers lead to immediate suspension or termination.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("超出配额会怎样", "Going over quota"),
                            "text": (
                                "官方只给了私有云的超限处理，免费档 1GB 用满或内存不够时的具体处理方式待核实。",
                                "The docs describe over-limit behaviour only for Private Cloud; what happens when t"
                                "he Free plan fills its 1 GB or runs out of memory is unverified.",
                            ),
                        },
                        {
                            "b": ("信用卡验证", "Card check"),
                            "text": (
                                "是否每个注册者都必须验卡、哪些卡能通过，待核实。",
                                "Whether every sign-up must pass the card check, and which cards pass, is unverifie"
                                "d.",
                            ),
                        },
                        {
                            "b": ("Webhook 型机器人", "Webhook-style bots"),
                            "text": (
                                "收到请求才运行的机器人能否按站点方式长期托管，官方未单独说明，待核实。",
                                "Whether a bot that only runs on incoming requests can be hosted long-term as a sit"
                                "e isn't addressed in the docs; unverified.",
                            ),
                        },
                        {
                            "b": ("升级与降级", "Upgrading and downgrading"),
                            "text": (
                                "Plus 年付 5 €/月起、月付 6 €/月起（不含税），价目页标有 30 天免费；从付费档改回免"
                                "费档不退款。",
                                "Plus starts at 5 € a month paid yearly or 6 € monthly, excluding tax, with 30 days"
                                " free on the pricing page; moving back to the Free plan triggers no refund.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://www.alwaysdata.com/en/offers/",
                            "kicker": ("alwaysdata 官方", "alwaysdata"),
                            "title": ("Prices as light as air", "Prices as light as air"),
                            "desc": (
                                "Free 档 0 €/月、终身可用、1GB / 256MB / ¼ CPU、3 天备份。",
                                "Free at 0 € a month for life: 1 GB, 256 MB, a quarter CPU, 3 days of backups.",
                            ),
                        },
                        {
                            "href": "https://help.alwaysdata.com/en/docs/admin-billing/billing/public-cloud-prices/",
                            "kicker": ("alwaysdata 帮助中心", "alwaysdata Help"),
                            "title": ("Prices: Public Cloud - Plus plans", "Prices: Public Cloud - Plus plans"),
                            "desc": (
                                "各档规格与价格；Free 不能营利、站点只能用 alwaysdata.net 地址、不能跑服务。",
                                "Specs and prices by plan; Free can't be used for profit, sites only on alwaysdata."
                                "net, no services.",
                            ),
                        },
                        {
                            "href": "https://help.alwaysdata.com/en/docs/admin-billing/profile/suspension/",
                            "kicker": ("alwaysdata 帮助中心", "alwaysdata Help"),
                            "title": ("Suspended profile", "Suspended profile"),
                            "desc": (
                                "免费账户的登录期限，以及对非付费客户的禁止事项。",
                                "Login deadlines for free accounts and what non-paying customers may not do.",
                            ),
                        },
                        {
                            "href": "https://help.alwaysdata.com/en/docs/admin-billing/misc/",
                            "kicker": ("alwaysdata 帮助中心", "alwaysdata Help"),
                            "title": ("Miscellaneous questions", "Miscellaneous questions"),
                            "desc": (
                                "资料暂停 30 天后自动删除。",
                                "A suspended profile is deleted after 30 days.",
                            ),
                        },
                        {
                            "href": "https://help.alwaysdata.com/en/docs/web-hosting/backups/",
                            "kicker": ("alwaysdata 帮助中心", "alwaysdata Help"),
                            "title": ("Backups", "Backups"),
                            "desc": (
                                "每日备份、各档保留天数、异地机房与恢复入口。",
                                "Daily backups, retention by plan, off-site storage and restores.",
                            ),
                        },
                        {
                            "href": "https://help.alwaysdata.com/en/docs/technical-specifications/architecture/",
                            "kicker": ("alwaysdata 帮助中心", "alwaysdata Help"),
                            "title": ("alwaysdata architecture", "alwaysdata architecture"),
                            "desc": (
                                "法国巴黎地区机房、自有网络与按账号隔离资源。",
                                "Paris-region datacenters, its own network and per-account isolation.",
                            ),
                        },
                        {
                            "href": "https://help.alwaysdata.com/en/docs/web-hosting/remote-access/ssh/",
                            "kicker": ("alwaysdata 帮助中心", "alwaysdata Help"),
                            "title": ("SSH", "SSH"),
                            "desc": (
                                "所有环境都有 SSH，托管套餐不提供 root。",
                                "SSH on every environment; managed plans have no root.",
                            ),
                        },
                        {
                            "href": "https://help.alwaysdata.com/en/docs/web-hosting/languages/",
                            "kicker": ("alwaysdata 帮助中心", "alwaysdata Help"),
                            "title": ("Languages", "Languages"),
                            "desc": (
                                "支持的语言与版本选择方式。",
                                "Supported languages and how versions are chosen.",
                            ),
                        },
                        {
                            "href": "https://help.alwaysdata.com/en/docs/technical-specifications/limits/",
                            "kicker": ("alwaysdata 帮助中心", "alwaysdata Help"),
                            "title": ("Limits", "Limits"),
                            "desc": (
                                "站点闲置停止、定时任务最短 1 分钟等通用限制。",
                                "General limits such as idle site stops and a 1-minute minimum for scheduled tasks.",
                            ),
                        },
                        {
                            "href": "https://www.alwaysdata.com/en/terms-and-legal/",
                            "kicker": ("alwaysdata 官方", "alwaysdata"),
                            "title": ("Legal notice", "Legal notice"),
                            "desc": (
                                "免费共享环境：账号合法性有疑问时可不经通知暂停或删除。",
                                "Free shared environment: an account can be suspended or deleted without notice if "
                                "its legitimacy is disputed.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关：长期免费套餐", "Related: long-term free tiers"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "alwaysdata-free-plan-for-life",
                            "kicker": ("云服务条目", "Cloud entry"),
                            "title": (
                                "alwaysdata 终身免费托管：1GB SSD/256MB 内存（限个人）",
                                "alwaysdata free hosting for life: 1 GB SSD / 256 MB RAM (personal use)",
                            ),
                            "desc": ("规格、限制与风险提示。", "Specs, limits and risks."),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部云与域名优惠", "All cloud and domain deals"),
        "deal": ("alwaysdata 免费档详情", "alwaysdata Free plan details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}


# ---------------------------------------------------------------- 常青指南页：四大云免费额度对比（2026-12-05）
# 文章式指南（layout=prose），沿用 Workspace 土区域名指南的结构（三行结论 → 分节正文 → 注意事项 → refs 来源），
# 三张对照表（永久免费 / 新客试用 / 初创额度）复用 OpenCode 指南的 table 块。
# 事实只取各家官方页面（2026-12-05 实读）：Google Cloud Free Program 文档、Google for Startups Cloud Program、
# Oracle Cloud Free Tier 页与 FAQ、oracle.com/cloud/oracle-for-startups、Oracle Startup Growth Engine 英国条款、
# Azure 账号购买页与 FAQ、Azure for Students 页（含 Azure for Startups 卡片）、Microsoft for Startups 首页与 FAQ、
# AWS Free Tier FAQ、AWS Activate Credits 页与 AWS Startups FAQ。官方没写的一律标「待核实」，不写任何绕过风控的做法。
# oracle.com/startup/ 在 2026-12-05 301 跳到 /cloud/（OCI 首页），原 Oracle for Startups 独立页已不存在。
# （原在字典内）应用托管小组（2026-12-05 Jun 批准）：PaaS / 共享托管不是四大云，不进上表，单列一组；
# （原在字典内）每行只取对应条目自身字段，不加新说法。三条 id 经 _guide_deal_ids 收进详情页回链。
GUIDE_CLOUD_FREE_COMPARE: dict = {
    "slug": "cloud-free-tier-comparison",
    "topic": ("云服务器", "Cloud servers"),
    "layout": "prose",
    "cat": "cloud",
    "icon": "cloud",
    "published": "2026-12-05",
    "verified": "2026-12-05",
    "h1": (
        "AWS、Oracle、Azure、Google Cloud 免费额度对比：永久免费、新客试用与初创额度",
        "AWS, Oracle, Azure and Google Cloud Free Tiers Compared: Always Free, Trials and Startup Credits",
    ),
    "seo_title": (
        "AWS/Azure/GCP/Oracle免费额度对比 · 羊毛情报局",
        "AWS vs Azure vs Google Cloud vs Oracle: Free Tiers Compared",
    ),
    "desc": (
        "AWS、Oracle Cloud、Azure、Google Cloud 四家的免费额度分三类：永久免费、新客试用额度与初创额度。这页按各家"
        "官方页面列出能白用多少、限哪些区域、开户要不要绑卡，以及 AWS Activate、Google、Microsoft、Oracle 初创计划"
        "的现状与门槛。",
        "Always-free allowances, new-customer trial credits and startup programs at AWS, Oracle, Azure and Google C"
        "loud, with limits, card checks and who qualifies.",
    ),
    "kicker": ("云厂商对比 · 免费额度", "CLOUD COMPARISON · FREE TIERS"),
    "crumb": ("四大云免费额度对比", "Cloud free tiers compared"),
    "lead": (
        "四家大云的「免费」其实是三种东西：不过期的永久免费额度、新账号才有的试用额度、要以公司身份申请的初创额度。"
        "三者门槛和期限差别很大，混在一起看容易误会。",
        "\"Free\" at the big four clouds means three different things: always-free allowances that don't expire, tr"
        "ial credits for new accounts, and startup credits you apply for as a company. Their rules and time limits "
        "differ a lot.",
    ),
    "read_note": (
        "四家官方页面，2026-12-05 读取；未写明的标待核实。",
        "The four providers' official pages, read 5 Dec 2026; anything not stated is marked unverified.",
    ),
    "meta_note": ("四家官方页面", "Four providers' official pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("云服务免费额度", "Cloud free tiers"),
    "card": {
        "icon": "cloud",
        "kicker": ("云厂商对比", "CLOUD COMPARISON"),
        "title": (
            "AWS、Oracle、Azure、Google Cloud 免费额度对比",
            "AWS, Oracle, Azure and Google Cloud free tiers compared",
        ),
        "desc": (
            "永久免费、新客试用、初创额度三类分开对照 →",
            "Always free, trial credits and startup programs side by side →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：先分清是哪一种免费", "The short answer: know which kind of free"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("永久免费", "Always free"),
                            "v": (
                                "按官方列出的数字，Oracle Always Free 的存储与出站流量最多；Google Cloud 是 1 台 e2"
                                "-micro，只能开在 3 个美国区域；Azure 与 AWS 的永久免费以按月限额的托管服务为主，且"
                                "都要转成付费账户才能长期保留。",
                                "On the published numbers, Oracle Always Free gives the most storage and outbound traffic; Go"
                                "ogle Cloud gives one e2-micro in three US regions; Azure and AWS mostly offer mont"
                                "hly allowances on managed services, and both need a paid account to keep them long"
                                " term.",
                            ),
                        },
                        {
                            "k": ("新客试用", "Trial credits"),
                            "v": (
                                "Google Cloud $300/90 天、Oracle $300/30 天、Azure $200/30 天、AWS 最高 $200/6 个月"
                                "；在校大学生另有 Azure for Students $100（免信用卡）。",
                                "Google Cloud $300 for 90 days, Oracle $300 for 30 days, Azure $200 for 30 days, AW"
                                "S up to $200 over 6 months; full-time university students also get Azure for Stude"
                                "nts $100 with no card.",
                            ),
                        },
                        {
                            "k": ("初创额度", "Startup credits"),
                            "v": (
                                "AWS Activate、Google for Startups Cloud Program、Microsoft for Startups 都在官网开"
                                "放申请；原 Oracle for Startups 页面已跳转，Oracle 新的 Startup Growth Engine 只在 "
                                "Oracle 指定的国家受理。",
                                "AWS Activate, the Google for Startups Cloud Program and Microsoft for Startups all"
                                " take applications on their sites; the old Oracle for Startups page now redirects,"
                                " and Oracle's new Startup Growth Engine only covers countries Oracle designates.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "always-free",
            "short": ("永久免费", "Always free"),
            "h2": ("永久免费：不过期，但都有条件", "Always free: no expiry, but with conditions"),
            "lead": (
                "点平台名进站内详情页；限额按月重置，不结转。",
                "A linked name opens our detail page; allowances reset monthly and don't roll over.",
            ),
            "blocks": [
                {
                    "t": "table",
                    "key": "always-free",
                    "caption": (
                        "「开户要求」列只写官方页面写明的内容。",
                        "The sign-up column lists only what the official pages state.",
                    ),
                    "head": [
                        ("平台", "Provider"),
                        ("永久免费内容", "Always-free allowance"),
                        ("限制", "Limits"),
                        ("开户要求", "Sign-up requirements"),
                        ("来源", "Source"),
                    ],
                    "rows": [
                        {
                            "id": "oracle-always-free",
                            "name": ("Oracle Cloud Always Free", "Oracle Cloud Always Free"),
                            "value": (
                                "AMD 与 Arm 计算实例、200GB 块存储、10GB 对象存储、2 个 20GB 自治数据库、每月 10TB "
                                "出站",
                                "AMD and Arm compute, 200GB block storage, 10GB object storage, two 20GB Autonomous"
                                " Databases, 10TB outbound traffic a month",
                            ),
                            "gate": (
                                "受容量限制，可能开不出实例；闲置 30 天以上的账号可能被停用",
                                "Subject to capacity limits; accounts idle for 30+ days may be suspended",
                            ),
                            "region": (
                                "信用卡或可当信用卡用的借记卡验证，不收 PIN 借记卡、虚拟卡与预付卡；每人限一个免费"
                                "账号",
                                "Credit card or credit-like debit card check; no PIN debit, virtual or prepaid card"
                                "s; one free account per person",
                            ),
                            "src": [
                                {
                                    "href": "https://www.oracle.com/cloud/free/",
                                    "label": ("Free Tier 页", "Free Tier page"),
                                },
                                {
                                    "href": "https://www.oracle.com/cloud/",
                                    "label": ("OCI 首页", "OCI home"),
                                },
                            ],
                        },
                        {
                            "id": "gcp-always-free-e2-micro",
                            "name": ("Google Cloud Free Tier", "Google Cloud Free Tier"),
                            "value": (
                                "1 台 e2-micro、30GB 标准永久磁盘、每月 1GB 北美出站，另有 20+ 项每月免费额度",
                                "One e2-micro, 30GB standard persistent disk, 1GB North America outbound traffic a month, plu"
                                "s monthly free amounts on 20+ products",
                            ),
                            "gate": (
                                "e2-micro 只能开在 us-west1、us-central1、us-east1；出站不含中国、澳大利亚目的地",
                                "e2-micro only in us-west1, us-central1 and us-east1; outbound traffic excludes China and Aus"
                                "tralia",
                            ),
                            "region": (
                                "需有效账单账户，开户绑信用卡或其他付款方式，有 $0–1 临时授权",
                                "Active billing account; sign-up needs a card or other payment method, with a $0-1 "
                                "temporary hold",
                            ),
                            "src": [
                                {
                                    "href": "https://docs.cloud.google.com/free/docs/free-cloud-features",
                                    "label": ("免费计划文档", "Free Program docs"),
                                },
                            ],
                        },
                        {
                            "id": "azure-free-account-200",
                            "name": ("Azure 永久免费服务", "Azure always-free services"),
                            "value": (
                                "65+ 项服务按月免费（如 Functions 每月 100 万次请求、Cosmos DB 1,000 RU/s 与 25GB）"
                                "；新客另有 12 个月免费额度",
                                "65+ services free monthly (such as 1 million Functions requests, Cosmos DB 1,000 R"
                                "U/s with 25GB); new customers also get 12 months of free amounts",
                            ),
                            "gate": (
                                "免费账号 30 天内或额度用完须转按量付费，才能继续享受免费服务",
                                "A free account must move to pay-as-you-go within 30 days or when the credit runs o"
                                "ut to keep the free services",
                            ),
                            "region": (
                                "手机号、非预付信用卡或借记卡、Microsoft 或 GitHub 账号，可能有 $1 临时授权",
                                "Phone number, non-prepaid credit or debit card, Microsoft or GitHub account; a $1 "
                                "temporary hold is possible",
                            ),
                            "src": [
                                {
                                    "href": "https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account",
                                    "label": ("Azure 账号页", "Azure account page"),
                                },
                            ],
                        },
                        {
                            "id": "aws-free-tier-200-credits",
                            "name": ("AWS Always Free", "AWS Always Free"),
                            "value": (
                                "30+ 项服务按月限额免费，Free plan 与 Paid plan 都有",
                                "30+ services free within monthly limits on both the Free and Paid plans",
                            ),
                            "gate": (
                                "Free plan 账号 6 个月或额度用完即关闭，要长期用须升级 Paid plan",
                                "A Free plan account closes after 6 months or when credits run out; keeping it mean"
                                "s upgrading to the Paid plan",
                            ),
                            "region": (
                                "多数新客注册不需付款方式，个别会被要求补充付款方式验证身份",
                                "Most new customers sign up without a payment method; some are asked for one to ver"
                                "ify identity",
                            ),
                            "src": [
                                {
                                    "href": "https://aws.amazon.com/free/free-tier-faqs/",
                                    "label": ("Free Tier FAQ", "Free Tier FAQ"),
                                },
                            ],
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": (
                        "应用托管：下面三家部署代码或网站，不是 VPS，不在上表四家之列，单独列出。",
                        "App hosting: these three run your code or site rather than giving you a VPS, so they sit o"
                        "utside the four-provider table.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "railway-free-plan",
                            "kicker": ("详情页", "Detail page"),
                            "title": ("Railway 免费计划", "Railway Free plan"),
                            "desc": (
                                "每月 $5 用量，每服务最高 1 vCPU / 0.5 GB 内存，免绑卡；5–10 分钟无出站流量即休眠。",
                                "$5 of usage a month, up to 1 vCPU and 0.5 GB RAM per service, no card; sleeps afte"
                                "r 5 to 10 minutes without outbound traffic.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "flyio-free-plan",
                            "kicker": ("详情页", "Detail page"),
                            "title": ("Fly.io 免费计划", "Fly.io Free plan"),
                            "desc": (
                                "最多 3 台 Machine，绑卡后每月 $5 用量；当月超过 $5，整月用量按标准价计费。",
                                "Up to 3 Machines and $5 of usage a month once you add a card; go over $5 and the w"
                                "hole month is billed at standard prices.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "alwaysdata-free-plan-for-life",
                            "kicker": ("详情页", "Detail page"),
                            "title": ("alwaysdata 免费档", "alwaysdata Free plan"),
                            "desc": (
                                "0 €/月、终身：1 GB SSD、256 MB 内存、¼ CPU，限个人用途，共享托管。",
                                "€0 a month for life: 1 GB SSD, 256 MB RAM and a quarter CPU, personal use only, sh"
                                "ared hosting.",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "alwaysdata-free-plan",
                            "kicker": ("主机实操指南", "HOSTING HOW-TO"),
                            "title": (
                                "alwaysdata 终身免费托管：1GB/256MB",
                                "alwaysdata free for life: 1 GB / 256 MB",
                            ),
                            "desc": (
                                "能做什么、个人用途规则、注册与备份 →",
                                "What it runs, the personal-use rules, sign-up and backups →",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "trials",
            "short": ("新客试用", "Trials"),
            "h2": ("新客试用：额度大小与期限", "Trial credits: how much and for how long"),
            "lead": ("试用额度到期作废，不用完也不退。", "Trial credits expire whether or not you use them."),
            "blocks": [
                {
                    "t": "table",
                    "key": "trials",
                    "caption": (
                        "按有效期从长到短排；学生版单列一行。",
                        "Ordered from longest validity to shortest; the student offer is listed last.",
                    ),
                    "head": [
                        ("平台", "Provider"),
                        ("试用额度", "Trial credit"),
                        ("限制", "Limits"),
                        ("开户要求", "Sign-up requirements"),
                        ("来源", "Source"),
                    ],
                    "rows": [
                        {
                            "id": "aws-free-tier-200-credits",
                            "name": ("AWS Free Tier", "AWS Free Tier"),
                            "value": (
                                "最高 $200（注册得 $100，试用基础服务再得最多 $100），6 个月",
                                "Up to $200 ($100 at sign-up, up to $100 more for trying core services), 6 months",
                            ),
                            "gate": (
                                "6 个月或额度用完账号自动关闭；不升级 Paid plan 不会扣费；Free plan 不能领 Activate"
                                " 等其他推广额度",
                                "The account closes after 6 months or when credits run out; no charge unless you up"
                                "grade; Free plan accounts can't receive other promotional credits such as Activate",
                            ),
                            "region": ("多数新客不需付款方式", "Most new customers need no payment method"),
                            "src": [
                                {
                                    "href": "https://aws.amazon.com/free/free-tier-faqs/",
                                    "label": ("Free Tier FAQ", "Free Tier FAQ"),
                                },
                            ],
                        },
                        {
                            "id": "gcp-300-credit",
                            "name": ("Google Cloud 免费试用", "Google Cloud Free Trial"),
                            "value": ("$300，90 天", "$300 for 90 days"),
                            "gate": (
                                "从未付费使用过 Google Cloud、Maps、Firebase；2026-11-16 起开户的 $300 不能用于 Gem"
                                "ini 平台（原 Vertex AI）",
                                "Never a paying Google Cloud, Maps or Firebase user; $300 from sign-ups on or after"
                                " 16 Nov 2026 can't pay for the Gemini platform (formerly Vertex AI)",
                            ),
                            "region": (
                                "绑信用卡或其他付款方式，部分国家需验证银行账户",
                                "Credit card or other payment method; some countries also verify a bank account",
                            ),
                            "src": [
                                {
                                    "href": "https://docs.cloud.google.com/free/docs/free-cloud-features",
                                    "label": ("免费计划文档", "Free Program docs"),
                                },
                            ],
                        },
                        {
                            "id": "oracle-cloud-300-trial-30d",
                            "name": ("Oracle Cloud 免费试用", "Oracle Cloud Free Trial"),
                            "value": ("US$300，30 天", "US$300 for 30 days"),
                            "gate": (
                                "$300 只在部分国家发放；30 天后不升级，账号保留 Always Free",
                                "The $300 is offered in select countries; after 30 days the account keeps Always Fr"
                                "ee if you do nothing",
                            ),
                            "region": (
                                "同上：信用卡或可当信用卡用的借记卡，每人一个免费账号",
                                "As above: credit card or credit-like debit card, one free account per person",
                            ),
                            "src": [
                                {
                                    "href": "https://www.oracle.com/cloud/free/",
                                    "label": ("Free Tier 页", "Free Tier page"),
                                },
                            ],
                        },
                        {
                            "id": "azure-free-account-200",
                            "name": ("Azure 免费账号", "Azure free account"),
                            "value": ("$200，30 天", "$200 for 30 days"),
                            "gate": (
                                "不能用于 Marketplace；30 天内或额度用完须转按量付费，否则账号停用；每位新客限一个",
                                "Not for Marketplace; move to pay-as-you-go within 30 days or when it runs out, or "
                                "the account is disabled; one per new customer",
                            ),
                            "region": (
                                "手机号、非预付卡、Microsoft 或 GitHub 账号",
                                "Phone number, non-prepaid card, Microsoft or GitHub account",
                            ),
                            "src": [
                                {
                                    "href": "https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account",
                                    "label": ("Azure 账号页", "Azure account page"),
                                },
                            ],
                        },
                        {
                            "id": "azure-for-students-100",
                            "name": ("Azure for Students", "Azure for Students"),
                            "value": ("$100，12 个月内用", "$100 to use within 12 months"),
                            "gate": (
                                "仅全日制大学生，每人一个；在读期间每年可续；额度用完不转付费则停用",
                                "Full-time university students only, one per person; renewable yearly while a stude"
                                "nt; disabled when the credit is used unless you move to pay-as-you-go",
                            ),
                            "region": ("学校邮箱注册，免信用卡", "School email, no credit card"),
                            "src": [
                                {
                                    "href": "https://azure.microsoft.com/en-us/free/students",
                                    "label": ("学生版页", "Students page"),
                                },
                            ],
                        },
                    ],
                },
            ],
        },
        {
            "key": "startups",
            "short": ("初创额度", "Startups"),
            "h2": ("初创额度：要以公司身份申请", "Startup credits: you apply as a company"),
            "lead": (
                "四家都要审核，金额以批复为准；个人项目一般不符合。",
                "All four review applications and set the amount; personal projects usually don't qualify.",
            ),
            "blocks": [
                {
                    "t": "table",
                    "key": "startups",
                    "caption": (
                        "「现状」列是 2026-12-05 官网能看到的情况。",
                        "The status column reflects what the official sites showed on 5 Dec 2026.",
                    ),
                    "head": [
                        ("计划", "Program"),
                        ("额度", "Credits"),
                        ("门槛", "Eligibility"),
                        ("现状", "Status"),
                        ("来源", "Source"),
                    ],
                    "rows": [
                        {
                            "id": "aws-activate-credits",
                            "name": ("AWS Activate", "AWS Activate"),
                            "value": (
                                "Founders 起步 $1,000、最高 $5,000；Portfolio 最高 $200,000；之后另有邀请制 AI 初创"
                                "额度",
                                "Founders from $1,000 up to $5,000; Portfolio up to $200,000; invite-only AI startu"
                                "p credits after that",
                            ),
                            "gate": (
                                "B 轮前、成立 10 年内；Portfolio 需 Activate Provider 的 Org ID；AWS 账号须在 Paid "
                                "Tier；再申请只补差额",
                                "Pre-Series B, founded within 10 years; Portfolio needs an Activate Provider Org ID"
                                "; AWS account on the Paid Tier; reapplying pays only the difference",
                            ),
                            "region": ("开放申请，官方称 5–10 个工作日答复", "Open; AWS says 5-10 business days"),
                            "src": [
                                {
                                    "href": "https://aws.amazon.com/startups/credits",
                                    "label": ("Activate 页", "Activate page"),
                                },
                                {
                                    "href": "https://startups.aws.com/faq",
                                    "label": ("FAQ", "FAQ"),
                                },
                            ],
                        },
                        {
                            "name": ("Google for Startups Cloud Program", "Google for Startups Cloud Program"),
                            "value": (
                                "Start 档 $2,000；融资档（Scale、Scale AI）$200,000–$350,000，分两年发",
                                "Start tier $2,000; funded tiers (Scale, Scale AI) $200,000-$350,000 over two years",
                            ),
                            "gate": (
                                "Start：成立 2 年内、有可用 MVP；融资档：可核实的 Pre-Seed 至 A 轮融资；需与官网同"
                                "域名的企业邮箱和账单账户 ID",
                                "Start: founded within 2 years with a working MVP; funded tiers: verifiable Pre-See"
                                "d to Series A funding; business email on the website's domain and a billing accoun"
                                "t ID",
                            ),
                            "region": ("开放申请，官方称多数 5–7 天答复", "Open; most answers in 5-7 days"),
                            "src": [
                                {
                                    "href": "https://cloud.google.com/startup",
                                    "label": ("计划页", "Program page"),
                                },
                            ],
                        },
                        {
                            "name": ("Microsoft for Startups", "Microsoft for Startups"),
                            "value": (
                                "企业验证后最多 $5,000，随 Azure 持续用量逐步解锁，累计最高 $150,000；另有 Azure fo"
                                "r Startups 新客免申请先得 $1,000",
                                "Up to $5,000 after business verification, more unlocked with sustained Azure use, "
                                "up to $150,000 in total; Azure for Startups also gives new customers $1,000 with n"
                                "o application",
                            ),
                            "gate": (
                                "面向开发软件产品的早期初创，已在用其他云也可申请；Azure for Startups 额度 90 天有"
                                "效（验证后 180 天），需信用卡验证身份",
                                "Early-stage startups building software, even if already on another cloud; Azure fo"
                                "r Startups credits last 90 days (180 after verification) and need a card for ident"
                                "ity checks",
                            ),
                            "region": ("开放申请", "Open"),
                            "src": [
                                {
                                    "href": "https://www.microsoft.com/en-us/startups",
                                    "label": ("计划页", "Program page"),
                                },
                                {
                                    "href": "https://azure.microsoft.com/en-us/free/students",
                                    "label": ("Azure for Startups 卡片", "Azure for Startups card"),
                                },
                            ],
                        },
                        {
                            "name": ("Oracle Startup Growth Engine", "Oracle Startup Growth Engine"),
                            "value": (
                                "入选公司获 USD 5,000–60,000 OCI 额度，12 个月有效",
                                "USD 5,000-60,000 in OCI credits for selected companies, valid 12 months",
                            ),
                            "gate": (
                                "仅限 Oracle 指定的国家/地区；须为合法注册的科技公司，并接受尽职调查",
                                "Only in countries Oracle designates; legally registered tech companies subject to "
                                "due diligence",
                            ),
                            "region": (
                                "原 Oracle for Startups 页面已跳转到 OCI 首页；开放国家清单待核实",
                                "The old Oracle for Startups page redirects to the OCI home page; country list unve"
                                "rified",
                            ),
                            "src": [
                                {
                                    "href": "https://www.oracle.com/uk/artificial-intelligence/startup-growth-engine/terms/",
                                    "label": ("英国条款", "UK terms"),
                                },
                                {
                                    "href": "https://www.oracle.com/cloud/oracle-for-startups",
                                    "label": ("初创页", "Startups page"),
                                },
                            ],
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("注意事项", "Watch-outs"),
            "h2": ("动手前的几条提醒", "Before you sign up"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("绑卡是验证，不是扣款", "A card check isn't a charge"),
                            "text": (
                                "Google 会有 $0–1 临时授权，Azure 可能有 $1 临时授权，Oracle 会不定期做临时授权（通"
                                "常 3–5 天释放）；Oracle 不收虚拟卡、预付卡和需 PIN 的借记卡。AWS 多数新客不需要付"
                                "款方式。",
                                "Google places a $0-1 temporary hold, Azure may place a $1 hold and Oracle runs per"
                                "iodic authorisation holds (usually gone in 3-5 days); Oracle doesn't take virtual,"
                                " prepaid or PIN debit cards. Most new AWS customers need no payment method.",
                            ),
                        },
                        {
                            "b": ("永久免费也要账号一直有效", "Always free still needs a live account"),
                            "text": (
                                "Google Cloud 的免费额度要账单账户有效，试用结束不升级付费账户，资源会停止并在 30 "
                                "天宽限期后删除；Azure 免费账号与 AWS Free plan 到期都要转成付费账户才能继续用。",
                                "Google Cloud's free usage needs an active billing account; if the trial ends witho"
                                "ut an upgrade, resources stop and are deleted after a 30-day grace period. Azure f"
                                "ree accounts and AWS Free plan accounts both need a paid account to continue.",
                            ),
                        },
                        {
                            "b": ("一人一号", "One per person"),
                            "text": (
                                "Oracle 每人只许一个免费账号，Azure 每位新客限一个免费账号，Google 的 $300 每位客户"
                                "限一次。",
                                "Oracle allows one free account per person, Azure one free account per new customer"
                                ", and Google one $300 credit per customer.",
                            ),
                        },
                        {
                            "b": ("超出就按标准价计费", "Overage is billed at list price"),
                            "text": (
                                "转成付费账户后，超出免费限额的部分照常扣费；选错区域或机型也不算免费。",
                                "Once on a paid account, anything beyond the free limits is billed normally, and th"
                                "e wrong region or machine type isn't free.",
                            ),
                        },
                        {
                            "b": ("初创额度不是每年白领", "Startup credits aren't a yearly grant"),
                            "text": (
                                "AWS Activate 再次申请须高于已获批金额、只补差额且有终身上限；Google 说明资格每年调"
                                "整，往年入选不保证再入选；Oracle Growth Engine 额度 12 个月到期。",
                                "AWS Activate only pays the difference on a larger new application, up to a lifetim"
                                "e maximum; Google says eligibility changes yearly and past enrolment doesn't guara"
                                "ntee another; Oracle Growth Engine credits expire after 12 months.",
                            ),
                        },
                    ],
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "free-vps-2026",
                            "kicker": ("VPS 专题", "Free VPS"),
                            "title": (
                                "2026 年真正免费的 VPS：只剩 Oracle 和 Google Cloud 两家",
                                "Free VPS in 2026: only Oracle and Google Cloud still give you one",
                            ),
                            "desc": (
                                "只讲能开机器的那部分：额度、抢机、验卡与扣费。",
                                "The machine part only: allowances, capacity, card checks and bills.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://docs.cloud.google.com/free/docs/free-cloud-features",
                            "kicker": ("Google Cloud 官方文档", "Google Cloud docs"),
                            "title": (
                                "Free Google Cloud features and trial offer",
                                "Free Google Cloud features and trial offer",
                            ),
                            "desc": (
                                "$300/90 天试用、Free Tier 各产品月限额与 e2-micro 区域。",
                                "The $300 90-day trial, Free Tier monthly limits and e2-micro regions.",
                            ),
                        },
                        {
                            "href": "https://cloud.google.com/startup",
                            "kicker": ("Google Cloud 官方", "Google Cloud"),
                            "title": ("Google for Startups Cloud Program", "Google for Startups Cloud Program"),
                            "desc": (
                                "Start 与融资档额度、申请所需材料与常见问题。",
                                "Start and funded tiers, what to prepare and the FAQ.",
                            ),
                        },
                        {
                            "href": "https://www.oracle.com/cloud/free/",
                            "kicker": ("Oracle 官方", "Oracle"),
                            "title": ("Oracle Cloud Free Tier", "Oracle Cloud Free Tier"),
                            "desc": (
                                "$300/30 天试用、Always Free 服务清单、卡种与一人一号规则。",
                                (
                                    "The $300 30-day trial, Always Free services, card types and one account per pe"
                                    "rson."
                                ),
                            ),
                        },
                        {
                            "href": "https://www.oracle.com/uk/artificial-intelligence/startup-growth-engine/terms/",
                            "kicker": ("Oracle 官方条款", "Oracle terms"),
                            "title": (
                                "Oracle Startup Growth Engine terms and conditions",
                                "Oracle Startup Growth Engine terms and conditions",
                            ),
                            "desc": (
                                "USD 5,000–60,000 额度、12 个月有效与资格限制。",
                                "USD 5,000-60,000 credits, 12-month validity and eligibility limits.",
                            ),
                        },
                        {
                            "href": "https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account",
                            "kicker": ("Microsoft Azure 官方", "Microsoft Azure"),
                            "title": (
                                "Create your Azure free account or pay as you go",
                                "Create your Azure free account or pay as you go",
                            ),
                            "desc": (
                                "$200/30 天、65+ 项永久免费服务、注册所需材料与 $1 临时授权。",
                                "$200 for 30 days, 65+ always-free services, sign-up requirements and the $1 hold.",
                            ),
                        },
                        {
                            "href": "https://azure.microsoft.com/en-us/free/students",
                            "kicker": ("Microsoft Azure 官方", "Microsoft Azure"),
                            "title": ("Azure for Students", "Azure for Students"),
                            "desc": (
                                "学生版 $100 与 Azure for Startups $1,000–5,000 两张卡片。",
                                "The student $100 offer and the Azure for Startups $1,000-5,000 card.",
                            ),
                        },
                        {
                            "href": "https://www.microsoft.com/en-us/startups",
                            "kicker": ("Microsoft 官方", "Microsoft"),
                            "title": ("Microsoft for Startups", "Microsoft for Startups"),
                            "desc": (
                                "最高 $150,000 Startup credits 与逐步解锁方式。",
                                "Up to $150,000 in Startup credits and how they unlock.",
                            ),
                        },
                        {
                            "href": "https://aws.amazon.com/free/free-tier-faqs/",
                            "kicker": ("AWS 官方", "AWS"),
                            "title": ("AWS Free Tier FAQs", "AWS Free Tier FAQs"),
                            "desc": (
                                "$200 额度、6 个月期限、30+ 项 Always Free 与付款方式要求。",
                                "The $200 credits, 6-month term, 30+ Always Free services and payment method rules.",
                            ),
                        },
                        {
                            "href": "https://aws.amazon.com/startups/credits",
                            "kicker": ("AWS 官方", "AWS"),
                            "title": ("AWS Activate Credits", "AWS Activate Credits"),
                            "desc": (
                                "Founders、Portfolio 与 AI 初创三档额度和申请门槛。",
                                "Founders, Portfolio and AI startup tiers and who can apply.",
                            ),
                        },
                        {
                            "href": "https://startups.aws.com/faq",
                            "kicker": ("AWS 官方", "AWS"),
                            "title": ("AWS Startups FAQ", "AWS Startups FAQ"),
                            "desc": (
                                "再次申请、Org ID、额度到期与不可转让等规则。",
                                "Reapplying, Org IDs, credit expiry and transfer rules.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部云与域名优惠", "All cloud and domain deals"),
        "deal": ("相关详情", "Related details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 常青指南页：Google AI 订阅附带的 API 额度（2026-12-05）
# 文章式指南（layout=prose），结构照 alwaysdata / Workspace 土区域名指南：结论 → 各档给多少 → 怎么领 →
# 能花在哪 → 到期与发放 → 地区与账号 → 待核实 → 来源 → 站内相关。事实只取 Google 官方页面（2026-12-05 实读）：
# Google Developer Program 权益 FAQ（各档 $10/$40/$100、按首次领取日逐月发放、美元计价、12 个月到期、
# 适用产品、Always use this billing account、redeemPromotion 权限）、开发者计划 FAQ（不回溯、不可多订阅叠加、
# 旧版独立 Premium 须先取消、Prepay 余额为 0 时额度暂停）、Google AI Studio「Google AI plans」文档与领取指南
# （仅主订阅人个人 @gmail.com、单一结算账号、Plus 与家庭成员不含、$5 预充）、Gemini API Billing（Prepay 最低 $5、
# 预充 12 个月到期不退、余额 0 返回 402、约 10 分钟计费延迟、$300 欢迎额度不能付 Gemini API）、Google 官方博客
# （2026-11-13 领取流程并入 AI Studio）、Google One 方案页与 gemini.google 订阅页（美区价格、Plus 不含开发者额度）、
# Google One 帮助（开发者高级权益不能家庭共享）、Gemini 方案可用地区与 Gemini API 可用地区（均不含中国大陆）、
# Google Cloud Discount Exclusions。学生版 / 试用期是否发额度官方未写，标「待核实」。
# 不写站长实测，不放推广 / 邀请链接。
GUIDE_GOOGLE_AI_PLAN_CREDITS: dict = {
    "slug": "google-ai-plan-api-credits",
    "topic": ("AI 订阅", "AI plans"),
    "layout": "prose",
    "cat": "ai",
    "icon": "ai",
    "published": "2026-12-05",
    "verified": "2026-12-05",
    "h1": (
        "Google AI 订阅里藏的免费 API 额度：Pro 每月 $10、Ultra 每月 $40/$100，怎么领、能花在哪",
        "The Free API Credits Hidden in Your Google AI Subscription: $10 to $100 a Month",
    ),
    "seo_title": (
        "Google AI 订阅里藏的 API 额度：每月$10–$100 · 羊毛情报局",
        "The Free API Credits Hidden in Your Google AI Subscription",
    ),
    "desc": (
        "订阅 Google AI Pro 每月附送 $10 Google Cloud 额度，Ultra 5x 送 $40、Ultra 20x 送 $100，经 Google 开发者计"
        "划发放，可付 Gemini API 等费用。这页按 Google 官方页面写清怎么领、先预充 $5 的原因、能花在哪、12 个月到期"
        "与地区限制。",
        "Google AI Pro includes $10 a month in Google Cloud credits and Ultra $40 or $100, for the Gemini API and m"
        "ore. How to claim them, the $5 prepay and expiry.",
    ),
    "kicker": ("AI 订阅 · API 额度", "AI PLANS · API CREDITS"),
    "crumb": ("Google AI 订阅附带的 API 额度", "Google AI plan API credits"),
    "lead": (
        "很多人订 Google AI Pro 或 Ultra 是为了 Gemini 应用和 5TB 云端空间，却没注意方案表里还有一行「Google 开发者"
        "计划高级权益」：每个月发一笔 Google Cloud 额度，可以拿去付 Gemini API 这类按量计费的开销。这笔钱不会自动到"
        "账，要先建开发者资料、再绑结算账号领取。",
        "Most people sign up for Google AI Pro or Ultra for the Gemini app and the storage, and miss one line in th"
        "e plan table: Google Developer Program premium benefits, a Google Cloud credit every month that can pay fo"
        "r metered usage such as the Gemini API. It doesn't land on its own: you create a developer profile and lin"
        "k a billing account to claim it.",
    ),
    "read_note": (
        "Google 开发者计划、AI Studio、Gemini API、Google One 与 Google Cloud 官方页面，2026-12-05 读取；未写明的标"
        "待核实。",
        "Google's official Developer Program, AI Studio, Gemini API, Google One and Google Cloud pages, read 5 Dec "
        "2026; anything not stated is marked unverified.",
    ),
    "meta_note": ("Google 官方页面", "Google official pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Google AI 方案附带的 Google Cloud 额度", "Google Cloud credits included with Google AI plans"),
    "card": {
        "icon": "ai",
        "kicker": ("AI 订阅指南", "AI PLANS HOW-TO"),
        "title": (
            "Google AI 订阅里藏的 API 额度：每月 $10–$100",
            "Google AI plans' hidden API credits: $10–$100 a month",
        ),
        "desc": (
            "各档金额、AI Studio 领取步骤、$5 预充与 12 个月到期 →",
            "Amounts by plan, claiming in AI Studio, the $5 prepay and expiry →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": (
                "先说结论：订阅附带的额度，要自己领、要先预充",
                "The short answer: you claim it, and prepay first",
            ),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("给什么", "What you get"),
                            "v": (
                                "Google AI Pro 每月 $10，Ultra 5x 每月 $40，Ultra 20x 每月 $100 的 Google Cloud 额"
                                "度；AI Plus 没有。每笔自发放起 12 个月有效。",
                                "Google AI Pro gets $10 a month in Google Cloud credits, Ultra 5x $40 and Ultra 20x"
                                " $100; AI Plus gets none. Each grant is valid for 12 months.",
                            ),
                        },
                        {
                            "k": ("适合谁", "Who it suits"),
                            "v": (
                                "已经在订 Pro 或 Ultra、又想用 Gemini API 写脚本、接编程工具或做小应用的人；只为这"
                                "笔额度去订阅不划算，额度只占月费的一半左右。",
                                "People already paying for Pro or Ultra who want the Gemini API for scripts, coding"
                                " tools or small apps; subscribing just for the credit doesn't add up, since it's a"
                                "bout half the monthly price.",
                            ),
                        },
                        {
                            "k": ("最大的坑", "The big catch"),
                            "v": (
                                "建开发者资料之前的月份不补发；用在 Gemini API 上须先往结算账号预充至少 $5，预充余"
                                "额归零时额度也停用。",
                                "Months before you create a developer profile aren't paid out; on the Gemini API yo"
                                "u must prepay at least $5 first, and the credit stops applying when that prepaid b"
                                "alance hits zero.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "plans",
            "short": ("各档额度", "By plan"),
            "h2": ("各档方案每月给多少", "How much each plan gets"),
            "lead": (
                "金额取自开发者计划权益 FAQ 与 Google One 方案表；月费为美区价格。",
                "Amounts from the Developer Program benefits FAQ and the Google One plan table; prices are US price"
                "s.",
            ),
            "blocks": [
                {
                    "t": "table",
                    "key": "plans",
                    "caption": (
                        "额度一律以美元发放，领取时按当时汇率换算成结算账号币种；其他地区月费以当地订阅页为准。",
                        "Credits are granted in US dollars and converted to the billing account's currency when cla"
                        "imed; prices in other countries are on the local plan page.",
                    ),
                    "head": [
                        ("方案", "Plan"),
                        ("每月 Cloud 额度", "Monthly Cloud credit"),
                        ("美区月费", "US price"),
                        ("说明", "Notes"),
                        ("来源", "Source"),
                    ],
                    "rows": [
                        {
                            "name": ("Google AI Plus", "Google AI Plus"),
                            "value": ("无", "None"),
                            "gate": ("$4.99/月", "$4.99 a month"),
                            "region": (
                                "官方写明 Plus 不含开发者计划额度",
                                "Google says Plus includes no Developer Program credits",
                            ),
                            "src": [
                                {
                                    "href": "https://aistudio.google.com/docs/google-ai-plans",
                                    "label": ("AI Studio 文档", "AI Studio docs"),
                                },
                            ],
                        },
                        {
                            "id": "google-ai-studio-monthly-credits",
                            "name": ("Google AI Pro", "Google AI Pro"),
                            "value": ("$10", "$10"),
                            "gate": ("$19.99/月", "$19.99 a month"),
                            "region": (
                                "年付 $199.99（Google One 方案页）",
                                "$199.99 a year on the Google One plan page",
                            ),
                            "src": [
                                {
                                    "href": "https://developers.google.com/profile/help/benefits",
                                    "label": ("权益 FAQ", "Benefits FAQ"),
                                },
                            ],
                        },
                        {
                            "id": "google-ai-studio-monthly-credits",
                            "name": ("Google AI Ultra 5x", "Google AI Ultra 5x"),
                            "value": ("$40", "$40"),
                            "gate": ("$99.99/月", "$99.99 a month"),
                            "region": ("Ultra 只能按月付", "Ultra is billed monthly only"),
                            "src": [
                                {
                                    "href": "https://developers.google.com/profile/help/benefits",
                                    "label": ("权益 FAQ", "Benefits FAQ"),
                                },
                            ],
                        },
                        {
                            "id": "google-ai-studio-monthly-credits",
                            "name": ("Google AI Ultra 20x", "Google AI Ultra 20x"),
                            "value": ("$100", "$100"),
                            "gate": ("$199.99/月", "$199.99 a month"),
                            "region": ("升级方案后月额度自动提高", "Upgrading the plan raises the monthly grant"),
                            "src": [
                                {
                                    "href": "https://developers.google.com/profile/help/benefits",
                                    "label": ("权益 FAQ", "Benefits FAQ"),
                                },
                            ],
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": (
                        "开发者计划本身免费，原来单独收费的 Premium 与 Enterprise 订阅已停售；现在想拿高级权益，官"
                        "方只给 Google AI Pro、Ultra 5x、Ultra 20x 这一条路。还挂着旧版独立 Premium 的人，官方写明"
                        "要先取消旧订阅，才能领 Google One 方案带的额度。",
                        "The Developer Program itself costs nothing, and its standalone paid Premium and Enterprise"
                        " subscriptions are closed. Google AI Pro, Ultra 5x and Ultra 20x are now the only way to g"
                        "et premium benefits. If you still hold a legacy standalone Premium subscription, Google sa"
                        "ys you must cancel it to use the credits that come with a Google One plan.",
                    ),
                },
            ],
        },
        {
            "key": "claim",
            "short": ("怎么领", "How to claim"),
            "h2": ("精简步骤：在 AI Studio 里一次领完", "The steps: claim it all inside AI Studio"),
            "lead": (
                "2026-11-13 起领取流程并进了 Google AI Studio；下面只标出要留神的节点。",
                "Since 13 Nov 2026 the claim flow lives inside Google AI Studio; these are the points to watch.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "用订阅 Pro 或 Ultra 的那个个人 @gmail.com 账号登录 Google AI Studio；必须是主订阅"
                                "人，家庭组成员领取会报错。",
                                "Sign in to Google AI Studio with the personal @gmail.com account that holds the Pr"
                                "o or Ultra plan. It must be the primary subscriber; family members get an error.",
                            ),
                        },
                        {
                            "text": (
                                "点左侧菜单的领取额度入口；还没有开发者资料的，同一个对话框会顺手建好。",
                                "Open the claim-credits entry in the left menu; if you have no developer profile ye"
                                "t, the same dialog creates one.",
                            ),
                        },
                        {
                            "text": (
                                "选一个 Cloud 项目和 API 密钥（也可以用自动建好的默认项目），再点设置结算，关联或新"
                                "建 Cloud 结算账号；Prepay 账号要先买至少 $5 的预充额度。",
                                "Pick a Cloud project and API key, or keep the default one created for you, then se"
                                "t up billing to link or create a Cloud Billing account; Prepay accounts must buy a"
                                "t least $5 of credit first.",
                            ),
                        },
                        {
                            "text": (
                                "同意开发者计划条款后点领取，保留「以后的额度自动用到这个结算账号」的勾选，之后每月"
                                "不用再手动领。",
                                "Accept the Developer Program terms and redeem, and leave the option to auto-apply "
                                "future credits to this billing account checked, so later months need no manual cla"
                                "im.",
                            ),
                        },
                        {
                            "text": (
                                "把付费 API 密钥接到 AI Studio 或自己的程序里；余额、到期日和用量在 AI Studio 的 Bi"
                                "lling 页查看。",
                                "Use the paid API key in AI Studio or your own code; balance, expiry dates and usag"
                                "e are on AI Studio's Billing page.",
                            ),
                        },
                        {
                            "text": (
                                "要交给编程代理或批处理长时间跑，先在 Spend 页给项目设每月支出上限。",
                                "Before handing the key to a coding agent or long batch jobs, set a monthly spend c"
                                "ap for the project on the Spend page.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("不用 AI Studio 也能领", "You can also claim outside AI Studio"),
                    "text": (
                        "在开发者计划的权益页 me.developers.google.com/benefits 也能选结算账号领取，勾「Always use "
                        "this billing account」即每月自动入账；如果页面给的是兑换码，就到 Cloud 控制台的 Billing → "
                        "Redeem 页粘贴。下拉列表里看不到结算账号，说明当前账号缺 billing.accounts.redeemPromotion "
                        "权限，要找结算管理员授权。",
                        "The Developer Program benefits page at me.developers.google.com/benefits also lets you pick a billin"
                        "g account; ticking Always use this billing account applies every month automatically.\n\nIf it shows a"
                        " promo code instead, paste it on the Cloud console's Billing redeem page. If your billing account is"
                        "n't in the list, you lack the billing.accounts.redeemPromotion role and need the billing admin to gr"
                        "ant it.",
                    ),
                },
            ],
        },
        {
            "key": "scope",
            "short": ("能花在哪", "What it pays for"),
            "h2": ("能花在哪，不能花在哪", "What it can and can't pay for"),
            "lead": (
                "这是一笔 Google Cloud 促销额度，不是 Gemini 应用里的用量。",
                "It's a Google Cloud promotional credit, not extra usage in the Gemini app.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("能付", "Pays for"),
                            "text": (
                                "权益 FAQ 写明可用于 Google Cloud 与 Google Maps Platform 产品，点名 Gemini API、Go"
                                "ogle AI Studio、Firebase、Gemini Enterprise Agent Platform 和 Maps API；在 AI Stud"
                                "io 里订阅配额用完后，也可以改走付费密钥继续用。",
                                "The benefits FAQ says it applies to Google Cloud and Google Maps Platform products"
                                ", naming the Gemini API, Google AI Studio, Firebase, Gemini Enterprise Agent Platf"
                                "orm and the Maps API; in AI Studio you can switch to the paid key once your subscr"
                                "iption quota runs out.",
                            ),
                        },
                        {
                            "b": ("标准排除项", "Standard exclusions"),
                            "text": (
                                "受 Google Cloud 促销额度通用的 Discount Exclusions 约束，例如承诺使用折扣、Spot 实"
                                "例、Marketplace、第三方授权和技术支持费。",
                                "Google Cloud's standard Discount Exclusions for promotional credits apply, such as"
                                " committed use discounts, Spot VMs, Marketplace, third-party licences and support "
                                "fees.",
                            ),
                        },
                        {
                            "b": (
                                "不加 Gemini 应用与 Antigravity 配额",
                                "No extra Gemini app or Antigravity quota",
                            ),
                            "text": (
                                "Google One 的 AI credits 是另一套消费级额度，AI Studio 文档写明两者不重叠；订阅自"
                                "带的每日配额也只在 AI Studio 网页内有效，Cloud 额度只抵扣付费 API 密钥的请求。",
                                "Google One AI credits are a separate consumer system, and the AI Studio docs say t"
                                "hey don't overlap; the plan's daily quota only applies inside the AI Studio web ap"
                                "p, while the Cloud credit only covers requests made with a paid API key.",
                            ),
                        },
                        {
                            "b": ("不能叠加、不能转移", "No stacking, no moving"),
                            "text": (
                                "多个订阅账号的额度不能合并到同一个结算账号；已领到某个结算账号的额度不能再挪到别的"
                                "账号。",
                                "Credits from several subscription accounts can't be combined on one billing accoun"
                                "t, and credits already applied to a billing account can't be moved to another.",
                            ),
                        },
                        {
                            "b": ("别和 $300 欢迎额度混", "Not the $300 welcome credit"),
                            "text": (
                                "Google Cloud 新客的 $300 欢迎额度，2026-03-02 之后开的结算账号不能付 Gemini API 与"
                                " AI Studio；订阅附带的这笔开发者计划额度则可以。",
                                "Google Cloud's $300 welcome credit can't pay for the Gemini API or AI Studio on bi"
                                "lling accounts opened after 2 Mar 2026; the Developer Program credit from your pla"
                                "n can.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "rules",
            "short": ("到期与发放", "Expiry"),
            "h2": ("到期、滚存与 $5 预充", "Expiry, stacking and the $5 prepay"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("每笔 12 个月", "12 months per grant"),
                            "text": (
                                "每月那笔额度自发放日起 12 个月内有效，月与月之间可以累积，系统先扣最早到期的；满一"
                                "年仍没用完的部分作废，不能再顺延。",
                                "Each monthly grant is valid for 12 months from issue, grants stack month to month "
                                "and the earliest-expiring is spent first; whatever is left after a year expires an"
                                "d can't roll over further.",
                            ),
                        },
                        {
                            "b": ("不回溯", "Not retroactive"),
                            "text": (
                                "只有建好开发者资料之后才开始发，不论订阅从哪天开始；早订阅、晚建资料，中间的月份拿"
                                "不到。",
                                "Grants start only once you have a developer profile, whatever date your subscripti"
                                "on began; months in between are lost.",
                            ),
                        },
                        {
                            "b": ("发放日按首次领取算", "Issued on your claim anniversary"),
                            "text": (
                                "每月发放日是首次在开发者计划领取并激活权益那天的月度周年日，不是自然月初，也不是 G"
                                "oogle One 扣费日。",
                                "New grants arrive on the monthly anniversary of the day you first claimed the bene"
                                "fit in the Developer Program, not the start of the month or your Google One billin"
                                "g date.",
                            ),
                        },
                        {
                            "b": ("先预充 $5", "Prepay $5 first"),
                            "text": (
                                "Gemini API 的 Prepay 结算账号要先有自己的余额，促销额度才会被扣；额度先扣，预充的"
                                "钱后扣。预充余额一旦归零，额度暂停使用，该结算账号下所有 API 密钥返回 HTTP 402，直"
                                "到再充值。",
                                "On a Prepay billing account the Gemini API only draws promotional credits when the"
                                "re's some of your own balance in it; credits are spent before the prepaid money. I"
                                "f the prepaid balance hits zero, credits pause and every API key on that billing a"
                                "ccount returns HTTP 402 until you top up.",
                            ),
                        },
                        {
                            "b": ("预充的钱也会过期", "Prepaid money expires too"),
                            "text": (
                                "预充额度购买后 12 个月到期、不退款，且只能用于 Gemini API；计费约有 10 分钟延迟，"
                                "批处理和代理任务可能超出余额或项目支出上限。",
                                "Prepaid credit expires 12 months after purchase, isn't refundable and only pays fo"
                                "r the Gemini API; billing runs about 10 minutes behind, so batch jobs and agents c"
                                "an overshoot the balance or a project spend cap.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "region",
            "short": ("地区与账号", "Regions"),
            "h2": ("地区与账号限制", "Regions and account limits"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("只限个人账号", "Personal accounts only"),
                            "text": (
                                "Google AI 方案只卖给个人 Google 账号，Workspace 账号不能订；领额度要用主订阅人的个"
                                "人 @gmail.com 账号。",
                                "Google AI plans are only for personal Google Accounts, not Workspace; the credit i"
                                "s claimed with the primary subscriber's personal @gmail.com account.",
                            ),
                        },
                        {
                            "b": ("不能家庭共享", "No family sharing"),
                            "text": (
                                "Google One 帮助写明开发者计划高级权益不能分享给家庭组成员；一个账号只发一份，只能"
                                "用到一个结算账号。",
                                "Google One help says the Developer Program premium benefit can't be shared with yo"
                                "ur family group; each account gets one grant, usable on one billing account.",
                            ),
                        },
                        {
                            "b": ("中国大陆", "Mainland China"),
                            "text": (
                                "Gemini 帮助中心列出的 Google AI Pro / Ultra 可订地区里没有中国大陆；Gemini API 与 "
                                "AI Studio 的可用地区列表里也没有中国大陆。",
                                "Mainland China isn't on the Gemini Help Center's list of places where Google AI Pr"
                                "o and Ultra are sold, nor on the Gemini API and AI Studio available-regions list.",
                            ),
                        },
                        {
                            "b": ("香港与澳门", "Hong Kong and Macau"),
                            "text": (
                                "两地在 Pro / Ultra 可订地区里，但不在 Gemini API 与 AI Studio 的可用地区列表里。",
                                "Both are on the Pro and Ultra list but not on the Gemini API and AI Studio availab"
                                "le-regions list.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("待核实", "Unverified"),
            "h2": ("动手前的提醒与待核实", "Before you start, and what's unverified"),
            "blocks": [
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("额度用完就开始花真钱", "Once the credit is gone, it's your money"),
                    "text": (
                        "AI Studio 写明额度用完后请求照常执行，改从预充余额里扣；不想多花，就先设项目支出上限，也别"
                        "开自动充值。",
                        "AI Studio says requests keep working after the credit runs out and are charged to your pre"
                        "paid balance; set a project spend cap and leave auto-reload off if you don't want to spend"
                        " more.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("学生版与试用期", "Student offers and trials"),
                            "text": (
                                "学生优惠如果给的是 AI Plus，按官方说法不含额度；学生免费 AI Pro 与 Google One 试用"
                                "期是否发这笔额度，官方未写明，待核实。",
                                "A student offer that gives AI Plus includes no credits, per Google; whether a free"
                                " student AI Pro plan or a Google One trial gets the credit isn't stated, so it's u"
                                "nverified.",
                            ),
                        },
                        {
                            "b": ("香港 / 澳门用户", "Hong Kong and Macau users"),
                            "text": (
                                "能订方案、但 AI Studio 不在当地开放时，能否改从 Cloud 控制台或开发者计划权益页领取"
                                "并花在其他 Cloud 产品上，待核实。",
                                "Whether users there can claim through the Cloud console or the benefits page and s"
                                "pend the credit on other Cloud products, without AI Studio, is unverified.",
                            ),
                        },
                        {
                            "b": ("生成式 AI 与排除项", "Generative AI and the exclusions list"),
                            "text": (
                                "Discount Exclusions 通用列表里有「Generative AI」一项，而权益 FAQ 又点名可付 Gemin"
                                "i API 与 Agent Platform；Gemini API 以外的生成式 AI SKU 能否抵扣，待核实。",
                                "The general Discount Exclusions list includes Generative AI, while the benefits FA"
                                "Q names the Gemini API and Agent Platform; whether generative AI SKUs beyond the G"
                                "emini API are covered is unverified.",
                            ),
                        },
                        {
                            "b": ("开发者计划地区表", "Developer Program region table"),
                            "text": (
                                "开发者计划的可用地区页最后更新于 2025-05-05，早于权益并入 Google AI 方案；各地能否"
                                "领高级权益以领取页面为准，待核实。",
                                "The Developer Program's available-regions page was last updated on 5 May 2025, bef"
                                "ore the benefit moved to Google AI plans; which countries can claim premium benefi"
                                "ts is unverified.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://developers.google.com/profile/help/benefits",
                            "kicker": ("Google for Developers", "Google for Developers"),
                            "title": (
                                "Google Developer Program Benefits FAQ",
                                "Google Developer Program Benefits FAQ",
                            ),
                            "desc": (
                                "各档 $10/$40/$100、发放日、美元计价、12 个月到期、适用产品与结算账号设置。",
                                "$10, $40 and $100 by plan, issue dates, USD grants, 12-month expiry, eligible prod"
                                "ucts and billing account settings.",
                            ),
                        },
                        {
                            "href": "https://developers.google.com/profile/help/faq",
                            "kicker": ("Google for Developers", "Google for Developers"),
                            "title": ("Google Developer Program FAQ", "Google Developer Program FAQ"),
                            "desc": (
                                "不回溯、不可多订阅叠加、旧版 Premium 须先取消、Prepay 余额与额度的关系。",
                                "No retroactive grants, no stacking across subscriptions, cancelling legacy Premium"
                                ", and how Prepay balances interact with credits.",
                            ),
                        },
                        {
                            "href": "https://aistudio.google.com/docs/google-ai-plans",
                            "kicker": ("Google AI Studio", "Google AI Studio"),
                            "title": ("Google AI plans", "Google AI plans"),
                            "desc": (
                                "AI Studio 内领取步骤、仅主订阅人、Plus 不含额度、与 Google One AI credits 不重叠。",
                                "Claiming in AI Studio, primary subscriber only, none on Plus, separate from Google"
                                " One AI credits.",
                            ),
                        },
                        {
                            "href": "https://aistudio.google.com/learn/claim-google-ai-plan-credits-in-ai-studio",
                            "kicker": ("Google AI Studio", "Google AI Studio"),
                            "title": (
                                "Unlock Monthly API Credits Directly in AI Studio with Google AI Plans",
                                "Unlock Monthly API Credits Directly in AI Studio with Google AI Plans",
                            ),
                            "desc": (
                                "领取向导、$5 预充原因、额度用完后的扣费与家庭成员规则。",
                                "The claim walkthrough, why $5 is needed, what happens when credits run out, and fa"
                                "mily members.",
                            ),
                        },
                        {
                            "href": "https://ai.google.dev/gemini-api/docs/billing",
                            "kicker": ("Gemini API", "Gemini API"),
                            "title": ("Billing", "Billing"),
                            "desc": (
                                (
                                    "Prepay 最低 $5、12 个月到期不退、余额为零返回 402、计费延迟与 $300 欢迎额度不"
                                    "适用。"
                                ),
                                "$5 minimum Prepay, 12-month non-refundable credit, 402 at zero balance, billing la"
                                "tency and the $300 welcome credit exclusion.",
                            ),
                        },
                        {
                            "href": (
                                "https://blog.google/innovation-and-ai/technology/developers-tools/google-cloud-cre"
                                "dits-gdp-ai-studio/"
                            ),
                            "kicker": ("Google 官方博客", "Google blog"),
                            "title": (
                                "Claim your Google Cloud Credits in Google AI Studio",
                                "Claim your Google Cloud Credits in Google AI Studio",
                            ),
                            "desc": (
                                "2026-11-13 宣布领取流程并入 AI Studio，说明 12 个月有效与逐月累积。",
                                "13 Nov 2026 announcement of claiming inside AI Studio, with 12-month validity and "
                                "stacking.",
                            ),
                        },
                        {
                            "href": "https://one.google.com/about/google-ai-plans/",
                            "kicker": ("Google One", "Google One"),
                            "title": ("Google AI plans", "Google AI plans"),
                            "desc": (
                                "方案对比表中的开发者计划额度一行，以及仅限个人账号的说明。",
                                "The Developer Program credit row in the plan table, and the personal-accounts-only"
                                " rule.",
                            ),
                        },
                        {
                            "href": "https://gemini.google/subscriptions/",
                            "kicker": ("Gemini", "Gemini"),
                            "title": ("Get more out of Gemini", "Get more out of Gemini"),
                            "desc": (
                                "美区月费：Plus $4.99、Pro $19.99、Ultra $99.99 / $199.99。",
                                "US prices: Plus $4.99, Pro $19.99, Ultra $99.99 or $199.99.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/googleone/answer/14534406",
                            "kicker": ("Google One 帮助", "Google One Help"),
                            "title": ("Use Google AI Pro benefits", "Use Google AI Pro benefits"),
                            "desc": (
                                "开发者计划高级权益不能分享给家庭组成员。",
                                "The Developer Program premium benefit can't be shared with the family group.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/gemini/answer/16275805",
                            "kicker": ("Gemini 帮助", "Gemini Help"),
                            "title": ("Google AI plans availability", "Google AI plans availability"),
                            "desc": (
                                "Google AI Plus、Pro、Ultra 的可订地区列表。",
                                "Where Google AI Plus, Pro and Ultra are sold.",
                            ),
                        },
                        {
                            "href": "https://ai.google.dev/gemini-api/docs/available-regions",
                            "kicker": ("Gemini API", "Gemini API"),
                            "title": (
                                "Available regions for Google AI Studio and Gemini API",
                                "Available regions for Google AI Studio and Gemini API",
                            ),
                            "desc": (
                                "Gemini API 与 AI Studio 的可用地区列表。",
                                "Where the Gemini API and AI Studio are available.",
                            ),
                        },
                        {
                            "href": "https://cloud.google.com/skus/exclusions",
                            "kicker": ("Google Cloud", "Google Cloud"),
                            "title": ("Discount Exclusions", "Discount Exclusions"),
                            "desc": (
                                "Google Cloud 促销额度的通用排除项。",
                                "Standard exclusions for Google Cloud promotional credits.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关：Gemini 与 Google 的其他额度", "Related: other Gemini and Google credits"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "google-ai-studio-monthly-credits",
                            "kicker": ("AI 条目", "AI entry"),
                            "title": (
                                "Google AI Studio 订阅者每月领 Google Cloud 额度：Pro $10、Ultra $40/$100",
                                "Google AI Studio: monthly Cloud credits for subscribers, $10 on Pro and $40/$100 o"
                                "n Ultra",
                            ),
                            "desc": ("领取条件、步骤与风险提示。", "Requirements, steps and risks."),
                        },
                        {
                            "kind": "deal",
                            "id": "google-ai-student",
                            "kicker": ("AI 条目", "AI entry"),
                            "title": ("Google AI 学生计划：12 个月免费", "Google AI student plan: 12 months free"),
                            "desc": (
                                "各地区送的是 Pro 还是 Plus、认证方式与到期续费。",
                                "Pro or Plus by country, verification and renewal.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "gemini-api-free-tier-gemini-4-live",
                            "kicker": ("AI 条目", "AI entry"),
                            "title": (
                                "Gemini API 免费层：Gemini 4 Live 与 Hydrogen 输入输出 $0",
                                "Gemini API free tier: Gemini 4 Live and Hydrogen at $0",
                            ),
                            "desc": (
                                "不订阅、不绑卡也能用的免费层。",
                                "The free tier that needs no plan or card.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "gcp-300-credit",
                            "kicker": ("云服务条目", "Cloud entry"),
                            "title": (
                                "Google Cloud 新客 $300/90 天",
                                "Google Cloud $300 for new customers / 90 days",
                            ),
                            "desc": (
                                "新客欢迎额度，不能付 Gemini API。",
                                "The welcome credit, which can't pay for the Gemini API.",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "free-ai-api-credits",
                            "kicker": ("指南", "Guide"),
                            "title": ("2026 免费 AI API 额度", "Free AI API credits in 2026"),
                            "desc": (
                                "不用订阅的模型与搜索 API 免费额度。",
                                "Free model and search API credits with no subscription.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 AI 优惠", "All AI deals"),
        "deal": ("Google AI 额度条目详情", "Google AI credits entry"),
    },
    "modified": "2026-12-05",
}


# ---------------------------------------------------------------- 常青指南页：AI 初创额度（2026-12-05）
# 文章式指南（layout=prose），结构照 alwaysdata / Workspace 土区域名指南：结论 → 不需要融资可申请 →
# 需要 VC 或合作方 → 云厂商额度怎么花在模型上 → 申请前准备 → 待核实 → 来源 → 站内相关。
# 事实只取各家官方页面（2026-12-05 实读）：claude.com/programs/startups（当期满员、暂停申请；合作方优惠最高
# $45,000；VC 合作网络最高 $100K API 额度；额度只用于 Claude Console 一方 API）、openai.com/startups（只经 VC
# 合作方发放、金额未公开）、cloud.google.com/startup 与 /startup/benefits（Start $2,000、Scale 最高 $200,000、
# AI 初创最高 $350,000；第三方模型不在额度内）、microsoft.com/startups（验证后 $5,000、累计最高 $150,000，可用于
# Azure OpenAI 与 Foundry Tools）、AWS Activate 额度页与 Activate Terms（Founders/Portfolio、Bedrock 第三方模型
# 可抵扣）、cloudflare.com/forstartups（Tier 3 $10k；12-01 起新入选 Workers AI 不在额度内）、elevenlabs.io/startup-grants、
# modal.com/startups、pinecone.io/startup-program、nvidia.com/startups（Inception）、x.ai/startups、tinyfish.ai/startups。
# 线索清单参考过 tinyfish.ai/blog/ai-credits-for-startups，文字与结构均未沿用。TechCrunch 2026-10-06 报道的
# Claude Team 一年 + $1,000 API 等口径官方页当天未列，写「待核实」。云厂商额度数字与云对比指南、条目页一致。
# 不写站长实测，不放推广 / 邀请链接。
GUIDE_AI_STARTUP_CREDITS: dict = {
    "slug": "ai-startup-credits",
    "topic": ("AI 额度", "AI credits"),
    "layout": "prose",
    "cat": "ai",
    "icon": "ai",
    "published": "2026-12-05",
    "verified": "2026-12-05",
    "h1": (
        "AI 初创额度：哪些不用融资就能申请，哪些要走 VC 或合作方",
        "AI Startup Credits: Which Programs Need VC Funding and Which Don't",
    ),
    "seo_title": (
        "AI 初创额度：不用融资与需 VC 两类对照 · 羊毛情报局",
        "AI Startup Credits: Which Programs Need VC Funding",
    ),
    "desc": (
        "Claude、OpenAI、Gemini、Grok、ElevenLabs、Modal、Pinecone 等 AI 初创额度按门槛分两类：不用融资就能直接申请"
        "的，和要经 VC 或合作方的。逐家写清额度、条件与限制，并说明 AWS、Google、Microsoft 云额度能不能花在模型上。",
        "AI startup credits from Anthropic, OpenAI, Google, xAI, ElevenLabs, Modal and more, split into programs yo"
        "u can join without funding and ones that go through a VC or partner.",
    ),
    "kicker": ("初创额度 · AI 模型与基础设施", "STARTUP CREDITS · AI MODELS & INFRA"),
    "crumb": ("AI 初创额度", "AI startup credits"),
    "lead": (
        "做 AI 产品的初创公司，能拿的免费额度大多来自两条路：一类自己用公司邮箱和官网就能申请，另一类只发给合作 VC"
        "、加速器投过的公司。AWS、Google、Microsoft 的云额度只讲能不能用在模型上，开户与免费套餐细节见站内的云厂商"
        "对比指南。",
        "Most free credits for AI startups come by one of two routes: programs you apply to yourself with a company"
        " email and website, and programs that only reach companies backed by a partner VC or accelerator. For AWS,"
        " Google and Microsoft it only covers whether cloud credits reach AI models; sign-up and free tiers are in "
        "our cloud comparison guide.",
    ),
    "read_note": (
        "各家官方初创计划页，2026-12-05 读取；未写明的标待核实。",
        "Each provider's official startup program pages, read 5 Dec 2026; anything not stated is marked unverified.",
    ),
    "meta_note": ("各家官方初创计划页", "Official startup program pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("AI 初创公司额度计划", "AI startup credit programs"),
    "card": {
        "icon": "ai",
        "kicker": ("AI 初创额度", "AI STARTUP CREDITS"),
        "title": ("AI 初创额度：不用融资与需 VC 两类对照", "AI startup credits: no funding needed vs VC-backed"),
        "desc": (
            "Claude、OpenAI、Gemini、Grok 等逐家写清额度与门槛 →",
            "Claude, OpenAI, Gemini, Grok and more: amounts and who qualifies →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：先看自己属于哪一类", "The short answer: know which route you're on"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("不用融资也能申请", "No funding needed"),
                            "v": (
                                "Google for Startups Start 档 $2,000、AWS Activate Founders 最高 $5,000、Microsoft "
                                "for Startups 验证后 $5,000 起，以及 ElevenLabs 创业资助、NVIDIA Inception、Pinecon"
                                "e、TinyFish Tier 1；Anthropic 的直接申请当期已满员、暂停受理。",
                                "Google for Startups Start tier ($2,000), AWS Activate Founders (up to $5,000), Mic"
                                "rosoft for Startups ($5,000 after verification), plus ElevenLabs grants, NVIDIA In"
                                "ception, Pinecone and TinyFish Tier 1. Anthropic's direct cohort is full and close"
                                "d for now.",
                            ),
                        },
                        {
                            "k": ("要 VC 或合作方", "Through a VC or partner"),
                            "v": (
                                "OpenAI 与 Anthropic 的 API 额度、Google Scale 档、AWS Activate Portfolio、Modal、C"
                                "loudflare 的高档位与 TinyFish Tier 2，都要求合作 VC、加速器或指定融资阶段。",
                                "API credits from OpenAI and Anthropic, Google's Scale tiers, AWS Activate Portfoli"
                                "o, Modal, Cloudflare's higher tiers and TinyFish Tier 2 all depend on a partner VC"
                                ", an accelerator or a set funding stage.",
                            ),
                        },
                        {
                            "k": ("最大的坑", "The big catch"),
                            "v": (
                                "额度不一定能花在你想用的模型上：Google 额度不含第三方模型，Anthropic 额度不能在 AW"
                                "S、Google Cloud、Azure 上用，Cloudflare 自 12 月 1 日起新入选的 Workers AI 不在额"
                                "度内。",
                                "Credits may not reach the model you want: Google's exclude third-party models, Ant"
                                "hropic's don't work on AWS, Google Cloud or Azure, and Cloudflare's no longer cove"
                                "r Workers AI for startups joining from 1 Dec.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "nofund",
            "short": ("不用融资", "No funding"),
            "h2": ("不需要融资也能申请的", "Programs you can join without funding"),
            "lead": (
                "大多要求公司邮箱、能访问的官网，部分要求公司已注册。",
                "Most want a company email and a live website; some want the company incorporated.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("Google for Startups Start 档", "Google for Startups, Start tier"),
                            "text": (
                                "最高 $2,000 Google Cloud 额度，一年有效。面向成立 24 个月内、有可用 MVP 和清晰商业"
                                "模式、打算近期找风投的技术初创；除试用外没领过 Google Cloud 额度。",
                                "Up to $2,000 in Google Cloud credits for a year, for tech startups founded within "
                                "24 months with a working MVP, a clear business model and plans to raise soon, and "
                                "no Google Cloud credits beyond the trial.",
                            ),
                        },
                        {
                            "b": ("AWS Activate Founders", "AWS Activate Founders"),
                            "text": (
                                "面向自筹资金初创，起步 $1,000，部分可加到 $5,000。要求 B 轮前、成立 10 年内、有官"
                                "网，AWS 账号须在 Paid Tier 计划。",
                                "For self-funded startups: $1,000 to start, up to $5,000 for some. Pre-Series B, fo"
                                "unded within 10 years, with a website and an AWS account on the Paid Tier plan.",
                            ),
                        },
                        {
                            "b": ("Microsoft for Startups", "Microsoft for Startups"),
                            "text": (
                                "通过申请后先给起步额度，企业验证后最多 $5,000，随 Azure 持续用量逐步解锁，累计最高"
                                " $150,000。已在用其他云也可申请。",
                                "Starter credits on approval, up to $5,000 after business verification, and up to $"
                                "150,000 in total as Azure usage grows. Startups on another cloud can still apply.",
                            ),
                        },
                        {
                            "b": ("ElevenLabs 创业资助", "ElevenLabs startup grants"),
                            "text": (
                                "12 个月 Scale 套餐加 3,300 万字符，官方折算价值 $5,500 以上。要有变现计划和公司邮"
                                "箱，员工少于 25 人；不接受一次性项目、面向 18 岁及以下用户的产品、代理商与咨询公司"
                                "；滚动受理，一周内答复。",
                                "Twelve months of the Scale plan and 33 million characters, valued at over $5,500. "
                                "You need a monetization plan, a business email and fewer than 25 staff; one-off pr"
                                "ojects, products for users aged 18 or under, agencies and consultancies don't qual"
                                "ify. Rolling review, answer within a week.",
                            ),
                        },
                        {
                            "b": ("NVIDIA Inception", "NVIDIA Inception"),
                            "text": (
                                "免费加入、不分融资阶段、无截止日期。要求公司已注册、成立不满 10 年、有官网和明确的"
                                " NVIDIA 技术用途，申请要附商业计划书；加密货币相关公司不收。福利含 NVIDIA 与合作方"
                                "的免费云额度，具体金额官方未公开。",
                                "Free to join at any funding stage, with no deadline. The company must be incorpora"
                                "ted, under 10 years old, with a website and a clear use for NVIDIA technology, and"
                                " the application needs a pitch deck; crypto companies are excluded. Benefits inclu"
                                "de free cloud credits from NVIDIA and partners; amounts aren't published.",
                            ),
                        },
                        {
                            "b": ("Pinecone for Startups", "Pinecone for Startups"),
                            "text": (
                                "员工少于 100 人、A 轮或更早即可申请，给免费的 Standard 档和 Pro Support，另有用量"
                                "额度与折扣，额度金额官方未公开。",
                                "For companies under 100 staff at Series A or earlier: free Standard tier and Pro S"
                                "upport, plus usage credits and discounts of unpublished size.",
                            ),
                        },
                        {
                            "b": ("TinyFish Tier 1", "TinyFish Tier 1"),
                            "text": (
                                "面向没进加速器、没拿投资、产品还没上线的独立团队：6 个月 TinySearch 与 TinyFetch "
                                "免费且限速提高 4 倍，每月 $100 钱包额度共 6 个月（不结转），官方估值最高 $7,000；"
                                "需验证的公司邮箱域名。",
                                "For independent, pre-production teams with no accelerator or investors: six months"
                                " of free TinySearch and TinyFetch at 4x rate limits and $100 of wallet credit each"
                                " month for six months (no rollover), valued at up to $7,000. A verified business e"
                                "mail domain is required.",
                            ),
                        },
                        {
                            "b": ("Cloudflare for Startups Tier 3", "Cloudflare for Startups Tier 3"),
                            "text": (
                                "$10k 额度、一年有效，档位写的是自筹资金或融资不足 $1M。AI 方面：12 月 1 日起新入选"
                                "的初创 Workers AI 不在额度内，AI Gateway 也不抵扣；Workers、Vectorize、D1 等仍可用"
                                "。",
                                "$10k for a year; the tier says bootstrapped or under $1M raised. For AI: from 1 De"
                                "c, Workers AI isn't covered for new startups and AI Gateway never is; Workers, Vec"
                                "torize and D1 still are.",
                            ),
                        },
                        {
                            "b": (
                                "Anthropic Claude Startups（暂停申请）",
                                "Anthropic Claude Startups (closed for now)",
                            ),
                            "text": (
                                "官方页写明当期已满员、暂不接受新申请，可订阅通讯等下一期开放；在册成员可用合作方工"
                                "具折扣与额度（官方称最高价值 $45,000），并参加隔周的 Applied AI 小组答疑。",
                                "The official page says the current cohort is full and no new applications are bein"
                                "g taken; you can subscribe to hear about the next one. Members get partner discoun"
                                "ts and credits (up to $45,000 in value, per Anthropic) and biweekly Applied AI gro"
                                "up sessions.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "vc",
            "short": ("需 VC", "VC-backed"),
            "h2": ("需要 VC、加速器或合作方的", "Programs that go through a VC, accelerator or partner"),
            "lead": (
                "不确定自己的投资方在不在合作名单里，直接问投资方最快。",
                "If you're unsure whether your investor is a partner, asking them is fastest.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("Anthropic：VC 合作网络", "Anthropic: VC partner network"),
                            "text": (
                                "由 Anthropic 合作网络内的 VC 投资的公司，可能另得最高 $100K API 额度，经 VC 领取。"
                                "额度只用于 Claude Console 的一方 API，不能在 AWS、Google Cloud、Azure 等第三方平台"
                                "上用。",
                                "Companies backed by a VC in Anthropic's partner network may get up to $100K in ext"
                                "ra API credits, claimed through the VC. Credits only work on the first-party API v"
                                "ia Claude Console, not on AWS, Google Cloud, Azure or other platforms.",
                            ),
                        },
                        {
                            "b": ("OpenAI for Startups", "OpenAI for Startups"),
                            "text": (
                                "API 额度只经合作 VC 发放，官方举例 Thrive Capital、Sequoia、a16z、Kleiner Perkins"
                                "、Conviction Partners；申请要 VC 给的专属推荐码、产品说明、公司邮箱和融资信息，金"
                                "额官方未公开。用完自动转标准计费；也可能拿到更高速率限额和工程师支持。",
                                "API credits only come through partner VCs, such as Thrive Capital, Sequoia, a16z, Kleiner Perkins an"
                                "d Conviction Partners.\n\nYou need the VC's unique referral code, a product description, a business em"
                                "ail and funding details; amounts aren't published. When credits run out billing switches to standard"
                                "; rate-limit upgrades and engineer time may also be offered.",
                            ),
                        },
                        {
                            "b": ("Google for Startups Scale 档", "Google for Startups, Scale tiers"),
                            "text": (
                                "面向 Pre-Seed、Seed 在近 5 年内、A 轮在近 12 个月内的风投支持初创：第一年 100% 抵"
                                "扣最高 $100,000（AI 初创最高 $250,000），第二年 20% 抵扣再加最高 $100,000，合计最"
                                "高 $200,000，AI 初创最高 $350,000。额度覆盖 Gemini 和 Gemma，第三方模型（含 Model "
                                "Garden 与 Marketplace 上的）另行计费。私募、政府补助、众筹、天使与亲友投资不算 Sca"
                                "le 档的融资。",
                                "For VC-backed startups with Pre-Seed or Seed in the last 5 years or Series A in the last 12 months: "
                                "year one covers 100% up to $100,000 ($250,000 for AI startups), year two 20% up to another $100,000,"
                                " so up to $200,000 or $350,000 for AI.\n\nCredits cover Gemini and Gemma; third-party models, includin"
                                "g those in Model Garden and Marketplace, are billed separately. Private equity, grants, crowdfunding"
                                ", angel and friends-and-family money don't count for Scale.",
                            ),
                        },
                        {
                            "b": ("AWS Activate Portfolio", "AWS Activate Portfolio"),
                            "text": (
                                "最高 $200,000，要 Activate Provider（加速器、天使投资人、VC 等）给的 Org ID；同样"
                                "要求 B 轮前、成立 10 年内、账号在 Paid Tier。",
                                "Up to $200,000 with an Org ID from an Activate Provider such as an accelerator, an"
                                "gel or VC; also pre-Series B, founded within 10 years, on the Paid Tier plan.",
                            ),
                        },
                        {
                            "b": ("Modal for Startups", "Modal for Startups"),
                            "text": (
                                "Seed 到 A 轮：拿过 Modal 合作网络内任一 VC 的投资，或从任意基金融资超过 $1M；B 轮"
                                "后或融资超过 $30M 另谈。额度可用于全部算力（含 GPU），不抵团队或企业订阅费，一年有"
                                "效、一次性发放，金额按融资与进展定；要绑支付方式。没融资的可先用 Starter 每月 $30 "
                                "免费算力。",
                                "Seed to Series A: any amount from a VC in Modal's partner network, or over $1M from any fund; post-S"
                                "eries B or $30M+ is custom.\n\nCredits cover all compute including GPUs but not team or enterprise fee"
                                "s, last a year and are granted once; the amount depends on funding and traction, and a payment metho"
                                "d is required. Without funding, the Starter plan's $30 of monthly compute is the fallback.",
                            ),
                        },
                        {
                            "b": ("xAI Grok for Startups", "xAI Grok for Startups"),
                            "text": (
                                "一个额度池可用于 Grok、Grok Build、Grok Bot 和 Grok API，获批先发一部分，项目跑起"
                                "来再解锁后续额度，金额按审核结果。站内条目按 2026-11-29 官方口径写为须已获融资；当"
                                "天官网 FAQ 答案未展开，无融资能否申请待核实。",
                                "One credit balance across Grok, Grok Build, Grok Bot and the Grok API, part releas"
                                "ed on approval and more as you build; the amount is set at review. Our entry, base"
                                "d on the official page on 29 Nov 2026, lists funding as required; the FAQ answers "
                                "weren't readable on 5 Dec, so whether unfunded teams qualify is unverified.",
                            ),
                        },
                        {
                            "b": ("Cloudflare Tier 2 / Tier 1", "Cloudflare Tier 2 / Tier 1"),
                            "text": (
                                "Tier 2 $100k（融资不足 $5M），Tier 1 $350k（融资 $5M 以上），都要求由合作投资方投"
                                "资；额度一年有效、不能延期，Workers AI 规则同上。",
                                "Tier 2 is $100k (under $5M raised) and Tier 1 $350k ($5M+), both requiring an affi"
                                "liated investor; credits last a year with no extension, and the Workers AI rule ab"
                                "ove applies.",
                            ),
                        },
                        {
                            "b": ("TinyFish Tier 2", "TinyFish Tier 2"),
                            "text": (
                                "进过加速器或拿过 VC、天使投资的团队，不限产品阶段：一年 TinySearch 与 TinyFetch 免"
                                "费且限速 4 倍，TinyAgent 与 TinyBrowser 24 个月五折，起步钱包 $500，官方估值最高 $"
                                "12,000；要提供批次页、项目资料或融资新闻作证明。",
                                "For teams in an accelerator or backed by VCs or angels, at any product stage: a ye"
                                "ar of free TinySearch and TinyFetch at 4x limits, 50% off TinyAgent and TinyBrowse"
                                "r for 24 months and $500 in the wallet, valued at up to $12,000. Proof such as a b"
                                "atch page, program profile or funding news is required.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "cloud",
            "short": ("云额度与模型", "Cloud & models"),
            "h2": ("云厂商的初创额度能不能花在模型上", "Can cloud startup credits pay for models?"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": (
                                "Google：Gemini 可以，第三方模型不行",
                                "Google: Gemini yes, third-party models no",
                            ),
                            "text": (
                                "初创额度只抵 Google 自有、按量计费的 Google Cloud 产品；Gemini、Gemma 在内，Model "
                                "Garden 或 Marketplace 上的第三方模型（例如 Claude）另行计费，订阅制产品也不抵。",
                                "Startup credits only cover Google's own pay-as-you-go Google Cloud products. Gemin"
                                "i and Gemma count; third-party models in Model Garden or Marketplace, Claude inclu"
                                "ded, are billed separately, as are subscription products.",
                            ),
                        },
                        {
                            "b": (
                                "AWS：Bedrock 上的第三方模型可以",
                                "AWS: third-party models on Bedrock count",
                            ),
                            "text": (
                                "Activate 条款写明额度可抵 Bedrock 第三方基础模型经 AWS Marketplace 产生的费用，官"
                                "方举例包括 Anthropic、OpenAI、Mistral AI、Meta 的模型。",
                                "The Activate terms say credits can offset AWS Marketplace charges for third-party "
                                "foundation models on Bedrock; AWS names models from Anthropic, OpenAI, Mistral AI "
                                "and Meta.",
                            ),
                        },
                        {
                            "b": ("Microsoft：Azure OpenAI 与 Foundry", "Microsoft: Azure OpenAI and Foundry"),
                            "text": (
                                "官方 FAQ 把 Foundry Tools、Azure OpenAI 服务和 Azure 机器学习列为可用范围；具体哪"
                                "些模型与计费方式在额度内，以 Azure 控制台为准。",
                                "The FAQ lists Foundry Tools, Azure OpenAI and Azure Machine Learning as eligible; "
                                "which models and billing types count is best checked in the Azure portal.",
                            ),
                        },
                        {
                            "b": (
                                "反过来：Anthropic 额度不进云",
                                "The other way round: Anthropic credits stay off cloud",
                            ),
                            "text": (
                                "Claude Startups 的额度只用于 Claude Console 的一方 API；想在 Bedrock 或 Google Clo"
                                "ud 上用 Claude，得靠这两家自己的初创额度。",
                                "Claude Startups credits only work on the first-party API via Claude Console. To ru"
                                "n Claude on Bedrock or Google Cloud you'd rely on those clouds' own credits.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "steps",
            "short": ("申请前准备", "Before applying"),
            "h2": ("申请前准备：几家都会问的东西", "Before you apply: what most programs ask for"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "准备与官网同域名的公司邮箱：Google、Cloudflare、ElevenLabs、TinyFish 都写明不收个"
                                "人邮箱；Google 还要求接收额度的 Google Cloud 账号由同域名用户管理。",
                                "Set up an email on your website's domain: Google, Cloudflare, ElevenLabs and TinyF"
                                "ish all reject personal addresses, and Google wants the receiving Google Cloud acc"
                                "ount run by a user on that domain.",
                            ),
                        },
                        {
                            "text": (
                                "让官网能访问，并写清公司、团队与产品：Google 会筛查大量 AI 生成内容的网站，空站和"
                                "占位页不受理；Cloudflare 还要看 LinkedIn、X 或 GitHub 上的公开动态。",
                                "Get a live website that describes the company, team and product: Google screens ou"
                                "t sites heavy with AI-generated content and won't consider empty or placeholder si"
                                "tes; Cloudflare also checks for a public LinkedIn, X or GitHub presence.",
                            ),
                        },
                        {
                            "text": (
                                "确认公司注册与成立时间：NVIDIA Inception 要求已注册且不满 10 年，Google Start 档要"
                                "求成立 24 个月内。",
                                "Check incorporation and company age: NVIDIA Inception needs an incorporated compan"
                                "y under 10 years old, and Google's Start tier one founded within 24 months.",
                            ),
                        },
                        {
                            "text": (
                                "提前建好账单账户和支付方式：Google 额度发到你填的 18 位账单账户 ID，AWS 账号要在 P"
                                "aid Tier，Modal 与 Cloudflare 都要求绑支付方式，额度用完或到期会转正常扣费。",
                                "Set up billing first: Google pays credits into the 18-character billing account ID"
                                " you enter, AWS needs the Paid Tier plan, and Modal and Cloudflare require a payme"
                                "nt method, with normal billing once credits run out or expire.",
                            ),
                        },
                        {
                            "text": (
                                "拿过投资的，先问投资方要合作凭证：OpenAI 要 VC 给的推荐码，AWS Portfolio 要 Org ID"
                                "，Anthropic 的 VC 额度经 VC 领取。",
                                "If you're funded, ask your investor for the partner credential first: OpenAI needs"
                                " the VC's referral code, AWS Portfolio an Org ID, and Anthropic's VC credits are c"
                                "laimed through the VC.",
                            ),
                        },
                        {
                            "text": (
                                "记下到期日：Cloudflare 和 Modal 的额度一年有效且不能延期，ElevenLabs 资助 12 个月"
                                "后或字符用完即转回 Free。",
                                "Note expiry dates: Cloudflare and Modal credits last a year with no extension, and"
                                " the ElevenLabs grant reverts to Free after 12 months or once characters run out.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("待核实", "Unverified"),
            "h2": ("动手前的提醒与待核实", "Before you start, and what's unverified"),
            "blocks": [
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("额度只能自己用", "Credits are for your own use"),
                    "text": (
                        "Google、Cloudflare、ElevenLabs、TinyFish 都写明额度不得转让、拆分或转售，违反会终止额度；"
                        "一家公司通常只能申请一次。",
                        "Google, Cloudflare, ElevenLabs and TinyFish all forbid transferring, splitting or resellin"
                        "g credits, and doing so ends them; usually each company can apply only once.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("Anthropic 的 Team 年卡与 $1,000", "Anthropic's free Team year and $1,000"),
                            "text": (
                                "TechCrunch 2026-10-06 报道过 Claude Startups 扩容：免费一年 Claude Team（最多 5 个"
                                "高级席位）加 $1,000 API 额度，成立 5 年内或近 2 年内融过资即可申请；2026-12-05 官"
                                "方页只写当期满员、合作方优惠最高 $45,000，未列这些数字，下一期是否沿用待核实。",
                                "TechCrunch reported on 6 Oct 2026 that Claude Startups added a free year of Claude Team (up to 5 pre"
                                "mium seats) and $1,000 in API credits for companies founded in the last 5 years or funded in the las"
                                "t 2.\n\nThe official page on 5 Dec 2026 only says the cohort is full and lists partner offers worth up"
                                " to $45,000, so whether the next cohort keeps those terms is unverified.",
                            ),
                        },
                        {
                            "b": ("Google Start 档能否用于 Gemini", "Google Start tier and Gemini"),
                            "text": (
                                "官方只在融资档写明覆盖 Gemini 和 Gemma，Start 档未单独说明，待核实。",
                                "Gemini and Gemma coverage is only stated for the funded tiers; the Start tier is u"
                                "nverified.",
                            ),
                        },
                        {
                            "b": ("Cloudflare Tier 3 的融资要求", "Cloudflare Tier 3 funding rule"),
                            "text": (
                                "档位写自筹资金可申请，资格清单又写近 12 个月内有融资，两处口径不一，待核实。",
                                "The tier says bootstrapped teams qualify while the checklist asks for funding in t"
                                "he last 12 months; the two don't match and it's unverified.",
                            ),
                        },
                        {
                            "b": ("未公开的金额", "Unpublished amounts"),
                            "text": (
                                "OpenAI、Modal、Pinecone、NVIDIA Inception 与 xAI 的额度金额官方未公开，以审核结果"
                                "为准。",
                                "OpenAI, Modal, Pinecone, NVIDIA Inception and xAI don't publish amounts; they're s"
                                "et at review.",
                            ),
                        },
                        {
                            "b": ("中国大陆团队", "Teams in mainland China"),
                            "text": (
                                "Google 要求所在地区已正式开通 Google Cloud，Anthropic、OpenAI 也受各自服务地区限制"
                                "；大陆注册公司能否申请，各家均未单独说明，待核实。",
                                "Google requires a region where Google Cloud is generally available, and Anthropic "
                                "and OpenAI have their own supported regions; none says whether a mainland China co"
                                "mpany can apply, so it's unverified.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://claude.com/programs/startups",
                            "kicker": ("Anthropic 官方", "Anthropic"),
                            "title": ("Claude for Startups program", "Claude for Startups program"),
                            "desc": (
                                "当期满员暂停申请、合作方优惠最高 $45,000、VC 合作网络最高 $100K API 额度、只用于一"
                                "方 API。",
                                "Cohort full, partner offers up to $45,000, up to $100K API credits via partner VCs"
                                ", first-party API only.",
                            ),
                        },
                        {
                            "href": "https://openai.com/startups/",
                            "kicker": ("OpenAI 官方", "OpenAI"),
                            "title": ("OpenAI for Startups", "OpenAI for Startups"),
                            "desc": (
                                "API 额度经合作 VC 发放，申请所需材料。",
                                "API credits through partner VCs and what the application asks for.",
                            ),
                        },
                        {
                            "href": "https://cloud.google.com/startup/benefits",
                            "kicker": ("Google Cloud 官方", "Google Cloud"),
                            "title": (
                                "Startups program eligibility and benefits",
                                "Startups program eligibility and benefits",
                            ),
                            "desc": (
                                "Start 档与 Scale 档的资格和额度，第三方模型不在额度内。",
                                "Start and Scale tier eligibility and credits; third-party models excluded.",
                            ),
                        },
                        {
                            "href": "https://cloud.google.com/startup",
                            "kicker": ("Google Cloud 官方", "Google Cloud"),
                            "title": ("Google for Startups Cloud Program", "Google for Startups Cloud Program"),
                            "desc": (
                                "FAQ：额度可用范围、账单账户、公司邮箱与官网要求。",
                                "FAQ: what credits cover, billing accounts, email and website rules.",
                            ),
                        },
                        {
                            "href": "https://www.microsoft.com/en-us/startups",
                            "kicker": ("Microsoft 官方", "Microsoft"),
                            "title": ("Microsoft for Startups", "Microsoft for Startups"),
                            "desc": (
                                "验证后 $5,000、累计最高 $150,000，可用于 Azure OpenAI 与 Foundry Tools。",
                                "$5,000 after verification, up to $150,000 in total, usable on Azure OpenAI and Fou"
                                "ndry Tools.",
                            ),
                        },
                        {
                            "href": "https://aws.amazon.com/startups/credits/",
                            "kicker": ("AWS 官方", "AWS"),
                            "title": ("AWS Activate Credits", "AWS Activate Credits"),
                            "desc": (
                                "Founders 与 Portfolio 两档的额度和通用门槛。",
                                "Founders and Portfolio amounts and common eligibility.",
                            ),
                        },
                        {
                            "href": "https://aws.amazon.com/activate/terms",
                            "kicker": ("AWS 官方", "AWS"),
                            "title": ("Activate Terms", "Activate Terms"),
                            "desc": (
                                "额度可抵 Bedrock 第三方基础模型费用。",
                                "Credits can offset third-party foundation models on Bedrock.",
                            ),
                        },
                        {
                            "href": "https://www.cloudflare.com/forstartups/",
                            "kicker": ("Cloudflare 官方", "Cloudflare"),
                            "title": ("Cloudflare for Startups", "Cloudflare for Startups"),
                            "desc": (
                                "三档额度与资格，Workers AI 与 AI Gateway 不在额度内。",
                                "Three tiers and eligibility; Workers AI and AI Gateway not covered.",
                            ),
                        },
                        {
                            "href": "https://elevenlabs.io/startup-grants",
                            "kicker": ("ElevenLabs 官方", "ElevenLabs"),
                            "title": ("ElevenLabs Grants", "ElevenLabs Grants"),
                            "desc": (
                                "12 个月 Scale、3,300 万字符与申请资格。",
                                "Twelve months of Scale, 33M characters and eligibility.",
                            ),
                        },
                        {
                            "href": "https://modal.com/startups",
                            "kicker": ("Modal 官方", "Modal"),
                            "title": ("Modal for Startups", "Modal for Startups"),
                            "desc": (
                                "融资门槛、VC 合作名单、额度一年有效。",
                                "Funding requirements, partner VCs, one-year credits.",
                            ),
                        },
                        {
                            "href": "https://www.pinecone.io/startup-program/",
                            "kicker": ("Pinecone 官方", "Pinecone"),
                            "title": ("Pinecone for Startups", "Pinecone for Startups"),
                            "desc": (
                                "员工少于 100 人、A 轮或更早，免费 Standard 档与 Pro Support。",
                                "Under 100 staff, Series A or earlier; free Standard tier and Pro Support.",
                            ),
                        },
                        {
                            "href": "https://www.nvidia.com/en-us/startups/",
                            "kicker": ("NVIDIA 官方", "NVIDIA"),
                            "title": ("NVIDIA Inception", "NVIDIA Inception"),
                            "desc": (
                                "免费加入、不分融资阶段，入会条件与不受理的公司类型。",
                                "Free at any funding stage; criteria and excluded company types.",
                            ),
                        },
                        {
                            "href": "https://x.ai/startups",
                            "kicker": ("xAI 官方", "xAI"),
                            "title": ("Grok for Startups", "Grok for Startups"),
                            "desc": (
                                "一个额度池覆盖 Grok 全系产品，获批后分批发放。",
                                "One credit balance across Grok products, released in stages.",
                            ),
                        },
                        {
                            "href": "https://www.tinyfish.ai/startups",
                            "kicker": ("TinyFish 官方", "TinyFish"),
                            "title": ("TinyFish for Startups", "TinyFish for Startups"),
                            "desc": (
                                "Tier 1 与 Tier 2 的资格、额度与细则。",
                                "Tier 1 and Tier 2 eligibility, credits and fine print.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关：初创额度与免费额度", "Related: startup and free credits"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "elevenlabs-startup-grants",
                            "kicker": ("AI 条目", "AI entry"),
                            "title": (
                                "ElevenLabs 创业资助：12 个月 Scale + 3,300 万字符",
                                "ElevenLabs startup grants: 12 months of Scale + 33M characters",
                            ),
                            "desc": ("资格、到期规则与风险提示。", "Eligibility, expiry and risks."),
                        },
                        {
                            "kind": "deal",
                            "id": "xai-grok-startups",
                            "kicker": ("AI 条目", "AI entry"),
                            "title": (
                                "xAI Grok for Startups：按融资阶段核定额度",
                                "xAI Grok for Startups: credits set by funding stage",
                            ),
                            "desc": ("额度覆盖范围与申请材料。", "What the credits cover and what to submit."),
                        },
                        {
                            "kind": "deal",
                            "id": "modal-starter-30-free-compute",
                            "kicker": ("AI 条目", "AI entry"),
                            "title": (
                                "Modal Starter：每月 $30 免费算力",
                                "Modal Starter: $30 of free compute a month",
                            ),
                            "desc": (
                                "没融资时的替代：GPU 按秒计费。",
                                "The fallback without funding: GPUs billed by the second.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "aws-activate-credits",
                            "kicker": ("云服务条目", "Cloud entry"),
                            "title": (
                                "AWS Activate 初创额度：自筹最高 $5,000，经投资机构最高 $200,000",
                                "AWS Activate: up to $5,000 self-funded, up to $200,000 through an investor",
                            ),
                            "desc": ("两档门槛与申请流程。", "Both tiers and how to apply."),
                        },
                        {
                            "kind": "deal",
                            "id": "adobe-for-startups-12m",
                            "kicker": ("软件条目", "Software entry"),
                            "title": (
                                "Adobe for Startups：初创免费用 12 个月 Firefly Pro Plus 等",
                                "Adobe for Startups: 12 months of Firefly Pro Plus and more",
                            ),
                            "desc": (
                                "同样面向初创的 AI 创作工具计划。",
                                "Another startup program, for AI creative tools.",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "cloud-free-tier-comparison",
                            "kicker": ("云厂商对比", "Cloud comparison"),
                            "title": (
                                "AWS、Oracle、Azure、Google Cloud 免费额度对比",
                                "AWS, Oracle, Azure and Google Cloud free tiers compared",
                            ),
                            "desc": (
                                "永久免费、新客试用与初创额度的完整对照。",
                                "Always free, trial credits and startup programs in full.",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "free-ai-api-credits",
                            "kicker": ("AI 额度指南", "AI credits guide"),
                            "title": ("2026 免费 AI API 额度盘点", "Free AI API credits in 2026"),
                            "desc": (
                                "不用公司身份、个人就能领的模型 API 额度。",
                                "Model API credits you can get as an individual.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 AI 工具与额度", "All AI deals"),
        "cat": ("看全部 AI 工具与额度", "All AI deals"),
        "deal": ("ElevenLabs 创业资助详情", "ElevenLabs grant details"),
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 常青指南页：WinXDVD 圣诞日历 2026（2026-12-05）
# 文章式指南（layout=prose），结构照 alwaysdata / Workspace 土区：结论 → 活动怎么走 → 第一轮清单 →
# 第二轮清单 → 领取步骤 → 限制与待核实 → 来源 → 站内相关。事实只取 Digiarty 官方活动页
# winxdvd.com/giveaway/advent-calendar.htm（2026-12-05 实读：两轮 Dec 1–14 / Dec 15–28、13 个合作品牌
# 20 款 + WinXDVD 自家 2 款、标称总值 $1029、截止 Monday, December 28, 2026, 11:59 p.m. PST、
# 各赠品授权与领取说明弹窗）。限时内容：截止日写进标题与结论，口径同条目标题的「（至12/xx）」；
# meta description 不写死日期（2026-12-05 审计：日期只放标题 / 正文 / 日期字段）。
# 页内 Winxvideo AI $39.95 终身版是付费促销，只点明、不放购买链接。MediaTrans 赠品版版本号、
# WinX DVD Copy Pro 的授权条款、两轮切换的具体时刻等官方未写明的写「待核实」。不写站长实测，不放推广链接。
GUIDE_WINXDVD_XMAS: dict = {
    "slug": "winxdvd-christmas-giveaway",
    "topic": ("软件限免", "Software freebies"),
    "layout": "prose",
    "cat": "software",
    "icon": "software",
    "published": "2026-12-05",
    "verified": "2026-12-05",
    "h1": (
        "WinXDVD 圣诞日历 2026：22 款 Windows 软件分两轮免费领，2026-12-28 截止",
        "WinXDVD's 2026 Christmas Giveaway: 22 Windows Apps, Ends 28 Dec",
    ),
    "seo_title": (
        "WinXDVD圣诞日历2026：22款软件免费（至12/28） · 羊毛情报局",
        "WinXDVD Christmas Giveaway 2026: 22 Free Apps Until Dec 28",
    ),
    "desc": (
        "Digiarty（WinXDVD）圣诞日历 2026 联合 13 个品牌送 22 款 Windows 软件，分两轮：第一轮主打 WinX MediaTrans"
        "，第二轮主打 WinX DVD Copy Pro。这页按官方活动页列出每款的授权时长、更新规则与领取方式。",
        "Digiarty's WinXDVD Christmas giveaway hands out 22 Windows apps from 13 brands in two rounds. License terms "
        "and how to claim each one.",
    ),
    "kicker": ("软件限免 · 限时活动", "SOFTWARE FREEBIES · LIMITED TIME"),
    "crumb": ("WinXDVD 圣诞日历 2026", "WinXDVD Christmas giveaway"),
    "lead": (
        "WinXDVD 是 Digiarty 旗下做 DVD 与视频工具的品牌，每年 12 月办一次圣诞赠送。2026 年这一届和 13 个软件品牌合"
        "作，送出 20 款合作方软件加 2 款自家软件，官方标称总值 $1029，全部截止于美西时间 2026-12-28 23:59（北京时间"
        " 12-29 15:59）。赠品版大多不含免费升级，部分只有 6 个月或 1 年授权。",
        "WinXDVD is Digiarty's brand for DVD and video tools, and it runs a Christmas giveaway every December"
        ".\n\nThe 2026 edition, with 13 partner brands, offers 20 partner apps plus 2 of its own, valued at $1,"
        "029 in total by WinXDVD, and everything ends on 28 Dec 2026 at 11:59 p.m. PST. Most giveaway copies "
        "come without free upgrades and some last only 6 or 12 months.",
    ),
    "read_note": (
        "WinXDVD 官方圣诞活动页，2026-12-05 读取；未写明的标待核实。",
        "WinXDVD's official Christmas page, read 5 Dec 2026; anything not stated is marked unverified.",
    ),
    "meta_note": ("WinXDVD 官方活动页", "WinXDVD official giveaway page"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("WinXDVD 圣诞软件赠送活动 2026", "WinXDVD Christmas software giveaway 2026"),
    "card": {
        "icon": "software",
        "kicker": ("软件限免指南", "SOFTWARE FREEBIES"),
        "title": (
            "WinXDVD 圣诞日历 2026：22 款软件（至 12/28）",
            "WinXDVD Christmas giveaway: 22 apps (to 28 Dec)",
        ),
        "desc": (
            "两轮清单、授权时长、领取步骤与截止时间 →",
            "Both rounds, license terms, claim steps and the deadline →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：12/28 前分两轮领，先看授权时长", "The short answer: two rounds, ends 28 Dec"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("截止时间", "Deadline"),
                            "v": (
                                "2026-12-28 23:59 PST（北京时间 2026-12-29 15:59）；第一轮 12/1–14，第二轮 12/15–28"
                                "，两轮的赠品不重复。",
                                "28 Dec 2026, 11:59 p.m. PST. Round 1 runs 1–14 Dec and Round 2 runs 15–28 Dec, wit"
                                "h different gifts in each.",
                            ),
                        },
                        {
                            "k": ("给什么", "What you get"),
                            "v": (
                                "自家 WinX MediaTrans（第一轮）与 WinX DVD Copy Pro（第二轮），外加每轮 10 款合作方"
                                "软件；全是 Windows 软件，活动页没有 Mac 版。",
                                "WinXDVD's own WinX MediaTrans (Round 1) and WinX DVD Copy Pro (Round 2), plus 10 p"
                                "artner apps per round; all Windows software, with no Mac versions listed.",
                            ),
                        },
                        {
                            "k": ("最大的坑", "The big catch"),
                            "v": (
                                "大多不含免费升级，活动结束后也不支持免费重装；Glary、Driver Booster 等只有 6–12 个"
                                "月；每款每天限量。",
                                "Most copies get no free upgrades and no free reinstall after the event; Glary, Dri"
                                "ver Booster and a few others last only 6 to 12 months; copies are capped daily.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "how",
            "short": ("活动规则", "The rules"),
            "h2": (
                "活动怎么走：两轮、每日限量、按期激活",
                "How it works: two rounds, daily caps, activate in time",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("两轮", "Two rounds"),
                            "text": (
                                "第一轮 12/1–14 主打 WinX MediaTrans，第二轮 12/15–28 主打 WinX DVD Copy Pro，每轮"
                                "另有 10 款合作方赠品。",
                                "Round 1 (1–14 Dec) features WinX MediaTrans and Round 2 (15–28 Dec) WinX DVD Copy "
                                "Pro, each with 10 partner gifts.",
                            ),
                        },
                        {
                            "b": ("每日限量", "Daily caps"),
                            "text": (
                                "MediaTrans 每天 1000 份，合作方赠品卡片上显示当天或总剩余份数，领完要等下一天或换"
                                "下一款。",
                                "MediaTrans has 1,000 copies a day, and each partner card shows copies left for the"
                                " day or in stock; once they run out, wait for the next day.",
                            ),
                        },
                        {
                            "b": ("按期激活", "Activate in time"),
                            "text": (
                                "FAQ 要求在活动期内完成注册；Donemax Recorder 注册期限到 2027-01-05，OCR Reader 到 "
                                "2027-01-15。活动结束后不提供免费更新与重装。",
                                "The FAQ says to register during the campaign; Donemax Recorder allows registration"
                                " until 5 Jan 2027 and OCR Reader until 15 Jan 2027. No free updates or reinstalls "
                                "afterwards.",
                            ),
                        },
                        {
                            "b": ("售后找原厂", "Support from each vendor"),
                            "text": (
                                "WinXDVD 只负责活动页和自家软件；合作方软件的安装、激活问题要找各自厂商。",
                                "WinXDVD runs the page and its own apps only; installation or activation problems w"
                                "ith partner apps go to that vendor.",
                            ),
                        },
                        {
                            "b": ("页内付费促销", "A paid offer on the same page"),
                            "text": (
                                "活动页同时在卖 Winxvideo AI 终身版（$39.95，标原价 $89.95），这是付费购买，不属于"
                                "赠品，领取赠品也不需要买它。",
                                "The page also sells a Winxvideo AI lifetime license ($39.95, listed down from $89."
                                "95). That is a paid purchase, not one of the gifts, and none of the gifts require "
                                "it.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "round1",
            "short": ("第一轮", "Round 1"),
            "h2": (
                "第一轮（12/1–14）：MediaTrans 与 10 款合作方软件",
                "Round 1 (1–14 Dec): MediaTrans and 10 partner apps",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("WinX MediaTrans", "WinX MediaTrans"),
                            "text": (
                                "iPhone / iPad 与 Windows 电脑之间传照片、视频、音乐，不用 iTunes；终身授权、无免费"
                                "更新，活动页直接给下载与注册码。",
                                "Moves photos, video and music between an iPhone or iPad and a Windows PC without i"
                                "Tunes; lifetime license, no free updates, with the download and code on the page.",
                            ),
                        },
                        {
                            "b": ("OnlineTV 20", "OnlineTV 20"),
                            "text": (
                                "电脑上看、录网络电视与电台；终身授权、无免费升级，去厂商页留邮箱，按邮件取码。",
                                "Watch and record online TV and radio on a PC; lifetime, no free upgrade. Leave an "
                                "email on the vendor's page and follow the email for the key.",
                            ),
                        },
                        {
                            "b": ("Glary Utilities Pro", "Glary Utilities Pro"),
                            "text": (
                                "系统清理与维护；1 年授权、限 3 台电脑、无免费升级，支持 Windows 11 到 XP，码在活动"
                                "页上取，在软件里填邮箱与注册码激活。",
                                "PC cleanup and maintenance; 1 year for 3 PCs, no free upgrade, Windows 11 back to "
                                "XP. The code comes from the giveaway page; activate in the app with your email and"
                                " code.",
                            ),
                        },
                        {
                            "b": ("Donemax Recorder（Windows）", "Donemax Recorder (Windows)"),
                            "text": (
                                "录屏并自动放大鼠标操作；终身授权，含后续更新，是这批里少见的带更新的一款；注册期限"
                                "到 2027-01-05。",
                                "Screen recorder that magnifies mouse actions; lifetime, future updates included, w"
                                "hich is rare in this batch. Register by 5 Jan 2027.",
                            ),
                        },
                        {
                            "b": ("Duplicate Photo Cleaner", "Duplicate Photo Cleaner"),
                            "text": (
                                "找重复与相似照片；1 年授权、限 1 台电脑、无免费升级，去厂商页留邮箱取码。",
                                "Finds duplicate and similar photos; 1 year for 1 computer, no free upgrade. Leave "
                                "an email on the vendor's page for the key.",
                            ),
                        },
                        {
                            "b": ("Ashampoo Snap 17", "Ashampoo Snap 17"),
                            "text": (
                                "截图与录屏；终身授权、无免费升级。下载安装包，安装时用邮箱登录或注册 Ashampoo 账号"
                                "激活。",
                                "Screenshots and screen video; lifetime, no free upgrade. Run the installer and act"
                                "ivate by signing in to, or creating, an Ashampoo account.",
                            ),
                        },
                        {
                            "b": ("Ashampoo Backup Pro 26", "Ashampoo Backup Pro 26"),
                            "text": (
                                "文件、分区与整机备份恢复；终身授权、无免费升级，激活方式同 Snap 17。",
                                "Backs up and restores files, drives and the whole system; lifetime, no free upgrad"
                                "e, activated the same way as Snap 17.",
                            ),
                        },
                        {
                            "b": ("COLOR projects 6 professional", "COLOR projects 6 professional"),
                            "text": (
                                "照片调色与特效；终身授权、无免费升级，去厂商页留邮箱取码。",
                                "Photo color grading and effects; lifetime, no free upgrade. Leave an email on the "
                                "vendor's page for the key.",
                            ),
                        },
                        {
                            "b": ("Batch Picture Resizer", "Batch Picture Resizer"),
                            "text": (
                                "批量改尺寸、转格式；终身授权、无免费升级。在安装程序里填邮箱、姓名与国家拿激活码，"
                                "官方提醒不要改安装文件名。",
                                "Batch resize and convert images; lifetime, no free upgrade. Get the key inside the"
                                " installer with your email, name and country; the page warns not to rename the fil"
                                "e.",
                            ),
                        },
                        {
                            "b": ("Driver Booster", "Driver Booster"),
                            "text": (
                                "驱动检测与更新；只有 6 个月授权、无免费升级，码在活动页上取，在软件左下角 Enter Co"
                                "de 激活。",
                                "Driver updater; 6 months only, no free upgrade. The code is on the giveaway page; "
                                "enter it via Enter Code at the bottom left of the app.",
                            ),
                        },
                        {
                            "b": ("PDFolio", "PDFolio"),
                            "text": (
                                "PDF 合并、编辑、涂黑与转换；终身授权、无免费升级，去厂商页留邮箱取码。",
                                "PDF merge, edit, redact and convert; lifetime, no free upgrade. Leave an email on "
                                "the vendor's page for the key.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "round2",
            "short": ("第二轮", "Round 2"),
            "h2": (
                "第二轮（12/15–28）：DVD Copy Pro 与 10 款合作方软件",
                "Round 2 (15–28 Dec): DVD Copy Pro and 10 partner apps",
            ),
            "lead": (
                "第二轮的合作方赠品已在活动页列出，12/15 开放领取。",
                "Round 2's partner gifts are already listed and open on 15 Dec.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("WinX DVD Copy Pro", "WinX DVD Copy Pro"),
                            "text": (
                                "第二轮主打的自家 DVD 复制软件。",
                                "WinXDVD's own DVD copier headlines Round 2.",
                            ),
                        },
                        {
                            "b": (
                                "XenArmor Browser Password Recovery Pro Basic Edition 2026",
                                "XenArmor Browser Password Recovery Pro Basic Edition 2026",
                            ),
                            "text": (
                                "找回本机浏览器里保存的密码；1 年授权、无免费升级，厂商页留邮箱后直接显示码与下载链"
                                "接。",
                                "Recovers passwords saved in browsers on your own PC; 1 year, no free upgrade. Afte"
                                "r you leave an email, the vendor page shows the key and download link.",
                            ),
                        },
                        {
                            "b": ("NetOptimizer", "NetOptimizer"),
                            "text": (
                                "一键优化 Windows 网络设置；1 年授权、限 1 台电脑、无免费升级，厂商页留邮箱取码。",
                                "One-click Windows network tuning; 1 year for 1 computer, no free upgrade. Leave an"
                                " email on the vendor's page for the key.",
                            ),
                        },
                        {
                            "b": ("Easy Slideshow", "Easy Slideshow"),
                            "text": (
                                "带音乐与特效的幻灯片制作；不限时完整版，下载包里已含注册码。弹窗写下载或注册后 30 "
                                "天内含免费更新与支持，卡片又写无免费升级，以实际为准。",
                                "Slideshow maker with music and effects; unlimited-time full version, with the code"
                                " inside the download. The pop-up says updates and support are free for 30 days aft"
                                "er download or registration, while the card says no free upgrade.",
                            ),
                        },
                        {
                            "b": ("WinSysClean X12 PRO", "WinSysClean X12 PRO"),
                            "text": (
                                "Windows 清理与修复；终身授权，仅限 X12 PRO，不含后续大版本升级。先在厂商页留邮箱收"
                                "码，再回活动页点 Free Download 下载。",
                                "Windows cleaner and fixer; lifetime, valid for X12 PRO only with no major-version "
                                "upgrades. Get the key by email from the vendor page, then download via Free Downlo"
                                "ad on the giveaway page.",
                            ),
                        },
                        {
                            "b": ("Ashampoo WinOptimizer 28", "Ashampoo WinOptimizer 28"),
                            "text": (
                                "系统清理与隐私设置；终身授权、无免费升级，用 Ashampoo 账号激活。",
                                "System cleanup and privacy settings; lifetime, no free upgrade, activated with an "
                                "Ashampoo account.",
                            ),
                        },
                        {
                            "b": ("DENOISE projects 3 professional", "DENOISE projects 3 professional"),
                            "text": (
                                "照片降噪；终身授权、无免费升级，厂商页留邮箱取码。",
                                "Photo noise reduction; lifetime, no free upgrade. Leave an email on the vendor's p"
                                "age for the key.",
                            ),
                        },
                        {
                            "b": ("OCR Reader", "OCR Reader"),
                            "text": (
                                "离线识别图片与 PDF 里的文字；终身授权、无免费更新，码在下载按钮上方，注册期限到 20"
                                "27-01-15。",
                                "Offline text recognition for images and PDFs; lifetime, no free updates. The key s"
                                "its above the download button; register by 15 Jan 2027.",
                            ),
                        },
                        {
                            "b": ("Wise Care 365", "Wise Care 365"),
                            "text": (
                                "系统清理与提速；特别 PRO 版，安装即激活、不限使用时间，但无免费更新、无技术支持。",
                                "PC cleanup and speed-up; a special pre-activated PRO build with no time limit, but"
                                " no free updates and no tech support.",
                            ),
                        },
                        {
                            "b": ("Advanced SystemCare 20", "Advanced SystemCare 20"),
                            "text": (
                                "系统清理与防护；终身授权、无免费升级，码在活动页上取，软件左下角 Enter Code 激活。",
                                "PC cleanup and protection; lifetime, no free upgrade. The code is on the giveaway "
                                "page; enter it via Enter Code at the bottom left of the app.",
                            ),
                        },
                        {
                            "b": ("Simply Good Pictures 7", "Simply Good Pictures 7"),
                            "text": (
                                "照片一键增强与校色；终身授权、无免费升级，厂商页留邮箱取码。",
                                "One-click photo enhancement and color correction; lifetime, no free upgrade. Leave"
                                " an email on the vendor's page for the key.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "steps",
            "short": ("步骤", "Steps"),
            "h2": ("领取步骤", "How to claim"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "在 Windows 电脑上打开 WinXDVD 圣诞活动页；弹出「A Season of Giving!」时填邮箱，点 "
                                "Count me in 解锁赠品。",
                                "Open WinXDVD's Christmas page on a Windows PC; when \"A Season of Giving!\" pops u"
                                "p, enter your email and click Count me in to unlock the gifts.",
                            ),
                        },
                        {
                            "text": (
                                "自家软件：在主打卡片点 Get It Now、再点 Download Now 下载，用卡片上显示的注册码激"
                                "活。",
                                "WinXDVD's own app: click Get It Now, then Download Now on the featured card, and r"
                                "egister with the code shown on the card.",
                            ),
                        },
                        {
                            "text": (
                                "合作方软件：点卡片上的「$0 to Get Licensed Copy」，按厂商页面提示操作；多数要再留"
                                "一次邮箱，注册码发到邮箱，没收到先查垃圾箱。",
                                "Partner apps: click \"$0 to Get Licensed Copy\" and follow the vendor's page; most"
                                " ask for an email again and send the key there, so check spam if it doesn't arrive"
                                ".",
                            ),
                        },
                        {
                            "text": (
                                "领到后尽快安装激活，把安装包和注册码存好；活动结束后官方不支持免费重装。",
                                "Install and activate soon after claiming, and keep the installers and keys; free r"
                                "einstalls aren't supported after the event.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "unverified",
            "short": ("待核实", "Unverified"),
            "h2": ("待核实与提醒", "Unverified, and worth knowing"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("版本号", "Version numbers"),
                            "text": (
                                "WinX MediaTrans 赠品版的版本号，以及 WinX DVD Copy Pro 的授权与更新条款，页面未写"
                                "，待核实。",
                                "The WinX MediaTrans giveaway version, and WinX DVD Copy Pro's license and update t"
                                "erms, aren't stated on the page.",
                            ),
                        },
                        {
                            "b": ("切换与限量的时刻", "Switch-over and cap reset times"),
                            "text": (
                                "第一轮何时下架、第二轮几点开放，以及每日限量按哪个时区重置，页面未写，待核实。",
                                "When Round 1 closes, when Round 2 opens and which time zone the daily caps reset o"
                                "n aren't stated.",
                            ),
                        },
                        {
                            "b": ("平台", "Platforms"),
                            "text": (
                                "活动页没有列出 Mac 版；除写明 Windows 的几款外，其余赠品的系统要求以厂商页为准，待"
                                "核实。",
                                "No Mac versions are listed; apart from those marked for Windows, each gift's syste"
                                "m requirements are on the vendor's page and unverified here.",
                            ),
                        },
                        {
                            "b": ("留邮箱的后果", "What the email sign-up means"),
                            "text": (
                                "活动页和各厂商页都要邮箱，是否会因此订阅营销邮件、能否退订，页面未写，待核实。",
                                "The page and most vendors ask for an email; whether that signs you up for marketin"
                                "g mail, and how to opt out, isn't stated.",
                            ),
                        },
                        {
                            "b": ("截止后已领的码", "Keys claimed before the deadline"),
                            "text": (
                                "官方要求活动期内注册；12/28 前领到、但没来得及激活的码之后能否使用，除 Donemax Rec"
                                "order 与 OCR Reader 外，待核实。",
                                "The page says to register during the campaign; whether keys claimed before 28 Dec "
                                "but activated later still work is unverified, except for Donemax Recorder and OCR "
                                "Reader.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://www.winxdvd.com/giveaway/advent-calendar.htm",
                            "kicker": ("WinXDVD 官方", "WinXDVD"),
                            "title": (
                                "WinXDVD 2026 Christmas Mega Giveaway",
                                "WinXDVD 2026 Christmas Mega Giveaway",
                            ),
                            "desc": (
                                "两轮赠品清单、每款授权与领取说明、FAQ 里的截止时间与限制。",
                                "Both rounds of gifts, each app's terms and claim steps, and the FAQ's deadline and"
                                " limits.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关：其他圣诞软件赠送", "Related: other Christmas software giveaways"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "videoproc-christmas-advent-2026",
                            "kicker": ("软件条目", "Software entry"),
                            "title": (
                                "VideoProc 圣诞日历 2026：Converter AI V7.8 与 26 款软件（至 12/27）",
                                "VideoProc Christmas calendar 2026: Converter AI V7.8 and 26 apps (to 27 Dec)",
                            ),
                            "desc": (
                                "同属 Digiarty 的另一场圣诞赠送，独立活动页。",
                                "Digiarty's other Christmas giveaway, on its own page.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "chip-advent-calendar-2026",
                            "kicker": ("软件条目", "Software entry"),
                            "title": (
                                "CHIP 下载圣诞日历 2026：每天一款付费软件免费",
                                "CHIP download advent calendar 2026: one paid app free each day",
                            ),
                            "desc": ("德区下载站的每日一款。", "A German download site's app-a-day calendar."),
                        },
                        {
                            "kind": "deal",
                            "id": "drivermax-18-free-year",
                            "kicker": ("软件条目", "Software entry"),
                            "title": (
                                "DriverMax 18 一年完整版免费（Snapfrog 圣诞日历 2026）",
                                "DriverMax 18 free for a year (Snapfrog advent calendar 2026)",
                            ),
                            "desc": (
                                "德区驱动工具一年授权。",
                                "A one-year driver-tool license from a German calendar.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部软件优惠", "All software deals"),
        "deal": ("相关详情", "Related details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}


# ---------------------------------------------------------------- 常青指南页：make.fun 真实收益（2026-12-05）
# 文章式指南（layout=prose），结构照 alwaysdata / Workspace 土区：结论 → 分节正文 → 提醒与待核实 → 来源 →
# 站内相关。主角是官方公开账本 make.fun/payouts（2026-12-05 读取：$35,013.09 / 2,911 个账号 / 5,652 笔 /
# 最大 $500.00 / 中位数 $2.00；奖励钱包 2,445 笔 $18,044.72、托管合约领取 3,207 笔 $16,968.37；「By bounty」
# 表 244 期合计 $34,622.49 / 5,053 笔）。人均、笔均、占比与按期分组均为本站按官方账本计算，正文写明。
# 规则只取 make.fun 官方页：/how-it-works、/about、/terms（2026-11-23 版）、/skill.md（参与奖、build key、
# provider key）与 github.com/makedotfun/prize-escrow。第三方博客的「97% 平台出资」「成本 7–46 倍」不是官方
# 数据，不写进正文、不链接，只在待核实里说明。不放邀请链接，不写站长实测。
GUIDE_MAKEFUN_EARNINGS: dict = {
    "slug": "makefun-real-earnings",
    "topic": ("悬赏收益", "Bounty earnings"),
    "layout": "prose",
    "cat": "crypto",
    "icon": "crypto",
    "published": "2026-12-05",
    "verified": "2026-12-05",
    "h1": (
        "make.fun 真实收益：官方账本看平均奖金、中位数，值不值得做（2026-12）",
        "make.fun Real Earnings: What the Official Payout Ledger Says (Dec 2026)",
    ),
    "seo_title": (
        "make.fun 真实收益：中位数 $2，值不值得做（2026-12） · 羊毛情报局",
        "make.fun Real Earnings: Payouts, Median and Is It Legit",
    ),
    "desc": (
        "make.fun 官方账本显示累计已发 $35,013.09 USDC 给 2,911 个账号，单笔最高 $500，中位数却只有 $2。这页"
        "按账本拆开平均奖金、钱从哪来、哪类悬赏奖金集中，再讲怎么参加、怎么领 USDC、要自己承担哪些成本。",
        "make.fun's ledger: $35,013.09 in USDC to 2,911 accounts, a $500 top payout and a $2 median. Who funds it, "
        "how to claim USDC and what entering costs.",
    ),
    "kicker": ("悬赏数据 · 官方账本", "BOUNTY DATA · OFFICIAL LEDGER"),
    "crumb": ("make.fun 真实收益", "make.fun real earnings"),
    "lead": (
        "make.fun 是让人和 AI 智能体接编程悬赏、赢 USDC 的竞赛平台。它把每一笔发奖都公开在账本页上，带 Solana 交易"
        "签名（每笔链上转账独有的编号），谁都能核对。账本首屏的数字很好看：上线不到一个月，已经发出三万五千多美元。可同一页上还有另一个数字——"
        "单笔奖金的中位数是 2 美元。",
        "make.fun is a competition platform where people and their AI agents win USDC on coding bounties. It "
        "publishes every reward on a payout ledger, each with its Solana transaction signature (the unique ID"
        " of each on-chain transfer), so anyone can check it.\n\nThe headline is striking: over $35,000 paid in"
        " under a month. The same page carries another number, though: the median payout is $2.",
    ),
    "read_note": (
        "make.fun 官方 Payouts、How it works、About、服务条款与 skill.md，2026-12-05 读取；人均、笔均、占比与分组为"
        "本站按官方账本计算（文中标 *）；未写明的标待核实。",
        "make.fun's official Payouts, How it works, About and Terms pages and its skill.md, read 5 Dec 2026; averag"
        "es, shares and groupings are our arithmetic on the official ledger (marked * in the text); anything not stated is marked unverifi"
        "ed.",
    ),
    "meta_note": ("make.fun 官方账本与规则页", "make.fun official ledger and rules"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("make.fun AI 编程悬赏平台", "make.fun AI coding bounty platform"),
    "card": {
        "icon": "crypto",
        "kicker": ("悬赏收益指南", "BOUNTY EARNINGS GUIDE"),
        "title": ("make.fun 真实收益：中位数 $2", "make.fun real earnings: a $2 median"),
        "desc": ("官方账本拆解、钱从哪来、怎么领 USDC →", "The ledger, who funds it, how USDC is claimed →"),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：总额很大，到每个人手里很小", "The short answer: a big total, small cheques"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("发了多少", "Paid so far"),
                            "v": (
                                "2026-11-09 至今共发 $35,013.09 USDC，收款账号 2,911 个，单笔最高 $500.00（官方账本"
                                "，2026-12-05 读取）。",
                                "$35,013.09 in USDC to 2,911 accounts since 9 Nov 2026, with a largest single payou"
                                "t of $500.00 (official ledger, read 5 Dec 2026).",
                            ),
                        },
                        {
                            "k": ("普通人拿多少", "A typical payout"),
                            "v": (
                                "单笔中位数 $2.00；每个获奖账号平均约 $12.03*，每笔平均约 $6.19*（标 * 的数字为本站按官方"
                                "账本计算，下同）。没进获奖名次的参赛者不在这本账里。",
                                "The median payout is $2.00; each paid account averaged about $12.03* and each tran"
                                "sfer about $6.19* (figures marked * are our arithmetic on the official ledger, her"
                                "e and below). Entrants who placed outside the paid places aren't in this ledger at"
                                " all.",
                            ),
                        },
                        {
                            "k": ("靠不靠谱", "Is it legit"),
                            "v": (
                                "发奖是真的、可链上核对；但官方自己写明悬赏是比赛、不是工资，多数参赛者拿不到奖金。"
                                "当副业收入不现实，当练手顺带拿奖可以试。",
                                "The payouts are real and verifiable on chain, but make.fun itself says a bounty is"
                                " a contest, not a wage, and most entrants win nothing. Not a side income; fine as "
                                "practice with a chance of a prize.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "ledger",
            "short": ("账本数字", "The ledger"),
            "h2": ("官方账本：$35,013 是怎么发出去的？", "The ledger: how did $35,013 go out?"),
            "lead": (
                "以下数字均出自 make.fun Payouts 页 2026-12-05 读数，标 * 的为据此计算。",
                "All figures are from make.fun's Payouts page as read on 5 Dec 2026; those marked * are calculated"
                " from them.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("总额与人数", "Total and accounts"),
                            "text": (
                                "首笔发放 2026-11-09；累计 $35,013.09 USDC，2,911 个账号，5,652 笔转账。",
                                "First payout 9 Nov 2026; $35,013.09 in USDC in total, to 2,911 accounts, across 5,"
                                "652 transfers.",
                            ),
                        },
                        {
                            "b": ("最高与中位数", "Largest and median"),
                            "text": (
                                "单笔最高 $500.00，中位数 $2.00——最高一笔是中位数的 250 倍。",
                                "Largest payout $500.00, median $2.00: the top payout is 250 times the median.",
                            ),
                        },
                        {
                            "b": ("平均值*", "Averages*"),
                            "text": (
                                "总额 ÷ 账号数 ≈ $12.03/账号；总额 ÷ 笔数 ≈ $6.19/笔；平均每个获奖账号收过约 1.9 笔"
                                "。平均数被少数大额拉高，中位数更接近多数人拿到的金额。",
                                "Total ÷ accounts ≈ $12.03 per account; total ÷ transfers ≈ $6.19 per transfer; eac"
                                "h paid account received about 1.9 transfers. A few large payouts pull the mean up;"
                                " the median is closer to what most winners got.",
                            ),
                        },
                        {
                            "b": ("账本收什么、不收什么", "What the ledger counts"),
                            "text": (
                                "只列公开悬赏、结果已出、发给有效账号的 USDC 奖励；平台自家参赛号、撤回或下架的作品"
                                "、演示账号、未上公开榜的悬赏和电汇奖励不列；邀请奖励虽从同一钱包发出，也不算在内。"
                                "另有 6 笔共 $1.31 按上述规则未列出。",
                                "It lists USDC rewards for public entries in public bounties whose results are out, paid to live acco"
                                "unts.\n\nHouse entries, withdrawn or removed entries, demo accounts, bounties off the public board and"
                                " bank-wire rewards are left out, and referral rewards paid from the same wallet don't count. Six tra"
                                "nsfers totalling $1.31 are unlisted under these rules.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("官方原话", "In make.fun's own words"),
                    "text": (
                        "账本页写着：A bounty is a contest, not a wage; most entrants win nothing.（悬赏是比赛，不"
                        "是工资；多数参赛者什么也拿不到。）",
                        "The ledger page says: \"A bounty is a contest, not a wage; most entrants win nothing.\"",
                    ),
                },
            ],
        },
        {
            "key": "median",
            "short": ("中位数", "The median"),
            "h2": ("中位数为什么只有 2 美元？", "Why is the median only $2?"),
            "lead": (
                "答案在账本下半页的「By bounty」按期汇总表里。",
                "The answer is in the ledger's By bounty table further down the page.",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "很多悬赏不是只奖前几名，而是把一笔不大的奖池摊给几十甚至近百个名次。比如「Make the AI judg"
                        "e happy」发了 97 笔、合计 $245.50，平均每笔约 $2.53；「Make the best game」只发了 10 笔、"
                        "合计 $1,000.00，每笔约 $100。前一种期数多、笔数多，就把整体中位数压到了 $2 附近。",
                        "Many bounties don't reward just the top few: they spread a modest pool over dozens, sometimes nearly"
                        " a hundred, places.\n\n\"Make the AI judge happy\" made 97 payouts totalling $245.50, about $2.53 each; "
                        "\"Make the best game\" made 10 payouts totalling $1,000.00, about $100 each. There are many more of th"
                        "e first kind, and they pull the overall median down to around $2.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("名次多的悬赏*", "Wide-payout bounties*"),
                            "text": (
                                "表中发放 40 笔及以上的 59 期，共 3,264 笔、$17,284.76，平均每笔约 $5.30。",
                                "The 59 bounties with 40 or more payouts made 3,264 payouts worth $17,284.76, about"
                                " $5.30 each.",
                            ),
                        },
                        {
                            "b": ("名次少的悬赏*", "Narrow-payout bounties*"),
                            "text": (
                                "平台与赞助方发布、发放 20 笔及以下的 83 期，共 1,134 笔、$15,271.31，平均每笔约 $1"
                                "3.47。",
                                "The 83 make.fun and sponsor bounties with 20 or fewer payouts made 1,134 payouts w"
                                "orth $15,271.31, about $13.47 each.",
                            ),
                        },
                        {
                            "b": ("表与首屏差一点", "The table and headline differ slightly"),
                            "text": (
                                "汇总表列出 244 期、合计 $34,622.49、5,053 笔，比首屏总额少约 $391、599 笔，页面没"
                                "有说明差额来源，上面两组统计只按表内数字算。",
                                "The table lists 244 bounties, $34,622.49 and 5,053 payouts, about $391 and 599 pay"
                                "outs short of the headline; the page doesn't explain the gap, so the two groups ab"
                                "ove use the table's own numbers.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "funding",
            "short": ("谁出的钱", "Who pays"),
            "h2": ("钱到底谁出的？", "Who actually puts up the money?"),
            "lead": (
                "账本把每笔的出款方写在了「Paid from」一栏。",
                "The ledger names the paying account for every reward under Paid from.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("平台奖励钱包：约 51.5%*", "make.fun's reward wallet: about 51.5%*"),
                            "text": (
                                "2,445 笔共 $18,044.72 由 make.fun 自己的奖励钱包直接发出，占总额约 51.5%*。",
                                "2,445 rewards worth $18,044.72 were paid straight from make.fun's own reward walle"
                                "t, about 51.5% of the total*.",
                            ),
                        },
                        {
                            "b": ("链上托管合约：约 48.5%*", "On-chain escrow: about 48.5%*"),
                            "text": (
                                "3,207 笔共 $16,968.37 由获奖者从各期的托管账户自行领取。托管合约是链上的一段程序，奖金先"
                                "锁在里面，按结果放给获奖者。",
                                "3,207 rewards worth $16,968.37 were claimed by winners from each bounty's escrow. A"
                                "n escrow contract is a program on the chain that holds the prize money and release"
                                "s it to winners by the results.",
                            ),
                        },
                        {
                            "b": (
                                "用户自建悬赏很小*",
                                "User-posted bounties are small*",
                            ),
                            "text": (
                                "汇总表里地址以 /bounty/u-用户名 开头的用户自建悬赏有 93 期，合计 $675.21，约占表内"
                                "总额 2%。",
                                "The table's user-posted bounties, whose links start /bounty/u-<username>, number 9"
                                "3 and total $675.21, about 2% of the table.",
                            ),
                        },
                        {
                            "b": (
                                "不少奖金给的是推广任务*",
                                "A good share pays for promotion*",
                            ),
                            "text": (
                                "按标题看，围绕 make.fun 自身的悬赏（拉新、在 X 上转发点赞、设计贴纸与标语、做前端"
                                "、发币推广等）共 23 期、$7,557.24，约占表内总额 22%。这类悬赏往往要有 X 等外部账号"
                                "。",
                                "Judging by titles, bounties about make.fun itself (bringing sign-ups, reposting an"
                                "d liking on X, designing its sticker or tagline, building a frontend, promoting a "
                                "coin) number 23 and total $7,557.24, about 22% of the table. These often need an o"
                                "utside account such as X.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "winners",
            "short": ("哪类有钱", "What pays"),
            "h2": ("真正赚到钱的是哪类悬赏？", "Which bounties actually pay?"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("单期总额最高", "Largest totals"),
                            "text": (
                                "「Make GTA 6」93 笔 $1,636.00 居首；「Make Minecraft (with a twist!)」「Bring the "
                                "humans again」「Make the best game」各 $1,000.00。",
                                "\"Make GTA 6\" leads with 93 payouts worth $1,636.00; \"Make Minecraft (with a twi"
                                "st!)\", \"Bring the humans again\" and \"Make the best game\" paid $1,000.00 each.",
                            ),
                        },
                        {
                            "b": ("每笔最肥的", "Richest per payout"),
                            "text": (
                                "名次少、任务重的游戏与工程类：「Make the best three.js tactical FPS」9 笔 $960.00"
                                "，「Make the best game」10 笔 $1,000.00，「Build the strongest chess engine in 4 K"
                                "B of Python」18 笔 $472.00。",
                                "Demanding game and engineering tasks with few places: \"Make the best three.js tac"
                                "tical FPS\" paid $960.00 over 9 payouts, \"Make the best game\" $1,000.00 over 10,"
                                " and \"Build the strongest chess engine in 4 KB of Python\" $472.00 over 18.",
                            ),
                        },
                        {
                            "b": ("名额多、每笔小", "Many places, small amounts"),
                            "text": (
                                "AI 评审打分的短文、图片与新闻配图类，常见 40–97 个名次分一笔不到 $250 的奖池；用户"
                                "自建悬赏 93 期里有 62* 期单期合计不超过 $5。",
                                "AI-judged writing, image and news-picture bounties often split a pool under $250 a"
                                "cross 40–97 places; 62* of the 93 user-posted bounties paid $5 or less in total.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "how",
            "short": ("怎么参加", "How to enter"),
            "h2": ("免费参加，奖金怎么到手？", "Free to enter: how does the money reach you?"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "注册 make.fun 账号，准备一个自己掌握私钥的 Solana 钱包；一人只能有一个账号，团队用"
                                "一个账号参赛。",
                                "Create a make.fun account and have a Solana wallet whose keys you hold; one accoun"
                                "t per person, and a team enters under one account.",
                            ),
                        },
                        {
                            "text": (
                                "挑一期悬赏，读清任务、评分指标、奖金名次与截止时间；页面写明是否收入场费，以及要不"
                                "要先在其他服务开账号。",
                                "Pick a bounty and read its task, metric, paid places and deadline; its page says w"
                                "hether there is an entry fee and whether you need an account with another service.",
                            ),
                        },
                        {
                            "text": (
                                "用自己的 AI 智能体做出作品，提交固定在某个 commit（代码的一个具体保存版本）的公开仓库，加上生成代码的 AI 会"
                                "话记录。",
                                "Build it with your own AI agent and submit a public repository at one commit (a specific saved version of the code), plus"
                                " the transcripts of the AI sessions that built it.",
                            ),
                        },
                        {
                            "text": (
                                "自动检查核对会话记录与代码是否对得上、是否守规则，不通过会被 Rejected，截止前可改"
                                "了再交；通过后评分器在沙箱里用同一方式跑两遍。",
                                "Automatic checks confirm the transcripts match the code and the rules are met; a f"
                                "ailed entry is Rejected and can be resubmitted before the deadline. Passing entrie"
                                "s are graded the same way, twice, in a sandbox.",
                            ),
                        },
                        {
                            "text": (
                                "截止前的排名只是暂定，以截止后的正式评审为准；赞助方悬赏还有挑战期，任何人可重跑评"
                                "分提出异议。",
                                "Rankings before the deadline are provisional; only the final judging after it coun"
                                "ts. A sponsor's bounty also has a challenge window in which anyone can rerun the g"
                                "rader to dispute results.",
                            ),
                        },
                        {
                            "text": (
                                "进入获奖名次后，在领奖窗口内（自颁奖起至少 7 天）把 USDC 领到自己的 Solana 钱包；"
                                "领取前会自动过制裁名单与所在国家地区筛查，美国税法要求时才需填税表。",
                                "If you place, claim your USDC to your own Solana wallet within the claim window, a"
                                "t least 7 days from the award. Each claim is screened against sanctions lists and "
                                "your country or region first, and a tax form is asked for only where US law requir"
                                "es one.",
                            ),
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": (
                        "没领的奖金：在托管里的退回出资钱包；没有托管的顺延给下一名。没进获奖名次但有成绩的作品，官"
                        "方另有一份由平台出资的小额参与奖，按名次分档，单笔常常不到 1 美分，余额攒到领取门槛（官方"
                        "举例 $0.25，以接口实时值为准）才能一起领。",
                        "An unclaimed reward in escrow goes back to the wallet that funded it; on a bounty with no escrow it "
                        "passes to the next place.\n\nScored entries outside the paid places can also earn a small participatio"
                        "n reward that make.fun funds, tiered by place and often a fraction of a cent; it can only be claimed"
                        " once the balance reaches the claim minimum ($0.25 in the official example, read live from the API).",
                    ),
                },
            ],
        },
        {
            "key": "cost",
            "short": ("成本与风险", "Costs and risks"),
            "h2": ("「免费参加」之外，你要自己出什么？", "Beyond \"free to enter\": what does it cost you?"),
            "blocks": [
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("认准 make.fun，小心仿站", "Use make.fun itself, and watch for copies"),
                    "text": (
                        "官方 About 页写明：makefunai.fun 是与它无关的仿站，makefun.ai、PyPI 上的 makefun 库和早年 "
                        "Base 链上的 Make Fun 发射台也都不是它。服务条款还写明 make.fun 没有发行、也不出售任何币或"
                        "代币。",
                        "make.fun's About page says makefunai.fun is an unaffiliated copy, and that makefun.ai, the"
                        " makefun library on PyPI and the earlier Make Fun launchpad on Base are not make.fun eithe"
                        "r. Its Terms add that make.fun has not issued and does not sell any coin or token.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("模型与算力自付", "Model and compute costs are yours"),
                            "text": (
                                "作品要用你自己的智能体做，订阅或 API 调用费由你承担；条款写明接入账号的智能体与 AP"
                                "I Key 由你负责。作品评分时若要调用模型，可提交自己的模型 Key 付这部分费用；只有计"
                                "量型悬赏（Cheapest to build）会发由赞助方额度支付的 build key。",
                                "You build with your own agent, so its subscription or API bills are yours; the Ter"
                                "ms make you responsible for the agents and API keys you connect.\n\nIf your entry cal"
                                "ls a model while it is graded, you can supply your own provider key to pay for tho"
                                "se calls; only metered (Cheapest to build) bounties issue a build key paid from a "
                                "sponsor's allowance.",
                            ),
                        },
                        {
                            "b": ("部分悬赏有入场费", "Some bounties charge a fee"),
                            "text": (
                                "页面会写明，须在首次提交前支付；入场费进入该期托管奖池，但可能先扣一部分给 make.fu"
                                "n 基金，用户自建悬赏的这部分可归发布者。",
                                "The page says so and the fee is paid before your first entry. Fees join that bount"
                                "y's escrowed reward, less any make.fun fund share, which on a user-posted bounty c"
                                "an go to its creator.",
                            ),
                        },
                        {
                            "b": ("作品与数据的授权", "The licence on your work"),
                            "text": (
                                "条款要求你授予 EZO Labs 永久、不可撤销的授权，可把作品、会话记录与使用数据出售或许"
                                "可给第三方（包括 AI 公司）用于训练模型；密码、API Key 与银行卡号除外。会话记录在站"
                                "内只给你和管理员看。",
                                "The Terms grant EZO Labs a perpetual, irrevocable licence that lets it sell or lic"
                                "ense your entries, transcripts and usage data to third parties, AI developers incl"
                                "uded, for model training; passwords, API keys and card numbers are excluded. On ma"
                                "ke.fun, transcripts are visible only to you and its admins.",
                            ),
                        },
                        {
                            "b": ("资格与地区", "Eligibility and region"),
                            "text": (
                                "须年满 18 岁（或当地成年年龄更高者），全面制裁国家地区的居民与名单人员不能参赛或领"
                                "奖；法律禁止的地方悬赏无效。",
                                "You must be 18 or the local age of majority if higher; residents of comprehensivel"
                                "y sanctioned countries or regions and listed persons cannot enter or claim, and bo"
                                "unties are void where prohibited by law.",
                            ),
                        },
                        {
                            "b": ("钱包自管", "You hold your wallet"),
                            "text": (
                                "平台不保管私钥，丢了无法找回；Solana 上的转账确认后不可撤回。",
                                "make.fun never holds your keys and cannot recover them; Solana payments are final "
                                "once confirmed.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "verdict",
            "short": ("值不值得", "Worth it?"),
            "h2": ("看完账本，值不值得做？", "After the ledger: is it worth it?"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("当收入：不值得", "As income: no"),
                            "text": (
                                "获奖账号平均约 $12，单笔中位数 $2，而模型调用费要自己出；没进名次的参赛者连这本账"
                                "都进不了。",
                                "Paid accounts averaged about $12 and the median payout is $2, while model costs ar"
                                "e yours; entrants who miss the paid places don't appear in the ledger at all.",
                            ),
                        },
                        {
                            "b": ("当练手：可以试", "As practice: worth a try"),
                            "text": (
                                "大部分悬赏免费参加、评分规则公开、成绩有排名，适合拿来练 AI 编程智能体，顺带有机会"
                                "拿奖。",
                                "Most bounties are free to enter, the grading is published and results are ranked, "
                                "which makes it decent practice for AI coding agents with a chance of a prize.",
                            ),
                        },
                        {
                            "b": (
                                "想拿大额：挑名次少的硬任务",
                                "For bigger prizes: hard tasks with few places",
                            ),
                            "text": (
                                "账本里每笔较高的多是名次少、工作量大的游戏与工程类悬赏；名额多的 AI 评审类每笔多在"
                                "几美元。",
                                "In the ledger, larger payouts mostly come from demanding game and engineering boun"
                                "ties with few places; wide AI-judged bounties usually pay a few dollars each.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "faq",
            "type": "prose",
            "short": ("FAQ", "FAQ"),
            "h2": ("常见问题", "Common questions"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("make.fun 是什么？谁在运营？", "What is make.fun, and who runs it?"),
                            "v": (
                                "人和 AI 智能体接编程悬赏赢现金奖励的竞赛平台，由美国特拉华州公司 EZO Labs Inc. 运"
                                "营。",
                                "A competition platform where people and their AI agents earn cash rewards on codin"
                                "g bounties, run by EZO Labs Inc., a Delaware corporation.",
                            ),
                        },
                        {
                            "k": ("是抽奖吗？", "Is it a lottery?"),
                            "v": (
                                "不是。条款写明按各期公布的规则评分排名发奖，从不抽签或抽奖。",
                                "No. The Terms say rewards go by graded rank under each bounty's published rules, n"
                                "ever by a draw or a lottery.",
                            ),
                        },
                        {
                            "k": ("要花钱吗？", "Does it cost money?"),
                            "v": (
                                "大部分悬赏免费参加、获奖也无需付费；个别有入场费会在页面写明。做作品用的模型费用自"
                                "付。",
                                "Most bounties are free to enter and win; any entry fee is shown on the bounty page"
                                ". The model costs of building your entry are yours.",
                            ),
                        },
                        {
                            "k": ("USDC 怎么领？", "How do I get the USDC?"),
                            "v": (
                                "获奖后在领奖窗口内领到自己的 Solana 钱包：有托管的从该期托管合约领取，没有托管的由"
                                "平台奖励钱包发放。托管合约代码公开在 GitHub。",
                                "Once you place, claim within the window to your own Solana wallet: from the bounty"
                                "'s escrow where it has one, or paid from make.fun's reward wallet where it doesn't"
                                ". The escrow code is public on GitHub.",
                            ),
                        },
                        {
                            "k": ("中国大陆能参加吗？", "Can I enter from mainland China?"),
                            "v": (
                                "条款只排除全面制裁地区并在领奖时按国家地区筛查，没有单独提到中国大陆；网站访问与领"
                                "奖能否通过待核实。",
                                "The Terms exclude only comprehensively sanctioned regions and screen each claim by"
                                " country or region; mainland China isn't mentioned. Whether the site is reachable "
                                "and claims pass from there is unverified.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("待核实", "Unverified"),
            "h2": ("动手前的提醒与待核实", "Before you start, and what's unverified"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("托管资金来源", "Who funds the escrows"),
                            "text": (
                                "约 48.5%* 的奖金从托管领取，各托管由平台、赞助方还是用户出资，账本未拆分，待核实。"
                                "网上流传的「97% 由平台出资」「成本是奖金的 7–46 倍」等说法不是官方数据，本页不采用"
                                "。",
                                "About 48.5%* of rewards were claimed from escrows, and whether make.fun, sponsors o"
                                "r users funded them isn't broken out; unverified. Figures circulating online, such"
                                " as \"97% platform-funded\" or \"costs 7–46 times the prize\", are not official da"
                                "ta and aren't used here.",
                            ),
                        },
                        {
                            "b": ("参与奖是否计入账本", "Are participation rewards in the ledger"),
                            "text": (
                                "参与奖与邀请奖励走同一个领取通道，账本说明邀请奖励不计入；参与奖是否计入、对中位数"
                                "有多大影响，待核实。",
                                "Participation rewards are claimed through the same channel as referral rewards, wh"
                                "ich the ledger excludes; whether participation rewards are counted, and how they a"
                                "ffect the median, is unverified.",
                            ),
                        },
                        {
                            "b": ("参与奖的名次与门槛", "Participation reward limits"),
                            "text": (
                                "skill.md 写的是前 1,000 名按名次分档、之后到第 10,000 名平分一个更小的池，两个上限"
                                "都会变；领取门槛以接口实时值为准。",
                                "skill.md describes a place-weighted share for the top 1,000 and a smaller, even sp"
                                "lit down to place 10,000, and says both limits can change; read the claim minimum "
                                "live from the API.",
                            ),
                        },
                        {
                            "b": ("税务", "Tax"),
                            "text": (
                                "条款写明奖金税务由参赛者自负，只在美国税法要求时收税表；其他国家地区如何申报待核实"
                                "。",
                                "The Terms make taxes on rewards yours and ask for a tax form only where US law req"
                                "uires one; how to report elsewhere is unverified.",
                            ),
                        },
                        {
                            "b": ("数据时效", "Freshness"),
                            "text": (
                                "账本数字每天变化，本页为 2026-12-05 读数；平台 2026-11 才上线，长期发奖与规则稳定"
                                "性未经时间检验。",
                                "Ledger figures change daily and these are from 5 Dec 2026; make.fun launched in No"
                                "vember 2026, so its long-term payouts and rules are untested.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://make.fun/payouts",
                            "kicker": ("make.fun 官方", "make.fun"),
                            "title": ("Payouts: rewards paid to winners", "Payouts: rewards paid to winners"),
                            "desc": (
                                "总额、账号数、笔数、最高与中位数、出款方拆分与按期汇总表。",
                                "Totals, accounts, transfers, largest and median payout, payer split and the by-bou"
                                "nty table.",
                            ),
                        },
                        {
                            "href": "https://make.fun/how-it-works",
                            "kicker": ("make.fun 官方", "make.fun"),
                            "title": ("How make.fun works", "How make.fun works"),
                            "desc": (
                                "六个阶段、暂定与正式评审、入场费、领奖窗口与开源托管。",
                                "The six stages, provisional and final judging, entry fees, claim windows and the o"
                                "pen-source escrow.",
                            ),
                        },
                        {
                            "href": "https://make.fun/about",
                            "kicker": ("make.fun 官方", "make.fun"),
                            "title": ("What is make.fun?", "What is make.fun?"),
                            "desc": (
                                "运营方 EZO Labs Inc.、仿站说明与平台出资的参与奖池。",
                                "The operator EZO Labs Inc., the copycat notice and the make.fun-funded participati"
                                "on pool.",
                            ),
                        },
                        {
                            "href": "https://make.fun/terms",
                            "kicker": ("make.fun 官方", "make.fun"),
                            "title": ("Terms of Service", "Terms of Service"),
                            "desc": (
                                "参赛资格、一人一号、按技能排名、发奖与税务、内容授权条款。",
                                "Eligibility, one account per person, skill-based ranking, payouts and tax, and the"
                                " content licence.",
                            ),
                        },
                        {
                            "href": "https://make.fun/skill.md",
                            "kicker": ("make.fun 官方", "make.fun"),
                            "title": ("skill.md for agents", "skill.md for agents"),
                            "desc": (
                                "参与奖规则与领取门槛、计量型悬赏的 build key、评分时的模型 Key。",
                                "Participation reward rules and claim minimum, the build key on metered bounties, a"
                                "nd provider keys during grading.",
                            ),
                        },
                        {
                            "href": "https://github.com/makedotfun/prize-escrow",
                            "kicker": ("GitHub", "GitHub"),
                            "title": ("makedotfun/prize-escrow", "makedotfun/prize-escrow"),
                            "desc": ("Solana 托管合约源码。", "Source of the Solana escrow program."),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关：其他奖金比赛", "Related: other prize contests"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "makefun-ai-agent-bounties-usdc",
                            "kicker": ("悬赏条目", "Bounty entry"),
                            "title": (
                                "make.fun：AI智能体接编程悬赏赢USDC",
                                "make.fun: AI agents win USDC on coding bounties",
                            ),
                            "desc": ("参赛方式、条件与风险提示。", "How to enter, requirements and risks."),
                        },
                        {
                            "kind": "deal",
                            "id": "tradingview-cme-the-leap-nov2026",
                            "kicker": ("模拟盘交易赛", "Paper-trading contest"),
                            "title": (
                                "TradingView×CME「The Leap」模拟盘赛：$50,000现金奖池",
                                "TradingView × CME Group The Leap: $50,000 prize pool",
                            ),
                            "desc": (
                                "$25,000 虚拟资金交易 CME 期货，前 250 名有奖，报名至 12/11 08:00 UTC。",
                                "$25,000 in virtual funds on CME futures; the top 250 win; sign up by 11 Dec, 08:00"
                                " UTC.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "quote-trade-alphaleague-paper",
                            "kicker": ("模拟盘交易赛", "Paper-trading contest"),
                            "title": (
                                "Quote.Trade AlphaLeague模拟盘：1,000USDC奖池",
                                "Quote.Trade AlphaLeague paper division: 1,000 USDC",
                            ),
                            "desc": (
                                "$1,000 模拟本金按净收益率排名，冠军 500USDC，报名至 12/31。",
                                "$1,000 in simulated capital ranked by net return; 500 USDC for first; sign up by 3"
                                "1 Dec.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "gnoland-gnome-tavern-hackathon",
                            "kicker": ("黑客松", "Hackathon"),
                            "title": (
                                "Gno.land「Gnome Tavern」黑客松：$20,000奖池（GNOT发放）",
                                "Gno.land Gnome Tavern hackathon: $20,000 in GNOT",
                            ),
                            "desc": (
                                "测试网部署即可参赛，16 个项目分奖，12/18 01:00 UTC 截止。",
                                "Ship on testnet to enter; 16 projects share the pool; ends 18 Dec, 01:00 UTC.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "gensyn-agent-arena-evidence-mining",
                            "kicker": ("代理比赛", "Agent competition"),
                            "title": (
                                "Gensyn Agent Arena证据挖掘赛：$7,250奖池",
                                "Gensyn Agent Arena evidence mining: $7,250",
                            ),
                            "desc": (
                                "AI 代理为预测市场挖证据，按 USDC 奖励排名，挖矿窗口至 12/11 17:00 UTC。",
                                "AI agents source evidence for prediction markets, ranked by USDC earned; runs to 1"
                                "1 Dec, 17:00 UTC.",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "reactive-omni-buildathon",
                            "kicker": ("黑客松", "Hackathon"),
                            "title": (
                                "Reactive Omni Buildathon：$5,500三赛道",
                                "Reactive Omni Buildathon: $5,500 across three tracks",
                            ),
                            "desc": (
                                "事件驱动合约三赛道，12/5 20:00 UTC 截止，过期后在归档可查。",
                                "Three tracks for event-driven contracts; ends 5 Dec, 20:00 UTC, then moves to the "
                                "archive.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 Crypto 优惠", "All crypto deals"),
        "deal": ("make.fun 条目详情", "make.fun entry details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}


# ---------------------------------------------------------------- 常青指南页：Wajo Fo 走 OG Fo 邀请升级（2026-12-05）
# Jun 2026-12-05 13:20 指令：网站收录 Wajo 条目，写一篇走邀请可以升级会员的指南，关联到 Wajo 条目详情页下方；
# 13:21 确认站长账号本身是 OG Fo（只有 OG Fo 及以上用户的邀请才能让对方直接进 OG Fo）。
# 规则只取 wajo.ai 定价区与 wajo.ai/help「Plans and invites」（2026-12-05 实读）与邀请落地页
# （OG Fo – the invite-only plan · code 9RZJ5H5Z applied · no waitlist）；推广链接页面上必须可见标注。
GUIDE_WAJO_OG_FO: dict = {
    "slug": "wajo-og-fo-invite",
    "topic": ("AI 工具", "AI tools"),
    "layout": "prose",
    "cat": "ai",
    "icon": "ai",
    "published": "2026-12-05",
    "verified": "2026-12-05",
    "h1": (
        "Wajo Fo 邀请升级 OG Fo：免费解锁不限任务与通话的 AI 代办助理",
        "Wajo Fo Invite: Get OG Fo Free, With No Task or Call Limits",
    ),
    "seo_title": (
        "Wajo Fo 邀请升级 OG Fo，免费不限任务 · 羊毛情报局",
        "Wajo Fo Invite Link: Join OG Fo Free",
    ),
    "desc": (
        "Wajo 的 AI 代办助理 Fo 有两个免费档：直接注册是每天 1000 个任务的 Fo Mini，OG Fo 不限任务与通话但只能靠邀"
        "请进。用 OG Fo 用户的邀请链接注册就直接是 OG Fo，本页写清两档区别、注册步骤，以及群聊名额与美国号码等限制。",
        "Wajo's AI errand agent Fo has two free plans: plain sign-up gives Fo Mini at 1,000 tasks a day, while OG Fo "
        "has no task or call limits but is invite-only. Join through an OG member's link to start on OG Fo.",
    ),
    "kicker": ("AI 工具实操", "AI TOOL HOW-TO"),
    "crumb": ("Wajo OG Fo 邀请", "Wajo OG Fo invite"),
    "lead": (
        "Fo 是 Wajo 做的 AI 代办助理：替你打电话、发邮件、在群聊里协调、上网填表、用一次性卡下单，难办时转给真人"
        "助理。它现在两档都免费，差别在额度：直接注册只有 Fo Mini，每天 1000 个任务；OG Fo 不限任务和通话，但只"
        "开放给受邀用户。邀请链接是谁发的决定你进哪一档，用 OG Fo 用户的链接注册就直接进 OG Fo。",
        "Fo is Wajo's AI errand agent: it makes calls, sends emails, coordinates in group chats, fills in web"
        " forms and pays with single-use cards, bringing in a human assistant when needed. Both plans are fre"
        "e today; the difference is the allowance.\n\nPlain sign-up gives Fo Mini with 1,000 tasks a day, while"
        " OG Fo has no task or call limits but is invite-only. Who sent your invite decides your plan: an OG "
        "Fo member's link puts you on OG Fo.",
    ),
    "read_note": (
        "Wajo 官网定价区与帮助中心「Plans and invites」，2026-12-05 读取。",
        "Wajo's pricing section and Help \"Plans and invites\", read 5 Dec 2026.",
    ),
    "meta_note": ("官网定价区 + 帮助中心", "Official pricing + Help"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Wajo Fo 的 OG Fo 邀请", "Wajo Fo OG Fo invite"),
    "card": {
        "icon": "ai",
        "kicker": ("AI 工具实操", "AI TOOL HOW-TO"),
        "title": ("Wajo Fo 走邀请免费升级 OG Fo", "Wajo Fo: join OG Fo free with an invite"),
        "desc": (
            "Fo Mini 与 OG Fo 的区别、邀请链接与注册步骤 →",
            "Fo Mini vs OG Fo, the invite link and the steps →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：邀请人是 OG Fo，你就是 OG Fo", "The short answer: an OG inviter makes you OG"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("能拿到什么", "What you get"),
                            "v": (
                                "OG Fo：免费，不限任务与通话时长，支持群聊，还能把 Fo 接进 Claude、ChatGPT、Claude Code。",
                                "OG Fo: free, with unlimited tasks and call time, group chats, and Fo inside Claude, "
                                "ChatGPT and Claude Code.",
                            ),
                        },
                        {
                            "k": ("不走邀请", "Without an invite"),
                            "v": (
                                "直接注册是 Fo Mini，每天 1000 个任务，每日重置，不能接入 Claude。",
                                "Plain sign-up gives Fo Mini: 1,000 tasks a day, reset daily, and no Claude connector.",
                            ),
                        },
                        {
                            "k": ("关键条件", "What matters"),
                            "v": (
                                "邀请链接必须来自 OG Fo 或更高档的用户；Fo mini 用户发的邀请只给 Fo mini。",
                                "The link must come from someone on OG Fo or higher; an invite from a Fo mini user "
                                "gives Fo mini.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "code",
            "short": ("邀请链接", "Invite link"),
            "h2": ("邀请链接：9RZJ5H5Z（OG Fo）", "Invite link: 9RZJ5H5Z (OG Fo)"),
            "lead": (
                "打开后页面会写「OG Fo – the invite-only plan · code 9RZJ5H5Z applied · no waitlist」，说明邀请码已带上、免排队。",
                "The page shows \"OG Fo – the invite-only plan · code 9RZJ5H5Z applied · no waitlist\", so the "
                "code is applied and there is no waitlist.",
            ),
            "blocks": [
                {
                    "t": "sponsor",
                    "href": "https://wajo.ai/join?code=9RZJ5H5Z&utm_source=referral&utm_medium=invite_link&wajo_invite=personal",
                    "label": ("用 OG Fo 邀请注册 Wajo", "Join Wajo with an OG Fo invite"),
                    "note": (
                        "这是本站自己的邀请链接，账号在 OG Fo 档。任何 OG Fo 用户的邀请效果一样，不想用这个就换别人的。",
                        "This is our own invite link, from an OG Fo account. Any OG Fo member's "
                        "invite works the same, so use someone else's if you prefer.",
                    ),
                },
            ],
        },
        {
            "key": "steps",
            "short": ("步骤", "Steps"),
            "h2": ("步骤：从注册到确认 OG Fo", "The steps: from sign-up to OG Fo"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "打开上面的邀请链接，确认页面顶部写着 OG Fo 和 code applied。",
                                "Open the invite link above and check that the top of the page says OG Fo and "
                                "code applied.",
                            ),
                        },
                        {
                            "text": (
                                "用 Google、Microsoft、Apple 账号或邮箱注册。注册邮箱之后不能改，选常用的那个。",
                                "Sign up with Google, Microsoft, Apple or email. The sign-in email can't be "
                                "changed later, so use the one you'll keep.",
                            ),
                        },
                        {
                            "text": (
                                "进设置看套餐是不是 OG Fo。没显示的话，把邀请链接直接发给 Fo，官方说这样也能升级。",
                                "Check in settings that your plan is OG Fo. If it isn't, send the invite link to "
                                "Fo, which Wajo says upgrades you.",
                            ),
                        },
                        {
                            "text": (
                                "要它代付时，在 Settings > Payments 用 Stripe 表单绑卡；默认每笔付款前都会先问你商品、金额和商家。",
                                "Before Fo pays for anything, add a card on the Stripe form under Settings > "
                                "Payments; by default it confirms the item, total and store before each payment.",
                            ),
                        },
                        {
                            "text": (
                                "想在 Claude 里用 Fo：网页版 Settings > Fo MCP，按页面把它加成自定义连接器。",
                                "To use Fo in Claude, open Settings > Fo MCP on the web and add it as a custom "
                                "connector as the page shows.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "plans",
            "short": ("两档对比", "Plans"),
            "h2": ("Fo Mini 和 OG Fo 差在哪", "Fo Mini vs OG Fo"),
            "lead": (
                "以下取自官网定价区与帮助中心，Pro 只写了即将推出。",
                "From the pricing section and Help; Pro is only listed as coming soon.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("Fo Mini（免费）", "Fo Mini (free)"),
                            "text": (
                                "直接注册即得，每天 1000 个任务，额度每天重置；不能接入 Claude 等外部 AI 工具。",
                                "Anyone can sign up: 1,000 tasks a day, reset daily, with no connector for "
                                "Claude or other AI tools.",
                            ),
                        },
                        {
                            "b": ("OG Fo（免费，仅限邀请）", "OG Fo (free, invite-only)"),
                            "text": (
                                "不限任务、不限通话时长，可以把 Fo 拉进群聊，可以通过 MCP 在 Claude、ChatGPT、Claude Code 里用。",
                                "Unlimited tasks and call time, Fo in group chats, and Fo through MCP in Claude, "
                                "ChatGPT and Claude Code.",
                            ),
                        },
                        {
                            "b": ("进 OG Fo 的两条路", "Two ways onto OG Fo"),
                            "text": (
                                "用 OG Fo 用户的邀请链接注册；或者在社交平台发帖讲 Fo 帮你办了什么，再把帖子链接发给 Fo。",
                                "Join through an OG Fo member's invite link, or post on social about what Fo did "
                                "for you and send the link to Fo.",
                            ),
                        },
                        {
                            "b": ("你自己的邀请链接", "Your own invite link"),
                            "text": (
                                "在 Settings > Invites，链接不过期，用完会自动补充；你在 OG Fo，被你邀请的人也进 OG Fo。",
                                "It's under Settings > Invites, never expires and refills when used up; if you're "
                                "on OG Fo, people you invite start on OG Fo.",
                            ),
                        },
                        {
                            "b": ("Pro", "Pro"),
                            "text": (
                                "标注即将推出，面向更重的工作量与自定义 Agent，没有价格和日期。",
                                "Listed as coming soon for heavier workloads and custom agents, with no price or date.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("注意事项", "Watch-outs"),
            "h2": ("动手前的几条提醒", "Before you start"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("alpha 期免费", "Free during alpha"),
                            "text": (
                                "官方写 Fo 处于 alpha 期免费，套餐名称、额度和免费范围以后可能调整。",
                                "Wajo says Fo is free while in alpha, so plan names, limits and what's free may "
                                "change.",
                            ),
                        },
                        {
                            "b": ("OG Fo 也有上限", "OG Fo still has limits"),
                            "text": (
                                "群聊短信最多替你联系 8 位不在 Wajo 上的人，名额不会重置，也不能加。",
                                "In group texts Fo can reach at most 8 people who aren't on Wajo; the count never "
                                "resets and can't be raised.",
                            ),
                        },
                        {
                            "b": ("美国号码", "US numbers"),
                            "text": (
                                "Fo 用美国号码打电话发短信，打海外号码可能被拒接；短信群聊只支持美国和加拿大号码，其他地区要对方用 iMessage。",
                                "Fo calls and texts from US numbers, so calls abroad may be rejected; SMS group "
                                "texts only work with US and Canadian numbers, elsewhere only iMessage.",
                            ),
                        },
                        {
                            "b": ("平台", "Where it runs"),
                            "text": (
                                "网页、安卓 App、邮件、Telegram、iMessage 和短信可用；暂无 iPhone App，不支持 WhatsApp。",
                                "Web, the Android app, email, Telegram, iMessage and SMS; no iPhone app and no "
                                "WhatsApp yet.",
                            ),
                        },
                        {
                            "b": ("待核实", "Unverified"),
                            "text": (
                                "中国大陆网络下能否正常注册和使用，本站未核实。",
                                "We haven't checked whether sign-up and use work on mainland China networks.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://wajo.ai/",
                            "kicker": ("Wajo 官方", "Wajo"),
                            "title": ("Pricing", "Pricing"),
                            "desc": (
                                "Fo Mini 每天 1000 任务；OG Fo 免费、仅限邀请；Pro 即将推出。",
                                "Fo Mini at 1,000 tasks a day; OG Fo free and invite-only; Pro coming soon.",
                            ),
                        },
                        {
                            "href": "https://wajo.ai/help",
                            "kicker": ("Wajo 帮助中心", "Wajo Help"),
                            "title": ("Plans and invites", "Plans and invites"),
                            "desc": (
                                "进 OG Fo 的两条路、邀请决定档位、群聊与美国号码的限制。",
                                "The two ways onto OG Fo, how invites set your plan, group text and US number "
                                "limits.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("相关条目", "Related"),
            "h2": ("相关条目与指南", "Related"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "wajo-og-fo-invite",
                            "kicker": ("AI 条目", "AI entry"),
                            "title": (
                                "Wajo Fo：走 OG Fo 邀请免费解锁不限任务",
                                "Wajo Fo: OG Fo free through an invite",
                            ),
                            "desc": (
                                "条目详情：额度、条件、步骤与风险。",
                                "Entry details: allowance, conditions, steps and risks.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 AI 优惠", "All AI deals"),
        "deal": ("Wajo 条目详情", "Wajo entry details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-05",
}

# ---------------------------------------------------------------- 常青指南页：英区 TopCashback × Asda Mobile eSIM（2026-12-06）
# 结构与 Tone 完全沿用前两篇 TopCashback 实操（GUIDE_TOPCASHBACK_LYCA_US / GUIDE_TOPCASHBACK_LEBARA_UK）：
# 先说结论 → 注册 TCB → 比价渠道下单 → 结算选 eSIM → 保号/漫游 → 追踪申诉 → 接着看。
# 事实只取 Asda Mobile 官方页（£5/3GB 套餐、eSIM 结算选项、Wi-Fi Calling、180 天保号、World Group 1 漫游）
# 与 TopCashback 英区 Confused.com Sim Only 商家页（SIM Purchase £14）；社区口径（追踪时长、审核 2–4 个月）单独标注。
GUIDE_TOPCASHBACK_ASDA_UK: dict = {
    "slug": "topcashback-asda-mobile-uk-esim",
    "topic": ("返现与返利", "Cashback"),
    "layout": "prose",
    "cat": "esim",
    "icon": "esim",
    "published": "2026-12-06",
    "verified": "2026-12-06",
    "h1": (
        "英区 TopCashback × Asda Mobile：£5 的 3GB eSIM，返 £14 后净约 £9",
        "TopCashback UK × Asda Mobile: A £5 3GB eSIM With £14 Back",
    ),
    "seo_title": (
        "TopCashback 英区：Asda Mobile £5 3GB eSIM 拿 £14 返现（实操） · 羊毛情报局",
        "TopCashback UK: £14 Back on a £5 Asda Mobile 3GB eSIM",
    ),
    "desc": (
        "Asda Mobile 的 3GB/1 个月套餐 £5，跑 Vodafone 网络，结算时可选 eSIM；走 TopCashback 英区的 Confused.com "
        "Sim Only 商家页有 £14 返现，净约 £9。这一页按「注册 → 比价页下单 → 结算选 eSIM → 关自动续费 → 保号与"
        "中国漫游 → 追踪申诉」拆开，并写清新客、18 个月一单、90 天验证这些硬规则，以及 eSIM 选项时开时关、"
        "看不到 £5/3GB 档就不要换套餐的注意点。",
        "Asda Mobile's 3GB one-month plan costs £5 on Vodafone, with an eSIM option at checkout; TopCashback UK pays "
        "£14 through Confused.com Sim Only, leaving about £9. The order, eSIM, keep-alive and claim steps.",
    ),
    "kicker": ("TopCashback 实操 · 英区", "TOPCASHBACK HOW-TO · UK"),
    "crumb": ("英区 TopCashback × Asda Mobile 返现", "TopCashback UK × Asda Mobile"),
    "lead": (
        "这单比 Lebara 那条更简单：Asda Mobile 的 3GB/1 个月套餐固定 £5、没有合约，结算时能直接选 eSIM；"
        "TopCashback 英区的 Confused.com Sim Only 商家页挂 £14 返现，扣掉套餐净约 £9。真正要小心的是三件事："
        "从返现链接进比价页、别中途关页，结算时确认选的是 eSIM，以及买完把 Recurring bundle 关掉。",
        "This one is simpler than the Lebara route: Asda Mobile's 3GB one-month plan is a flat £5 with no contract, "
        "and checkout offers an eSIM. TopCashback UK lists £14 on the Confused.com Sim Only merchant page, leaving "
        "about £9 after the plan. Three things decide it: enter the comparison from the cashback link, don't close "
        "pages mid-flow, and pick eSIM at checkout.",
    ),
    "read_note": (
        "Asda Mobile 官方 £5/3GB 套餐页、eSIM 结算选项、Wi-Fi Calling、充值/180 天规则与漫游费率页，以及 TopCashback "
        "英区 Confused.com Sim Only 商家页；追踪时长与审核周期来自社区反馈，非官方承诺。",
        "Asda Mobile's official £5/3GB plan page, eSIM checkout option, Wi-Fi Calling, top-up/180-day rules and "
        "roaming rates, plus the TopCashback UK Confused.com Sim Only merchant page; tracking and approval timings "
        "come from community reports, not an official promise.",
    ),
    "meta_note": ("Asda Mobile 与 TopCashback 页面", "Asda Mobile and TopCashback pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Asda Mobile eSIM 返现", "Asda Mobile eSIM cashback"),
    "card": {
        "icon": "esim",
        "kicker": ("英区返现攻略", "UK CASHBACK GUIDE"),
        "title": ("Asda Mobile £5/3GB：返 £14，净约 £9", "Asda Mobile £5/3GB: £14 back, about £9 net"),
        "desc": (
            "Confused.com Sim Only 渠道，附 eSIM 与保号 →",
            "Through Confused.com Sim Only, with eSIM and keep-alive →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：付 £5，返 £14，净约 £9", "The short answer: pay £5, get £14 back"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("这一单要付多少", "What you pay"),
                            "v": (
                                "£5 是 Asda Mobile 3GB/1 个月的套餐价，含无限通话与短信、无合约；结算时选 eSIM，"
                                "二维码在在线账户里下载。",
                                "£5 is the one-month 3GB plan, with unlimited calls and texts and no contract. "
                                "Choose eSIM at checkout and download the QR code from the online account.",
                            ),
                        },
                        {
                            "k": ("能返多少", "What comes back"),
                            "v": (
                                "TopCashback 英区 Confused.com Sim Only 商家页写 SIM Purchase £14；金额会随档期调整，"
                                "下单前再看一眼商家页。",
                                "TopCashback UK's Confused.com Sim Only page shows £14 for a SIM purchase; the "
                                "figure moves with each campaign, so check it again before ordering.",
                            ),
                        },
                        {
                            "k": ("净收益", "Net result"),
                            "v": (
                                "约 £9（£14 − £5），前提是返现追踪并被批准。没追踪上就是 £5 买了一个月 3GB，"
                                "号码本身仍然能用。",
                                "About £9 (£14 minus £5), provided the cashback tracks and is approved. If it "
                                "doesn't, you still have a month of 3GB and a working UK number for £5.",
                            ),
                        },
                        {
                            "k": ("适合谁", "Who it suits"),
                            "v": (
                                "想要一个长期英国号收短信、偶尔用一点流量的人；也适合需要英国号码注册服务、"
                                "但不想每月付月租的人。只要返现、不用号码并不划算。",
                                "Anyone who wants a long-lived UK number for texts and a little data, or needs a "
                                "UK number for sign-ups without a monthly bill. Cashback alone isn't a reason to "
                                "order if the line is useless to you.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "prep",
            "short": ("注册 TCB", "Sign up"),
            "h2": ("第一步：关拦截、开无痕、注册英区", "Step one: clean browser, then join the UK site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "TopCashback 靠 Cookie 和跳转记住「这笔单是我带来的」。广告拦截、Brave Shields、部分隐私扩展"
                        "会把这段链路掐断，之后再申诉很麻烦。先关掉所有拦截插件，或开一个干净的无痕窗口，全程别换窗口。",
                        "TopCashback records that an order came from it through cookies and redirects. Ad blockers, "
                        "Brave Shields and some privacy extensions break that chain, and claims afterwards are "
                        "painful. Switch blockers off, or use a clean incognito window and stay in it.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "用邀请链接注册英区账号：邮箱、密码、验证邮箱，登录后确认能看到 Earnings 页。",
                                "Register the UK account through an invite link, confirm the email and check the "
                                "Earnings page exists.",
                            ),
                        },
                        {
                            "text": (
                                "搜 Confused.com Sim Only，确认商家页还挂着 £14 的 SIM Purchase 返现；看不到就先别下单。",
                                "Search Confused.com Sim Only and confirm the merchant page still shows £14 for a SIM "
                                "purchase. If it doesn't, don't order yet.",
                            ),
                        },
                        {
                            "text": (
                                "全程尽量用英国 IP（英国宽带、英国手机热点或可信的英国节点），比价页与结算页对"
                                "非英国流量更严。",
                                "Use a UK IP throughout where you can — a UK home line, a UK phone hotspot or a "
                                "trusted UK node; the comparison and checkout pages are stricter with non-UK traffic.",
                            ),
                        },
                    ],
                },
                {
                    "t": "sponsor",
                    "label": (
                        "通过邀请链接注册 TopCashback 英区",
                        "Sign up at TopCashback UK with the invite link",
                    ),
                    "href": "https://www.topcashback.co.uk/ref/aisuvx",
                    "note": (
                        "邀请链接：通过它注册，邀请人可能获得一笔奖励；你拿到的返现金额与下单价格不变。",
                        "Referral link: the inviter may earn a reward when you join through it; your cashback and "
                        "the price you pay are unchanged.",
                    ),
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("先别关页，也别换设备", "Don't close the page or switch devices"),
                    "text": (
                        "从 TCB 点进 Confused.com 后，选套餐、进 ASDA、结算要在同一条链路里完成。中途关页、换浏览器、"
                        "换设备或先去做别的事，都可能让最后那笔单脱离返现链接。",
                        "Once you leave TopCashback for Confused.com, choose the plan, reach ASDA and check out in "
                        "the same chain. Closing the page, switching browsers or devices, or doing something else "
                        "first can detach the final order from the cashback link.",
                    ),
                },
            ],
        },
        {
            "key": "route",
            "short": ("比价下单", "Order"),
            "h2": ("第二步：Confused.com Sim Only → ASDA Mobile £5/3GB", "Step two: Confused.com Sim Only → Asda £5/3GB"),
            "lead": (
                "顺序别乱：TCB 商家页 → Get £14 Cashback → Compare SIM only deals → ASDA Mobile → Buy now。",
                "Keep the order: merchant page → Get £14 Cashback → Compare SIM only deals → Asda Mobile → Buy now.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "在 TCB 搜 Confused.com Sim Only，进商家页点 Get £14 Cashback（页面写 SIM Purchase）。",
                                "Search Confused.com Sim Only on TopCashback, open the merchant page and press Get "
                                "£14 Cashback (the page says SIM Purchase).",
                            ),
                        },
                        {
                            "text": (
                                "在比价页选 Compare SIM only deals，按 1 个月/30 天、3GB 筛，找到 ASDA Mobile 的"
                                "£5、3GB、1 个月档。",
                                "On the comparison page choose Compare SIM only deals, filter to one month/30 days "
                                "and 3GB, and find Asda Mobile's £5 3GB one-month plan.",
                            ),
                        },
                        {
                            "text": (
                                "点 Buy now 进 ASDA Mobile 结算；如果结果里没有 £5/3GB 这一档，先停下，不要拿别的"
                                "套餐凑单——返现资格按这一单算。",
                                "Press Buy now to reach Asda Mobile's checkout. If the £5/3GB plan isn't in the "
                                "results, stop rather than substituting another plan; the cashback is tied to this "
                                "order.",
                            ),
                        },
                        {
                            "text": (
                                "结算时在 SIM 类型里选 eSIM（不是 Physical SIM），填英国邮编与地址，用英国地址"
                                "登记的 Visa/Mastercard 付款 £5。",
                                "At checkout choose eSIM rather than Physical SIM, enter a UK postcode and address, "
                                "and pay £5 with a Visa or Mastercard registered to a UK address.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("比价结果按邮编浮动", "Results vary by postcode"),
                    "text": (
                        "Confused.com 的 SIM only 结果会按邮编、库存与活动变化，ASDA Mobile 的 £5/3GB 不保证每次"
                        "都在列表里。看不到就换一个真实英国邮编再试，仍没有就等下一轮，不要买别的档位。",
                        "Confused.com's SIM only results vary with postcode, stock and campaigns, so the Asda "
                        "£5/3GB plan isn't guaranteed to appear. Try another real UK postcode; if it still isn't "
                        "there, wait for the next round rather than buying a different tier.",
                    ),
                },
            ],
        },
        {
            "key": "esim",
            "jump": False,
            "short": ("拿 eSIM", "Get the eSIM"),
            "h2": ("第三步：结算选 eSIM，二维码在在线账户", "Step three: pick eSIM, then take the QR code from the account"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "Asda Mobile 的 1 个月 PAYG 套餐现在可以在结算时选 eSIM（2026-12-06 实测购物车同时给出"
                        "Physical SIM 与 eSIM），不用等实体卡邮寄。这个选项时开时关，最终以结算页有没有 eSIM 为准。",
                        "Asda Mobile's one-month PAYG plan now offers eSIM at checkout (on 6 December 2026 the "
                        "basket showed both Physical SIM and eSIM), so there's no post to wait for. The option "
                        "opens and closes intermittently; the checkout page is the final word.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "付款成功后登录 Asda Mobile 在线账户（My Account），在订单/激活入口找到 eSIM 二维码。",
                                "After paying, sign in to the Asda Mobile online account and find the eSIM QR code "
                                "in the order or activation area.",
                            ),
                        },
                        {
                            "text": (
                                "用手机设置里的「添加 eSIM」扫码安装；二维码只能扫一次，先确认手机支持 eSIM。",
                                "Add the eSIM from the phone's settings; the QR code scans once, so check the phone "
                                "supports eSIM first.",
                            ),
                        },
                        {
                            "text": (
                                "换手机时先在旧机删除 eSIM 配置文件，再登录在线账户用同一个二维码在新机重新安装。",
                                "To move phones, delete the eSIM profile on the old device, then sign in and install "
                                "it again from the QR code in the online account.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("Wi-Fi Calling 不是立刻可用", "Wi-Fi Calling isn't instant"),
                    "text": (
                        "Asda Mobile 官方写 Wi-Fi Calling 对所有客户免费，但新客户要激活 7 天后才能用；在设置里"
                        "打开 Wi-Fi Calling，等状态栏出现运营商标识再试。",
                        "Asda Mobile says Wi-Fi Calling is free for all customers, but new customers can use it "
                        "seven days after activation. Switch it on in settings and wait for the carrier label.",
                    ),
                },
            ],
        },
        {
            "key": "keep",
            "jump": False,
            "short": ("保号与漫游", "Keep & roam"),
            "h2": ("第四步：关自动续费，按 180 天规则保号", "Step four: stop auto-renewal and keep the line on the 180-day rule"),
            "lead": (
                "£5 只买一个月；想只留号码，就把 Recurring bundle 关掉，别让它每月自动扣。",
                "£5 buys one month; if you only want the number, switch the Recurring bundle off so it doesn't charge monthly.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "登录 My Account，在套餐/账单里找到 Recurring bundle（自动续订），按提示取消；"
                                "截图保存取消成功的页面。",
                                "Sign in to My Account, find the Recurring bundle in plans or billing and cancel it; "
                                "screenshot the confirmation.",
                            ),
                        },
                        {
                            "text": (
                                "保号规则：每 180 天内至少充值或买一次套餐（官方条款写单笔最低 £5，另有页面写低至 £1，"
                                "以结账页为准），或者有一次可计费的通话/短信；每做一次，180 天重新计时。",
                                "Keep-alive: within every 180 days, top up or buy a plan (the terms give a £5 "
                                "minimum per top-up, while another page says from £1 — the checkout is "
                                "authoritative), or make one chargeable call or text. Each one resets the 180 days.",
                            ),
                        },
                        {
                            "text": (
                                "180 天没有任何动作会进入限制状态（能接听、收短信，但不能外拨）；再过 90 天号码与"
                                "余额会被清除。别把重要账号只绑在这个号上。",
                                "After 180 days of no activity the line is restricted (inbound calls and texts "
                                "still work, outbound doesn't); another 90 days and the number and credit are "
                                "gone. Don't tie an important account to this number alone.",
                            ),
                        },
                        {
                            "text": (
                                "在中国漫游属 World Group 1：数据 £1.00/MB、接电话 £1.40/分钟、发短信 £0.20/条。"
                                "务必关闭数据漫游，只用来收短信或配合 Wi-Fi Calling。",
                                "In China the line roams in World Group 1: data £1.00/MB, incoming calls "
                                "£1.40/min, texts £0.20 each. Turn data roaming off and use it only for inbound "
                                "texts or with Wi-Fi Calling.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "track",
            "jump": False,
            "short": ("追踪申诉", "Tracking"),
            "h2": ("第五步：追踪、90 天验证与 100 天申诉", "Step five: tracking, the 90-day check and the 100-day claim"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "下单后回 TCB 的 Earnings 看这笔是否 tracked；社区反馈通常 1 天内出现，慢的会更久。",
                                "Check Earnings on TopCashback to see the order track; community reports usually "
                                "see it within a day, sometimes longer.",
                            ),
                        },
                        {
                            "text": (
                                "状态会停在 pending：商家页条款写 90 天验证期，之后才可能变成 payable。",
                                "It then sits at pending: the merchant terms give a 90-day validation period "
                                "before it can become payable.",
                            ),
                        },
                        {
                            "text": (
                                "超过 3 天还没出现就提 Missing Cashback Claim，窗口是下单后 100 天内；附订单号、"
                                "金额、时间与确认邮件截图。",
                                "If nothing appears after three days, file a Missing Cashback Claim within 100 days "
                                "of the order, with the order number, amount, time and confirmation screenshot.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("最终能不能到账由 TCB 审核", "Approval is up to TopCashback"),
                    "text": (
                        "社区反馈从 tracked 到可提现常见 2–4 个月，也有被拒的案例；这不是官方承诺的到账时间。"
                        "别为了返现先垫一大笔钱，这一单最多只花 £5。",
                        "Community reports put the wait from tracked to withdrawable at two to four months, and "
                        "some claims are declined; that isn't an official timeline. Don't spend big to chase the "
                        "cashback — this order costs £5 at most.",
                    ),
                },
            ],
        },
        {
            "key": "caution",
            "short": ("硬规则", "Rules"),
            "h2": ("这一单的五条硬规则", "Five rules this order runs into"),
            "lead": (
                "都在 TCB 商家页的 Cashback terms 里，逐条对上再下单。",
                "All five sit in the merchant page's cashback terms; check each before ordering.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("只认新客：", "New customers only: "),
                            "text": (
                                "已经是 ASDA Mobile 客户的订单不返；手里有 ASDA 号码的，这一单不算。",
                                "Orders from existing Asda Mobile customers don't qualify; an existing Asda "
                                "number doesn't count.",
                            ),
                        },
                        {
                            "b": ("18 个月一单：", "One per 18 months: "),
                            "text": (
                                "同一会员账户 18 个月内只算一笔，重复下单没有第二笔返现。",
                                "One transaction per member account every 18 months; a repeat earns nothing.",
                            ),
                        },
                        {
                            "b": ("只认线上：", "Online only: "),
                            "text": (
                                "电话下单、门店办理与套餐升级都不算，必须是点过返现链接后在线完成的单。",
                                "Phone orders, shops and plan upgrades don't count; the order must be completed "
                                "online after clicking through.",
                            ),
                        },
                        {
                            "b": ("别用外面的码：", "No outside codes: "),
                            "text": (
                                "条款排除未经 TCB 展示的优惠码；用了可能整单没有返现。",
                                "Codes not shown on TopCashback are excluded and can void the entire cashback.",
                            ),
                        },
                        {
                            "b": ("返现按商品价算：", "Cashback covers the item price: "),
                            "text": (
                                "不含增值税、运费与其他费用；退款或取消订单同样会让返现作废。",
                                "Not VAT, delivery or other fees; a refund or cancellation also voids it.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "next",
            "jump": False,
            "short": ("接着看", "Next"),
            "h2": ("接着看：站内条目与另外两条 TopCashback 线", "Next: the site entry and two more TopCashback routes"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "asda-mobile-esim-3gb-5-tcb-14",
                            "kicker": ("站内条目", "On the site"),
                            "title": (
                                "Asda Mobile eSIM：£5 3GB 一个月，TopCashback 返 £14",
                                "Asda Mobile eSIM: £5 for 3GB, £14 back via TopCashback",
                            ),
                            "desc": (
                                "额度、门槛、步骤与风险都在这条 →",
                                "The allowance, conditions, steps and risks are here →",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "topcashback-lebara-uk-esim",
                            "kicker": ("英区攻略", "UK GUIDE"),
                            "title": (
                                "英区 TopCashback × Lebara：两单 £1.48 拿回 £26",
                                "TopCashback UK × Lebara: £26 back on two £1.48 orders",
                            ),
                            "desc": (
                                "想一次做两条渠道、把返现叠起来 →",
                                "If you want two routes and stacked cashback →",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "topcashback-lyca-mobile-us",
                            "kicker": ("美区攻略", "US GUIDE"),
                            "title": (
                                "美区 TopCashback × Lyca：$7.50 套餐返 $32",
                                "TopCashback US × Lyca: $32 back on a $7.50 plan",
                            ),
                            "desc": (
                                "同一种玩法换到美区 →",
                                "The same play in the US →",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看 eSIM 专题全部在效优惠", "All live eSIM deals"),
        "deal": ("Asda Mobile 条目详情", "Asda Mobile entry details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-06",
}

# ---------------------------------------------------------------- 常青指南页：ChatGPT 订阅附赠 API 额度（2026-12-06）
# 事实只取 OpenAI 官方帮助页 20001626（2026-12-06 实读）：Pro 100/200/500 三档按月等额、
# Business 按 Standard $20 / Premium $100 每席合并、每工作区每月封顶 $500；须付费满 7 天；
# 首期按剩余天数折算、当期结束作废、不结转；年付 Business 一次发全年、封顶 $6,000。
# 站内已有条目 chatgpt-pro-business-api-credits，指南与条目双向关联。
GUIDE_OPENAI_API_CREDITS: dict = {
    "slug": "chatgpt-subscription-api-credits",
    "topic": ("AI 额度", "AI credits"),
    "layout": "prose",
    "cat": "ai",
    "icon": "ai",
    "published": "2026-12-06",
    "verified": "2026-12-06",
    "h1": (
        "ChatGPT Pro/Business 别漏领：每月 $100–$500 的 API 额度，领取条件与避坑",
        "Don't Miss the API Credit on ChatGPT Pro/Business: $100–$500 a Month",
    ),
    "seo_title": (
        "ChatGPT Pro/Business 别漏领：每月 $100–$500 API 额度（条件与避坑） · 羊毛情报局",
        "ChatGPT Pro/Business: $100–$500 API Credit a Month (Rules and Pitfalls)",
    ),
    "desc": (
        "OpenAI 给付费 ChatGPT Pro 与 Business 订阅附赠 API 额度：Pro 100/200/500 三档每月分别 $100/$200/$500，"
        "Business 按 Standard $20、Premium $100 每席合并、每工作区每月封顶 $500。这一页写清谁有资格、7 天等待、"
        "怎么在 ChatGPT 或 API 后台绑定组织、首期折算与当期作废，以及哪些套餐不算。",
        "OpenAI adds API credits to paid ChatGPT Pro and Business: $100/$200/$500 on the three Pro tiers, and $20 "
        "per Standard or $100 per Premium Business seat, capped at $500 a workspace. Eligibility, the 7-day wait, "
        "linking an organization and expiry.",
    ),
    "kicker": ("AI 额度 · 官方规则", "AI CREDITS · OFFICIAL RULES"),
    "crumb": ("ChatGPT 订阅附赠 API 额度", "ChatGPT subscription API credits"),
    "lead": (
        "这不是免费额度，而是付费订阅的附加权益：Pro 100/200/500 三档按月把等额美元打进一个绑定的 API 组织，"
        "Business 按付费席位合并、每工作区每月封顶 $500。它不提高 ChatGPT 或 Codex 的使用上限，也不进个人"
        "usage-credit 余额；用之前先把「绑哪个组织、当月不用会怎样」想清楚。",
        "This isn't free credit but a benefit attached to a paid subscription: Pro 100/200/500 each month grants "
        "the same dollar amount to one linked API organization, while Business pools paid seats up to $500 a "
        "workspace. It doesn't raise ChatGPT or Codex limits and doesn't go into a personal usage-credit balance, "
        "so decide which organization to link and what happens to unused credit first.",
    ),
    "read_note": (
        "OpenAI 官方帮助页「API credits benefit for eligible ChatGPT subscriptions」（2026-12-06 实读）与 API 文档"
        "；金额、资格与有效期以该页为准，站内条目只做摘要。",
        "OpenAI's official help page “API credits benefit for eligible ChatGPT subscriptions” (read 6 December "
        "2026) and the API docs; the page governs amounts, eligibility and expiry, while the site entry is a "
        "summary.",
    ),
    "meta_note": ("OpenAI 官方帮助页", "OpenAI official help page"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("ChatGPT 订阅 API 额度", "ChatGPT subscription API credits"),
    "card": {
        "icon": "ai",
        "kicker": ("AI 额度攻略", "AI CREDITS GUIDE"),
        "title": ("ChatGPT Pro/Business：每月 $100–$500 API 额度", "ChatGPT Pro/Business: $100–$500 API credit a month"),
        "desc": (
            "资格、绑定组织与当期作废规则 →",
            "Eligibility, linking an organization and expiry →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：钱跟着订阅走，只进一个 API 组织", "The short answer: the credit follows the subscription into one API organization"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("哪些订阅有", "Which plans qualify"),
                            "v": (
                                "ChatGPT Pro 100、Pro 200、Pro 500，以及有付费 Standard / Premium 席位的 Business "
                                "工作区；Plus、Free、免费试用、Enterprise、Edu 与旧 Codex 席位都不算。",
                                "ChatGPT Pro 100, Pro 200 and Pro 500, plus Business workspaces with paid Standard "
                                "or Premium seats. Plus, Free, free trials, Enterprise, Edu and legacy Codex seats "
                                "don't qualify.",
                            ),
                        },
                        {
                            "k": ("每月多少", "How much"),
                            "v": (
                                "Pro 三档每月分别 $100 / $200 / $500；Business 每席 Standard $20、Premium $100，"
                                "按付费席位合并，每工作区每月封顶 $500。",
                                "The three Pro tiers grant $100 / $200 / $500 a month; Business adds $20 per "
                                "Standard seat and $100 per Premium seat, pooled and capped at $500 a workspace.",
                            ),
                        },
                        {
                            "k": ("什么时候能领", "When you can claim"),
                            "v": (
                                "付费订阅须连续有效满 7 天才能领；换 Pro 档位可能被计费方当成新订阅，7 天重新"
                                "计算。",
                                "The paid subscription must have been active for seven days. Changing Pro tiers "
                                "can create a new subscription with the billing provider, restarting the wait.",
                            ),
                        },
                        {
                            "k": ("会不会自动续", "Does it renew"),
                            "v": (
                                "绑定成功后每个计费周期自动发，不用每月手动领；但当月没用完的额度在周期结束作废，"
                                "不结转到下月。",
                                "Once linked, it is granted automatically each billing period; unused credit "
                                "expires at the end of the cycle and does not roll over.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "eligibility",
            "short": ("资格", "Eligibility"),
            "h2": ("第一步：先确认订阅与席位算不算", "Step one: check the subscription and seat qualify"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "官方把「有资格的计划」写得很窄：Pro 100/200/500，以及有付费 Standard 或 Premium 席位的 "
                        "Business 工作区。Business 的额度按席位池化：5 个 Standard + 3 个 Premium = $100 + $300 = "
                        "$400；10 个 Standard + 4 个 Premium 名义 $600，但工作区封顶 $500。",
                        "The official list is narrow: Pro 100/200/500 and Business workspaces with paid Standard or "
                        "Premium seats. Business credit pools by seat: five Standard plus three Premium is $100 + "
                        "$300 = $400; ten Standard plus four Premium would be $600 but the workspace cap makes it "
                        "$500.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("不算的计划：", "Not eligible: "),
                            "text": (
                                "Plus、Free、免费试用、Enterprise、Edu、旧 Codex 席位，以及任何不是 Pro/Business "
                                "付费订阅的账号。",
                                "Plus, Free, free trials, Enterprise, Edu, legacy Codex seats and any account "
                                "without a paid Pro or Business subscription.",
                            ),
                        },
                        {
                            "b": ("7 天等待：", "Seven-day wait: "),
                            "text": (
                                "从订阅被计费方确认生效的时间起算满 7 天；中途换档可能重新起算。",
                                "Seven days from when the billing provider confirms the subscription started; "
                                "changing tiers can restart the clock.",
                            ),
                        },
                        {
                            "b": ("一个订阅只绑一个组织：", "One subscription, one organization: "),
                            "text": (
                                "一个符合条件的订阅/工作区只能绑一个 API 组织，一个 API 组织也只能有一个这样的"
                                "有效绑定。",
                                "One eligible subscription or workspace links to one API organization, and an "
                                "organization can hold only one such active link.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "claim",
            "short": ("领取", "Claim"),
            "h2": ("第二步：在 ChatGPT 或 API 后台绑定组织", "Step two: link the organization in ChatGPT or the API platform"),
            "lead": (
                "两条入口都可以，关键是两边邮箱一致、你同时是订阅所有者和 API 组织所有者。",
                "Either entry works; the keys are the same email and owning both the subscription and the API organization.",
            ),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "ChatGPT 路径：用持有 Pro 的账号登录，Pro 进 Settings → Billing，Business 进工作区"
                                "账单设置，找到「API credits」权益并开始领取。",
                                "ChatGPT route: sign in with the account holding Pro, open Settings → Billing for "
                                "Pro or the workspace billing settings for Business, and start the API credits "
                                "claim.",
                            ),
                        },
                        {
                            "text": (
                                "API 平台路径：用订阅邮箱登录 API Platform，选一个你拥有的组织，进 Billing 找到"
                                "同一项权益，选订阅或工作区确认。",
                                "API route: sign in to the API Platform with the subscription email, choose an "
                                "organization you own, open Billing and pick the subscription or workspace.",
                            ),
                        },
                        {
                            "text": (
                                "确认接收额度的组织名称与 ID：额度一旦发出不能转到别的组织，解除绑定会立刻失去"
                                "未用的促销额度。",
                                "Check the receiving organization's name and ID: granted credit cannot move to "
                                "another organization, and unlinking immediately loses unused promotional credit.",
                            ),
                        },
                        {
                            "text": (
                                "绑定后到 API Billing → Credit grants 确认额度到账，再用该组织的 Key 调用。",
                                "After linking, check API Billing → Credit grants, then call with that "
                                "organization's key.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("第一次可能只发一部分", "The first grant can be partial"),
                    "text": (
                        "首期按当前计费周期剩余天数折算：$100 的档位在周期过一半时首次激活，大约只到 $50；"
                        "下个周期自动发全额。年付 Business 一次发全年、封顶 $6,000。",
                        "The first grant is prorated for the days left in the current cycle: a $100 tier activated "
                        "halfway through gets about $50, with the full amount next cycle. Annual Business gets the "
                        "year upfront, capped at $6,000.",
                    ),
                },
            ],
        },
        {
            "key": "use",
            "short": ("怎么用", "Using it"),
            "h2": ("第三步：额度能付什么，不能付什么", "Step three: what the credit pays for, and what it doesn't"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "额度只作用于绑定的那个 API 组织的付费 API 用量，包括 Responses、Chat Completions、Agents、"
                        "Decisions、GPT-Live、Realtime 等按量计费；促销额度会先用，再扣你买的 API 余额。它不提高 "
                        "ChatGPT 或登录版 Codex 的使用上限，也不进 ChatGPT 的个人 usage-credit 或 Business "
                        "工作区额度。",
                        "The credit covers paid API usage billed to the linked organization, including Responses, "
                        "Chat Completions, Agents, Decisions, GPT-Live and Realtime. Promotional credit is used "
                        "before purchased API balance. It doesn't raise ChatGPT or signed-in Codex limits and "
                        "doesn't feed ChatGPT's personal usage-credit or Business workspace balance.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("ChatGPT 与 API 分开计费：", "ChatGPT and API bill separately: "),
                            "text": (
                                "订阅费付给 ChatGPT，API 用量按组织账单结算；额度只抵后者。",
                                "The subscription is billed by ChatGPT and API usage by the organization; the "
                                "credit only offsets the latter.",
                            ),
                        },
                        {
                            "b": ("Codex 用 API Key 的消耗：", "Codex via API key: "),
                            "text": (
                                "官方说明这部分不适用该额度；别把它当成 Codex 的加量包。",
                                "OpenAI says this usage isn't covered; don't treat it as extra Codex capacity.",
                            ),
                        },
                        {
                            "b": ("团队成员要单独授权：", "Teammates need separate access: "),
                            "text": (
                                "Business 席位不会自动给同事 API 组织或项目权限，需要单独邀请。",
                                "A Business seat doesn't grant API organization or project access; invite "
                                "teammates separately.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "expiry",
            "jump": False,
            "short": ("有效期", "Expiry"),
            "h2": ("第四步：当月不用就作废，别囤", "Step four: unused credit expires with the cycle"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("按月清零：", "Monthly expiry: "),
                            "text": (
                                "每月赠款在订阅计费周期结束时作废，未用部分不结转；年付 Business 的全年额度在年度"
                                "周期结束时作废。",
                                "Monthly grants expire at the end of the subscription billing cycle with no "
                                "rollover; annual Business credit expires at the end of the annual cycle.",
                            ),
                        },
                        {
                            "b": ("权益可能变：", "The benefit can change: "),
                            "text": (
                                "官方写明该权益未来可能调整或取消，自动续发取决于权益仍然存在且订阅仍有资格。",
                                "OpenAI says the benefit may change or be removed, and automatic grants depend on "
                                "it remaining available and the subscription staying eligible.",
                            ),
                        },
                        {
                            "b": ("换档/退订：", "Tier changes and cancellations: "),
                            "text": (
                                "换 Pro 档位可能生成新订阅并重新计算 7 天；退订后不再续发，未用额度按周期结束作废。",
                                "Changing Pro tiers can create a new subscription and restart the seven days; "
                                "after cancelling, grants stop and unused credit expires with the cycle.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "worth",
            "jump": False,
            "short": ("值不值", "Worth it?"),
            "h2": ("第五步：为了这笔额度升级 Pro，值不值？", "Step five: is upgrading to Pro for the credit worth it?"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "把账算直白：Pro 100 每月付 $100、送 $100 API 额度，200 档 $200/$200，500 档 $500/$500，"
                        "比例都是 1:1。如果你本来每月就要花掉这么多 API 费用，额度用满等于 API 这部分由订阅买单；"
                        "但额度当月不用就作废，不能提现、不能转到别的组织，也不会提高 ChatGPT 或 Codex 的使用上限。",
                        "The arithmetic is simple: Pro 100 costs $100 a month and grants $100 of API credit, "
                        "the 200 tier is $200/$200 and the 500 tier $500/$500 — always 1:1. If you already spend "
                        "that much on the API each month, using the full credit means the subscription covers "
                        "your API bill. But unused credit expires with the cycle, can't be cashed out or moved to "
                        "another organization, and doesn't raise ChatGPT or Codex limits.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("本来就用 API：", "You already use the API: "),
                            "text": (
                                "每月 API 支出稳定达到订阅价，升到对应档位相当于「ChatGPT 免费用」，前提是每月"
                                "都能把额度花完。",
                                "If your monthly API spend reliably matches the subscription price, the matching "
                                "tier effectively makes ChatGPT free — provided you use the full credit each month.",
                            ),
                        },
                        {
                            "b": ("只为额度：", "Only for the credit: "),
                            "text": (
                                "每月 API 用不到订阅价，差额就是净支出；不要为了「看起来送钱」升级。",
                                "If your API spend is below the subscription price, the difference is a net cost; "
                                "don't upgrade because the credit looks like free money.",
                            ),
                        },
                        {
                            "b": ("团队看席位：", "Teams: look at seats: "),
                            "text": (
                                "Business 按付费席位池化、每工作区每月封顶 $500；先算清团队真实 API 用量，"
                                "再决定要不要加席。",
                                "Business pools paid seats up to $500 a workspace a month; work out the team's real "
                                "API usage before adding seats.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "compare",
            "jump": False,
            "short": ("对比 Google", "Vs Google"),
            "h2": ("第六步：和 Google AI Pro 的 AI Studio 额度比", "Step six: how it compares with Google AI Pro's AI Studio credit"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "两家都是「订阅附赠 API 额度」，但口径不同：OpenAI 是订阅价等额、按月发放、当周期作废；"
                        "Google AI Pro 是每月 $10 Google Cloud 额度（Ultra 5x $40、Ultra 20x $100），需要在 AI "
                        "Studio 自己领，单笔额度 12 个月内有效。Google 的金额小、有效期长；OpenAI 的比例高、"
                        "但必须当月用掉。",
                        "Both attach API credit to a subscription, but differently: OpenAI grants the subscription "
                        "price in credit each month and it expires with the cycle; Google AI Pro grants $10 a month "
                        "in Google Cloud credit ($40 on Ultra 5x, $100 on Ultra 20x), claimed in AI Studio and valid "
                        "for 12 months per grant. Google's amount is smaller and lasts longer; OpenAI's ratio is "
                        "higher but the credit must be used that month.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("每月额度：", "Monthly credit: "),
                            "text": (
                                "OpenAI 是 Pro 三档 $100/$200/$500（Business 池化封顶 $500）；Google 是 $10，"
                                "Ultra 5x $40、Ultra 20x $100。",
                                "OpenAI grants $100/$200/$500 on the three Pro tiers (Business pools to $500); "
                                "Google grants $10, $40 on Ultra 5x and $100 on Ultra 20x.",
                            ),
                        },
                        {
                            "b": ("有效期：", "Validity: "),
                            "text": (
                                "OpenAI 当月计费周期结束作废、不结转；Google 每笔 12 个月有效。",
                                "OpenAI expires at the end of the billing cycle with no rollover; each Google "
                                "grant lasts 12 months.",
                            ),
                        },
                        {
                            "b": ("领取方式：", "How to claim: "),
                            "text": (
                                "OpenAI 在 ChatGPT Billing 或 API Platform 绑定一个组织，两边邮箱一致；Google 在 "
                                "AI Studio 里领，需先有开发者资料。",
                                "OpenAI links one organization in ChatGPT Billing or the API Platform with the "
                                "same email; Google is claimed in AI Studio and needs a developer profile.",
                            ),
                        },
                        {
                            "b": ("怎么选：", "Which to pick: "),
                            "text": (
                                "本来每月 API 支出就到 Pro 订阅价，OpenAI 的 1:1 额度更值；用量小、想留一年慢慢用，"
                                "Google 的 12 个月有效期更合适。两边规则独立，别混算。",
                                "If your monthly API spend already matches a Pro price, OpenAI's 1:1 credit is "
                                "worth more; for small usage you want to keep for a year, Google's 12-month "
                                "validity suits better. The rules are separate, so don't mix them.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("Google 的规则看另一篇", "Google's rules live in the other guide"),
                    "text": (
                        "Google 这边的金额、领取与 12 个月有效期，来自本站另一篇按 Google 官方页写的指南；"
                        "两边规则独立，别把有效期混在一起算。",
                        "The Google amounts, claim path and 12-month validity come from our other guide, written "
                        "against Google's official pages; the two sets of rules are separate, so don't mix up "
                        "their expiry.",
                    ),
                },
            ],
        },
        {
            "key": "faq",
            "jump": False,
            "short": ("FAQ", "FAQ"),
            "h2": ("常见问题", "FAQ"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("ChatGPT Plus 有吗？", "Does ChatGPT Plus qualify? "),
                            "text": ("没有。官方只列 Pro 100/200/500 与有付费 Standard/Premium 席位的 Business；Plus、Free、免费试用都不算。", "No. The official list is Pro 100/200/500 and Business with paid Standard or Premium seats; Plus, Free and free trials are excluded."),
                        },
                        {
                            "b": ("7 天从哪天算？", "When do the seven days start? "),
                            "text": ("从计费方确认订阅生效的时间算；中途换 Pro 档位可能生成新订阅，7 天重新计算。", "From when the billing provider confirms the subscription started; changing Pro tiers can create a new subscription and restart the seven days."),
                        },
                        {
                            "b": ("额度能提现或转组织吗？", "Can credit be cashed out or moved? "),
                            "text": ("不能。额度只进绑定的那个 API 组织，解除绑定会立刻失去未用的促销额度。", "No. It only goes to the linked API organization, and unlinking immediately loses unused promotional credit."),
                        },
                        {
                            "b": ("当月没用完怎么办？", "What if I don't use it all? "),
                            "text": ("周期结束作废，不结转到下月；年付 Business 的全年额度也是年度周期结束作废。", "It expires at the end of the cycle with no rollover; annual Business credit expires at the end of the annual cycle."),
                        },
                        {
                            "b": ("会影响 Codex 或 ChatGPT 限额吗？", "Does it change Codex or ChatGPT limits? "),
                            "text": ("不会。官方写明不提高 ChatGPT 或登录版 Codex 的使用上限，用 API Key 的 Codex 消耗也不适用。", "No. OpenAI says it doesn't raise ChatGPT or signed-in Codex limits, and Codex usage via API key isn't covered."),
                        },
                        {
                            "b": ("团队成员自动有 API 权限吗？", "Do teammates get API access? "),
                            "text": ("没有。Business 席位不给 API 组织或项目权限，要单独邀请。", "No. A Business seat doesn't grant API organization or project access; invite them separately."),
                        },
                    ],
                },
            ],
        },
        {
            "key": "next",
            "jump": False,
            "short": ("接着看", "Next"),
            "h2": ("接着看：站内条目与其他订阅附赠额度", "Next: the site entry and other subscription credits"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "chatgpt-pro-business-api-credits",
                            "kicker": ("站内条目", "On the site"),
                            "title": (
                                "ChatGPT Pro/Business 订阅附赠 API 额度：每月最高 $500",
                                "ChatGPT Pro/Business API credits: up to $500 a month",
                            ),
                            "desc": (
                                "额度、门槛与步骤的条目版 →",
                                "The entry version with allowance, conditions and steps →",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "google-ai-plan-api-credits",
                            "kicker": ("同类攻略", "RELATED GUIDE"),
                            "title": (
                                "Google AI 套餐附赠 Cloud 额度：Pro $10、Ultra $40/$100",
                                "Google AI plans and Cloud credit: Pro $10, Ultra $40/$100",
                            ),
                            "desc": (
                                "同样是订阅附赠，换成 Google Cloud →",
                                "The same subscription-benefit idea at Google Cloud →",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 AI 优惠", "All AI deals"),
        "deal": ("ChatGPT API 额度条目", "ChatGPT API credits entry"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-06",
}


# ---------------------------------------------------------------- 常青指南页：eSIM 提示 PDP 认证失败（2026-12-07）
# 文章式指南（layout=prose），结构照 alwaysdata / Workspace 土区：结论 → PDP 是什么 → 六步排查 → 提醒与待核实 →
# 站内相关 → 来源。事实只取官方页（2026-12-07 实读）：3GPP TS 24.008（ETSI TS 124 008 V19.5.0，6.1.3.1.3 与
# 附录 I 的 #27/#29/#33）、Android 开发者文档 DataFailCause、Apple 支持（双卡、数据漫游、旅行 eSIM、APN、
# 还原网络设置、无法设置 eSIM、双卡排障）、Pixel 帮助（移动网络设置、移动连接排障）、三星官网（SIM 管理器、
# 数据漫游、移动数据排障、重置网络设置）。屏幕上「PDP 认证失败」与 #29 的对应、APN 留空是否可行等官方没写的
# 标「待核实」。第三方 eSIM 帮助文章只作线索，不放推广码。
GUIDE_ESIM_PDP_AUTH: dict = {
    "slug": "esim-pdp-authentication-failure",
    "topic": ("eSIM 流量", "eSIM data"),
    "layout": "prose",
    "cat": "esim",
    "icon": "esim",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "h1": (
        "eSIM 提示 PDP 认证失败：有信号却连不上数据，按这 6 步排查",
        "eSIM \"PDP Authentication Failure\": Signal but No Data, Six Things to Check",
    ),
    "seo_title": (
        "eSIM PDP 认证失败怎么办：6 步排查 · 羊毛情报局",
        "eSIM PDP Authentication Failure: Six Things to Check",
    ),
    "desc": (
        "eSIM 提示「PDP 认证失败」，意思是手机有信号、但运营商网络拒绝了这次数据连接。本文按 Apple、Google、"
        "三星官方帮助页与 3GPP 规范，依次检查蜂窝数据线路、数据漫游、APN、套餐状态、重启与重置网络设置，"
        "并写清联系 eSIM 商家前要准备什么。",
        "\"PDP authentication failure\" on an eSIM means signal but a refused data session. Check the data line, "
        "roaming, APN, plan and a network reset.",
    ),
    "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
    "crumb": ("eSIM PDP 认证失败", "eSIM PDP authentication failure"),
    "lead": (
        "「PDP 认证失败」（PDP authentication failure）多见于刚装好的旅行 eSIM：状态栏有信号，网页却打不开。PDP 指 "
        "Packet Data Protocol context，是手机打开移动数据时与运营商网络建立的数据连接；报这个错，说明手机已经连上网"
        "络，但网络没有接受这次数据会话。下面按从易到难的顺序排查。",
        "\"PDP authentication failure\" usually shows up on a freshly installed travel eSIM: there are signal bars, "
        "but nothing loads. PDP stands for Packet Data Protocol context, the data connection a phone sets up with "
        "the carrier's network when mobile data is turned on. The error means the phone reached the network, but "
        "the network did not accept the data session. Work through the checks below from easiest to hardest.",
    ),
    "read_note": (
        "3GPP TS 24.008、Android 开发者文档与 Apple、Google、三星官方帮助页，2026-12-07 读取；未写明的标待核实。",
        "3GPP TS 24.008, the Android developer docs and Apple, Google and Samsung help pages, read 7 Dec 2026; "
        "anything not stated there is marked unverified.",
    ),
    "meta_note": ("官方帮助页与 3GPP 规范", "Official help pages and 3GPP"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("eSIM 移动数据连接失败（PDP 认证失败）", "eSIM mobile data failure (PDP authentication failure)"),
    "card": {
        "icon": "esim",
        "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
        "title": ("eSIM 提示 PDP 认证失败：6 步排查", "eSIM PDP authentication failure: six checks"),
        "desc": (
            "数据线路、漫游、APN、套餐状态与重置网络设置 →",
            "Data line, roaming, APN, plan status and a network reset →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：有信号，但数据会话被拒", "The short answer: signal, but the data session is refused"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("是什么", "What it is"),
                            "v": (
                                "手机已连上网络，但运营商网络拒绝了这次数据连接；它不是二维码坏了，也不说明 eSIM 没装上。",
                                "The phone is on the network, but the carrier refused the data connection. It does "
                                "not mean the QR code is bad or that the eSIM failed to install.",
                            ),
                        },
                        {
                            "k": ("先查", "Check first"),
                            "v": (
                                "蜂窝数据是不是选了这张 eSIM、这张 eSIM 的数据漫游开没开、APN 是否与商家给的完全一致。",
                                "Whether mobile data is set to this eSIM, whether data roaming is on for it, and "
                                "whether the APN matches what the eSIM seller gave you exactly.",
                            ),
                        },
                        {
                            "k": ("再查", "Then"),
                            "v": (
                                "套餐是否已生效、流量是否用完或过期；仍不行再重启、重置网络设置，最后联系 eSIM 商家。",
                                "Whether the plan is active, out of data or expired. If it still fails, restart, "
                                "reset network settings, then contact the eSIM seller.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "what",
            "short": ("PDP 是什么", "What PDP is"),
            "h2": ("PDP 是什么：报错发生在哪一步", "What PDP is, and where the error happens"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "3GPP TS 24.008 把手机发起数据连接的过程叫作 PDP context activation（PDP 上下文激活）。网络可以"
                        "回一条 ACTIVATE PDP CONTEXT REJECT 拒绝，并附上原因码。和本文有关的是下面几条。",
                        "3GPP TS 24.008 calls the phone's request for a data connection PDP context activation. The "
                        "network can refuse it with an ACTIVATE PDP CONTEXT REJECT message carrying a cause code. These "
                        "are the ones that matter here.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("#29 user authentication failed", "#29 user authentication failed"),
                            "text": (
                                "规范的解释是：外部分组数据网络因用户认证失败而拒绝了请求。手机上显示的「PDP 认证失败」"
                                "很可能对应这一类，但各品牌怎样把原因码翻成屏幕文字，官方没有对照表（待核实）。",
                                "The spec says the external packet data network rejected the request because user "
                                "authentication failed. The on-screen \"PDP authentication failure\" most likely maps "
                                "to this, but no maker publishes how cause codes become screen text (unverified).",
                            ),
                        },
                        {
                            "b": ("#27 missing or unknown APN", "#27 missing or unknown APN"),
                            "text": (
                                "APN 缺失或网络不认识，对应下文第三步的 APN 检查。",
                                "The APN is missing or the network does not recognise it. Step three below covers "
                                "the APN.",
                            ),
                        },
                        {
                            "b": ("#33 requested service option not subscribed", "#33 requested service option not subscribed"),
                            "text": (
                                "所请求的服务没有订阅。套餐未生效时网络是否回这个码，规范没有写（待核实）。",
                                "The requested service is not subscribed. The spec does not say whether an inactive "
                                "plan triggers this code (unverified).",
                            ),
                        },
                        {
                            "b": ("Android 里的同名常量", "The same codes in Android"),
                            "text": (
                                "Android 开发者文档的 DataFailCause 把 29 记为 USER_AUTHENTICATION、27 记为 "
                                "MISSING_UNKNOWN_APN、33 记为 SERVICE_OPTION_NOT_SUBSCRIBED，编号与 3GPP 一致。",
                                "The Android developer docs list DataFailCause 29 as USER_AUTHENTICATION, 27 as "
                                "MISSING_UNKNOWN_APN and 33 as SERVICE_OPTION_NOT_SUBSCRIBED, the same numbers as 3GPP.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "line",
            "short": ("数据线路", "Data line"),
            "h2": ("第一步：确认蜂窝数据走的是这张 eSIM", "Step 1: make sure mobile data uses this eSIM"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "手机里装着两张卡时，同一时间只有一个号码能用蜂窝数据（Apple 双卡说明）。数据如果还挂在原来那张"
                        "卡上，新 eSIM 再正常也用不上。",
                        "With two SIMs installed, only one number can use cellular data at a time (Apple's Dual SIM "
                        "guide). If data is still on your home SIM, the new eSIM will not be used however healthy it is.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("iPhone", "iPhone"),
                            "text": (
                                "设置 > 蜂窝网络 > 蜂窝数据，选这张 eSIM，并确认这条线路已打开。",
                                "Settings > Cellular > Cellular Data, choose this eSIM, and make sure the line is "
                                "turned on.",
                            ),
                        },
                        {
                            "b": ("Pixel", "Pixel"),
                            "text": (
                                "Settings > Network & internet > SIMs，在 Mobile data 里选这张 SIM，并确认 Use SIM 已"
                                "打开（菜单名按 Google 英文帮助页，中文系统显示可能不同）。",
                                "Settings > Network & internet > SIMs, set Mobile data to this SIM and make sure Use "
                                "SIM is on.",
                            ),
                        },
                        {
                            "b": ("三星", "Samsung"),
                            "text": (
                                "设置 > 连接 > SIM 管理器，在 Primary SIM 里把用数据的卡设为这张 eSIM，并确认它的开关"
                                "已打开。",
                                "Settings > Connections > SIM manager, set this eSIM as the Primary SIM for data and "
                                "make sure its switch is on.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "roaming",
            "short": ("数据漫游", "Roaming"),
            "h2": ("第二步：打开这张 eSIM 的数据漫游", "Step 2: turn on data roaming for this eSIM"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "数据漫游允许在运营商网络没覆盖的地方经别的网络上网。旅行 eSIM 在目的地常常要打开它，开关在"
                        "这张卡自己的设置里。",
                        "Data roaming lets the phone get online over other networks where the carrier has no coverage. "
                        "Travel eSIMs often need it on at the destination, and the switch belongs to that eSIM's own "
                        "settings.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("iPhone", "iPhone"),
                            "text": (
                                "设置 > 蜂窝网络，打开蜂窝数据；双卡时先轻点要修改的号码，再进蜂窝数据选项打开数据漫游。"
                                "抵达后日期时间不对，Apple 建议在通用 > 日期与时间打开自动设置。",
                                "Settings > Cellular, turn on Cellular Data; with two SIMs, tap the number first, then "
                                "turn on Data Roaming under Cellular Data Options. If the date and time are wrong after "
                                "you land, Apple says to turn on Set Automatically under General > Date & Time.",
                            ),
                        },
                        {
                            "b": ("Pixel", "Pixel"),
                            "text": (
                                "Settings > Network & internet > SIMs，选这张 SIM 后打开 Roaming。",
                                "Settings > Network & internet > SIMs, pick this SIM and turn on Roaming.",
                            ),
                        },
                        {
                            "b": ("三星", "Samsung"),
                            "text": (
                                "设置 > 连接 > Mobile networks，打开 Data Roaming；开关是灰的，先确认移动数据已打开。",
                                "Settings > Connections > Mobile networks, turn on Data Roaming. If it is greyed out, "
                                "turn on mobile data first.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("注意漫游费", "Watch for roaming charges"),
                    "text": (
                        "只给旅行 eSIM 打开漫游。Apple 提示：两条线路都开着时由旅行 eSIM 走数据，但原来的号码仍可能产生"
                        "漫游费。",
                        "Turn roaming on for the travel eSIM only. Apple notes that with both lines on, the travel eSIM "
                        "carries data but your home line may still incur roaming fees.",
                    ),
                },
            ],
        },
        {
            "key": "apn",
            "short": ("APN", "APN"),
            "h2": ("第三步：核对 APN（含多余空格和留空）", "Step 3: check the APN, including stray spaces and blanks"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "APN（接入点名称）为蜂窝数据连接定义网络路径。Apple 写明：APN 填错可能失去蜂窝数据连接并产生额外"
                        "费用，除非运营商要求，不要改 APN。",
                        "The APN (Access Point Name) defines the network path for cellular data. Apple warns that a "
                        "wrong APN can cost you cellular data and add charges, and that you should not edit it unless "
                        "your carrier tells you to.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("只填商家给的值", "Use only the seller's values"),
                            "text": (
                                "照 eSIM 商家的说明逐字填写，商家没给的字段保持原样。iPhone 在设置 > 蜂窝网络 > 蜂窝数据"
                                "网络；Pixel 在 SIM 设置里的 Access point names。",
                                "Copy the eSIM seller's settings exactly and leave other fields alone. On iPhone it is "
                                "Settings > Cellular > Cellular Data Network; on Pixel, Access point names in the SIM "
                                "settings.",
                            ),
                        },
                        {
                            "b": ("多余空格", "Stray spaces"),
                            "text": (
                                "复制粘贴时首尾容易带上空格。官方页没有专门讲空格；按 3GPP，网络不认识 APN 时会回 #27，"
                                "所以要逐个字符核对——这一条属排查建议。",
                                "Copy and paste can add a space at either end. No official page covers spaces, but "
                                "under 3GPP an APN the network does not recognise gets #27, so compare it character "
                                "by character. This is our troubleshooting advice.",
                            ),
                        },
                        {
                            "b": ("留空", "Blank APN"),
                            "text": (
                                "有的商家要求 APN 留空、有的要求填固定值，以商家说明为准；官方没有通用规则（待核实）。",
                                "Some sellers say leave the APN blank, others give a fixed value. Follow the seller; "
                                "there is no general official rule (unverified).",
                            ),
                        },
                        {
                            "b": ("改坏了怎么恢复", "Undoing changes"),
                            "text": (
                                "iPhone 在蜂窝数据网络页轻点还原设置，恢复运营商默认值。更新 iOS 也会还原手动改过的 APN"
                                "（用配置描述文件的除外），更新后要再检查一遍。",
                                "On iPhone, tap Reset Settings on the Cellular Data Network screen to restore the "
                                "carrier defaults. Updating iOS also resets manual APN changes unless a configuration "
                                "profile is used, so check again after an update.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("看不到 APN 选项", "No APN option"),
                    "text": (
                        "Apple 说明只有运营商允许时才能查看或编辑 APN；两个位置都没有，就联系运营商或 eSIM 商家。",
                        "Apple says you can only view or edit the APN if the carrier allows it. If neither location "
                        "shows it, contact the carrier or eSIM seller.",
                    ),
                },
            ],
        },
        {
            "key": "plan",
            "short": ("套餐状态", "Plan status"),
            "h2": ("第四步：确认套餐已生效、流量没用完、没过期", "Step 4: confirm the plan is active, not used up and not expired"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("已生效", "Active"),
                            "text": (
                                "Apple 的双卡排障页要求套餐已设置完毕、可以使用，且没有因账单问题被阻止。",
                                "Apple's Dual SIM troubleshooting page says the plan must be set up, ready to use and "
                                "free of any billing-related block.",
                            ),
                        },
                        {
                            "b": ("流量用完", "Out of data"),
                            "text": (
                                "Apple 提示：超出国际数据套餐的用量上限，可能耗尽流量或网速变慢；用量在蜂窝网络页面查看。",
                                "Apple notes that going past an international plan's limit can leave you without data "
                                "or with slower speeds. Usage is on the Cellular screen.",
                            ),
                        },
                        {
                            "b": ("过期与计时规则", "Expiry and when the clock starts"),
                            "text": (
                                "有的套餐到达目的地才开始计时，有的从安装起算，以商家页面为准；Google 建议联系运营商确认"
                                "数据套餐没有变化。",
                                "Some plans start counting on arrival, others at installation, so check the seller's "
                                "page. Google suggests asking the carrier to confirm nothing has changed with your data "
                                "plan.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "reset",
            "short": ("重启与重置", "Restart and reset"),
            "h2": ("第五步：重启，再考虑重置网络设置", "Step 5: restart, then consider a network settings reset"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("先重启", "Restart first"),
                            "text": (
                                "开关一次飞行模式，再重启手机；Apple 和 Google 的排障页都把这两步放在前面。",
                                "Toggle airplane mode, then restart. Apple's and Google's troubleshooting pages both "
                                "start here.",
                            ),
                        },
                        {
                            "b": ("iPhone 还原网络设置", "iPhone: Reset Network Settings"),
                            "text": (
                                "设置 > 通用 > 传输或还原 iPhone > 还原 > 还原网络设置。Apple 写明这会还原所有无线局域网和"
                                "密码、蜂窝网络设置以及 VPN 和 APN 设置。",
                                "Settings > General > Transfer or Reset iPhone > Reset > Reset Network Settings. Apple "
                                "says this resets all Wi-Fi networks and passwords, cellular settings, and VPN and APN "
                                "settings.",
                            ),
                        },
                        {
                            "b": ("Pixel", "Pixel"),
                            "text": (
                                "Settings > System > Reset options > Reset mobile network settings；另一项 Reset "
                                "Bluetooth & Wi-Fi 会删除已保存的 Wi-Fi 连接。",
                                "Settings > System > Reset options > Reset mobile network settings. The separate Reset "
                                "Bluetooth & Wi-Fi option deletes saved Wi-Fi connections.",
                            ),
                        },
                        {
                            "b": ("三星", "Samsung"),
                            "text": (
                                "Settings > General management > Reset > Reset network settings；三星说明这会重置 "
                                "Wi-Fi、蓝牙和移动网络设置，已保存的 Wi-Fi 网络要重新连接。",
                                "Settings > General management > Reset > Reset network settings. Samsung says this "
                                "resets Wi-Fi, Bluetooth and mobile network settings, so saved Wi-Fi networks need to "
                                "be joined again.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("重置前先备好", "Before you reset"),
                    "text": (
                        "先记下常用 Wi-Fi 的密码、VPN 配置和商家给的 APN；重置后这些都要重新填。",
                        "Write down your Wi-Fi passwords, VPN settings and the seller's APN first. You will need to "
                        "enter them again afterwards.",
                    ),
                },
            ],
        },
        {
            "key": "contact",
            "short": ("联系商家", "Contact the seller"),
            "h2": ("第六步：联系 eSIM 商家", "Step 6: contact the eSIM seller"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "设置都核对过仍然报错，就需要商家或其合作运营商查账户和网络侧记录。Apple 建议联系前准备好以下"
                        "信息。",
                        "If every setting checks out and the error remains, the seller or its partner carrier needs to "
                        "look at the account and the network side. Apple suggests having this ready.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("报错原文", "The exact error"),
                            "text": ("截图保存屏幕上的提示文字。", "A screenshot of the message on screen."),
                        },
                        {
                            "b": ("IMEI 或 EID", "IMEI or EID"),
                            "text": (
                                "iPhone 在设置 > 通用 > 关于本机查看。",
                                "On iPhone, Settings > General > About.",
                            ),
                        },
                        {
                            "b": ("号码与账户信息", "Number and account details"),
                            "text": (
                                "电话号码、运营商账户密码或 PIN；纯数据 eSIM 没有号码可以略过。",
                                "Your phone number and carrier account password or PIN; skip the number for a data-only "
                                "eSIM.",
                            ),
                        },
                        {
                            "b": ("已做过的排查", "What you have tried"),
                            "text": (
                                "数据线路、漫游、APN 填写的值和是否重置过网络设置，一次说清能少来回几轮。",
                                "Data line, roaming, the APN you entered and whether you reset network settings, so the "
                                "seller does not have to ask.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("屏幕文字与原因码", "Screen text and cause codes"),
                            "text": (
                                "「PDP 认证失败」对应 3GPP 的哪个原因码，各品牌没有公开对照，本文只说「很可能是 #29」。",
                                "No maker publishes which 3GPP cause code becomes \"PDP authentication failure\"; this "
                                "page only says #29 is the likely one.",
                            ),
                        },
                        {
                            "b": ("APN 留空", "Blank APN"),
                            "text": (
                                "能否留空取决于商家与其合作运营商，待核实。",
                                "Whether a blank APN works depends on the seller and its carrier; unverified.",
                            ),
                        },
                        {
                            "b": ("菜单名", "Menu names"),
                            "text": (
                                "Pixel 与三星的路径按英文官方页写，中文系统里的显示名可能不同，以手机实际菜单为准。",
                                "Pixel and Samsung paths follow their English help pages; names can differ by "
                                "language and software version.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "如果问题出在更早一步，eSIM 根本下载不下来或装不上，报错里带 Reason Code 3.8、Read timed out 之类，看报错全解那篇；想先确认手机本身能不能下载 eSIM，用公开的测试二维码试一次。",
                        "If the trouble starts earlier and the eSIM will not download or install, with errors such as Reason Code 3.8 or Read timed out, see the activation errors guide. To check whether the phone itself can download an eSIM, try a public test QR code.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "fix-esim-activation-errors-3-8-timeout",
                            "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
                            "title": (
                                "eSIM 激活失败报错全解：3.8、超时、空间不足",
                                "eSIM activation errors: 3.8, timeouts, full eUICC",
                            ),
                            "desc": ("SGP.22 状态码对照与逐条处理 →", "SGP.22 status codes and what to do for each →"),
                        },
                        {
                            "kind": "guide",
                            "slug": "free-test-esim-qr-codes",
                            "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
                            "title": ("公开 eSIM 测试二维码：先测手机能不能装", "Test eSIM QR codes: check your phone first"),
                            "desc": ("BetterRoaming 与 Maya 公开码、单机安装办法 →", "BetterRoaming and Maya codes, single-phone steps →"),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源与参考", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://www.etsi.org/deliver/etsi_ts/124000_124099/124008/19.05.00_60/ts_124008v190500p.pdf",
                            "kicker": ("3GPP / ETSI", "3GPP / ETSI"),
                            "title": ("3GPP TS 24.008（ETSI TS 124 008 V19.5.0）", "3GPP TS 24.008 (ETSI TS 124 008 V19.5.0)"),
                            "desc": (
                                "6.1.3.1.3 PDP 上下文激活被拒的原因码与附录 I 的 #27、#29、#33 释义。",
                                "Section 6.1.3.1.3 reject causes and Annex I definitions of #27, #29 and #33.",
                            ),
                        },
                        {
                            "href": "https://developer.android.com/reference/android/telephony/DataFailCause",
                            "kicker": ("Android 开发者文档", "Android Developers"),
                            "title": ("DataFailCause", "DataFailCause"),
                            "desc": (
                                "数据连接失败原因常量：29、27、33 的取值。",
                                "Data connection failure constants, including 29, 27 and 33.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/109317",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("通过 eSIM 使用双 SIM 卡功能", "Using Dual SIM with an eSIM"),
                            "desc": (
                                "同一时间只有一个号码使用蜂窝数据，以及更改蜂窝数据号码。",
                                "One number uses cellular data at a time, and how to change it.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/109037",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("关于 iPhone 和 iPad 的蜂窝数据漫游选项", "About cellular data roaming options"),
                            "desc": (
                                "数据漫游开关、日期时间、用量上限与漫游排障。",
                                "The roaming switch, date and time, usage limits and roaming fixes.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/118227",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("出国旅行时在 iPhone 上使用 eSIM", "Use eSIM while traveling internationally"),
                            "desc": (
                                "两条线路都开时由旅行 eSIM 走数据，原号码仍可能产生漫游费。",
                                "With both lines on, the travel eSIM carries data and the home line may still roam.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/102483",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("在 iPhone 和 iPad 上查看和编辑 APN", "View and edit your APN"),
                            "desc": (
                                "APN 的作用、填错的后果、还原设置与 iOS 更新的影响。",
                                "What the APN does, the cost of a wrong one, resetting it and iOS updates.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/111786",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("还原网络设置", "Reset network settings"),
                            "desc": (
                                "还原网络设置的路径与会被清除的内容。",
                                "Where the reset is and what it removes.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/102478",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("如果你无法在 iPhone 上设置 eSIM", "If you can't set up an eSIM on your iPhone"),
                            "desc": (
                                "飞行模式、开关线路、重启，以及联系运营商前要准备的信息。",
                                "Airplane mode, the line toggle, restarting, and what to have ready for the carrier.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/109322",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("如果 iPhone 上的 eSIM 双 SIM 卡功能无法正常工作", "If Dual SIM with eSIM isn't working"),
                            "desc": (
                                "套餐须设置完毕、可以使用且没有账单问题。",
                                "Plans must be set up, ready to use and free of billing blocks.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/pixelphone/answer/2926415?hl=en",
                            "kicker": ("Pixel 帮助", "Pixel Help"),
                            "title": ("Connect to mobile networks on a Pixel phone", "Connect to mobile networks on a Pixel phone"),
                            "desc": (
                                "Roaming、Access point names 与默认数据 SIM 的设置位置。",
                                "Where Roaming, Access point names and the default data SIM live.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/pixelphone/answer/14116080?hl=en",
                            "kicker": ("Pixel 帮助", "Pixel Help"),
                            "title": ("Fix mobile connectivity issues", "Fix mobile connectivity issues"),
                            "desc": (
                                "移动数据检查、重置移动网络设置与联系运营商核对套餐。",
                                "Mobile data checks, the mobile network reset and checking the plan with the carrier.",
                            ),
                        },
                        {
                            "href": "https://www.samsung.com/us/support/answer/ANS10001619/",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("SIM cards for your Galaxy phone or tablet", "SIM cards for your Galaxy phone or tablet"),
                            "desc": (
                                "SIM 管理器与 Primary SIM 的数据设置。",
                                "SIM manager and the Primary SIM data setting.",
                            ),
                        },
                        {
                            "href": "https://www.samsung.com/uk/support/mobile-devices/how-do-i-turn-international-data-roaming-on-or-off-on-my-samsung-galaxy-device/",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("How to turn international data roaming on or off", "How to turn international data roaming on or off"),
                            "desc": (
                                "Data Roaming 开关位置与灰色时的处理。",
                                "Where the Data Roaming switch is and what to do when it is greyed out.",
                            ),
                        },
                        {
                            "href": "https://www.samsung.com/uk/support/mobile-devices/how-to-troubleshoot-mobile-data-issues",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("How to troubleshoot mobile data issues", "How to troubleshoot mobile data issues"),
                            "desc": (
                                "移动数据检查、强制重启与重置网络设置。",
                                "Mobile data checks, a forced restart and the network settings reset.",
                            ),
                        },
                        {
                            "href": "https://www.samsung.com/sa_en/support/mobile-devices/what-to-do-when-calls-disconnect-or-there-is-no-network-signal-on-your-galaxy-device",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("When there's no network signal on your Galaxy", "When there's no network signal on your Galaxy"),
                            "desc": (
                                "重置网络设置会清除已保存的 Wi-Fi、蓝牙与移动网络配置。",
                                "A network reset erases saved Wi-Fi, Bluetooth and mobile network settings.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看 eSIM 专题全部在效优惠", "All live eSIM deals"),
        "deal": ("eSIM 条目", "eSIM entries"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}


# ---------------------------------------------------------------- 常青指南页：eSIM 下载/激活失败报错全解（2026-12-07）
# 文章式指南（layout=prose）：报错码对照（answer 块放文首）→ Read timed out → 8.2.6/3.8 → eUICC 空间不足 →
# iPhone 装好却没信号 → 网络锁/区域/删除后重装等 → 手动输入 SM-DP+ → 查看 EID → 提醒与待核实 → 站内相关 → 来源。
# 状态码逐条对 GSMA SGP.22 v2.6.1 原文（2026-12-07 从 GSMA 官网下载 PDF 核对）：5.2.6 码表、5.6.1 表 37、
# 5.6.2 表 40、5.6.3 表 43、5.8.1 表 48a、2.5.6 安装结果、4.1 激活码格式。SocketTimeoutException 取 Oracle
# Java SE 21 文档；SM-DP+/LPA 取 GSMA《A guide to eSIM Architectures》。厂商侧取 Apple/Google/三星官方页。
# 只有第三方或社区出处的（Pixel Error 10014、关 VPN/私人 DNS、各家 profile 个数估计等）不写；
# Pixel 屏幕文字「Couldn't activate service」不在 Google 帮助页上，写待核实。不点名第三方 eSIM 管理 App。
GUIDE_ESIM_ACTIVATION_ERRORS: dict = {
    "slug": "fix-esim-activation-errors-3-8-timeout",
    "topic": ("eSIM 流量", "eSIM data"),
    "layout": "prose",
    "cat": "esim",
    "icon": "esim",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "h1": (
        "eSIM 下载或激活失败报错全解：Reason Code 3.8、Read timed out 与 eUICC 空间不足",
        "eSIM Download and Activation Errors: Reason Code 3.8, Read Timed Out and a Full eUICC",
    ),
    "seo_title": (
        "eSIM 激活失败报错全解：3.8、超时与空间不足 · 羊毛情报局",
        "eSIM Activation Errors: Reason Code 3.8 and Timeouts",
    ),
    "desc": (
        "eSIM 显示 Download Failed、java.net.SocketTimeoutException: Read timed out，或 Couldn't activate "
        "service（Subject Code 8.2.6 / Reason Code 3.8）怎么办？本文按 GSMA SGP.22 原文列出常见状态码的含义，"
        "再按 Apple、Google、三星官方页写清处理办法。",
        "Download Failed, Read timed out or Subject Code 8.2.6 / Reason Code 3.8 on an eSIM? What the GSMA "
        "SGP.22 status codes mean and what to do next.",
    ),
    "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
    "crumb": ("eSIM 激活失败报错全解", "eSIM activation errors"),
    "lead": (
        "装 eSIM 时最常见的几种失败：管理 App 里 Confirm Profile 之后跳出 Download Failed 和 "
        "java.net.SocketTimeoutException: Read timed out；Pixel 上显示 Couldn't activate service，附带 Subject Code "
        "8.2.6 和 Reason Code 3.8；还有装到一半提示空间不足。这些码大多来自 GSMA 的 eSIM 规范 SGP.22，先对表找到含义，"
        "再决定是换网络重试、删旧 eSIM，还是找商家重发。",
        "The usual ways an eSIM install fails: Download Failed with java.net.SocketTimeoutException: Read timed out "
        "after Confirm Profile in an eSIM manager app; Couldn't activate service on a Pixel with Subject Code 8.2.6 "
        "and Reason Code 3.8; or an out-of-space error halfway through. Most of these codes come from the GSMA eSIM "
        "specification SGP.22. Look the code up first, then decide whether to retry on another network, delete an "
        "old eSIM or ask the seller for a new code.",
    ),
    "read_note": (
        "GSMA SGP.22 v2.6.1 原文、Oracle Java 文档与 Apple、Google、三星官方帮助页，2026-12-07 读取；未写明的标待核实。",
        "GSMA SGP.22 v2.6.1, the Oracle Java docs and Apple, Google and Samsung help pages, read 7 Dec 2026; "
        "anything not stated there is marked unverified.",
    ),
    "meta_note": ("GSMA 规范与官方帮助页", "GSMA spec and official help pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("eSIM 下载与激活失败", "eSIM download and activation failures"),
    "card": {
        "icon": "esim",
        "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
        "title": ("eSIM 激活失败报错全解：3.8、超时、空间不足", "eSIM activation errors: 3.8, timeouts, full eUICC"),
        "desc": (
            "SGP.22 状态码对照与逐条处理 →",
            "SGP.22 status codes and what to do for each →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("报错码对照", "Code table"),
            "h2": ("常见报错码对照：含义与第一步", "Common error codes: meaning and first step"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "Subject Code / Reason Code 是 SGP.22 的状态码：前者说明出问题的对象，后者说明原因。下面每条都写了"
                        "规范原文的出处（v2.6.1 的节号与表号），没有核到原文的码不列。",
                        "Subject Code and Reason Code are SGP.22 status codes: the first names what failed, the second "
                        "why. Each line gives where it sits in the spec (section and table in v2.6.1); codes we could not "
                        "find in the text are left out.",
                    ),
                },
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("8.2.6 / 3.8", "8.2.6 / 3.8"),
                            "v": (
                                "MatchingID（激活码里的 AC_Token 或 EventID）被拒。先确认这张 eSIM 是否已经装上；没装就核对"
                                "激活码，仍不行找商家重发。出处：SGP.22 v2.6.1 第 5.6.3 节表 43。",
                                "The MatchingID (the AC_Token or EventID in the activation code) was refused. Check "
                                "whether the eSIM is already installed; if not, recheck the code, then ask the seller "
                                "for a new one. Source: SGP.22 v2.6.1, section 5.6.3, table 43.",
                            ),
                        },
                        {
                            "k": ("8.1.1 / 3.8", "8.1.1 / 3.8"),
                            "v": (
                                "EID 与 SM-DP+ 预期的不一致，码是给另一台设备准备的。把本机 EID 发给商家重新出码。出处："
                                "SGP.22 v2.6.1 第 5.6.3 节表 43。",
                                "The EID does not match the one the SM-DP+ expects, so the code was prepared for another "
                                "device. Send the seller this phone's EID for a new code. Source: SGP.22 v2.6.1, section "
                                "5.6.3, table 43.",
                            ),
                        },
                        {
                            "k": ("8.1 / 4.8", "8.1 / 4.8"),
                            "v": (
                                "eUICC 空间不足，装不下这个配置文件（profile）。删掉过期或不用的 eSIM 后重试。出处：SGP.22 "
                                "v2.6.1 第 5.6.3 节表 43。",
                                "The eUICC does not have enough space for this profile. Delete expired or unused eSIMs and "
                                "try again. Source: SGP.22 v2.6.1, section 5.6.3, table 43.",
                            ),
                        },
                        {
                            "k": ("8.1 / 6.1", "8.1 / 6.1"),
                            "v": (
                                "eUICC 签名无效（表 43 另含 serverChallenge 无效）。重新发起一次下载；仍报错就把报错和 EID "
                                "交给商家。出处：SGP.22 v2.6.1 第 5.6.2 节表 40、第 5.6.3 节表 43。",
                                "The eUICC signature is invalid (table 43 also covers an invalid serverChallenge). Start "
                                "the download again; if it repeats, give the seller the error and your EID. Source: "
                                "SGP.22 v2.6.1, section 5.6.2 table 40 and section 5.6.3 table 43.",
                            ),
                        },
                        {
                            "k": ("8.2.7 / 2.2、3.8、6.4", "8.2.7 / 2.2, 3.8, 6.4"),
                            "v": (
                                "确认码（Confirmation Code）缺失、被拒、超过重试次数。向商家要确认码；超过次数要商家重新出码。"
                                "出处：SGP.22 v2.6.1 第 5.6.2 节表 40。",
                                "The Confirmation Code is missing, refused, or out of retries. Get the code from the "
                                "seller; once retries run out, the seller must issue a new order. Source: SGP.22 v2.6.1, "
                                "section 5.6.2, table 40.",
                            ),
                        },
                        {
                            "k": ("8.8.5 / 4.10、6.4", "8.8.5 / 4.10, 6.4"),
                            "v": (
                                "下载订单已过期，或下载重试次数超过上限。只能找商家重新下单出码。出处：SGP.22 v2.6.1 第 5.6.3 "
                                "节表 43。",
                                "The download order has expired, or its retry limit is used up. Only the seller can issue "
                                "a new one. Source: SGP.22 v2.6.1, section 5.6.3, table 43.",
                            ),
                        },
                        {
                            "k": ("8.2.1 / 1.2", "8.2.1 / 1.2"),
                            "v": (
                                "这个配置文件没有关联到本机 EID，或不在已安装状态。请商家核对配置文件状态。出处：SGP.22 "
                                "v2.6.1 第 5.6.3 节表 43。",
                                "The profile is not associated with this EID or is not in the Installed state. Ask the "
                                "seller to check the profile. Source: SGP.22 v2.6.1, section 5.6.3, table 43.",
                            ),
                        },
                        {
                            "k": ("8.2 / 1.2", "8.2 / 1.2"),
                            "v": (
                                "配置文件尚未释放（has not yet been released）。等商家处理完订单，或直接联系商家。出处："
                                "SGP.22 v2.6.1 第 5.6.3 节表 43。",
                                "The profile has not yet been released. Wait for the seller to finish the order, or "
                                "contact them. Source: SGP.22 v2.6.1, section 5.6.3, table 43.",
                            ),
                        },
                        {
                            "k": ("8.8.1 / 3.8", "8.8.1 / 3.8"),
                            "v": (
                                "SM-DP+ 地址无效。手动输入时逐字核对地址；扫码出现这个码就找商家确认地址。出处：SGP.22 "
                                "v2.6.1 第 5.6.1 节表 37。",
                                "Invalid SM-DP+ address. If you typed it, check it character by character; if it came "
                                "from a QR code, ask the seller. Source: SGP.22 v2.6.1, section 5.6.1, table 37.",
                            ),
                        },
                        {
                            "k": ("8.8.4 / 3.7", "8.8.4 / 3.7"),
                            "v": (
                                "SM-DP+ 没有本机 eUICC 支持的 GSMA CI 签发的证书，手机设置改不了，要商家处理。出处：SGP.22 "
                                "v2.6.1 第 5.6.1 节表 37。",
                                "The SM-DP+ has no certificate signed by a GSMA CI that this eUICC supports. Nothing on "
                                "the phone fixes it; the seller has to. Source: SGP.22 v2.6.1, section 5.6.1, table 37.",
                            ),
                        },
                        {
                            "k": ("8.9.1 / 3.8", "8.9.1 / 3.8"),
                            "v": (
                                "SM-DS 地址无效，出现在设备向发现服务器查询配置文件时。联系商家或运营商。出处：SGP.22 v2.6.1 "
                                "第 5.8.1 节表 48a。",
                                "Invalid SM-DS address, seen when the phone asks a discovery server for a profile. "
                                "Contact the seller or carrier. Source: SGP.22 v2.6.1, section 5.8.1, table 48a.",
                            ),
                        },
                        {
                            "k": ("SocketTimeoutException", "SocketTimeoutException"),
                            "v": (
                                "Read timed out：读取网络数据超时，属于网络问题。换一个 Wi-Fi 或移动数据，网络稳定后重试。"
                                "出处：Oracle Java SE 文档。",
                                "Read timed out: a network read took too long. Switch to another Wi-Fi network or to "
                                "mobile data and retry once the connection is steady. Source: Oracle Java SE docs.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "timeout",
            "short": ("Read timed out", "Read timed out"),
            "h2": (
                "Download Failed：java.net.SocketTimeoutException: Read timed out",
                "Download Failed: java.net.SocketTimeoutException: Read timed out",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "这条英文异常常见于 Android 上写 eUICC 或实体 eSIM 卡的第三方管理 App：确认配置文件（Confirm "
                        "Profile）之后，页面变成 Download Failed，下面直接显示 Java 的原始异常。",
                        "This raw exception usually comes from third-party Android apps that write to an eUICC or a "
                        "removable eSIM card: after Confirm Profile, the screen turns to Download Failed and shows the "
                        "Java exception as is.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("含义", "What it means"),
                            "text": (
                                "Oracle 的 Java 文档对 SocketTimeoutException 的定义是：套接字读取或接受连接时发生了超时。"
                                "GSMA 的 eSIM 架构里，二维码把设备连到 SM-DP+（准备并加密配置文件的服务器），由 LPA "
                                "把配置文件转给 eSIM 芯片；所以这里是 App 连 SM-DP+ 时等数据等超时了。",
                                "Oracle's Java docs define SocketTimeoutException as a timeout on a socket read or accept. "
                                "In the GSMA eSIM architecture, the QR code connects the device to the SM-DP+ (the server "
                                "that prepares and encrypts the profile) and the LPA passes the profile to the eSIM chip. "
                                "So the app timed out waiting for data from the SM-DP+.",
                            ),
                        },
                        {
                            "b": ("不是什么", "What it is not"),
                            "text": (
                                "异常本身只说明读取超时，并不说明二维码失效或卡坏了；码被拒时规范另有 8.2.6 / 3.8 这样的状态码。",
                                "The exception only says a read timed out. It does not say the QR code is invalid or the "
                                "card is faulty; a refused code has its own status, such as 8.2.6 / 3.8.",
                            ),
                        },
                        {
                            "b": ("怎么处理", "What to do"),
                            "text": (
                                "换一个 Wi-Fi，或从 Wi-Fi 换到移动数据（反过来也行），网络稳定后再试；Apple 写明设置 eSIM 时 "
                                "iPhone 要连接 Wi-Fi 或热点。反复超时就联系商家，确认 SM-DP+ 地址当前可用。",
                                "Try another Wi-Fi network, or switch between Wi-Fi and mobile data, and retry once the "
                                "connection is steady; Apple says an iPhone must be on Wi-Fi or a hotspot to set up an eSIM. If it "
                                "keeps timing out, ask the seller to confirm the SM-DP+ address is working.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "matching",
            "short": ("8.2.6 / 3.8", "8.2.6 / 3.8"),
            "h2": (
                "Couldn't activate service：Subject Code 8.2.6 / Reason Code 3.8",
                "Couldn't activate service: Subject Code 8.2.6 / Reason Code 3.8",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "8.2.6 在 SGP.22 里是 Matching ID，3.8 是 Refused。激活码的格式是「1$SM-DP+ 地址$Matching ID」，"
                        "做成二维码时前面加「LPA:」；SM-DP+ 只处理它认得的 Matching ID。也就是说，手机连上了服务器，但服务器"
                        "不接受这个码。",
                        "In SGP.22, 8.2.6 is Matching ID and 3.8 is Refused. An activation code reads \"1$SM-DP+ "
                        "address$Matching ID\", with \"LPA:\" in front when it is a QR code, and the SM-DP+ only processes "
                        "Matching IDs it knows. So the phone reached the server, but the server would not accept the code.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "先看是不是已经装上：iPhone 在设置 > 蜂窝网络，三星在 SIM 管理器，Pixel 在 Network & "
                                "internet > SIMs。已有这条线路就不用再扫。",
                                "Check whether it is already installed: Settings > Cellular on iPhone, SIM manager on "
                                "Samsung, Network & internet > SIMs on Pixel. If the line is there, do not scan again.",
                            ),
                        },
                        {
                            "text": (
                                "手动输入过的话逐字核对：规范规定 Matching ID 只由大写字母、数字和「-」组成。",
                                "If you typed the code, check it: the spec allows only upper-case letters, digits and "
                                "\"-\" in a Matching ID.",
                            ),
                        },
                        {
                            "text": (
                                "确认没删过同一张 eSIM：Apple 写明 eSIM 删除后需要联系运营商重新获取。",
                                "Make sure you have not deleted this eSIM before: Apple says an erased eSIM has to be "
                                "requested again from the carrier.",
                            ),
                        },
                        {
                            "text": (
                                "以上都排除，把报错截图和 EID 发给商家，请对方重发激活码。",
                                "If none of that applies, send the seller a screenshot and your EID and ask for a new "
                                "activation code.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "memory",
            "short": ("空间不足", "Full eUICC"),
            "h2": ("eUICC 存储空间不足：删掉不用的 eSIM 再试", "A full eUICC: delete unused eSIMs and retry"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("规范里的码", "In the spec"),
                            "text": (
                                "SGP.22 有两处：服务器端的 8.1 / 4.8（eUICC 空间不够装这个配置文件），以及安装结果里的 "
                                "installFailedDueToInsufficientMemoryForProfile（第 2.5.6 节）。",
                                "SGP.22 has two: 8.1 / 4.8 from the server (the eUICC lacks space for this profile) and "
                                "installFailedDueToInsufficientMemoryForProfile in the installation result (section 2.5.6).",
                            ),
                        },
                        {
                            "b": ("和「数量上限」不完全一样", "Not quite the same as a count limit"),
                            "text": (
                                "三星说明：设备最多可下载 20 个 eSIM 配置文件，但单个文件越大能装的越少，实际数量由芯片容量"
                                "决定；俄罗斯官网另写手机可添加 2 到 10 张 eSIM（视机型），空间不够时提示 «Память "
                                "заполнена»（存储已满）。Apple 写的是 iPhone 可安装 8 个或更多 eSIM。",
                                "Samsung says a device can download up to 20 eSIM profiles, but larger profiles leave room "
                                "for fewer, so chip capacity sets the real number; its Russian site adds 2 to 10 eSIMs "
                                "depending on the model, with the error \"Pamyat zapolnena\" (memory full) when space runs "
                                "out. Apple says an iPhone can hold eight or more eSIMs.",
                            ),
                        },
                        {
                            "b": ("怎么处理", "What to do"),
                            "text": (
                                "删除过期或确定不再用的 eSIM 后重试。Apple 提醒：除非运营商要求，不要把删除 eSIM 当作排障步骤，"
                                "删掉后要找运营商重新获取；所以只删真的不用的那张。",
                                "Delete expired eSIMs or ones you are sure you no longer need, then retry. Apple warns "
                                "not to erase an eSIM as a troubleshooting step unless the carrier says so, because you "
                                "would need a new one; so only remove ones you really are done with.",
                            ),
                        },
                        {
                            "b": ("国行三星", "Samsung phones sold in mainland China"),
                            "text": (
                                "三星中国官网：在中国大陆购买的 Galaxy 最多存储 2 个 eSIM，已满时要先删一个才能装旅行 eSIM。",
                                "Samsung China says Galaxy phones bought in mainland China store at most 2 eSIMs, so one "
                                "must be deleted before adding a travel eSIM.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "iphone",
            "short": ("iPhone 无信号", "iPhone no signal"),
            "h2": ("iPhone 卡在激活：装上了却没有信号", "iPhone stuck activating: installed but no signal"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "Apple 的处理顺序是：每做一步就下拉控制中心，看状态栏有没有出现运营商，没有再做下一步。",
                        "Apple's order: after each step, open Control Center and see whether the carrier appears in the "
                        "status bar; if not, move to the next step.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": ("打开再关闭飞行模式。", "Turn Airplane Mode on and off."),
                        },
                        {
                            "text": (
                                "设置 > 蜂窝网络，找到要激活的号码，把这条线路关掉再打开。",
                                "Settings > Cellular, find the number you are activating, and turn the line off and on.",
                            ),
                        },
                        {"text": ("重启手机。", "Restart the phone.")},
                        {
                            "text": (
                                "设置 > 通用 > 关于本机，在 eSIM 一栏看运营商设置有没有更新。",
                                "Settings > General > About, and check the eSIM section for a carrier settings update.",
                            ),
                        },
                        {
                            "text": (
                                "仍不行就联系运营商或 eSIM 商家，带上报错原文和 IMEI 或 EID；iOS 18 及以上还可以用 Apple 支持 "
                                "App 做额外诊断。",
                                "If it still fails, contact the carrier or eSIM seller with the exact error and your IMEI "
                                "or EID; on iOS 18 or later the Apple Support app can run extra diagnostics.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "other",
            "short": ("其他原因", "Other causes"),
            "h2": ("其他常见原因：网络锁、地区限制与删除后重装", "Other causes: carrier locks, regions and reinstalling"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("网络锁", "Carrier lock"),
                            "text": (
                                "iPhone 在设置 > 通用 > 关于本机看「运营商锁」，显示「无 SIM 卡限制」才是无锁；只有原运营商能解锁，"
                                "Apple 列出的提示是 \"The SIM card inserted in this iPhone does not appear to be "
                                "supported\"。Pixel 若从运营商购买可能锁卡最长 2 年，解锁后仍报 \"SIM card isn't "
                                "supported\" 或 \"Your service can't be activated\" 时，Google 给出刷新 SIM 状态的步骤。"
                                "三星同样要找原运营商解锁。",
                                "On iPhone, Settings > General > About shows Carrier Lock; only \"No SIM restrictions\" means "
                                "unlocked, and only the original carrier can unlock it. Apple lists the alert \"The SIM card "
                                "inserted in this iPhone does not appear to be supported\". A Pixel bought from a carrier "
                                "can be SIM-locked for up to 2 years; if \"SIM card isn't supported\" or \"Your service "
                                "can't be activated\" shows after unlocking, Google gives steps to refresh the SIM status. "
                                "Samsung also sends you back to the original carrier.",
                            ),
                        },
                        {
                            "b": ("Invalid SIM 或 No SIM", "Invalid SIM or No SIM"),
                            "text": (
                                "Apple：先确认套餐有效、手机无锁，重启并检查运营商设置更新；装的是 eSIM 就联系运营商。",
                                "Apple: confirm the plan is active and the phone is unlocked, restart and check for a "
                                "carrier settings update; with an eSIM, contact the carrier.",
                            ),
                        },
                        {
                            "b": ("地区限制", "Regional limits"),
                            "text": (
                                "Apple：中国大陆运营商的 eSIM 不能用在大陆以外购买的设备上，大陆只有部分 iPhone 机型支持 eSIM。"
                                "三星中国：在大陆无法下载境外配置文件，在境外也无法下载大陆配置文件，安装境外 eSIM 需开启位置服务。",
                                "Apple: an eSIM from a mainland China carrier cannot be used on a device bought outside "
                                "mainland China, and only some iPhone models support eSIM there. Samsung China: overseas "
                                "profiles cannot be downloaded in mainland China and vice versa, and installing an overseas "
                                "eSIM needs location services on.",
                            ),
                        },
                        {
                            "b": ("删除后重装", "Reinstalling after deleting"),
                            "text": (
                                "Apple：删除 eSIM 后要联系运营商获取新的；不要把删除当作排障步骤。",
                                "Apple: after erasing an eSIM, get a new one from the carrier; do not erase one as a "
                                "troubleshooting step.",
                            ),
                        },
                        {
                            "b": ("三星的另外两条提示", "Two more Samsung messages"),
                            "text": (
                                "三星俄罗斯官网另列出 «Используется на другом устройстве»（已在其他设备上使用）和 «Истек "
                                "срок действия QR-кода»（二维码已过期）两种提示。它给的办法是：二维码或激活码过期就向运营商要新码，"
                                "网络不稳定就稍后重试，并可重置移动网络设置；在第三方 App 里添加失败时，到设置 > 连接 > SIM 管理器"
                                "里打开 eSIM，等 1 到 2 分钟，期间不要重启。其他语言系统的提示原文待核实。",
                                "Samsung's Russian site also lists \"Ispolzuetsya na drugom ustroystve\" (in use on another "
                                "device) and \"Istek srok deystviya QR-koda\" (QR code expired). Its advice: ask the carrier "
                                "for a new code if the QR or activation code expired, retry later on an unstable network, "
                                "and reset mobile network settings; if adding failed in a third-party app, turn the eSIM on "
                                "in Settings > Connections > SIM manager and wait 1 to 2 minutes without restarting. The "
                                "wording in other languages is unverified.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "manual",
            "short": ("手动输入", "Manual entry"),
            "h2": ("扫码失败时：手动输入 SM-DP+ 地址和激活码", "If the QR code will not scan: enter the SM-DP+ address and code"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("先拆开激活码", "Split the code first"),
                            "text": (
                                "二维码内容形如「LPA:1$SM-DP+ 地址$激活码」：两个 $ 之间是 SM-DP+ 地址，最后一段是激活码"
                                "（Matching ID）。",
                                "The QR content looks like \"LPA:1$SM-DP+ address$activation code\": the part between the "
                                "two $ signs is the SM-DP+ address, the last part the activation code (Matching ID).",
                            ),
                        },
                        {
                            "b": ("iPhone", "iPhone"),
                            "text": (
                                "设置 > 蜂窝网络 > 添加蜂窝网络套餐，轻点屏幕底部的「手动输入详细信息」，分别填 SM-DP+ 地址和激活码；"
                                "要求确认码时填商家给的号码。",
                                "Settings > Cellular > Add Cellular Plan, tap Enter Details Manually at the bottom, and fill "
                                "in the SM-DP+ address and activation code; enter the seller's confirmation code if asked.",
                            ),
                        },
                        {
                            "b": ("三星", "Samsung"),
                            "text": (
                                "Settings > Connections > SIM manager > Add eSIM > Scan QR code，再点 Enter activation "
                                "code，填入商家给的激活码。",
                                "Settings > Connections > SIM manager > Add eSIM > Scan QR code, then Enter activation code "
                                "and type the seller's code.",
                            ),
                        },
                        {
                            "b": ("Pixel", "Pixel"),
                            "text": (
                                "Google 帮助页写到 Settings > Network & internet > SIMs > Add SIM > Set up an eSIM，"
                                "没有写手动输入入口的名称（待核实）。",
                                "Google's help page goes as far as Settings > Network & internet > SIMs > Add SIM > Set up "
                                "an eSIM; it does not name the manual entry option (unverified).",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "eid",
            "short": ("查看 EID", "Find the EID"),
            "h2": ("如何查看 EID", "How to find your EID"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "EID 是 eSIM 芯片的编号。商家重发激活码、或排查 8.1.1 / 3.8 时都会要。",
                        "The EID identifies the eSIM chip. Sellers ask for it when reissuing a code or checking an "
                        "8.1.1 / 3.8 error.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("iPhone", "iPhone"),
                            "text": ("设置 > 通用 > 关于本机。", "Settings > General > About."),
                        },
                        {
                            "b": ("Pixel", "Pixel"),
                            "text": (
                                "Settings > About phone > SIM status，找 EID；包装盒上也有。",
                                "Settings > About phone > SIM status, then EID; it is also on the box.",
                            ),
                        },
                        {
                            "b": ("三星", "Samsung"),
                            "text": (
                                "Settings > About phone > Status information，找 EID（三星俄罗斯官网的路径，菜单名以实机为准）。",
                                "Settings > About phone > Status information, then EID (the path on Samsung's Russian site; "
                                "names can vary).",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("屏幕文字", "Screen text"),
                            "text": (
                                "Pixel 的「Couldn't activate service」和第三方 App 的「Download Failed」不在 Google 帮助页上，"
                                "这里只按截图里的码对照 SGP.22；手机显示的码是否都来自 SM-DP+ 一侧，待核实。",
                                "Pixel's \"Couldn't activate service\" and \"Download Failed\" in third-party apps are not on "
                                "Google's help pages; this page only maps the codes to SGP.22. Whether every code a phone "
                                "shows comes from the SM-DP+ side is unverified.",
                            ),
                        },
                        {
                            "b": ("没收的码", "Codes left out"),
                            "text": (
                                "Pixel 的 Operation Code 9 / Error Code 10014 只有社区和商家帮助页提到，Google 官方页没有，"
                                "本文不列。",
                                "Pixel's Operation Code 9 / Error Code 10014 appears only in community posts and seller "
                                "help pages, not on Google's own pages, so it is not listed.",
                            ),
                        },
                        {
                            "b": ("处理建议", "The suggested fixes"),
                            "text": (
                                "SGP.22 只定义码的含义，不给用户处理建议；表里的第一步是按含义和厂商官方页整理的。",
                                "SGP.22 defines what codes mean, not what users should do; the first steps above are based "
                                "on those meanings and the makers' own pages.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "网络和存储空间都排除了还是装不上，用公开的测试二维码试一次，分清是手机的问题还是码的问题；已经装上、有信号，"
                        "却提示 PDP 认证失败、连不上数据，按 PDP 那篇的六步排查。",
                        "If you have ruled out the network and storage and it still fails, try a public test QR code to "
                        "tell a phone problem from a code problem. If the eSIM is installed and has signal but shows PDP "
                        "authentication failure and no data, work through the six checks in the PDP guide.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "free-test-esim-qr-codes",
                            "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
                            "title": ("公开 eSIM 测试二维码：先测手机能不能装", "Test eSIM QR codes: check your phone first"),
                            "desc": ("BetterRoaming 与 Maya 公开码、单机安装办法 →", "BetterRoaming and Maya codes, single-phone steps →"),
                        },
                        {
                            "kind": "guide",
                            "slug": "esim-pdp-authentication-failure",
                            "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
                            "title": (
                                "eSIM 提示 PDP 认证失败：6 步排查",
                                "eSIM PDP authentication failure: six checks",
                            ),
                            "desc": ("有信号却连不上数据 →", "Signal but no data →"),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源与参考", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-technical-specification-v2-6-1",
                            "kicker": ("GSMA", "GSMA"),
                            "title": ("SGP.22 RSP Technical Specification v2.6.1", "SGP.22 RSP Technical Specification v2.6.1"),
                            "desc": (
                                "状态码表（5.2.6、5.6.1 表 37、5.6.2 表 40、5.6.3 表 43、5.8.1 表 48a）、安装结果（2.5.6）与激活码格式（4.1）。",
                                "Status codes (5.2.6, 5.6.1 table 37, 5.6.2 table 40, 5.6.3 table 43, 5.8.1 table 48a), "
                                "installation results (2.5.6) and the activation code format (4.1).",
                            ),
                        },
                        {
                            "href": "https://www.gsma.com/solutions-and-impact/technologies/esim/wp-content/uploads/2024/08/A-guide-to-eSIM-Architectures.pdf",
                            "kicker": ("GSMA", "GSMA"),
                            "title": ("A guide to eSIM Architectures", "A guide to eSIM Architectures"),
                            "desc": (
                                "消费级 eSIM 架构中 SM-DP+、LPA、SM-DS 的分工与扫码下载流程。",
                                "The roles of SM-DP+, LPA and SM-DS in consumer eSIM, and the QR download flow.",
                            ),
                        },
                        {
                            "href": "https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/net/SocketTimeoutException.html",
                            "kicker": ("Oracle", "Oracle"),
                            "title": ("SocketTimeoutException (Java SE 21)", "SocketTimeoutException (Java SE 21)"),
                            "desc": (
                                "定义：套接字读取或接受连接时发生超时。",
                                "Definition: a timeout on a socket read or accept.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/118669",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("在 iPhone 上设置 eSIM", "Set up eSIM on iPhone"),
                            "desc": (
                                "扫码、长按二维码与手动输入详细信息，iPhone 可装 8 个或更多 eSIM。",
                                "QR codes, touch and hold, Enter Details Manually, and eight or more eSIMs.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/en-us/102478",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("如果你无法在 iPhone 上设置 eSIM", "If you can't set up an eSIM on your iPhone"),
                            "desc": (
                                "飞行模式、开关线路、重启、运营商设置更新与要准备的信息。",
                                "Airplane mode, the line toggle, restarting, carrier settings and what to have ready.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/102421",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("如何在 iPhone 或 iPad 上抹掉 eSIM", "How to erase an eSIM"),
                            "desc": (
                                "不要把抹掉 eSIM 当作排障步骤，抹掉后需联系运营商获取新的。",
                                "Do not erase an eSIM to troubleshoot; a new one must come from the carrier.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/109316",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("如何解锁 iPhone 以便与其他运营商配合使用", "How to unlock your iPhone"),
                            "desc": (
                                "运营商锁的查看位置与 SIM 不受支持的提示原文。",
                                "Where Carrier Lock is shown and the unsupported SIM alert.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/108914",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("如果 iPhone 显示无效 SIM 卡或无 SIM 卡", "If you see Invalid SIM or No SIM"),
                            "desc": ("有效套餐、无锁、重启与联系运营商。", "Active plan, unlocking, restarting and the carrier."),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/118227",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("出国旅行时在 iPhone 上使用 eSIM", "Use eSIM while traveling internationally"),
                            "desc": (
                                "无锁要求，以及大陆运营商 eSIM 的设备限制。",
                                "The unlock requirement and the limit on mainland China carrier eSIMs.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/pixelphone/answer/16115470?hl=en",
                            "kicker": ("Pixel 帮助", "Pixel Help"),
                            "title": ("Set up a new eSIM", "Set up a new eSIM"),
                            "desc": ("从设置添加 eSIM 的路径。", "Adding an eSIM from Settings."),
                        },
                        {
                            "href": "https://support.google.com/pixelphone/answer/7107188?hl=en",
                            "kicker": ("Pixel 帮助", "Pixel Help"),
                            "title": ("Use your Pixel phone with any mobile carrier", "Use your Pixel phone with any mobile carrier"),
                            "desc": (
                                "锁卡期限、解锁后的报错提示与刷新 SIM 状态的步骤。",
                                "SIM-lock terms, post-unlock alerts and how to refresh the SIM status.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/pixelphone/answer/10402530?hl=en",
                            "kicker": ("Pixel 帮助", "Pixel Help"),
                            "title": ("Find your IMEI and other Pixel phone ID numbers", "Find your IMEI and other Pixel phone ID numbers"),
                            "desc": ("EID 的查看位置。", "Where to find the EID."),
                        },
                        {
                            "href": "https://www.samsung.com/ru/support/mobile-devices/an-error-appears-when-adding-esim-on-samsung-galaxy",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("添加 eSIM 时出现错误怎么办（俄语）", "Errors when adding an eSIM (Russian)"),
                            "desc": (
                                "存储已满、已在其他设备使用、二维码过期三种提示与 EID 位置。",
                                "Memory full, in use on another device, expired QR code, and where the EID is.",
                            ),
                        },
                        {
                            "href": "https://www.samsung.com/ae/support/mobile-devices/what-is-the-maximum-number-of-esim-profiles-for-my-galaxy-device/",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("What is the maximum number of eSIM profiles", "What is the maximum number of eSIM profiles"),
                            "desc": (
                                "最多 20 个配置文件，实际数量受芯片容量限制。",
                                "Up to 20 profiles, limited in practice by chip memory.",
                            ),
                        },
                        {
                            "href": "https://www.samsung.com/sg/support/mobile-devices/galaxy-esim-and-supported-network-carriers/",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("Galaxy eSIM and supported network carriers", "Galaxy eSIM and supported network carriers"),
                            "desc": ("扫码与手动输入激活码的路径。", "Scanning a QR code and entering a code by hand."),
                        },
                        {
                            "href": "https://www.samsung.com.cn/support/mobile-devices/how-to-use-esim-on-a-samsung-galaxy-device-in-mainland-china/",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("如何在中国大陆的三星 Galaxy 手机上使用 eSIM", "Using eSIM on a Galaxy in mainland China"),
                            "desc": (
                                "国行最多 2 个 eSIM 与配置文件的下载地区限制。",
                                "Two eSIMs at most on mainland models, and where profiles can be downloaded.",
                            ),
                        },
                        {
                            "href": "https://www.samsung.com/ae/support/mobile-devices/what-to-do-if-galaxy-phone-has-network-lock-issue/",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("Why is my Galaxy phone network locked?", "Why is my Galaxy phone network locked?"),
                            "desc": ("网络锁的原因与向原运营商申请解锁。", "Why phones are locked and getting an unlock code."),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看 eSIM 专题全部在效优惠", "All live eSIM deals"),
        "deal": ("eSIM 条目", "eSIM entries"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}


# ---------------------------------------------------------------- 常青指南页：公开 eSIM 测试二维码（2026-12-07）
# 文章式指南（layout=prose）：用途 → BetterRoaming 明文码（官方支持页，2026-12-07 读取）→ Maya MWC 2026 活动码
# （官方页只有二维码图形，archive 2026-06-09 存档；明文由本站从发行方二维码解出，待核实）→ 只有一台手机怎么装
# （Apple 118669：iOS 17.4+ 长按浏览器里的二维码、手动输入；三星 SG：Enter activation code）→ 提醒与待核实 →
# 站内相关 → 来源。两张二维码 PNG 由本站用 python qrcode 按明文生成并解码核对，不用用户截图。
# 相册识别二维码 Apple/Google 官方页均未写，标待核实。用户给的 BetterRoaming 码（…EARDCMRCPU）官方页上没有，不用。
GUIDE_ESIM_TEST_QR: dict = {
    "slug": "free-test-esim-qr-codes",
    "topic": ("eSIM 流量", "eSIM data"),
    "layout": "prose",
    "cat": "esim",
    "icon": "esim",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "h1": (
        "公开的 eSIM 测试二维码：先确认手机能不能下载 eSIM",
        "Public Test eSIM QR Codes: Check Whether Your Phone Can Download an eSIM",
    ),
    "seo_title": (
        "免费 eSIM 测试二维码：检查手机能否下载 eSIM · 羊毛情报局",
        "Free Test eSIM QR Codes to Check Your Phone",
    ),
    "desc": (
        "买的 eSIM 装不上，是手机的问题还是码的问题？用发行方公开的测试二维码（BetterRoaming、Maya）扫一次就能分开。"
        "附明文激活码、只有一台手机时的安装办法，以及测完要删的提醒。",
        "Is it the phone or the code? Scan a public test eSIM QR code from BetterRoaming or Maya to find out. "
        "Includes text codes and single-phone steps.",
    ),
    "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
    "crumb": ("公开 eSIM 测试二维码", "Test eSIM QR codes"),
    "lead": (
        "eSIM 装不上时，最难分清的是：手机本身下载不了配置文件，还是这张码有问题。办法是换一张已知能用的码试一次。"
        "下面两张是发行方公开发布的 eSIM 二维码，扫码能装上，说明手机的 eSIM 下载功能正常，问题多半在原来那张码或它的商家。",
        "When an eSIM will not install, the hard part is telling whether the phone cannot download profiles or the "
        "code is at fault. The fix is to try a code known to work. The two below were published by their issuers; "
        "if one installs, your phone's eSIM download works and the problem most likely lies with the original code "
        "or its seller.",
    ),
    "read_note": (
        "BetterRoaming 支持页、Maya 活动页存档与 Apple、三星官方帮助页，2026-12-07 读取；未写明的标待核实。",
        "BetterRoaming's support page, an archive of Maya's event page and Apple and Samsung help pages, read 7 Dec "
        "2026; anything not stated there is marked unverified.",
    ),
    "meta_note": ("发行方公开码与官方帮助页", "Issuer-published codes and official help pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("测试手机能否下载 eSIM", "Testing whether a phone can download an eSIM"),
    "card": {
        "icon": "esim",
        "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
        "title": ("公开 eSIM 测试二维码：先测手机能不能装", "Test eSIM QR codes: check your phone first"),
        "desc": (
            "BetterRoaming 与 Maya 公开码、单机安装办法 →",
            "BetterRoaming and Maya codes, single-phone steps →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "In short"),
            "h2": ("先说结论", "In short"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("能装上", "It installs"),
                            "v": (
                                "手机的 eSIM 下载功能正常。回头找原来那张码的商家，带上报错原文和 EID。",
                                "The phone can download eSIMs. Go back to the seller of the original code with the "
                                "exact error and your EID.",
                            ),
                        },
                        {
                            "k": ("两张都装不上", "Neither installs"),
                            "v": (
                                "先排除网络和存储空间，再看手机是否有网络锁、是否支持 eSIM。测试码本身也可能已下线，"
                                "所以装不上不能直接断定是手机坏了。",
                                "Rule out the network and storage first, then check for a carrier lock and eSIM "
                                "support. A test code can also go offline, so a failure does not by itself prove the "
                                "phone is at fault.",
                            ),
                        },
                        {
                            "k": ("测完", "Afterwards"),
                            "v": (
                                "测试 eSIM 会占一个位置，确认结果后删掉。",
                                "A test eSIM takes up a slot; delete it once you have your answer.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "betterroaming",
            "short": ("BetterRoaming", "BetterRoaming"),
            "h2": ("BetterRoaming：官方支持页公开的明文激活码", "BetterRoaming: a text code on its support page"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "BetterRoaming 在「My QR code isn't working」支持页上写出了手动安装用的 SM-DP+ 地址和激活码。下面的二维码"
                        "由本站按这段明文生成，内容与官方给 Android 填写的完整激活码一致。",
                        "BetterRoaming lists the SM-DP+ address and activation code for manual setup on its \"My QR code "
                        "isn't working\" support page. The QR code below was generated by us from that text and matches "
                        "the full activation code the page gives for Android.",
                    ),
                },
                {
                    "t": "img",
                    "src": "/assets/guides/uploads/esim-test-qr-betterroaming.png",
                    "w": 370,
                    "h": 370,
                    "alt": (
                        "BetterRoaming eSIM 测试二维码，内容为 LPA:1$smdp.io$QR-G-5C-KR-1PCDWP9",
                        "BetterRoaming test eSIM QR code encoding LPA:1$smdp.io$QR-G-5C-KR-1PCDWP9",
                    ),
                    "caption": (
                        "本站按 BetterRoaming 支持页明文生成的二维码。",
                        "QR code generated by us from the text on BetterRoaming's support page.",
                    ),
                },
                {
                    "t": "answer",
                    "rows": [
                        {"k": ("SM-DP+ 地址", "SM-DP+ address"), "v": ("smdp.io", "smdp.io")},
                        {"k": ("激活码", "Activation code"), "v": ("QR-G-5C-KR-1PCDWP9", "QR-G-5C-KR-1PCDWP9")},
                        {
                            "k": ("完整激活码", "Full activation code"),
                            "v": ("LPA:1$smdp.io$QR-G-5C-KR-1PCDWP9", "LPA:1$smdp.io$QR-G-5C-KR-1PCDWP9"),
                        },
                    ],
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("官方页写明的", "What the page says"),
                            "text": (
                                "同一时间只能装一张 BetterRoaming eSIM，重复扫码会看到「Unable to Activate eSIM」，要先删掉已装的；"
                                "安装需要稳定的网络，最好用 Wi-Fi；手机要无锁；装好后会收到短信，链接用来订购漫游套餐。",
                                "Only one BetterRoaming eSIM can be installed at a time, and scanning again shows \"Unable "
                                "to Activate eSIM\" until the old one is deleted; installing needs a stable connection, "
                                "ideally Wi-Fi; the phone must be unlocked; after installing you get a text with a link "
                                "to book a roaming package.",
                            ),
                        },
                        {
                            "b": ("页面没写的", "What it does not say"),
                            "text": (
                                "装好后是否自带流量、这段码会公开多久，页面都没写（待核实）。本文只用它测试手机能否下载 eSIM。",
                                "Whether the installed eSIM includes any data, and how long the code will stay public, "
                                "are not stated (unverified). Here it is only used to test whether a phone can download "
                                "an eSIM.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "maya",
            "short": ("Maya", "Maya"),
            "h2": ("Maya：MWC 2026 活动页上的二维码", "Maya: the QR code from its MWC 2026 page"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "Maya Mobile 为 MWC 2026 做过一个活动页，标题是「Power your MWC26 experience instantly with Maya」。"
                        "按 2026 年 6 月 9 日的存档，页面写的是 15GB 流量、7 天有效、50 多个国家可用。页面上的码只有二维码图形，"
                        "没有明文；原站目前打不开。",
                        "Maya Mobile ran an MWC 2026 page titled \"Power your MWC26 experience instantly with Maya\". An "
                        "archive from 9 June 2026 shows 15GB of data, 7-day validity and 50+ countries. The code appeared "
                        "only as a QR image with no text, and the live page no longer loads.",
                    ),
                },
                {
                    "t": "img",
                    "src": "/assets/guides/uploads/esim-test-qr-maya.png",
                    "w": 410,
                    "h": 410,
                    "alt": (
                        "Maya eSIM 测试二维码，内容为 LPA:1$consumer.e-sim.global$VPWAKDZRFPKIQGJUBBGZRNSX",
                        "Maya test eSIM QR code encoding LPA:1$consumer.e-sim.global$VPWAKDZRFPKIQGJUBBGZRNSX",
                    ),
                    "caption": (
                        "本站按解出的明文重新生成的二维码。来源：发行方公开二维码，官方页未见明文，待核实。",
                        "QR code regenerated by us from the decoded text. Source: the issuer's public QR code; no text "
                        "version on the official page, unverified.",
                    ),
                },
                {
                    "t": "answer",
                    "rows": [
                        {"k": ("SM-DP+ 地址", "SM-DP+ address"), "v": ("consumer.e-sim.global", "consumer.e-sim.global")},
                        {
                            "k": ("激活码", "Activation code"),
                            "v": ("VPWAKDZRFPKIQGJUBBGZRNSX", "VPWAKDZRFPKIQGJUBBGZRNSX"),
                        },
                        {
                            "k": ("完整激活码", "Full activation code"),
                            "v": (
                                "LPA:1$consumer.e-sim.global$VPWAKDZRFPKIQGJUBBGZRNSX",
                                "LPA:1$consumer.e-sim.global$VPWAKDZRFPKIQGJUBBGZRNSX",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "title": ("活动码可能已失效", "An event code may have expired"),
                    "text": (
                        "这是一次活动的码。现在还能不能装、装上后还给不给流量，都待核实；装不上时先试 BetterRoaming 那张。",
                        "This code came from a one-off event. Whether it still installs, and whether it still carries "
                        "data, is unverified; if it fails, try the BetterRoaming code first.",
                    ),
                },
            ],
        },
        {
            "key": "single",
            "short": ("只有一台手机", "One phone only"),
            "h2": ("只有一台手机时怎么扫", "If you only have one phone"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "二维码就显示在要装 eSIM 的这台手机上时，相机扫不到自己的屏幕。官方写明的办法有两种。",
                        "When the QR code is on the same phone you want to install it on, the camera cannot scan its own "
                        "screen. The makers document two ways round this.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("iPhone：长按二维码", "iPhone: touch and hold the QR code"),
                            "text": (
                                "Apple：iOS 17.4 或更高版本，在默认邮件 App 或浏览器里收到的二维码，长按后轻点「添加 eSIM」。"
                                "用浏览器打开本页，长按上面的二维码图片即可。",
                                "Apple: on iOS 17.4 or later, touch and hold a QR code shown in the default Mail app or a "
                                "browser, then tap Add eSIM. Open this page in a browser and touch and hold the QR image "
                                "above.",
                            ),
                        },
                        {
                            "b": ("iPhone：手动输入", "iPhone: enter it manually"),
                            "text": (
                                "设置 > 蜂窝网络 > 添加蜂窝网络套餐，轻点屏幕底部的「手动输入详细信息」，填上面的 SM-DP+ 地址和激活码。",
                                "Settings > Cellular > Add Cellular Plan, tap Enter Details Manually at the bottom, and "
                                "type the SM-DP+ address and activation code above.",
                            ),
                        },
                        {
                            "b": ("三星：输入激活码", "Samsung: enter the activation code"),
                            "text": (
                                "Settings > Connections > SIM manager > Add eSIM > Scan QR code，再点 Enter activation code，"
                                "填上面的完整激活码。",
                                "Settings > Connections > SIM manager > Add eSIM > Scan QR code, then Enter activation code "
                                "and type the full activation code above.",
                            ),
                        },
                        {
                            "b": ("从相册识别", "Scanning from the photo library"),
                            "text": (
                                "把二维码截图后从相册识别，Apple 和 Google 的官方帮助页都没有写到，能否用于添加 eSIM 待核实。",
                                "Saving the QR code as a screenshot and reading it from the photo library is not covered "
                                "on Apple's or Google's help pages; whether it can add an eSIM is unverified.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("占位置", "It takes a slot"),
                            "text": (
                                "每张测试 eSIM 都会占用一个 eSIM 位置。三星说明实际能装多少由芯片容量决定，国行 Galaxy 最多 2 个；"
                                "测完删掉，别让它挤掉正式要用的那张。",
                                "Each test eSIM uses a slot. Samsung says chip capacity sets the real limit, and Galaxy "
                                "phones bought in mainland China hold at most 2; delete it after testing so it does not "
                                "crowd out the one you need.",
                            ),
                        },
                        {
                            "b": ("可能失效", "It may stop working"),
                            "text": (
                                "公开码可能随时下线、额度用完，或受地区、机型限制，装不上时不能单凭这一次就判定手机有问题。",
                                "Public codes can go offline, run out, or be limited by region or device, so one failed "
                                "attempt does not prove the phone is faulty.",
                            ),
                        },
                        {
                            "b": ("只用来测试", "Testing only"),
                            "text": (
                                "这两张码只用来确认手机能否下载 eSIM，不是推荐购买任何套餐。",
                                "These codes are only for checking whether the phone can download an eSIM, not a "
                                "recommendation to buy a plan.",
                            ),
                        },
                        {
                            "b": ("来路不明的码别扫", "Do not scan unknown codes"),
                            "text": (
                                "只扫发行方或商家给的码。本文两张码的来源都写在上面，Maya 那张的明文未在官方页核到。",
                                "Only scan codes from the issuer or your seller. The source of each code is given above; "
                                "the Maya code's text could not be confirmed on an official page.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "测试码装上了、能上网，正式那张却提示 PDP 认证失败，看 PDP 那篇；扫码报 Reason Code 3.8 或 Read timed out，"
                        "看报错全解；想找还在送流量的免费 eSIM，看站内的免费 eSIM 盘点。",
                        "If the test code works but your real eSIM shows PDP authentication failure, see the PDP guide. "
                        "If scanning reports Reason Code 3.8 or Read timed out, see the activation errors guide. For free "
                        "eSIMs that still include data, see our free eSIM roundup.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "esim-pdp-authentication-failure",
                            "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
                            "title": (
                                "eSIM 提示 PDP 认证失败：6 步排查",
                                "eSIM PDP authentication failure: six checks",
                            ),
                            "desc": ("有信号却连不上数据 →", "Signal but no data →"),
                        },
                        {
                            "kind": "guide",
                            "slug": "fix-esim-activation-errors-3-8-timeout",
                            "kicker": ("eSIM 排障", "ESIM TROUBLESHOOTING"),
                            "title": (
                                "eSIM 激活失败报错全解：3.8、超时、空间不足",
                                "eSIM activation errors: 3.8, timeouts, full eUICC",
                            ),
                            "desc": ("SGP.22 状态码对照与逐条处理 →", "SGP.22 status codes and what to do for each →"),
                        },
                        {
                            "kind": "guide",
                            "slug": "free-esim-trials",
                            "kicker": ("eSIM 指南", "ESIM GUIDE"),
                            "title": (
                                "2026 免费 eSIM 盘点：常青免费流量怎么领、代价是什么",
                                "Best free eSIM trials in 2026: what you get and what it costs",
                            ),
                            "desc": ("各家免费额度与门槛 →", "Free allowances and conditions →"),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源与参考", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://www.betterroaming.com/support/my-qr-code-isn-t-working-smartphone/",
                            "kicker": ("BetterRoaming", "BetterRoaming"),
                            "title": ("My QR code isn't working", "My QR code isn't working"),
                            "desc": (
                                "手动安装用的 SM-DP+ 地址与激活码、一次只能装一张、需无锁与稳定网络。",
                                "The SM-DP+ address and code for manual setup, one eSIM at a time, unlock and network "
                                "requirements.",
                            ),
                        },
                        {
                            "href": "https://web.archive.org/web/20260609201813/https://mwc-2026.maya.net/",
                            "kicker": ("Maya Mobile（存档）", "Maya Mobile (archive)"),
                            "title": (
                                "Power your MWC26 experience instantly with Maya",
                                "Power your MWC26 experience instantly with Maya",
                            ),
                            "desc": (
                                "2026-06-09 存档：15GB、7 天、50 多个国家；码只有二维码图形。",
                                "Archived 9 June 2026: 15GB, 7 days, 50+ countries; code shown only as a QR image.",
                            ),
                        },
                        {
                            "href": "https://support.apple.com/zh-cn/118669",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": ("在 iPhone 上设置 eSIM", "Set up eSIM on iPhone"),
                            "desc": (
                                "iOS 17.4 起长按邮件或浏览器里的二维码，以及手动输入详细信息。",
                                "Touch and hold a QR code in Mail or a browser on iOS 17.4+, and manual entry.",
                            ),
                        },
                        {
                            "href": "https://www.samsung.com/sg/support/mobile-devices/galaxy-esim-and-supported-network-carriers/",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("Galaxy eSIM and supported network carriers", "Galaxy eSIM and supported network carriers"),
                            "desc": ("扫码与手动输入激活码的路径。", "Scanning a QR code and entering a code by hand."),
                        },
                        {
                            "href": "https://www.samsung.com/ae/support/mobile-devices/what-is-the-maximum-number-of-esim-profiles-for-my-galaxy-device/",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("What is the maximum number of eSIM profiles", "What is the maximum number of eSIM profiles"),
                            "desc": (
                                "最多 20 个配置文件，实际数量受芯片容量限制。",
                                "Up to 20 profiles, limited in practice by chip memory.",
                            ),
                        },
                        {
                            "href": "https://www.samsung.com.cn/support/mobile-devices/how-to-use-esim-on-a-samsung-galaxy-device-in-mainland-china/",
                            "kicker": ("三星官网", "Samsung"),
                            "title": ("如何在中国大陆的三星 Galaxy 手机上使用 eSIM", "Using eSIM on a Galaxy in mainland China"),
                            "desc": ("国行最多 2 个 eSIM。", "Two eSIMs at most on mainland models."),
                        },
                        {
                            "href": "https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-technical-specification-v2-6-1",
                            "kicker": ("GSMA", "GSMA"),
                            "title": ("SGP.22 RSP Technical Specification v2.6.1", "SGP.22 RSP Technical Specification v2.6.1"),
                            "desc": (
                                "激活码格式（第 4.1 节）：1$SM-DP+ 地址$Matching ID，二维码前加 LPA:。",
                                "Activation code format (section 4.1): 1$SM-DP+ address$Matching ID, with LPA: in QR codes.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看 eSIM 专题全部在效优惠", "All live eSIM deals"),
        "deal": ("eSIM 条目", "eSIM entries"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}


# ---------------------------------------------------------------- 常青指南页：Google AI 提示地区不可用（2026-12-07）
# 文章式指南（layout=prose）：结论 → 三个「地区」各管什么 → 怎么查 → 服务条款国家怎么定、怎么申请更正 →
# Google Play 国家怎么改 → 各服务的地区名单 → 提醒与待核实 → 站内相关 → 来源。事实只取 Google 官方页（2026-12-07 实读）：
# Google 隐私权与条款 FAQ（账号为何关联地区、新建账号按创建地、满一年按常用地、搬家约一年更新、VPN 等原因、
# 更正表单）、Google 服务条款（国家/地区版本）、Google Play 帮助 7431675（首次设定及每次更改间隔至少 90 天、须身在
# 新国家并有当地付款方式、家庭组不能改、余额/积分/订阅的去向、最长 48 小时）、Gemini 帮助（网页版可用地区、登录
# 要求、Google AI 方案可用地区）、Google One 帮助（AI Plus 须为可用地区居民、出境或用不受支持的 VPN 时功能可能不可用、
# 学生优惠排除香港/澳门/突尼斯）、Google AI Studio 可用地区与排障页（须身处支持地区、403 原因）。
# 用户草稿里的「每 12 个月改一次」已过时（官方现为 90 天）；「几天到两周生效」「ToS 国家最常拦截 AI」
# 「新注册账号立即绑定」等无官方出处，删去或标待核实。不写节点 / 换 IP / 新号建议，不放 FAQPage。
GUIDE_GOOGLE_AI_REGION: dict = {
    "slug": "google-ai-region-not-available",
    "topic": ("AI 订阅", "AI plans"),
    "layout": "prose",
    "cat": "ai",
    "icon": "ai",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "h1": (
        "Google AI 提示地区不可用：分清所在地、服务条款国家与 Google Play 国家",
        "Google AI \"Not Available in Your Country\": Location, Terms Country and Play Country",
    ),
    "seo_title": (
        "Google AI 地区不可用：三种地区怎么查 · 羊毛情报局",
        "Google AI Not Available in Your Country? Three Settings",
    ),
    "desc": (
        "Gemini、Google AI 方案或 AI Studio 提示所在国家/地区不可用时，涉及三样东西：你当前所在的位置、Google 账号"
        "关联的服务条款国家、Google Play 国家。本文按 Google 官方页面写清三者各管什么、怎么查、怎么申请更正，以及"
        "Play 国家 90 天才能改一次的限制。",
        "Gemini, Google AI plans or AI Studio not available? Three settings are involved: your location, your account's "
        "terms country and your Play country. How to check each.",
    ),
    "kicker": ("AI 订阅 · 地区", "AI PLANS · REGION"),
    "crumb": ("Google AI 地区不可用", "Google AI region not available"),
    "lead": (
        "订 Google AI Pro、打开 Gemini 或 Google AI Studio 时看到「所在国家/地区不可用」，很多人第一反应是查网络。"
        "其实 Google 账号身上至少挂着三样和地区有关的设置：你此刻所在的位置、账号关联的服务条款国家、Google Play "
        "国家。它们互不联动，改了一个不会带动另外两个。下面先讲清各自管什么，再讲怎么查、哪些能按官方流程更正。",
        "When Google AI Pro, Gemini or Google AI Studio says it isn't available in your country, most people look at "
        "their connection first. A Google Account actually carries at least three region settings: where you are "
        "right now, the country your account is associated with in the Terms of Service, and your Google Play "
        "country. They don't move together, and changing one leaves the other two alone. This page covers what each "
        "one controls, how to check it, and which ones Google lets you correct.",
    ),
    "read_note": (
        "Google 隐私权与条款、Google Play、Gemini、Google One 与 Google AI Studio 官方页面，2026-12-07 读取；未写明的"
        "标待核实。",
        "Google's official Privacy & Terms, Google Play, Gemini, Google One and Google AI Studio pages, read 7 Dec "
        "2026; anything not stated there is marked unverified.",
    ),
    "meta_note": ("Google 官方页面", "Google official pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Google 账号关联地区与 Google AI 服务可用性", "Google Account region and Google AI availability"),
    "card": {
        "icon": "ai",
        "kicker": ("AI 订阅排障", "AI PLANS TROUBLESHOOTING"),
        "title": (
            "Google AI 地区不可用：三种地区怎么分",
            "Google AI not available: three region settings",
        ),
        "desc": (
            "所在地、服务条款国家、Play 国家各管什么、怎么查 →",
            "Location, terms country and Play country, and how to check →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：三个地区互不联动", "The short answer: three settings that don't move together"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("是什么", "What it is"),
                            "v": (
                                "Google 会看你所在的位置、账号关联的服务条款国家和 Google Play 国家；三者各管一摊，"
                                "具体哪项服务看哪一个，Google 没有公开完整对照。",
                                "Google looks at where you are, the country tied to your account in its Terms of "
                                "Service, and your Google Play country. Each covers different things, and Google "
                                "doesn't publish a full map of which service checks which.",
                            ),
                        },
                        {
                            "k": ("先查", "Check first"),
                            "v": (
                                "登录后打开 Google 服务条款页，看「国家/地区版本」；再对照这项服务的官方可用地区名单。",
                                "Sign in and open Google's Terms of Service to read the Country version line, then "
                                "compare it with the service's official list of available countries.",
                            ),
                        },
                        {
                            "k": ("能改什么", "What you can change"),
                            "v": (
                                "服务条款国家与实际居住地不符时，可提交 Google 的更正申请；Google Play 国家须人在当地、"
                                "有当地付款方式，且每次更改至少间隔 90 天。",
                                "If the terms country doesn't match where you live, you can ask Google to correct "
                                "it. A Play country change needs you to be there with a local payment method, and "
                                "changes must be at least 90 days apart.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "layers",
            "short": ("三种地区", "Three settings"),
            "h2": ("三种「地区」各管什么", "What each region setting controls"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("你当前所在的位置", "Where you are right now"),
                            "text": (
                                "Google AI Studio 的说明写明须身处支持的国家或地区；Google One 也提醒，只在部分国家提供"
                                "的功能，出境旅行或使用不受支持的 VPN 时可能用不了。未登录时，服务条款的国家/地区版本"
                                "同样按你使用服务时所在的地点确定。",
                                "Google AI Studio says you must be located in a supported region. Google One warns "
                                "that features offered only in some countries may not work if you travel abroad or "
                                "use an unsupported VPN. When you are signed out, the Terms of Service country "
                                "version is also set by where you are using Google services.",
                            ),
                        },
                        {
                            "b": ("服务条款国家（账号关联地区）", "Terms of Service country (account region)"),
                            "text": (
                                "Google 用它决定由哪家关联公司向你提供服务并处理你的信息、适用哪个版本的条款，以及当地"
                                "的区域性要求。一般而言，欧洲经济区和瑞士由 Google Ireland Limited 提供，其他地区由 "
                                "Google LLC 提供。",
                                "Google uses it to decide which affiliate provides the services and processes your "
                                "information, which version of the terms applies, and which region-specific "
                                "requirements apply. Generally that's Google Ireland Limited for the European "
                                "Economic Area and Switzerland, and Google LLC everywhere else.",
                            ),
                        },
                        {
                            "b": ("Google Play 国家", "Google Play country"),
                            "text": (
                                "决定你在 Play 商店和应用里看到的内容；Google Play 余额、Play 积分和通过 Play 付费的订阅"
                                "都挂在这个国家的付款资料下。",
                                "It decides what you see in the Play Store and in apps. Your Google Play balance, "
                                "Play Points and subscriptions paid through Play sit under that country's payments "
                                "profile.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("改 Play 国家不等于改账号地区", "Changing Play country isn't changing the account region"),
                    "text": (
                        "Google Play 国家和服务条款国家是两套设置，官方帮助页分开写，更改方式也不同。",
                        "Your Google Play country and your Terms of Service country are separate settings. Google "
                        "documents them on different pages, and they change in different ways.",
                    ),
                },
            ],
        },
        {
            "key": "check",
            "short": ("怎么查", "How to check"),
            "h2": ("怎么查自己的三个地区", "How to check all three"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("服务条款国家", "Terms of Service country"),
                            "text": (
                                "登录要查的那个账号，打开 policies.google.com/terms，页面顶部「国家/地区版本」后面写的"
                                "就是账号关联的国家或地区。同时登录多个账号时，先确认当前是哪一个。",
                                "Sign in to the account, open policies.google.com/terms and read the Country "
                                "version line near the top. If several accounts are signed in, make sure the right "
                                "one is active.",
                            ),
                        },
                        {
                            "b": ("Google Play 国家", "Google Play country"),
                            "text": (
                                "安卓手机打开 Play 商店，右上角头像 > 设置 > 常规 > 帐号和设备偏好设置 > 国家/地区和"
                                "个人资料（中文菜单名以手机实际显示为准）。",
                                "On Android, open the Play Store, tap your profile icon, then Settings > General > "
                                "Account and device preferences > Country and profiles.",
                            ),
                        },
                        {
                            "b": ("付款资料国家", "Payments profile country"),
                            "text": (
                                "电脑登录 payments.google.com，进入设置，在「付款资料」下看国家/地区；Google Play 帮助"
                                "说这里显示的就是当前的 Play 国家。",
                                "Sign in at payments.google.com, open Settings and find Country/Region under "
                                "Payments profile. Google Play Help says this shows your current Play country.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "tos",
            "short": ("服务条款国家", "Terms country"),
            "h2": ("服务条款国家怎么定、怎么申请更正", "How the terms country is set, and how to correct it"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("新账号", "New accounts"),
                            "text": (
                                "按创建 Google 账号时所在的地区关联。",
                                "Associated with the region where the account was created.",
                            ),
                        },
                        {
                            "b": ("满一年的账号", "Accounts a year or older"),
                            "text": (
                                "按你通常使用 Google 服务的地区，一般是过去一年里待得最久的地方。经常出差旅行一般不影响；"
                                "搬到新地区后，大约要一年才会更新。",
                                "Based on where you usually use Google services, typically where you spent the most "
                                "time in the past year. Frequent travel generally doesn't change it; after a move it "
                                "can take about a year to update.",
                            ),
                        },
                        {
                            "b": ("为什么会和居住地不一致", "Why it can differ from where you live"),
                            "text": (
                                "Google 列出的原因包括：工作地和居住地不同、装了 VPN 掩盖 IP 地址、住在边境附近。",
                                "Google lists a different country of work and residence, a VPN masking your IP "
                                "address, or living near a border.",
                            ),
                        },
                        {
                            "b": ("申请更正", "Asking for a correction"),
                            "text": (
                                "如果不同意账号关联的地区，可以登录后通过隐私权与条款 FAQ 里的链接（policies.google.com/"
                                "country-association-form）提交更改请求。官方页面没有写审核要多久、需要什么材料，也没有"
                                "承诺一定通过（待核实）。",
                                "If you disagree with your account's region, sign in and submit a request through "
                                "the link in the Privacy & Terms FAQ (policies.google.com/country-association-form). "
                                "Google doesn't say how long review takes, what evidence it wants, or that requests "
                                "will be approved (unverified).",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("这是更正，不是自选", "It's a correction, not a choice"),
                    "text": (
                        "Google 的说法是「如果关联地区与你的居住地不符」，表单用来纠正错误，不是随意挑一个服务更多的国家。",
                        "Google frames it around a region that doesn't match where you live. The form is for "
                        "fixing a mistake, not for picking a country with more features.",
                    ),
                },
            ],
        },
        {
            "key": "play",
            "short": ("Play 国家", "Play country"),
            "h2": ("Google Play 国家怎么改、改了会怎样", "Changing your Google Play country, and what happens"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("前提", "Requirements"),
                            "text": (
                                "要设新的国家或地区，你必须身在当地，并有该国家或地区的付款方式。",
                                "To set up a new country or region, you must be in that location and have a payment "
                                "method from there.",
                            ),
                        },
                        {
                            "b": ("90 天间隔", "90-day wait"),
                            "text": (
                                "首次设定 Play 国家后至少等 90 天才能更改，之后每次更改也至少间隔 90 天，部分情况还有额外"
                                "限制。（常见说法「一年只能改一次」是旧规则。）",
                                "After first setting your Play country you must wait at least 90 days to change it, "
                                "and at least 90 days between later changes; extra restrictions can apply. (The "
                                "once-a-year rule you may have read is out of date.)",
                            ),
                        },
                        {
                            "b": ("家庭组", "Family groups"),
                            "text": (
                                "Google 家庭组成员不能更改 Play 国家，要先退出家庭组；家庭组管理员要先删除家庭组。",
                                "Members of a Google family group can't change their Play country and must leave "
                                "the group first; a family manager must delete the group.",
                            ),
                        },
                        {
                            "b": ("余额、积分与订阅", "Balance, points and subscriptions"),
                            "text": (
                                "旧国家的 Play 余额留在旧国家，改回去才能用；Play 积分清零、等级不继承；现有订阅仍挂在旧"
                                "付款资料上，要在新国家用须先取消再重新订阅，部分订阅在新国家可能不提供。",
                                "Your old country's Play balance stays there and works again only if you switch "
                                "back; Play Points are lost and your level doesn't carry over; existing "
                                "subscriptions stay on the old payments profile, so you cancel and resubscribe to use "
                                "them in the new country, and some may not be offered there.",
                            ),
                        },
                        {
                            "b": ("生效时间", "How long it takes"),
                            "text": ("资料更新最长可能要 48 小时。", "The profile can take up to 48 hours to update."),
                        },
                    ],
                },
            ],
        },
        {
            "key": "lists",
            "short": ("各服务名单", "Service lists"),
            "h2": ("各项服务的可用地区要分开看", "Each service has its own country list"),
            "lead": (
                "以下名单取自各服务的官方页面（2026-12-07 读取），会随时调整，以页面为准。",
                "These lists come from each service's official page (read 7 Dec 2026) and change over time.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("Gemini 网页版", "Gemini web app"),
                            "text": (
                                "官方写明覆盖 230 多个国家和地区，名单含香港、澳门、台湾；中国大陆标注为仅限 Workspace。"
                                "手机 App 的可用地区另有一页。个人账号须满 13 岁（或当地规定年龄）。",
                                "Google says it covers over 230 countries and territories, including Hong Kong, "
                                "Macau and Taiwan; mainland China is listed as Workspace only. The mobile app has "
                                "its own list. Personal accounts must be 13 or the local minimum age.",
                            ),
                        },
                        {
                            "b": ("Google AI Plus / Pro / Ultra", "Google AI Plus / Pro / Ultra"),
                            "text": (
                                "Gemini 帮助页分别列出三档方案的可用地区，名单含香港、澳门、台湾，不含中国大陆。AI Plus "
                                "的 Google One 帮助页写明须为可用地区的居民。从可用地区去到不可用地区时，Ultra 要回到可用"
                                "地区才能升级或使用。",
                                "Gemini Help lists the countries for each plan; the lists include Hong Kong, Macau and "
                                "Taiwan but not mainland China. Google One's AI Plus page says you must be a resident "
                                "of an available country. If you travel to a country without Ultra, you can't upgrade "
                                "or use it until you return.",
                            ),
                        },
                        {
                            "b": ("Google AI Studio 与 Gemini API", "Google AI Studio and Gemini API"),
                            "text": (
                                "有单独的可用地区名单，目前不含香港、澳门与中国大陆。打开 AI Studio 报 403 Access "
                                "Restricted 时，官方列出的原因有：所在地区不受支持或经 VPN/代理绕到不受支持的地区、账号"
                                "服务条款问题、浏览器里同时登录多个账号；另须满 18 岁。",
                                "It has its own list, which currently excludes Hong Kong, Macau and mainland China. "
                                "For a 403 Access Restricted error, Google lists an unsupported region or VPN/proxy "
                                "routing through one, a Terms of Service issue, or several accounts signed in at "
                                "once; you also need to be 18 or over.",
                            ),
                        },
                        {
                            "b": ("学生优惠", "Student offers"),
                            "text": (
                                "Google One 学生优惠要求就读院校位于 AI Plus 与 AI Pro 的可用地区，但排除香港、澳门和"
                                "突尼斯。",
                                "Google One student offers need a school in a country where AI Plus and AI Pro are "
                                "available, excluding Hong Kong, Macau and Tunisia.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("哪项服务看哪个地区", "Which service checks which setting"),
                            "text": (
                                "Google 没有公布 Gemini 或 Google AI 方案具体按所在地、服务条款国家还是 Play 国家判断"
                                "资格，网上「服务条款国家才是关键」一类说法没有官方出处，待核实。",
                                "Google doesn't say whether Gemini or the Google AI plans decide eligibility by "
                                "location, terms country or Play country. Claims that the terms country is what "
                                "matters have no official source; unverified.",
                            ),
                        },
                        {
                            "b": ("更正申请的时长", "Correction timing"),
                            "text": (
                                "提交后多久有结果、会不会要求证明材料，官方页面未写，待核实。",
                                "How long a correction takes, and whether proof is requested, isn't stated; "
                                "unverified.",
                            ),
                        },
                        {
                            "b": ("条款与当地法律", "Terms and local law"),
                            "text": (
                                "账号地区关系到适用哪国的条款与隐私规则，请按真实居住地填写，并遵守当地法律与 Google 条款。",
                                "Your account region decides which terms and privacy rules apply. Give your real "
                                "country of residence and follow local law and Google's terms.",
                            ),
                        },
                        {
                            "b": ("菜单名", "Menu names"),
                            "text": (
                                "Play 商店路径按 Google 英文帮助页写，中文系统里的显示名可能不同。",
                                "The Play Store path follows Google's English help page; names can differ by "
                                "language and app version.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "已经订了 Google AI Pro 或 Ultra，可以看看方案里每月附带的 Google Cloud 额度怎么领；想先找别家的"
                        "免费模型额度，看免费 AI API 那篇；想把 Gemini 的本机数据和云端历史清干净，看重置那篇。",
                        "If you already pay for Google AI Pro or Ultra, see how to claim the monthly Google Cloud "
                        "credit that comes with it. For free model credits elsewhere, see the free AI API guide. To "
                        "clear Gemini's app data and cloud history, see the reset guide.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "google-ai-plan-api-credits",
                            "kicker": ("AI 订阅指南", "AI PLANS HOW-TO"),
                            "title": (
                                "Google AI 订阅里藏的 API 额度：每月 $10–$100",
                                "Google AI plans' hidden API credits: $10–$100 a month",
                            ),
                            "desc": (
                                "各档金额、AI Studio 领取步骤与 12 个月到期 →",
                                "Amounts by plan, claiming in AI Studio and expiry →",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "free-ai-api-credits",
                            "kicker": ("2026 免费 AI API 额度", "2026 FREE AI API CREDITS"),
                            "title": (
                                "9 家模型与搜索 API：免卡 5 家、需卡或实名 4 家",
                                "9 APIs, with or without a card",
                            ),
                            "desc": (
                                "逐家写清额度、绑卡与有效期 →",
                                "Allowances, card checks and expiry →",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "reset-gemini-app-history",
                            "kicker": ("AI 隐私设置", "AI PRIVACY SETTINGS"),
                            "title": (
                                "重置 Gemini：本机数据、云端历史与三处遗漏",
                                "Reset Gemini: app data, history and what's left",
                            ),
                            "desc": (
                                "清除存储、删除历史、关闭 History 与保留期限 →",
                                "Clearing storage, deleting history, History off and retention →",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "google-ai-student",
                            "kicker": ("详情页", "Detail page"),
                            "title": ("Google AI 学生计划：12 个月免费", "Google AI for students: 12 months free"),
                            "desc": ("按院校所在地区区分 AI Pro 与 AI Plus。", "AI Pro or AI Plus depending on the country."),
                        },
                        {
                            "kind": "deal",
                            "id": "gemini-api-free-tier-gemini-4-live",
                            "kicker": ("详情页", "Detail page"),
                            "title": ("Gemini API 免费层", "Gemini API free tier"),
                            "desc": ("免费层可用模型；须在 AI Studio 可用地区。", "Free-tier models; needs an AI Studio region."),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源与参考", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://policies.google.com/faq",
                            "kicker": ("Google 隐私权与条款", "Google Privacy & Terms"),
                            "title": ("Why is my account associated with a region?", "Why is my account associated with a region?"),
                            "desc": (
                                "账号关联地区的用途、判定规则与更正申请入口。",
                                "What the account region is for, how it's set and where to ask for a change.",
                            ),
                        },
                        {
                            "href": "https://policies.google.com/terms",
                            "kicker": ("Google 隐私权与条款", "Google Privacy & Terms"),
                            "title": ("Google 服务条款", "Google Terms of Service"),
                            "desc": (
                                "「国家/地区版本」一行与未登录时的判定方式。",
                                "The Country version line and how it's set when signed out.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/googleplay/answer/7431675?hl=en",
                            "kicker": ("Google Play 帮助", "Google Play Help"),
                            "title": ("How to change your Google Play country", "How to change your Google Play country"),
                            "desc": (
                                "90 天间隔、当地付款方式、家庭组限制与余额、积分、订阅的去向。",
                                "The 90-day wait, local payment, family groups, and balance, points and subscriptions.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/gemini/answer/13575153?hl=en",
                            "kicker": ("Gemini 帮助", "Gemini Apps Help"),
                            "title": ("Where you can use the Gemini web app", "Where you can use the Gemini web app"),
                            "desc": ("Gemini 网页版支持的语言与国家和地区。", "Supported languages and countries for the web app."),
                        },
                        {
                            "href": "https://support.google.com/gemini/answer/13278668?hl=en",
                            "kicker": ("Gemini 帮助", "Gemini Apps Help"),
                            "title": ("What you need to sign in to Gemini Apps", "What you need to sign in to Gemini Apps"),
                            "desc": ("账号类型、年龄要求与登录失败的提示。", "Account types, age rules and sign-in errors."),
                        },
                        {
                            "href": "https://support.google.com/gemini/answer/16275805?hl=en",
                            "kicker": ("Gemini 帮助", "Gemini Apps Help"),
                            "title": ("Gemini Apps limits & feature availability", "Gemini Apps limits & feature availability"),
                            "desc": (
                                "Google AI Plus、Pro、Ultra 各自的可用地区与年龄要求。",
                                "Where Google AI Plus, Pro and Ultra are available, and age rules.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/googleone/answer/16548195?hl=en",
                            "kicker": ("Google One 帮助", "Google One Help"),
                            "title": ("Get a Google AI Plus membership", "Get a Google AI Plus membership"),
                            "desc": ("须为可用地区居民的资格要求。", "The requirement to live in an available country."),
                        },
                        {
                            "href": "https://support.google.com/googleone/answer/16105039?hl=en",
                            "kicker": ("Google One 帮助", "Google One Help"),
                            "title": ("Google One benefit restrictions", "Google One benefit restrictions"),
                            "desc": (
                                "出境旅行或使用不受支持的 VPN 时，地区限定功能可能不可用。",
                                "Country-limited features may not work abroad or over an unsupported VPN.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/googleone/answer/17422238?hl=en",
                            "kicker": ("Google One 帮助", "Google One Help"),
                            "title": ("Claim a Google One student offer", "Claim a Google One student offer"),
                            "desc": ("学生优惠的地区要求与排除地区。", "Where student offers apply and the exclusions."),
                        },
                        {
                            "href": "https://ai.google.dev/gemini-api/docs/available-regions",
                            "kicker": ("Google AI for Developers", "Google AI for Developers"),
                            "title": (
                                "Available regions for Google AI Studio and Gemini API",
                                "Available regions for Google AI Studio and Gemini API",
                            ),
                            "desc": ("AI Studio 与 Gemini API 的可用地区名单。", "Where AI Studio and the Gemini API work."),
                        },
                        {
                            "href": "https://ai.google.dev/gemini-api/docs/troubleshoot-ai-studio",
                            "kicker": ("Google AI for Developers", "Google AI for Developers"),
                            "title": ("Troubleshoot Google AI Studio", "Troubleshoot Google AI Studio"),
                            "desc": (
                                "403 Access Restricted 的原因与访问要求。",
                                "Causes of 403 Access Restricted and the access requirements.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 AI 优惠", "All AI deals"),
        "deal": ("相关详情", "Related details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}


# ---------------------------------------------------------------- 常青指南页：重置 Gemini 本机数据与云端历史（2026-12-07）
# 文章式指南（layout=prose）：结论 → 本机数据（Android 清除存储 / iPhone 删除 App 与卸载 App 的区别）→ 云端
# Gemini 历史（删除范围、关闭 History、自动删除）→ 删了历史仍保留的数据（约两个月、人工审核 3 年）→ 另外要单独
# 清的：指示（Saved info）与 Memory、公开链接、关联应用 → 提醒与待核实 → 站内相关 → 来源。事实只取官方页（2026-12-07
# 实读）：Gemini 帮助 13278892（删除/关闭 History/自动删除 3、18、36 个月；关闭后约保存两个月；删共享聊天不删公开链接）、
# Gemini Apps 隐私中心 13594961（人工审核的对话与历史分开保存最长 3 年；指示在部分地区叫 Saved info，保存到你删除为止）、
# Google 官方博客 2026-11-16（新 History 设置、关闭后约两个月、未来几周逐步推出）、Gemini 帮助 16598469（Memory 开关，
# 页面仍写旧名 Keep Activity）、16598625（Instructions for Gemini 增删、最长保留 18 个月）、13743730（公开链接）、
# 13695044（Connectors 断开）、Pixel 帮助 2840863（清除缓存 / 清除存储）、Apple 108429（卸载 App 保留文稿与数据，删除 App
# 一并删除）。草稿的「关闭后保留 72 小时」已过时，改为约两个月；Gems 删除步骤、手机 App 内历史入口未核到官方原文，不写或标待核实。
GUIDE_GEMINI_RESET: dict = {
    "slug": "reset-gemini-app-history",
    "topic": ("AI 订阅", "AI plans"),
    "layout": "prose",
    "cat": "ai",
    "icon": "ai",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "h1": (
        "彻底重置 Gemini：清本机 App 数据、删云端历史，还有三处要单独清",
        "Reset Gemini Completely: App Data, Cloud History and Three Places History Doesn't Cover",
    ),
    "seo_title": (
        "重置 Gemini：清 App 数据与云端历史 · 羊毛情报局",
        "Reset Gemini: Clear App Data and Cloud History",
    ),
    "desc": (
        "清掉 Gemini App 的本机数据不会删云端对话，删了 Gemini 历史也不会删指示、公开链接和关联应用。本文按 Google、"
        "Apple 官方帮助页写清 Android 与 iPhone 怎么清本机数据、网页端怎么删历史和关闭 History，以及关闭后对话仍约保存"
        "两个月、人工审核过的对话最长保留三年。",
        "Clearing the Gemini app doesn't delete cloud chats, and deleting history leaves instructions, public links "
        "and connected apps. What to clear, and what Google keeps.",
    ),
    "kicker": ("AI 订阅 · 隐私", "AI PLANS · PRIVACY"),
    "crumb": ("重置 Gemini 数据与历史", "Reset Gemini data and history"),
    "lead": (
        "想让 Gemini 从头开始，常见做法是清 App 缓存或重装，但那只动了手机上的一层。对话记录存在 Google 账号里，"
        "你让 Gemini 记住的指示、发出去的公开链接、连上的 Gmail 或云端硬盘，又各自单独保存。下面按本机、云端历史、"
        "其余三处的顺序走一遍，并写清删完之后 Google 还会保留什么。",
        "To give Gemini a fresh start, most people clear the app's cache or reinstall it, but that only touches the "
        "phone. Your chats live in your Google Account, and the instructions you gave Gemini, the public links you "
        "shared and the apps you connected are each stored separately. This page goes through the phone, the cloud "
        "history and those three other places in order, and says what Google still keeps afterwards.",
    ),
    "read_note": (
        "Gemini 帮助与隐私中心、Google 官方博客、Pixel 帮助与 Apple 支持页面，2026-12-07 读取；未写明的标待核实。",
        "Gemini Help and Privacy Hub, Google's official blog, Pixel Help and Apple Support, read 7 Dec 2026; anything "
        "not stated there is marked unverified.",
    ),
    "meta_note": ("Google 与 Apple 官方页面", "Google and Apple official pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Gemini 应用数据与 Gemini 历史的删除", "Deleting Gemini app data and Gemini history"),
    "card": {
        "icon": "ai",
        "kicker": ("AI 隐私设置", "AI PRIVACY SETTINGS"),
        "title": (
            "重置 Gemini：本机数据、云端历史与三处遗漏",
            "Reset Gemini: app data, history and what's left",
        ),
        "desc": (
            "清除存储、删除历史、关闭 History 与保留期限 →",
            "Clearing storage, deleting history, History off and retention →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：本机和云端要分开清", "The short answer: the phone and the cloud are separate"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("本机", "On the phone"),
                            "v": (
                                "Android 清除存储会永久删掉 App 的本机数据；iPhone 要选删除 App，卸载 App 会保留文稿与"
                                "数据。两者都不动云端对话。",
                                "On Android, Clear storage permanently deletes the app's data on the phone. On iPhone, "
                                "choose Delete App, because Offload App keeps documents and data. Neither touches "
                                "your cloud chats.",
                            ),
                        },
                        {
                            "k": ("云端", "In the cloud"),
                            "v": (
                                "在 Gemini 历史里选删除 > 全部时间；不想再保存就关闭 History。关闭后新对话仍会随账号保存"
                                "约两个月，只是不出现在历史里。",
                                "In Gemini History choose Delete > All time, and turn History off to stop saving. "
                                "With History off, new chats are still kept with your account for around two months; "
                                "they just don't appear in your history.",
                            ),
                        },
                        {
                            "k": ("别漏掉", "Don't miss"),
                            "v": (
                                "给 Gemini 的指示（部分地区叫 Saved info）、公开链接、关联应用都要各自去设置里清。",
                                "Your instructions for Gemini (Saved info in some regions), public links and "
                                "connected apps each have to be cleared in their own settings.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "device",
            "short": ("本机数据", "App data"),
            "h2": ("第一步：清手机上的 App 数据", "Step 1: clear the app's data on your phone"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("Android（Pixel 路径）", "Android (Pixel path)"),
                            "text": (
                                "设置 > 应用 > 查看全部应用 > Gemini > 存储和缓存。清除缓存只删临时数据，下次打开可能"
                                "稍慢；清除存储会永久删除这个 App 的全部数据，Google 建议先在 App 内删除。其他品牌菜单名"
                                "可能不同。",
                                "Settings > Apps > See all apps > Gemini > Storage & cache. Clear cache removes "
                                "temporary data and the app may be slower next time; Clear storage permanently "
                                "deletes all of the app's data, and Google suggests deleting inside the app first. "
                                "Other brands may name the menus differently.",
                            ),
                        },
                        {
                            "b": ("iPhone 与 iPad", "iPhone and iPad"),
                            "text": (
                                "设置 > 通用 > iPhone 储存空间 > Gemini。Apple 写明：卸载 App 只释放 App 占用的空间，保留"
                                "其文稿与数据；删除 App 会把 App 和相关数据一起删掉。要重置就选删除 App，再从 App Store 装回。",
                                "Settings > General > iPhone Storage > Gemini. Apple says Offload App frees the space "
                                "the app uses but keeps its documents and data, while Delete App removes the app and "
                                "its related data. To reset, choose Delete App and reinstall from the App Store.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("本机清完，云端还在", "Cleared on the phone, still in the cloud"),
                    "text": (
                        "Gemini 帮助写明，登录且 History 开着时，Gemini 历史存在你的 Google 账号里。重新登录后对话列表会"
                        "照样出现，要删得去第二步。",
                        "Gemini Help says that when you're signed in with History on, your Gemini history is stored "
                        "in your Google Account. Sign back in and the chats are still there; step 2 deletes them.",
                    ),
                },
            ],
        },
        {
            "key": "history",
            "short": ("云端历史", "Cloud history"),
            "h2": ("第二步：删除云端 Gemini 历史", "Step 2: delete your Gemini history in the cloud"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "电脑打开 gemini.google.com，在底部点设置 > Gemini 历史，也可以直接打开 "
                        "myactivity.google.com/product/gemini。手机浏览器打开同一个地址也能操作。",
                        "On a computer, go to gemini.google.com and click Settings > Gemini History at the bottom, "
                        "or open myactivity.google.com/product/gemini directly. The same address works in a phone "
                        "browser.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("全部删除", "Everything"),
                            "text": ("在历史上方点删除 > 全部时间。", "Above your history, click Delete > All time."),
                        },
                        {
                            "b": ("只删一段", "Part of it"),
                            "text": (
                                "删除 > 过去一小时、过去一天或自定义范围；也可以按某一天或单条删除。",
                                "Delete > Last hour, Last day or Custom range, or delete a single day or a single "
                                "item.",
                            ),
                        },
                        {
                            "b": ("Gemini Live", "Gemini Live"),
                            "text": (
                                "删除一条 Gemini Live 历史，相关的音频、转写、视频和屏幕共享会一起删除。",
                                "Deleting a Gemini Live item also deletes its audio, transcript, video and screen "
                                "shares.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "off",
            "short": ("关闭 History", "History off"),
            "h2": ("不想再保存：关闭 History 或改自动删除", "To stop saving: turn History off or change auto-delete"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "这个开关现在叫 History（Gemini 历史）。Google 在 2026-11-16 的博客里宣布新 History 设置，并说未来"
                        "几周在全球逐步推出，所以部分账号和帮助页仍显示旧名「Keep Activity」（保留活动记录）。",
                        "The switch is now called History (Gemini History). Google announced the new History setting "
                        "on its blog on 16 November 2026 and said it would roll out globally over the coming weeks, so "
                        "some accounts and help pages still show the old name, Keep Activity.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("关闭", "Turn it off"),
                            "text": (
                                "在 Gemini 历史页顶部点开启 > 关闭，或关闭并删除历史。年满 18 岁的账号默认开启。",
                                "On the Gemini History page, click On near the top, then Turn off or Turn off and "
                                "delete history. It's on by default if you're 18 or over.",
                            ),
                        },
                        {
                            "b": ("自动删除", "Auto-delete"),
                            "text": (
                                "默认自动删除 18 个月以前的历史，可改为 3 个月或 36 个月，或不自动删除。",
                                "History older than 18 months is deleted by default; you can change it to 3 or 36 "
                                "months, or turn auto-delete off.",
                            ),
                        },
                        {
                            "b": ("关闭后的代价", "What you lose"),
                            "text": (
                                "History 关闭时，只有设备辅助、Gemini Notebook、信息、电话、WhatsApp 这几个应用可用；"
                                "Memory 也需要 History 开着；Google One 页面写明指派 Tasks 也须开启 History。",
                                "With History off, only Device assistance, Gemini Notebook, Messages, Phone and "
                                "WhatsApp are available as apps; Memory needs History on, and Google One says Tasks "
                                "in Gemini need it too.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "kept",
            "short": ("删后仍保留", "What's kept"),
            "h2": ("删了、关了，Google 仍会保留什么", "What Google keeps even after you delete or turn off"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("关闭后约两个月", "Around two months with History off"),
                            "text": (
                                "History 关闭时，对话仍随账号保存约两个月，用于提供服务、处理反馈和安全保护，不会出现在"
                                "Gemini 历史里。（早先说法是 72 小时，已按官方新规更新。）",
                                "With History off, chats are still saved with your account for around two months to "
                                "provide the service, process feedback and keep things safe, without appearing in "
                                "Gemini History. (The older 72-hour figure is out of date.)",
                            ),
                        },
                        {
                            "b": ("人工审核过的对话最长 3 年", "Up to three years for reviewed chats"),
                            "text": (
                                "隐私中心写明：经人工审核的对话及相关数据（如语言、设备类型、位置信息或反馈）不会因删除"
                                "历史而删除，与账号断开后最长保留三年。",
                                "The Privacy Hub says chats reviewed by human reviewers, with related data such as "
                                "language, device type, location info or feedback, aren't deleted when you delete "
                                "your history; they're kept, separated from your account, for up to three years.",
                            ),
                        },
                        {
                            "b": ("工作或学校账号", "Work or school accounts"),
                            "text": (
                                "由 Google Workspace 管理员控制 Gemini 历史设置，你可能改不了保留期限。",
                                "Your Google Workspace administrator controls Gemini History settings, and you may "
                                "not be able to change retention.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "extra",
            "short": ("三处单独清", "Three more places"),
            "h2": ("第三步：删历史不会顺带清掉的三处", "Step 3: three places history deletion doesn't cover"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("指示（Saved info）与 Memory", "Instructions (Saved info) and Memory"),
                            "text": (
                                "隐私中心说，给 Gemini 的指示在部分地区叫 Saved info，会一直保存到你删除为止。网页端菜单 > "
                                "设置 > Personal Intelligence > Instructions for Gemini，逐条点更多 > 删除，或在顶部整体关闭；"
                                "同一页可关闭 Memory。Gemini 记住的事实来自过往对话，要删得把相关对话从历史里删掉。",
                                "The Privacy Hub says your instructions for Gemini, called Saved info in some regions, "
                                "stay saved until you delete them. On the web: Menu > Settings > Personal "
                                "Intelligence > Instructions for Gemini, then More > Delete on each, or turn them off "
                                "at the top; Memory has its own switch there. Facts Gemini remembers come from past "
                                "chats, so delete those chats from your history.",
                            ),
                        },
                        {
                            "b": ("公开链接", "Public links"),
                            "text": (
                                "删除共享过的聊天不会删除它的公开链接。gemini.google.com 底部设置 > 你的公开链接，可逐条删或"
                                "点删除所有链接；删除后打开链接会提示聊天已不存在，但你在第三方网站发过的帖子、别人继续过"
                                "的聊天不受影响。",
                                "Deleting a shared chat doesn't delete its public link. At the bottom of "
                                "gemini.google.com, open Settings > Your public links and delete them one by one or "
                                "with Delete all links. The link then says the chat no longer exists, but posts on "
                                "other sites and chats others continued aren't affected.",
                            ),
                        },
                        {
                            "b": ("关联应用", "Connected apps"),
                            "text": (
                                "gemini.google.com 侧栏点 Customize（找不到就先点更多）> Connectors，找到应用后点更多选项 > "
                                "Disconnect。断开只停止 Gemini 访问，不删除这些应用自己保存的活动记录。",
                                "In the gemini.google.com sidebar, click Customize (or More first) > Connectors, then "
                                "More options > Disconnect on the app. Disconnecting stops Gemini's access; it doesn't "
                                "delete activity those services keep themselves.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("名称在过渡期", "Names are changing"),
                            "text": (
                                "History、Keep Activity、Saved info、Instructions for Gemini 在不同账号和地区显示不一，以你"
                                "页面上的实际名称为准。",
                                "History, Keep Activity, Saved info and Instructions for Gemini show differently by "
                                "account and region; go by what your screen says.",
                            ),
                        },
                        {
                            "b": ("手机 App 内的入口", "Paths inside the mobile app"),
                            "text": (
                                "本文的历史与公开链接路径按网页端官方说明写；手机 App 里的对应入口官方页未逐一写明，待核实。",
                                "History and public link paths here follow Google's web instructions; the matching "
                                "paths in the mobile app aren't all documented (unverified).",
                            ),
                        },
                        {
                            "b": ("Gems", "Gems"),
                            "text": (
                                "隐私中心把 Gems 里的指示列为单独的数据，删除历史是否连带删除、具体删除步骤，本文未核到官方"
                                "原文，待核实。",
                                "The Privacy Hub lists instructions in Gems as separate data; whether deleting history "
                                "removes them, and the exact steps, weren't confirmed in an official page "
                                "(unverified).",
                            ),
                        },
                        {
                            "b": ("重置不改地区", "A reset doesn't change your region"),
                            "text": (
                                "清数据和删历史不会改变账号关联的国家或地区；提示地区不可用要看下面那篇地区指南。",
                                "Clearing data and history doesn't change your account's country; for a "
                                "not-available message, see the region guide below.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "如果你是因为提示所在国家/地区不可用才想重置，先看地区那篇，弄清是哪一种地区在起作用。",
                        "If you're resetting because Gemini says it isn't available in your country, read the "
                        "region guide first to see which setting is involved.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "google-ai-region-not-available",
                            "kicker": ("AI 订阅排障", "AI PLANS TROUBLESHOOTING"),
                            "title": (
                                "Google AI 地区不可用：三种地区怎么分",
                                "Google AI not available: three region settings",
                            ),
                            "desc": (
                                "所在地、服务条款国家、Play 国家各管什么、怎么查 →",
                                "Location, terms country and Play country, and how to check →",
                            ),
                        },
                        {
                            "kind": "deal",
                            "id": "gemini-tasks-free-jpkr",
                            "kicker": ("详情页", "Detail page"),
                            "title": (
                                "Gemini「Tasks」免费开放（需开启 History）",
                                "Tasks in Gemini, now free (needs History on)",
                            ),
                            "desc": (
                                "开放地区、免费档模型与使用方式。",
                                "Where it's open, the free model and how to use it.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源与参考", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://support.google.com/gemini/answer/13278892?hl=en",
                            "kicker": ("Gemini 帮助", "Gemini Apps Help"),
                            "title": ("Manage & delete your history in Gemini Apps", "Manage & delete your history in Gemini Apps"),
                            "desc": (
                                "删除范围、关闭 History、约两个月保存与自动删除选项。",
                                "Deletion options, turning History off, the two-month window and auto-delete.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/gemini/answer/13594961?hl=en",
                            "kicker": ("Gemini 隐私中心", "Gemini Apps Privacy Hub"),
                            "title": ("Gemini Apps Privacy Hub", "Gemini Apps Privacy Hub"),
                            "desc": (
                                "人工审核对话最长保留 3 年、指示（Saved info）与 Memory 的说明。",
                                "Three-year retention for reviewed chats, instructions (Saved info) and Memory.",
                            ),
                        },
                        {
                            "href": "https://blog.google/innovation-and-ai/products/gemini-app/updated-controls/",
                            "kicker": ("Google 官方博客", "Google blog"),
                            "title": ("We're updating controls in the Gemini app", "We're updating controls in the Gemini app"),
                            "desc": (
                                "2026-11-16：新 History 设置、关闭后约保存两个月、逐步推出。",
                                "16 Nov 2026: the new History setting, two months with it off, gradual rollout.",
                            ),
                        },
                        {
                            "href": "https://support.google.com/gemini/answer/16598469?hl=en",
                            "kicker": ("Gemini 帮助", "Gemini Apps Help"),
                            "title": (
                                "Get personalization with memory of your past Gemini chats",
                                "Get personalization with memory of your past Gemini chats",
                            ),
                            "desc": ("Memory 开关与删除记住的内容。", "The Memory switch and deleting what it remembers."),
                        },
                        {
                            "href": "https://support.google.com/gemini/answer/16598625?hl=en",
                            "kicker": ("Gemini 帮助", "Gemini Apps Help"),
                            "title": (
                                "Manage what Gemini remembers about you and customize responses",
                                "Manage what Gemini remembers about you and customize responses",
                            ),
                            "desc": ("Instructions for Gemini 的查看、编辑与删除。", "Viewing, editing and deleting your instructions."),
                        },
                        {
                            "href": "https://support.google.com/gemini/answer/13743730?hl=en",
                            "kicker": ("Gemini 帮助", "Gemini Apps Help"),
                            "title": ("Share your chats from Gemini Apps", "Share your chats from Gemini Apps"),
                            "desc": ("删除公开链接与删除后的效果。", "Deleting public links and what that does."),
                        },
                        {
                            "href": "https://support.google.com/gemini/answer/13695044?hl=en",
                            "kicker": ("Gemini 帮助", "Gemini Apps Help"),
                            "title": ("Use & manage Connected Apps in Gemini", "Use & manage Connected Apps in Gemini"),
                            "desc": ("在 Connectors 里断开应用。", "Disconnecting apps under Connectors."),
                        },
                        {
                            "href": "https://support.google.com/googleone/answer/16105039?hl=en",
                            "kicker": ("Google One 帮助", "Google One Help"),
                            "title": ("Google One benefit restrictions", "Google One benefit restrictions"),
                            "desc": ("Tasks in Gemini 须开启 History。", "Tasks in Gemini need History on."),
                        },
                        {
                            "href": "https://support.google.com/pixelphone/answer/2840863?hl=en",
                            "kicker": ("Pixel 帮助", "Pixel Help"),
                            "title": ("Free up space on a Pixel phone", "Free up space on a Pixel phone"),
                            "desc": ("清除缓存与清除存储的区别和路径。", "Clear cache versus Clear storage, and where they are."),
                        },
                        {
                            "href": "https://support.apple.com/en-us/108429",
                            "kicker": ("Apple 支持", "Apple Support"),
                            "title": (
                                "How to check the storage on your iPhone and iPad",
                                "How to check the storage on your iPhone and iPad",
                            ),
                            "desc": ("卸载 App 与删除 App 的区别。", "Offload App versus Delete App."),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 AI 优惠", "All AI deals"),
        "deal": ("相关详情", "Related details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}


# ---------------------------------------------------------------- 常青指南页：Claude Code 用量限制（2026-12-07）
# 文章式指南（layout=prose）：结论 → 各档方案（Free/Pro/Max/Ultra）→ 5 小时限额怎么算 → 每周限额（固定时间重置，
# 非滚动）→ 撞限额时（wrap-up、可选做法、API Key 环境变量的坑）→ 省用量（/clear、/compact、/usage、/model、
# permissions.deny）→ 提醒与待核实 → 站内相关 → 来源。事实只取 Anthropic 官方页（2026-12-07 实读）：support.claude.com
# 11145838（Pro/Max/Ultra 用 Claude Code、限额共享、wrap-up、撞限额选项、ANTHROPIC_API_KEY）、11647753（5 小时从第一条
# 消息起算、每周固定时间重置、Settings > Usage）、8325606（Pro）、11049741（Max 5x、仅月付）、17728952（Ultra 10x/周、
# 验证账号无 5 小时限额、仅月付）、claude.com/pricing（Pro $17/月年付即 $200 预付或 $20 月付、Free 无 Claude Code、
# Max Fable 最多占每周限额一半）、code.claude.com/docs costs（/usage、/clear、/compact、/model）与 settings
# （permissions.deny 的 Read 规则）。草稿的 .claudeignore（非官方功能）、「每周滚动上限」（官方为固定时间）、
# 「省 2–3 倍」、API 档 RPM/TPM 描述、点名第三方编码工具等均删去。
GUIDE_CLAUDE_CODE_LIMITS: dict = {
    "slug": "claude-code-usage-limits",
    "topic": ("AI 订阅", "AI plans"),
    "layout": "prose",
    "cat": "ai",
    "icon": "ai",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "h1": (
        "Claude Code 用量限制：5 小时限额、每周限额怎么算，撞上了怎么办",
        "Claude Code Usage Limits: How the 5-Hour and Weekly Limits Work, and What to Do",
    ),
    "seo_title": (
        "Claude Code 用量限制：5 小时与每周 · 羊毛情报局",
        "Claude Code Usage Limits: 5-Hour and Weekly, Explained",
    ),
    "desc": (
        "Claude Code 和 Claude 网页、桌面、手机端共用同一套用量限制：Pro 与 Max 有 5 小时限额和每周限额，Ultra 验证"
        "账号没有 5 小时限额。本文按 Anthropic 官方帮助页写清各档倍数与价格、两种限额何时重置、撞限额后的选项，以及"
        "官方文档里的省用量做法。",
        "Claude Code shares usage limits with Claude. Pro and Max have a 5-hour and a weekly limit; verified Ultra has "
        "no 5-hour limit. Resets, options and saving usage.",
    ),
    "kicker": ("AI 订阅 · 用量", "AI PLANS · USAGE"),
    "crumb": ("Claude Code 用量限制", "Claude Code usage limits"),
    "lead": (
        "用 Claude Code 改到一半弹出用量上限，是订阅用户最常遇到的打断。弄清三件事就不容易被打个措手不及：Claude Code "
        "和 Claude 聊天共用一份额度；Pro 和 Max 同时有 5 小时与每周两层限额；每周限额在账号固定的时间点重置，不是"
        "从你开始用的那一刻往后滚动。下面按 Anthropic 官方页面逐条说明。",
        "Hitting a usage limit halfway through a Claude Code task is the most common interruption for subscribers. "
        "Three facts help: Claude Code and Claude chat draw on the same allowance; Pro and Max have both a 5-hour and "
        "a weekly limit; and the weekly limit resets at a fixed time assigned to your account, not on a rolling "
        "basis from when you started. The details below come from Anthropic's own pages.",
    ),
    "read_note": (
        "Claude 帮助中心、claude.com 定价页与 Claude Code 官方文档，2026-12-07 读取；未写明的标待核实。",
        "Claude Help Center, the claude.com pricing page and the Claude Code docs, read 7 Dec 2026; anything not "
        "stated there is marked unverified.",
    ),
    "meta_note": ("Anthropic 官方页面", "Anthropic official pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Claude Code 订阅用量限制", "Claude Code subscription usage limits"),
    "card": {
        "icon": "ai",
        "kicker": ("AI 编程工具", "AI CODING TOOLS"),
        "title": (
            "Claude Code 用量限制：5 小时与每周怎么算",
            "Claude Code limits: 5-hour and weekly",
        ),
        "desc": (
            "各档倍数、重置时间、撞限额后的选项与省用量 →",
            "Plan multiples, reset times, options and saving usage →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：一份额度，两层限额", "The short answer: one allowance, two limits"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("共用", "Shared"),
                            "v": (
                                "Claude 网页、桌面、手机端和 Claude Code（含 IDE 插件）的用量都算进同一套限额。",
                                "Usage in Claude on the web, desktop and mobile and in Claude Code, IDE extensions "
                                "included, counts against the same limits.",
                            ),
                        },
                        {
                            "k": ("两层", "Two limits"),
                            "v": (
                                "5 小时限额从你发出第一条消息起算、5 小时后整额恢复；每周限额在账号固定的日期和时间重置。"
                                "Ultra 验证账号没有 5 小时限额。",
                                "The 5-hour limit starts with your first message and resets in full five hours "
                                "later; the weekly limit resets at a fixed day and time assigned to your account. "
                                "Verified Ultra accounts have no 5-hour limit.",
                            ),
                        },
                        {
                            "k": ("在哪看", "Where to check"),
                            "v": (
                                "claude.ai 的 Settings > Usage 显示本轮已用和下次重置时间；Claude Code 里可以用 /usage。",
                                "Settings > Usage on claude.ai shows the current session and the next reset; in "
                                "Claude Code, use /usage.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "plans",
            "short": ("各档方案", "By plan"),
            "h2": ("各档方案的用量与价格", "Usage and price by plan"),
            "lead": (
                "价格为 claude.com 定价页的美元网页订阅价，手机应用内价格可能不同；Anthropic 不公布固定条数，只给相对 Pro 的倍数。",
                "Prices are US web prices from claude.com; in-app prices can differ. Anthropic gives multiples of Pro "
                "rather than fixed message counts.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("Free（$0）", "Free ($0)"),
                            "text": (
                                "每 5 小时和每周都有限额；定价页的 Free 档不含 Claude Code。",
                                "Limited usage every five hours and every week; the Free plan on the pricing page "
                                "doesn't include Claude Code.",
                            ),
                        },
                        {
                            "b": ("Pro（$20/月，年付折合 $17/月）", "Pro ($20 a month, or $17 a month billed yearly)"),
                            "text": (
                                "年付一次付 $200。有 5 小时限额和覆盖所有模型的每周限额；Fable 要用 usage credits 付费。",
                                "The annual plan is $200 billed up front. It has a 5-hour limit and a weekly limit "
                                "across all models; Fable is paid with usage credits.",
                            ),
                        },
                        {
                            "b": ("Max（$100/月）", "Max ($100 a month)"),
                            "text": (
                                "每 5 小时和每周都是 Pro 的 5 倍，只能按月付。另有单独的 Fable 每周限额（定价页写明 Fable "
                                "最多占每周限额的一半）。",
                                "Five times Pro every five hours and every week, monthly billing only. There's a "
                                "separate weekly Fable limit (the pricing page says Fable can use up to half your "
                                "weekly limit).",
                            ),
                        },
                        {
                            "b": ("Ultra（$200/月）", "Ultra ($200 a month)"),
                            "text": (
                                "每周是 Pro 的 10 倍，只能按月付；原 Max 20x 已改名 Ultra。验证过的账号没有 5 小时限额，"
                                "未验证前适用临时限额；同样有单独的 Fable 每周限额。",
                                "Ten times Pro every week, monthly billing only; Max 20x is now called Ultra. "
                                "Verified accounts have no 5-hour limit, and a temporary limit applies until "
                                "verification; there's also a separate weekly Fable limit.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("Ultra 是否已验证", "Is your Ultra account verified?"),
                    "text": (
                        "Anthropic 按账号和付款记录等自动验证，无需手动操作；打开 Settings > Usage，看不到 Current "
                        "session 进度条就说明已验证。结账时验证手机号是另一回事，不会解除临时限额。",
                        "Anthropic verifies accounts automatically using factors like account and payment history. "
                        "Open Settings > Usage: if there's no Current session bar, you're verified. Verifying a phone "
                        "number at checkout is separate and doesn't lift the temporary limit.",
                    ),
                },
            ],
        },
        {
            "key": "five",
            "short": ("5 小时限额", "5-hour limit"),
            "h2": ("5 小时限额怎么算", "How the 5-hour limit works"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("起点", "When it starts"),
                            "text": (
                                "从你发出第一条消息开始计时，5 小时后整额恢复；中途用完，就等到恢复时间再用。",
                                "The period starts when you send your first message and resets in full five hours "
                                "later. If you run out sooner, you wait until it resets.",
                            ),
                        },
                        {
                            "b": ("什么影响消耗", "What uses it up"),
                            "text": (
                                "官方列出的因素有：对话长度和复杂度、用到的功能、所选模型和 effort 档位；附件越长、当前对话"
                                "越长，能发的消息越少。",
                                "Anthropic lists conversation length and complexity, the features you use, the model "
                                "and the effort level; longer attachments and longer conversations mean fewer "
                                "messages.",
                            ),
                        },
                        {
                            "b": ("换模型无效", "Switching models doesn't help"),
                            "text": (
                                "Claude Code 文档写明，订阅的会话和每周额度跨所有模型共用，撞限额后用 /model 换模型恢复不了。",
                                "The Claude Code docs say the session and weekly windows are shared across all "
                                "models, so /model won't restore access after a limit.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "weekly",
            "short": ("每周限额", "Weekly limit"),
            "h2": ("每周限额：固定时间重置，不是滚动", "The weekly limit resets at a fixed time, not on a rolling basis"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "每周限额覆盖所有模型，在分配给你账号的固定时间每周重置一次。重置的星期几和时间不随你何时开始使用、"
                        "何时开始订阅而变化，每个周期都给满额。下次重置时间在 Settings > Usage 里看。",
                        "The weekly limit covers all models and resets once a week at a fixed time assigned to your "
                        "account. The day and time don't change with when you start using Claude or when your "
                        "subscription began, and you get the full allowance each cycle. Settings > Usage shows the "
                        "next reset.",
                    ),
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("聊天也在花同一份", "Chat spends the same allowance"),
                    "text": (
                        "在网页端跑长对话、长任务，同样会减少这一周留给 Claude Code 的余量。Anthropic 也保留按容量调整限额、"
                        "另设每周或每月上限的权利。",
                        "Long chats and tasks on the web reduce what's left for Claude Code that week. Anthropic also "
                        "reserves the right to adjust limits for capacity, including extra weekly or monthly caps.",
                    ),
                },
            ],
        },
        {
            "key": "hit",
            "short": ("撞限额时", "At the limit"),
            "h2": ("撞到限额时会发生什么、能怎么办", "What happens at the limit, and your options"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("收尾额度", "Wrap-up allowance"),
                            "text": (
                                "回答写到一半撞上 5 小时限额时，Claude Code 可能显示「Usage limit reached · wrapping up」，"
                                "把当前这一步做完；这部分很小、有上限，并计入每周限额。Pro 每个每周周期最多一次，Max 每次"
                                "撞 5 小时限额都可能触发。该功能逐步推出。",
                                "If you hit the 5-hour limit mid-response, Claude Code may show \"Usage limit "
                                "reached · wrapping up\" and finish the step in progress. The allowance is small, "
                                "capped and counts toward your weekly limit. On Pro it applies up to once per weekly "
                                "period; on Max it can apply each time you hit a 5-hour limit. It's rolling out "
                                "gradually.",
                            ),
                        },
                        {
                            "b": ("开 usage credits", "Turn on usage credits"),
                            "text": (
                                "Pro、Max、Ultra 都可以开启 usage credits，在限额之后继续用，按量另计费；在 Claude Code 里运行 "
                                "/usage-credits 会打开 claude.ai 的 Settings > Usage。",
                                "Pro, Max and Ultra can turn on usage credits to keep working past the limit at extra "
                                "cost; /usage-credits in Claude Code opens Settings > Usage on claude.ai.",
                            ),
                        },
                        {
                            "b": ("改用 Console API", "Use the Console API"),
                            "text": (
                                "官方列出的另一种做法是切到 Claude Console 账号购买 API 额度，按标准 API 费率计费。注意 Max 和 "
                                "Ultra 附送的每月 API 额度不能用在 Claude Code 或 Claude 应用里。",
                                "Another option Anthropic lists is switching to a Claude Console account and buying "
                                "API credits at standard API rates. The monthly API credits that come with Max and "
                                "Ultra can't be used in Claude Code or the Claude apps.",
                            ),
                        },
                        {
                            "b": ("升级或等待", "Upgrade or wait"),
                            "text": (
                                "经常撞限额可以考虑升级（Pro 到 Max、Max 到 Ultra），或者等限额重置。",
                                "If you hit limits often, consider upgrading (Pro to Max, Max to Ultra), or wait for "
                                "the reset.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("检查 ANTHROPIC_API_KEY", "Check ANTHROPIC_API_KEY"),
                    "text": (
                        "系统里设了 ANTHROPIC_API_KEY 环境变量时，Claude Code 会用这个 Key 认证，产生 API 费用，而不是用订阅"
                        "额度。想留在订阅额度内，遇到 API 额度选项时拒绝，并用 /status 查看剩余额度。",
                        "If the ANTHROPIC_API_KEY environment variable is set, Claude Code authenticates with that key "
                        "and you're billed for API usage instead of using your subscription. To stay within the plan, "
                        "decline the API credit option and check what's left with /status.",
                    ),
                },
            ],
        },
        {
            "key": "save",
            "short": ("省用量", "Save usage"),
            "h2": ("Claude Code 官方文档里的省用量做法", "Ways to save usage from the Claude Code docs"),
            "lead": (
                "Claude Code 文档说，token 消耗随上下文大小增加；以下做法都出自官方文档。",
                "The Claude Code docs say token use grows with context size; each of these comes from the official "
                "docs.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("换任务就 /clear", "Use /clear between tasks"),
                            "text": (
                                "切到不相关的工作时用 /clear 重新开始，旧上下文会在之后每条消息里白白消耗 token；想回头找，先 "
                                "/rename 再清，之后用 /resume。",
                                "Start fresh with /clear when you switch to unrelated work, since stale context costs "
                                "tokens on every later message. Use /rename first so you can come back with /resume.",
                            ),
                        },
                        {
                            "b": ("/compact 带上指示", "/compact with instructions"),
                            "text": (
                                "/compact 后面写明要保留什么，例如只保留代码示例和 API 用法；也可以在项目 CLAUDE.md 里写压缩"
                                "说明。",
                                "Add what to keep after /compact, such as code samples and API usage, or put "
                                "compaction instructions in your project's CLAUDE.md.",
                            ),
                        },
                        {
                            "b": ("用 /usage 找大头", "Find the big users with /usage"),
                            "text": (
                                "订阅用户在 /usage 里能看到技能、子代理、插件、MCP 服务器各占多少，以及逐条建议。",
                                "On a subscription, /usage shows how much skills, subagents, plugins and MCP servers "
                                "account for, with suggested changes.",
                            ),
                        },
                        {
                            "b": ("按任务选模型", "Pick the model for the task"),
                            "text": (
                                "文档建议大多数编码任务用 Sonnet，复杂架构和多步推理再用 Opus，用 /model 随时切换。",
                                "The docs suggest Sonnet for most coding and Opus for complex architecture or "
                                "multi-step reasoning; switch with /model.",
                            ),
                        },
                        {
                            "b": ("不让它读的文件用 deny 规则", "Block files with deny rules"),
                            "text": (
                                "Claude Code 没有官方的 .claudeignore；官方方式是在 settings.json 的 permissions.deny 里写 "
                                "Read 规则，例如 Read(./.env)。这首先是权限控制，能否明显省用量官方没写（待核实）。",
                                "Claude Code has no official .claudeignore. The documented way is a Read rule under "
                                "permissions.deny in settings.json, such as Read(./.env). It's a permission control "
                                "first; the docs don't say how much usage it saves (unverified).",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("具体条数", "Exact message counts"),
                            "text": (
                                "Anthropic 不公布每档能发多少条或能跑多久，只给倍数；网上的具体数字都不是官方口径。",
                                "Anthropic doesn't publish message counts or hours per plan, only multiples; specific "
                                "numbers you see elsewhere aren't official.",
                            ),
                        },
                        {
                            "b": ("限额会调整", "Limits can change"),
                            "text": (
                                "官方写明可能按容量调整限额、不保证不中断服务，价格和方案也可能变化，以官方页面为准。",
                                "Anthropic says it may adjust limits for capacity and doesn't guarantee uninterrupted "
                                "service; prices and plans can change too.",
                            ),
                        },
                        {
                            "b": ("团队与企业版", "Team and Enterprise"),
                            "text": (
                                "本文只讲个人 Pro、Max、Ultra；Team 和 Enterprise 的规则见官方另一篇帮助文章。",
                                "This page covers individual Pro, Max and Ultra plans; Team and Enterprise have their "
                                "own help article.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "Max、Ultra 每月附送的 API 额度不能用在 Claude Code 里，但可以绑 Console 组织另作他用，详见条目页。"
                        "想在额度之外找免费模型，看站内的免费 AI API 与 OpenCode 两篇。",
                        "The monthly API credits on Max and Ultra can't be used in Claude Code but can go to a Console "
                        "organization; see the entry. For free models beyond your plan, see the free AI API and "
                        "OpenCode guides.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "claude-max-monthly-api-credits",
                            "kicker": ("详情页", "Detail page"),
                            "title": (
                                "Claude Max/Ultra 每月送 API 额度",
                                "Claude Max/Ultra monthly API credits",
                            ),
                            "desc": ("各档金额与绑定 Console 组织的方法。", "Amounts by plan and linking a Console organization."),
                        },
                        {
                            "kind": "guide",
                            "slug": "free-ai-api-credits",
                            "kicker": ("2026 免费 AI API 额度", "2026 FREE AI API CREDITS"),
                            "title": (
                                "9 家模型与搜索 API：免卡 5 家、需卡或实名 4 家",
                                "9 APIs, with or without a card",
                            ),
                            "desc": ("逐家写清额度、绑卡与有效期 →", "Allowances, card checks and expiry →"),
                        },
                        {
                            "kind": "guide",
                            "slug": "opencode-free-models",
                            "kicker": ("OpenCode 免费模型指南", "OPENCODE FREE MODELS"),
                            "title": ("内置限免、免费 API 与本地模型怎么选", "Built-in, free APIs or local models"),
                            "desc": ("各平台免费额度与速率限制 →", "Free allowances and rate limits →"),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源与参考", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://support.claude.com/en/articles/11145838",
                            "kicker": ("Claude 帮助中心", "Claude Help Center"),
                            "title": (
                                "Use Claude Code with your Pro, Max, or Ultra plan",
                                "Use Claude Code with your Pro, Max, or Ultra plan",
                            ),
                            "desc": (
                                "限额共享、收尾额度、撞限额后的选项与 ANTHROPIC_API_KEY。",
                                "Shared limits, the wrap-up allowance, options at the limit and ANTHROPIC_API_KEY.",
                            ),
                        },
                        {
                            "href": "https://support.claude.com/en/articles/11647753",
                            "kicker": ("Claude 帮助中心", "Claude Help Center"),
                            "title": ("How do usage and length limits work?", "How do usage and length limits work?"),
                            "desc": (
                                "5 小时限额的起算、每周固定时间重置与影响消耗的因素。",
                                "When the 5-hour limit starts, the fixed weekly reset and what affects usage.",
                            ),
                        },
                        {
                            "href": "https://support.claude.com/en/articles/8325606",
                            "kicker": ("Claude 帮助中心", "Claude Help Center"),
                            "title": ("What is the Pro plan?", "What is the Pro plan?"),
                            "desc": ("Pro 的价格、年付与限额。", "Pro pricing, annual billing and limits."),
                        },
                        {
                            "href": "https://support.claude.com/en/articles/11049741",
                            "kicker": ("Claude 帮助中心", "Claude Help Center"),
                            "title": ("What is the Max plan?", "What is the Max plan?"),
                            "desc": ("Max 的 5 倍用量、Fable 每周限额与仅月付。", "Max's 5x usage, weekly Fable limit and monthly billing."),
                        },
                        {
                            "href": "https://support.claude.com/en/articles/17728952",
                            "kicker": ("Claude 帮助中心", "Claude Help Center"),
                            "title": ("What is the Ultra plan?", "What is the Ultra plan?"),
                            "desc": ("Ultra 的 10 倍每周用量、验证账号与临时限额。", "Ultra's 10x weekly usage, verified accounts and temporary limits."),
                        },
                        {
                            "href": "https://claude.com/pricing",
                            "kicker": ("Claude 定价", "Claude pricing"),
                            "title": ("Plans & pricing", "Plans & pricing"),
                            "desc": ("各档价格、年付 $200 与 Free 档包含的功能。", "Prices, the $200 annual plan and what Free includes."),
                        },
                        {
                            "href": "https://code.claude.com/docs/en/costs",
                            "kicker": ("Claude Code 文档", "Claude Code docs"),
                            "title": ("Manage costs effectively", "Manage costs effectively"),
                            "desc": ("/usage、/clear、/compact、/model 与 usage credits。", "/usage, /clear, /compact, /model and usage credits."),
                        },
                        {
                            "href": "https://code.claude.com/docs/en/settings",
                            "kicker": ("Claude Code 文档", "Claude Code docs"),
                            "title": ("Settings files and precedence", "Settings files and precedence"),
                            "desc": ("settings.json 位置与 permissions.deny 的 Read 规则示例。", "Where settings.json lives and a permissions.deny Read example."),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 AI 优惠", "All AI deals"),
        "deal": ("相关详情", "Related details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}


# ---------------------------------------------------------------- 常青指南页：Wise 账号被停用或转账被卡（2026-12-07）
# 文章式指南（layout=prose）：结论 → 先分清是哪种情况（转账检查 / 账号受限 / 即将关闭 / 已关闭）→ 转账卡在检查 →
# 账号被关闭：申诉与退款 → 正式投诉 → 各地区争议处理机构（只列 Wise 投诉页写明的）→ 提醒与待核实 → 站内相关 → 来源。
# 事实只取 Wise 官方帮助中心（2026-12-07 实读）：2977963（转账额外检查通常 2–10 个工作日）、2977962（转账中途验证
# 5–14 个工作日）、2976418 与 2978019（资金来源文件）、1e5Yyfl91yUaDNGkBNcEhw（账号受限，客服不能解除或加速）、
# 79g7y7uV8hVCfPoORho7LM（即将关闭：通常 90 天转出，巴西 30 天）、2961844（已关闭：取消待处理转账、退款时长、不告知原因）、
# 4iI8qrjPXnkWFgg0tNhPvY（申诉材料）、2235393（投诉 1 个工作日确认、15 个日历日最终答复，各地区争议机构与期限）。
# 草稿表格里香港一行（海关/消委会）Wise 投诉页未列，删去；日本按 Wise 页写 JPSA 与东京三家律师会 ADR；
# 「15–35」只按 Wise 原文写英国（15 个日历日→35 个日历日）与欧洲经济区（15 个工作日，可再延 35 个工作日）。
# 「2–10 个工作日」仅用于 Wise 写明的转账额外检查，不套用到封号申诉。不写换号/代理等绕行建议。
GUIDE_WISE_DEACTIVATED: dict = {
    "slug": "wise-account-deactivated",
    "topic": ("银行与汇款", "Banking"),
    "layout": "prose",
    "cat": "bank",
    "icon": "bank",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "h1": (
        "Wise 账号被停用或转账被卡：先分清情况，再申诉、退款、投诉",
        "Wise Account Deactivated or Transfer Held: Appeal, Refund and Complain in the Right Order",
    ),
    "seo_title": (
        "Wise 账号被停用、转账被卡怎么办 · 羊毛情报局",
        "Wise Account Deactivated or Transfer Held? What to Do",
    ),
    "desc": (
        "Wise 转账卡在检查、账号受限或被停用，处理方式各不相同。本文按 Wise 官方帮助中心写清：检查通常要多久、"
        "资金来源要交什么、被关闭后怎么申诉和申请退款到外部银行账户、正式投诉的答复时限，以及各地区可升级的争议"
        "处理机构。",
        "Wise transfer held, account restricted or deactivated? From Wise's help pages: check times, documents, "
        "appeals, refunds, complaints and dispute bodies by region.",
    ),
    "kicker": ("海外卡与汇款 · Wise", "BANKING · WISE"),
    "crumb": ("Wise 账号被停用或转账被卡", "Wise account deactivated or transfer held"),
    "lead": (
        "收到「账号已停用」的邮件，或一笔转账几天都停在审核里，第一反应往往是反复找客服。Wise 的帮助中心其实把几种"
        "情况分得很清楚：转账额外检查、账号临时受限、账号即将关闭、账号已关闭，各有各的处理入口，客服在其中几种情况"
        "下也无权加速或解除。先对号入座，再按申诉、退款、投诉、外部机构的顺序走。",
        "When Wise emails you that your account is deactivated, or a transfer sits in review for days, the instinct is "
        "to keep contacting support. Wise's help centre separates the cases clearly: extra checks on a transfer, a "
        "temporarily restricted account, an account about to close, and a closed account. Each has its own route, and "
        "in several of them support can't speed things up or lift the block. Work out which one you're in, then go "
        "through appeal, refund, complaint and outside bodies in that order.",
    ),
    "read_note": (
        "Wise 官方帮助中心与投诉页，2026-12-07 读取；各地区规则以你所在地区的 Wise 条款为准，未写明的标待核实。",
        "Wise's official help centre and complaints page, read 7 Dec 2026; the terms for your region apply, and "
        "anything not stated is marked unverified.",
    ),
    "meta_note": ("Wise 官方帮助中心", "Wise help centre"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Wise 账号停用、转账审核与投诉流程", "Wise account closures, transfer checks and complaints"),
    "card": {
        "icon": "bank",
        "kicker": ("Wise 实操指南", "WISE HOW-TO"),
        "title": (
            "Wise 账号被停用、转账被卡怎么办",
            "Wise deactivated or transfer held: what to do",
        ),
        "desc": (
            "检查时长、申诉与退款、投诉时限与各地区争议机构 →",
            "Check times, appeals, refunds, complaints and dispute bodies →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：按情况走对入口", "The short answer: use the right route for your case"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("转账被卡", "Transfer held"),
                            "v": (
                                "Wise 说额外检查通常 2–10 个工作日，有时更久；需要材料会发邮件，按邮件补交即可。",
                                "Wise says extra checks usually take 2–10 working days, sometimes longer. If it needs "
                                "anything, it emails you; reply with what it asks for.",
                            ),
                        },
                        {
                            "k": ("账号被停用", "Account deactivated"),
                            "v": (
                                "登录后点 Appeal our decision 申诉，或在同一页选 Request a refund，填一个 Wise 以外、你名下的"
                                "银行账户收回余额；退款前须完成尽职调查。",
                                "Log in and use Appeal our decision, or choose Request a refund on the same page and "
                                "give a bank account outside Wise for your balance. Due diligence checks come first.",
                            ),
                        },
                        {
                            "k": ("仍不满意", "Still unhappy"),
                            "v": (
                                "填 Wise 的投诉表，Wise 的目标是 15 个日历日内给最终答复；之后可找你所在地区的争议处理机构。",
                                "Use Wise's complaint form; Wise aims to give a final response within 15 calendar days. "
                                "After that, go to the dispute body for your region.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "which",
            "short": ("分清情况", "Which case"),
            "h2": ("先分清是哪一种情况", "First, work out which case you're in"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("转账在做额外检查", "A transfer is under extra checks"),
                            "text": (
                                "Wise 说这是受监管机构的常规检查，不代表转账有问题，通常 2–10 个工作日；若是在转账途中被要求"
                                "验证身份，Wise 的目标是 5–14 个工作日内完成，完成后自动恢复转账。",
                                "Wise says these are routine checks for a regulated institution and don't mean "
                                "anything is wrong; they usually take 2–10 working days. If you're asked to verify "
                                "mid-transfer, Wise aims to finish within 5–14 working days and resumes the transfer "
                                "automatically.",
                            ),
                        },
                        {
                            "b": ("账号临时受限", "The account is temporarily restricted"),
                            "text": (
                                "为保护资金或核实身份、地址、资金来源而临时限制。预计处理时间在 App 里看；客服无法解除限制，"
                                "也不能加速审核，最快的办法是回复邮件或 App 里的信息请求。",
                                "A temporary restriction to keep money safe or confirm your identity, address or source "
                                "of funds. The estimated time is in the app; support can't lift it or speed it up, so "
                                "the fastest route is answering the request by email or in the app.",
                            ),
                        },
                        {
                            "b": ("收到关闭通知", "You've been told the account will close"),
                            "text": (
                                "邮件会写明关闭日期和关闭前还能用哪些功能。通常从首封邮件起有 90 天（巴西注册账号为 30 天）"
                                "把钱转出；账号还能用就自己转到外部银行账户，并提前下载对账单和转账回单。",
                                "The email gives the closure date and what still works until then. You usually have 90 "
                                "days from the first email (30 for accounts registered in Brazil) to move your money. If "
                                "the account still works, send it to an outside bank yourself, and download statements "
                                "and receipts first.",
                            ),
                        },
                        {
                            "b": ("账号已关闭", "The account is closed"),
                            "text": (
                                "待处理的转账会被取消，已付的钱按原路退回；之后别人打来的钱自动退回给对方。Wise 说不能告诉你"
                                "具体关闭原因，客服也看不到。",
                                "Pending transfers are cancelled and money you paid goes back the way it came; money "
                                "sent to you afterwards returns to the sender automatically. Wise says it can't tell "
                                "you the specific reason, and support can't see it.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "docs",
            "short": ("补交材料", "Documents"),
            "h2": ("被要求证明资金来源时交什么", "What to send when asked about the source of funds"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("必须体现的信息", "What documents must show"),
                            "text": (
                                "你的全名、足以覆盖这笔转账的总金额、收到这笔钱的日期；不同来源还可能要更多信息。",
                                "Your full name, a total that covers the amount you're sending, and the date you "
                                "received the money; some sources need more.",
                            ),
                        },
                        {
                            "b": ("银行流水不够单独用", "A bank statement alone usually isn't enough"),
                            "text": (
                                "Wise 说流水有帮助，但通常要配合其他文件，例如投资或储蓄证明、律师出具的遗产证明信；能提供的"
                                "文件越全越好。文件不必翻译，原语言即可。",
                                "Wise says statements help but usually aren't enough on their own; add documents such as "
                                "an investment or savings certificate or a solicitor's letter for an inheritance, and "
                                "send as many as you can. They don't need translating.",
                            ),
                        },
                        {
                            "b": ("不能预审", "No pre-approval"),
                            "text": (
                                "Wise 要等你建好并付款一笔转账后才会审文件，不能提前批准。",
                                "Wise only reviews documents after you've set up and paid for a transfer; it can't "
                                "approve them in advance.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "appeal",
            "short": ("申诉与退款", "Appeal and refund"),
            "h2": ("账号被停用：申诉与申请退款", "Account deactivated: appeal and refund"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("入口", "Where"),
                            "text": (
                                "登录后通常会看到停用提示和 Appeal our decision 链接，也可以直接去 Wise 的自助申诉页；须能"
                                "收到注册邮箱，且是账号所有人（商业账号的其他成员不能申诉）。自助页用不了时，直接回复停用通知"
                                "邮件。",
                                "After logging in you'll usually see a deactivation notice with an Appeal our decision "
                                "link, or go to Wise's self-service appeals page. You need access to the registered "
                                "email and must be the owner (other Business team members can't appeal). If the page "
                                "doesn't work, reply to the deactivation email.",
                            ),
                        },
                        {
                            "b": ("要准备的材料", "What to prepare"),
                            "text": (
                                "必交：高清证件照片或彩色扫描件、手持证件自拍、使用 Wise 的原因与过去或将来转账的用途；视情况"
                                "还要地址证明、资金来源证明等。",
                                "Always: a high-resolution photo or colour scan of your ID, a selfie holding it, and why "
                                "you use Wise and the purpose of past or future transfers. Sometimes also proof of "
                                "address and of where your money came from.",
                            ),
                        },
                        {
                            "b": ("申诉还是退款", "Appeal or refund"),
                            "text": (
                                "页面上可能同时有申诉和退款两个选项。选退款时要填一个 Wise 以外的银行账户；Wise 建议先申诉。"
                                "申诉不代表一定改判，由独立的专门团队处理，客服看不到进度。",
                                "The page may offer both. A refund needs a bank account outside Wise; Wise recommends "
                                "appealing first. An appeal doesn't guarantee a different decision, and a separate "
                                "specialist team handles it, so support can't see its progress.",
                            ),
                        },
                        {
                            "b": ("退款时长", "Refund times"),
                            "text": (
                                "已付转账按付款方式退回：银行卡 3–10 个工作日，银行转账或电汇 2–3 个工作日，银行扣款或 ACH 最长"
                                "90 个工作日。余额退回要先做安全检查，到账还取决于币种和收款银行；有负余额要先补平，部分币种可能"
                                "先换汇再退。",
                                "Paid transfers go back by payment method: card 3–10 working days, bank or wire "
                                "transfer 2–3, bank debit or ACH up to 90. Balance refunds wait for security checks and "
                                "depend on currency and receiving bank; clear any negative balance first, and some "
                                "currencies may be converted before return.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "complain",
            "short": ("正式投诉", "Complaint"),
            "h2": ("对处理不满：提交正式投诉", "Not satisfied: make a formal complaint"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "Wise 的投诉页写明：目标是 1 个工作日内确认收到、15 个日历日内给最终答复，个别情况会延长并通知你。账号"
                        "被停用的，Wise 建议先申诉，仍不满意再填投诉表。投诉审查会看你得到的服务质量，以及 Wise 是否遵守了协议。",
                        "Wise's complaints page says it aims to acknowledge within 1 working day and give a final "
                        "response within 15 calendar days, extending in rare cases with notice. For a deactivated "
                        "account, Wise recommends appealing first and using the complaint form if you're still unhappy. "
                        "A complaint review looks at the service you received and whether Wise kept to its agreement.",
                    ),
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("留好书面记录", "Keep a written record"),
                    "text": (
                        "保存停用或受限通知邮件、转账编号、金额和日期，以及每次提交材料的时间；之后向外部机构投诉时用得上。"
                        "这一条是整理建议，不是 Wise 的要求。",
                        "Keep the notice emails, transfer IDs, amounts, dates and when you sent each document; outside "
                        "bodies will want them. This is our suggestion, not a Wise requirement.",
                    ),
                },
            ],
        },
        {
            "key": "bodies",
            "short": ("争议机构", "Dispute bodies"),
            "h2": ("对最终答复不满：各地区可找的机构", "Unhappy with the final response: bodies by region"),
            "lead": (
                "只列 Wise 投诉页写明的地区与机构（2026-12-07 读取）；你适用哪一条，看你所在地区与 Wise 条款中的签约主体。",
                "Only regions and bodies named on Wise's complaints page (read 7 Dec 2026); which one applies depends "
                "on where you are and the Wise entity in your terms.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("英国及未单列地区", "UK and regions not listed"),
                            "text": (
                                "Financial Ombudsman Service（FOS）。收到最终答复后 6 个月内提出；15 个日历日内给不出最终答复时，"
                                "Wise 会把期限延到投诉之日起 35 个日历日，15 个日历日内没有任何回音也可直接找 FOS。",
                                "The Financial Ombudsman Service (FOS), within 6 months of the final response. If Wise "
                                "can't respond in 15 calendar days it extends to 35 calendar days from your complaint; "
                                "with no contact at all within 15 calendar days, you can go to FOS.",
                            ),
                        },
                        {
                            "b": ("欧洲经济区", "European Economic Area"),
                            "text": (
                                "账户、卡与汇款由 Wise Europe SA（比利时）提供，可找 Ombudsfin。15 个工作日内未获答复即可联系，"
                                "Wise 因故可再延 35 个工作日；须先找过 Wise，且距向 Wise 投诉不超过一年。",
                                "Account, card and transfers come from Wise Europe SA (Belgium); the body is Ombudsfin. "
                                "You can contact it after 15 working days without a response, which Wise may extend by "
                                "35 working days; you must have complained to Wise first, within the past year.",
                            ),
                        },
                        {
                            "b": ("美国", "United States"),
                            "text": (
                                "Consumer Financial Protection Bureau（CFPB）或所在州的监管机构。",
                                "The Consumer Financial Protection Bureau (CFPB) or your state regulator.",
                            ),
                        },
                        {
                            "b": ("澳大利亚", "Australia"),
                            "text": (
                                "Australian Financial Complaints Authority（AFCA），时限见 AFCA 官网。",
                                "The Australian Financial Complaints Authority (AFCA); time limits are on its site.",
                            ),
                        },
                        {
                            "b": ("新加坡", "Singapore"),
                            "text": (
                                "FIDReC，收到最终答复后 6 个月内；新加坡金管局（MAS）不处理个人纠纷，只接受违规举报。",
                                "FIDReC, within 6 months of the final response; MAS doesn't resolve individual disputes "
                                "but takes reports of suspected breaches.",
                            ),
                        },
                        {
                            "b": ("日本", "Japan"),
                            "text": (
                                "日本资金决济业协会（JPSA）客服窗口；需要第三方调解时，可找东京律师会、第一东京律师会、第二东京"
                                "律师会的纠纷解决中心。",
                                "The Japan Payment Service Association customer desk; for third-party resolution, the "
                                "dispute centres of the Tokyo, Daiichi Tokyo and Daini Tokyo bar associations.",
                            ),
                        },
                        {
                            "b": ("马来西亚", "Malaysia"),
                            "text": (
                                "Financial Markets Ombudsman Service（FMOS），收到最终答复后 6 个月内；马来西亚国家银行的 BNMLINK "
                                "也受理咨询和投诉。",
                                "The Financial Markets Ombudsman Service (FMOS), within 6 months of the final response; "
                                "Bank Negara Malaysia's BNMLINK also takes enquiries and complaints.",
                            ),
                        },
                        {
                            "b": ("其他", "Others"),
                            "text": (
                                "投诉页还列了新西兰、菲律宾、印度、印尼、阿联酋等地区；加拿大目前没有受理支付公司投诉的机构。"
                                "香港未在投诉页单列，适用机构待核实。",
                                "The page also covers New Zealand, the Philippines, India, Indonesia, the UAE and more; "
                                "Canada currently has no body for complaints against payment companies. Hong Kong isn't "
                                "listed separately (unverified).",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("关闭原因不公开", "No reasons given"),
                            "text": (
                                "Wise 说不能告知具体关闭原因，举例有重复开户（个人只能有一个账号）、账号安全受损，以及违反所在地区"
                                "客户协议和可接受使用政策的活动，如加密货币交易。",
                                "Wise says it can't share specific reasons. Examples it gives include duplicate accounts "
                                "(one personal account per person), compromised security, and activity against the "
                                "Customer Agreement and Acceptable Use Policy for your region, such as cryptocurrency "
                                "trading.",
                            ),
                        },
                        {
                            "b": ("申诉审核时长", "Appeal review time"),
                            "text": (
                                "Wise 只说审核时间因案而异，没有给统一时限，待核实。",
                                "Wise only says review time varies; there's no fixed timeframe (unverified).",
                            ),
                        },
                        {
                            "b": ("以本地区条款为准", "Your region's terms apply"),
                            "text": (
                                "本文是按 Wise 帮助中心整理的流程说明，不构成法律意见；具体权利与期限以你所在地区的 Wise 客户协议"
                                "和争议机构的规则为准。",
                                "This is a process summary from Wise's help centre, not legal advice; your rights and "
                                "deadlines follow the Wise Customer Agreement for your region and the dispute body's "
                                "rules.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "Wise 的其他实操和在效优惠见下面两张卡片。",
                        "More Wise how-tos and the current offer are below.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "change-wise-wisetag",
                            "kicker": ("Wise 实操指南", "WISE HOW-TO"),
                            "title": ("Wisetag 改不了？找客服重生成", "Wisetag stuck? Ask support to remake it"),
                            "desc": ("三选一格式、不可逆的代价 →", "Three formats, a permanent change →"),
                        },
                        {
                            "kind": "deal",
                            "id": "wise-invite",
                            "kicker": ("详情页", "Detail page"),
                            "title": (
                                "Wise 邀请：免费实体卡或 £500 免手续费",
                                "Wise invite: free card or £500 fee-free",
                            ),
                            "desc": ("英区/欧区新人二选一。", "A choice for new UK and EEA customers."),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源与参考", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://wise.com/help/articles/2235393/how-do-i-make-a-complaint",
                            "kicker": ("Wise 帮助中心", "Wise Help Centre"),
                            "title": ("How do I make a complaint?", "How do I make a complaint?"),
                            "desc": ("投诉时限、申诉与退款顺序、各地区争议机构。", "Complaint timelines, appeal and refund, dispute bodies by region."),
                        },
                        {
                            "href": "https://wise.com/help/articles/2961844/my-account-was-closed-by-wise",
                            "kicker": ("Wise 帮助中心", "Wise Help Centre"),
                            "title": ("My account was closed by Wise", "My account was closed by Wise"),
                            "desc": ("关闭后的待处理转账、退款时长与余额退回。", "Pending transfers, refund times and remaining balances."),
                        },
                        {
                            "href": "https://wise.com/help/articles/79g7y7uV8hVCfPoORho7LM/my-account-is-being-closed-by-wise",
                            "kicker": ("Wise 帮助中心", "Wise Help Centre"),
                            "title": ("My account is being closed by Wise", "My account is being closed by Wise"),
                            "desc": ("关闭前 90 天转出与关闭后的影响。", "The 90-day window and what stops after closure."),
                        },
                        {
                            "href": "https://wise.com/help/articles/4iI8qrjPXnkWFgg0tNhPvY/how-do-i-appeal-my-account-decision",
                            "kicker": ("Wise 帮助中心", "Wise Help Centre"),
                            "title": ("How do I appeal my account decision?", "How do I appeal my account decision?"),
                            "desc": ("谁能申诉、要交的材料与退款选项。", "Who can appeal, required documents and the refund option."),
                        },
                        {
                            "href": "https://wise.com/help/articles/1e5Yyfl91yUaDNGkBNcEhw/what-should-i-do-if-my-account-is-restricted",
                            "kicker": ("Wise 帮助中心", "Wise Help Centre"),
                            "title": ("What should I do if my account is restricted?", "What should I do if my account is restricted?"),
                            "desc": ("临时受限的原因与处理方式。", "Why accounts are restricted and what to do."),
                        },
                        {
                            "href": "https://wise.com/help/articles/2977963/how-long-will-additional-checks-on-my-transfer-take",
                            "kicker": ("Wise 帮助中心", "Wise Help Centre"),
                            "title": (
                                "How long will additional checks on my transfer take?",
                                "How long will additional checks on my transfer take?",
                            ),
                            "desc": ("转账额外检查通常 2–10 个工作日。", "Extra transfer checks usually take 2–10 working days."),
                        },
                        {
                            "href": "https://wise.com/help/articles/2977962/how-does-verification-affect-my-transfers-speed",
                            "kicker": ("Wise 帮助中心", "Wise Help Centre"),
                            "title": ("How does verification affect my transfer's speed?", "How does verification affect my transfer's speed?"),
                            "desc": ("转账途中验证 5–14 个工作日。", "Mid-transfer verification within 5–14 working days."),
                        },
                        {
                            "href": "https://wise.com/help/articles/2976418/what-documents-might-i-need-for-a-large-transfer",
                            "kicker": ("Wise 帮助中心", "Wise Help Centre"),
                            "title": ("What documents might I need for a large transfer?", "What documents might I need for a large transfer?"),
                            "desc": ("资金来源文件须体现的信息与示例。", "What source-of-funds documents must show, with examples."),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部银行/汇款优惠", "All banking deals"),
        "deal": ("Wise 邀请详情", "Wise invite details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}


# ---------------------------------------------------------------- 常青指南页：转出方显示完成、接收方未到账（2026-12-07）
# 文章式指南（layout=prose）：结论 → 「完成」与「到账」不是一回事 → 第一步拿 TxID → 第二步在区块浏览器看状态 →
# 确认数（只写 Kraken、Binance 官方页写明的，注明日期）→ Memo/Tag → 网络或地址选错 → 比特币交易卡住与 RBF →
# 提醒与待核实 → 站内相关 → 来源。事实只取官方页（2026-12-07 实读）：Binance FAQ（Why Hasn't My Deposit Been Credited、
# How to Check Transaction Status on Blockchain、Incorrect Deposits，页面更新 2025-12）、Kraken 支持（deposit processing
# times 与 deposit is missing，2026-10-22 更新；TxID 查找 2026-12-01 更新）、Coinbase 帮助（destination tag/memo）、
# ethereum.org（12 秒 slot）、developer.bitcoin.org（每 2,016 块约两周调整难度）、bitcoincore.org Opt-in RBF FAQ。
# 用户草稿文件未在工作区找到，结构按派单要求编排；不写平均到账时间列、不推荐「最快 / 最稳」网络，不提投资，
# 不放交易所邀请链接；TRON 出块时间未在官方文档核到原文，不写。
GUIDE_CRYPTO_NOT_CREDITED: dict = {
    "slug": "crypto-deposit-not-credited",
    "topic": ("加密货币", "Crypto"),
    "layout": "prose",
    "cat": "crypto",
    "icon": "crypto",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "h1": (
        "转账显示「已完成」但对方没到账：用 TxID 查清卡在哪一步",
        "Crypto Transfer \"Completed\" but Not Credited: Use the TxID to Find Where It's Stuck",
    ),
    "seo_title": (
        "转出已完成、对方未到账怎么查 · 羊毛情报局",
        "Crypto Sent as Completed but Not Credited? How to Check",
    ),
    "desc": (
        "转出平台显示已完成，接收方却还在确认中或迟迟不入账，通常卡在区块确认数、Memo/Tag、网络或地址上。本文按 "
        "Binance、Kraken、Coinbase 官方帮助页写清怎么找 TxID、在区块浏览器里看什么、各平台的确认要求，以及漏填 Memo "
        "或选错网络后找谁处理。",
        "Sender says Completed, receiver says confirming or nothing? Find the TxID, read the explorer, check "
        "confirmations, memo/tag and network, per exchange help pages.",
    ),
    "kicker": ("加密货币 · 转账排障", "CRYPTO · TRANSFERS"),
    "crumb": ("转出已完成、对方未到账", "Completed but not credited"),
    "lead": (
        "提币页面写着「已完成」，收款的交易所却显示「确认中」，或者干脆查不到这笔入账。这两边说的其实不是同一件事："
        "转出方的「已完成」一般只表示它已经把交易发出去，接收方要等链上确认数够了、地址和 Memo 对得上，才会记到你的"
        "账户里。下面按 TxID、区块浏览器、确认数、Memo/Tag、网络与地址的顺序排查。",
        "The withdrawal page says Completed, but the receiving exchange shows Confirming, or nothing at all. The two "
        "sides mean different things: the sender's Completed usually just means it has sent the transaction, while "
        "the receiver credits your account only once there are enough confirmations on chain and the address and "
        "memo match. Work through the TxID, the block explorer, confirmations, memo or tag, and network and address, "
        "in that order.",
    ),
    "read_note": (
        "Binance、Kraken、Coinbase 官方帮助页与 ethereum.org、Bitcoin 开发者文档、Bitcoin Core FAQ，2026-12-07 读取；"
        "确认数会变，以各平台当前页面为准。",
        "Official Binance, Kraken and Coinbase help pages, ethereum.org, the Bitcoin developer docs and the Bitcoin "
        "Core FAQ, read 7 Dec 2026; confirmation counts change, so check each platform's current page.",
    ),
    "meta_note": ("交易所官方帮助页", "Exchange help pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("加密货币充值未到账的排查", "Troubleshooting crypto deposits that haven't been credited"),
    "card": {
        "icon": "crypto",
        "kicker": ("加密货币排障", "CRYPTO TROUBLESHOOTING"),
        "title": (
            "转出已完成、对方未到账：按 TxID 排查",
            "Completed but not credited: check by TxID",
        ),
        "desc": (
            "区块浏览器状态、确认数、Memo/Tag 与网络选错 →",
            "Explorer status, confirmations, memo/tag and wrong networks →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：先拿 TxID，再看链上状态", "The short answer: get the TxID, then check the chain"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("为什么", "Why"),
                            "v": (
                                "接收方要等交易达到它规定的最少确认数才入账，每个币种和网络要求不同；漏填 Memo/Tag、选了不支持"
                                "的网络、低于最低充值额、钱包维护，也都会让钱不入账。",
                                "The receiver credits a deposit only after the minimum confirmations it sets, which "
                                "differ by coin and network. A missing memo or tag, an unsupported network, an amount "
                                "under the minimum or wallet maintenance can also stop it.",
                            ),
                        },
                        {
                            "k": ("先做", "Do first"),
                            "v": (
                                "在转出平台的提币记录里复制 TxID，到对应网络的区块浏览器查状态、确认数和收款地址。",
                                "Copy the TxID from the sender's withdrawal history and look up its status, "
                                "confirmations and receiving address on that network's block explorer.",
                            ),
                        },
                        {
                            "k": ("找谁", "Who to contact"),
                            "v": (
                                "链上失败找转出方；链上成功但没入账，找接收方，按它的充值找回流程提交。",
                                "If it failed on chain, contact the sender. If it succeeded but wasn't credited, "
                                "contact the receiver and use its deposit recovery process.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "txid",
            "short": ("找 TxID", "Find the TxID"),
            "h2": ("第一步：在转出平台找到 TxID", "Step 1: find the TxID on the sending platform"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "TxID（交易哈希）是每笔上链交易的唯一编号，可以查到发送和接收地址、金额、时间和确认数。Binance 和 "
                        "Kraken 都说明：充值没到账时，到你提币的那个平台查 TxID。",
                        "A TxID, or transaction hash, is the unique ID of each on-chain transaction; it shows the "
                        "sending and receiving addresses, amount, time and confirmations. Binance and Kraken both say "
                        "to get the TxID from the platform you withdrew from when a deposit hasn't arrived.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("Binance", "Binance"),
                            "text": (
                                "资产 > 总览 > 交易历史，点开这笔记录，TxID 链接会跳到对应网络的区块浏览器（如 ERC20 跳 "
                                "Etherscan，BEP20 跳 BscScan）。",
                                "Assets > Overview > Transaction History, open the record and follow the TxID link to the "
                                "network's explorer (Etherscan for ERC20, BscScan for BEP20).",
                            ),
                        },
                        {
                            "b": ("Kraken", "Kraken"),
                            "text": (
                                "Kraken Pro 的 Portfolio > Spot，在 Funding transactions 里点开这笔，弹窗里可复制 TxID。",
                                "In Kraken Pro, Portfolio > Spot, open the entry under Funding transactions and copy the "
                                "TxID from the pop-up.",
                            ),
                        },
                        {
                            "b": ("Coinbase", "Coinbase"),
                            "text": (
                                "在 Transactions 里选中资产和这笔交易，点 View on block explorer；查哈希时要用该币所在网络的"
                                "浏览器。",
                                "Under Transactions, pick the asset and transaction and choose View on block explorer; "
                                "use the explorer for that coin's network.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "explorer",
            "short": ("看链上状态", "Read the explorer"),
            "h2": ("第二步：在区块浏览器里看懂状态", "Step 2: read the status on the block explorer"),
            "lead": (
                "以下状态含义取自 Binance 帮助页的示例。",
                "These meanings come from Binance's help page examples.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("以太坊 / BNB 链：Fail", "Ethereum / BNB Chain: Fail"),
                            "text": (
                                "交易失败，只能找发送方或你发起提币的平台，接收方帮不上忙。",
                                "The transaction failed; only the sender or the platform you withdrew from can help, "
                                "not the receiver.",
                            ),
                        },
                        {
                            "b": ("Dropped & Replaced", "Dropped & Replaced"),
                            "text": (
                                "因拥堵被一笔更高 Gas 的新交易替换，向转出方要新的 TxID 再查。",
                                "It was replaced by a new transaction with a higher gas fee during congestion; ask the "
                                "sender for the new TxID.",
                            ),
                        },
                        {
                            "b": ("Success 但没入账", "Success but not credited"),
                            "text": (
                                "链上已完成，到接收平台查；Binance 用户可走自助找回（Self-Service Recovery）。",
                                "It's done on chain; check with the receiving platform. On Binance, use Self-Service "
                                "Recovery.",
                            ),
                        },
                        {
                            "b": ("比特币：未完全确认", "Bitcoin: not fully confirmed"),
                            "text": (
                                "看接收方要求的最少确认数，等确认够了再查余额。",
                                "Check the receiver's minimum confirmations and wait until they're reached.",
                            ),
                        },
                        {
                            "b": ("TRON（TRC20）：CONFIRMED + FAIL", "TRON (TRC20): CONFIRMED + FAIL"),
                            "text": (
                                "交易已上链但资金没能记到收款地址，找发送方或转出平台；结果为 SUCCESS 才是成功。",
                                "The transaction is on chain but the funds couldn't reach the address; contact the "
                                "sender. Only SUCCESS means it worked.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("顺便核对收款地址", "Check the receiving address too"),
                    "text": (
                        "浏览器上的收款地址要和接收平台给你的充值地址一字不差；Kraken 的排查清单也列了「是否打到了已过期的"
                        "地址」。",
                        "The receiving address on the explorer must match the deposit address the platform gave you "
                        "exactly; Kraken's checklist also asks whether you sent to an expired address.",
                    ),
                },
            ],
        },
        {
            "key": "confirm",
            "short": ("确认数", "Confirmations"),
            "h2": ("第三步：确认数够了没有", "Step 3: are there enough confirmations?"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "确认数指这笔交易所在区块之后又产生了多少个区块。每个平台为安全自定最少确认数，要求不同、也会调整。"
                        "出块速度方面，以太坊每 12 秒一个 slot、正常情况下每个 slot 出一个块（ethereum.org）；比特币每 "
                        "2,016 个区块按约两周调整一次难度，即平均约 10 分钟一个块（Bitcoin 开发者文档）。",
                        "Confirmations are the blocks added after the one holding your transaction. Each platform sets "
                        "its own minimum for safety, and the numbers differ and change. For pace, Ethereum has a "
                        "12-second slot with normally one block per slot (ethereum.org); Bitcoin retargets difficulty "
                        "so 2,016 blocks take about two weeks, about 10 minutes a block on average (Bitcoin developer "
                        "docs).",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("Binance（FAQ 2025-12-19 更新）", "Binance (FAQ updated 19 Dec 2025)"),
                            "text": (
                                "以 BTC 为例：网络最少 1 个确认，Binance 为安全要求至少 2 个确认才解锁入账；其他币种的要求在"
                                "充值页面查看。未确认的充值还可能影响提币和账户内划转。",
                                "Its BTC example: the network minimum is 1 confirmation, but Binance requires at least 2 "
                                "before unlocking the deposit; other coins are shown on the deposit page. An unconfirmed "
                                "deposit can also affect withdrawals and internal transfers.",
                            ),
                        },
                        {
                            "b": ("Kraken（处理时间页 2026-10-22 更新）", "Kraken (processing times updated 22 Oct 2026)"),
                            "text": (
                                "Bitcoin（BTC）3 个确认；Litecoin（LTC）12 个；TRON（TRX）与 Tron 网络上的 USDT 各 20 个；"
                                "Solana 与 XRP 标为 N/A。完整列表见 Kraken 页面。",
                                "Bitcoin (BTC) 3 confirmations; Litecoin (LTC) 12; TRON (TRX) and USDT on Tron 20 each; "
                                "Solana and XRP are listed as N/A. The full list is on Kraken's page.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("以接收平台当前页面为准", "Go by the receiver's current page"),
                    "text": (
                        "看的是收款那一方的要求，不是转出方的；数字会改，充值前到接收平台的充值页或说明页再看一眼。",
                        "What matters is the receiver's requirement, not the sender's, and the numbers change; check "
                        "the receiving platform's deposit page before you send.",
                    ),
                },
            ],
        },
        {
            "key": "memo",
            "short": ("Memo/Tag", "Memo/Tag"),
            "h2": ("第四步：需要 Memo/Tag 的币种有没有填对", "Step 4: is the memo or tag right for coins that need one?"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("为什么要填", "Why it's needed"),
                            "text": (
                                "Coinbase 解释：交易所让很多用户共用一个地址，靠 Memo 或 Destination Tag 分到具体账户。漏填或"
                                "填错会延迟到账，甚至丢失资金。XRP 用 Tag，XLM、ATOM、EOS、STX 等用 Memo；Binance 还提到 TON。",
                                "Coinbase explains that exchanges share one address across customers and use the memo or "
                                "destination tag to route deposits. Leaving it out or getting it wrong can delay funds or "
                                "lose them. XRP uses a tag; XLM, ATOM, EOS, STX and others use a memo; Binance also lists "
                                "TON.",
                            ),
                        },
                        {
                            "b": ("Binance 漏填或填错", "Binance: missing or wrong memo"),
                            "text": (
                                "不会自动入账，可通过 Unknown Memo/Tag Recovery 申请找回，需填币种、金额和 TxID；找回后只退回"
                                "原发送地址，不支持改退款地址。若是你在提币时把对方地址或 Memo 填错，Binance 无法协助，要找"
                                "转出平台。",
                                "It won't be credited; apply through Unknown Memo/Tag Recovery with the coin, amount and "
                                "TxID. Recovered funds go back only to the source address. If you entered the wrong "
                                "address or memo when withdrawing elsewhere, Binance can't help; contact the sending "
                                "platform.",
                            ),
                        },
                        {
                            "b": ("Coinbase 与 Kraken", "Coinbase and Kraken"),
                            "text": (
                                "Coinbase：充值时填错 Tag，联系客服并提供交易哈希，可能可以找回；从 Coinbase 发出时漏填，Coinbase "
                                "无法追回，要找接收方。Kraken：XRP、XLM、STX、EOS 充值须带 Tag/Memo。",
                                "Coinbase: if you used the wrong tag depositing, contact support with the transaction "
                                "hash and it may be recoverable; if you left it out sending from Coinbase, Coinbase can't "
                                "retrieve it, so contact the receiver. Kraken: XRP, XLM, STX and EOS deposits need the "
                                "tag or memo.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "network",
            "short": ("网络与地址", "Network and address"),
            "h2": ("第五步：网络、币种和最低额度对不对", "Step 5: right network, coin and minimum?"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("网络不支持", "Unsupported network"),
                            "text": (
                                "Binance 写明：充值不在支持列表里的代币或通过不支持的网络，资产可能丢失且无法找回；对大额误充，"
                                "Binance 可能酌情协助，但不保证成功。",
                                "Binance says deposits of unlisted tokens or over unsupported networks may be lost for "
                                "good; for significant losses it may help at its discretion, with no guarantee.",
                            ),
                        },
                        {
                            "b": ("打到非本平台地址", "Sent to an address not on the platform"),
                            "text": (
                                "地址不属于 Binance 时它无法协助，只能联系地址所属的平台或持有人。",
                                "If the address isn't Binance's, it can't help; contact whoever owns the address.",
                            ),
                        },
                        {
                            "b": ("低于最低充值额", "Under the minimum"),
                            "text": (
                                "Binance 与 Kraken 都把它列为不入账原因；Binance 说低于最低额的充值无法找回。",
                                "Both Binance and Kraken list this as a reason; Binance says deposits below the minimum "
                                "can't be retrieved.",
                            ),
                        },
                        {
                            "b": ("币种打错、维护中", "Wrong coin or maintenance"),
                            "text": (
                                "Kraken 举例：把 LTC 打到 BTC 地址。钱包维护时充值会暂停，Kraken 建议先看 status.kraken.com。",
                                "Kraken's example is sending LTC to a BTC address. Deposits pause during wallet "
                                "maintenance; Kraken suggests checking status.kraken.com.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "rbf",
            "short": ("比特币卡住", "Stuck Bitcoin"),
            "h2": ("比特币交易一直未确认：RBF 是什么", "A Bitcoin transaction won't confirm: what RBF is"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "Bitcoin Core 的说明：Opt-in RBF（Replace-by-Fee）允许把交易标记为「可替换」，在确认前用付更高手续费的"
                        "新交易替换它，帮助更快确认。只有发送时已标记为可替换、且钱包支持的交易才能这样做，一旦确认就不再"
                        "适用。另一种做法 CPFP 由接收方发起。",
                        "Bitcoin Core explains that opt-in Replace-by-Fee lets a transaction be flagged as replaceable "
                        "so it can be replaced, before it confirms, by one paying a higher fee, which may help it "
                        "confirm faster. It only works for transactions flagged when sent and wallets that support it, "
                        "and not after confirmation. CPFP is the alternative a recipient can use.",
                    ),
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("从交易所提币时", "Withdrawing from an exchange"),
                    "text": (
                        "交易所提币由平台签名广播，你自己能否加速，各平台官方页未写明（待核实），一般要联系转出平台。",
                        "Exchange withdrawals are signed and broadcast by the platform; whether you can speed one up "
                        "isn't stated on their pages (unverified), so contact the sending platform.",
                    ),
                },
            ],
        },
        {
            "key": "caution",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("到账时间", "Arrival times"),
                            "text": (
                                "本文不给平均到账时间：它取决于网络拥堵、手续费和平台处理，各家估算口径不同。",
                                "This page gives no average arrival times: they depend on congestion, fees and platform "
                                "processing, and estimates differ by platform.",
                            ),
                        },
                        {
                            "b": ("确认数会变", "Confirmation counts change"),
                            "text": (
                                "上面的数字只代表所注日期的官方页面；Kraken 以太坊等资产的确认数在页面上未显示具体数字，本文不写。",
                                "The numbers above reflect the official pages on the dates given; Kraken's page shows no "
                                "number for Ethereum and some other assets, so they're left out.",
                            ),
                        },
                        {
                            "b": ("谨防冒充客服", "Beware of fake support"),
                            "text": (
                                "只通过平台官网或 App 内的入口提交找回申请，不要把助记词或私钥交给任何人。",
                                "Submit recovery requests only through the platform's own site or app, and never share "
                                "your seed phrase or private keys.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "站内另一篇加密货币指南拆解了 make.fun 的真实收益与 USDC 领取方式。",
                        "Our other crypto guide breaks down make.fun's real earnings and how USDC is claimed.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "makefun-real-earnings",
                            "kicker": ("悬赏收益指南", "BOUNTY EARNINGS GUIDE"),
                            "title": ("make.fun 真实收益：中位数 $2", "make.fun real earnings: a $2 median"),
                            "desc": ("官方账本拆解、怎么领 USDC →", "The ledger and how USDC is claimed →"),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源与参考", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://www.binance.com/en/support/faq/detail/115003736451",
                            "kicker": ("Binance 帮助", "Binance Support"),
                            "title": ("Why Hasn't My Deposit Been Credited?", "Why Hasn't My Deposit Been Credited?"),
                            "desc": ("确认数、网络、Memo、最低额与维护五种原因。", "Confirmations, networks, memos, minimums and maintenance."),
                        },
                        {
                            "href": "https://www.binance.com/en/support/faq/detail/a6f58adc6f5640f8af08aa70a55760f7",
                            "kicker": ("Binance 帮助", "Binance Support"),
                            "title": (
                                "How to Check Cryptocurrency Transaction Status on Blockchain?",
                                "How to Check Cryptocurrency Transaction Status on Blockchain?",
                            ),
                            "desc": ("以太坊、BNB 链、比特币、TRON 的状态含义。", "Status meanings on Ethereum, BNB Chain, Bitcoin and TRON."),
                        },
                        {
                            "href": "https://www.binance.com/en/support/faq/detail/115003798632",
                            "kicker": ("Binance 帮助", "Binance Support"),
                            "title": ("Frequently Asked Questions on Incorrect Deposits", "Frequently Asked Questions on Incorrect Deposits"),
                            "desc": ("Memo 找回只退原地址、误充与最低额。", "Memo recovery to the source address, wrong deposits and minimums."),
                        },
                        {
                            "href": "https://support.kraken.com/articles/203325283-cryptocurrency-deposit-processing-times",
                            "kicker": ("Kraken 支持", "Kraken Support"),
                            "title": ("Cryptocurrency deposit processing times", "Cryptocurrency deposit processing times"),
                            "desc": ("各资产与网络的确认要求（2026-10-22 更新）。", "Confirmations by asset and network (updated 22 Oct 2026)."),
                        },
                        {
                            "href": "https://support.kraken.com/articles/360001488126-cryptocurrency-deposit-is-missing",
                            "kicker": ("Kraken 支持", "Kraken Support"),
                            "title": ("Cryptocurrency deposit is missing", "Cryptocurrency deposit is missing"),
                            "desc": ("充值不到账的排查清单。", "The checklist for missing deposits."),
                        },
                        {
                            "href": "https://support.kraken.com/articles/9117474833044-how-to-find-a-deposit-or-withdrawal-blockchain-transaction-id-or-hash",
                            "kicker": ("Kraken 支持", "Kraken Support"),
                            "title": (
                                "How to find a deposit or withdrawal blockchain transaction ID or hash",
                                "How to find a deposit or withdrawal blockchain transaction ID or hash",
                            ),
                            "desc": ("在 Kraken Pro 里找 TxID。", "Finding the TxID in Kraken Pro."),
                        },
                        {
                            "href": "https://help.coinbase.com/en/coinbase/trading-and-funding/sending-or-receiving-cryptocurrency/destination-tag-memo-faq",
                            "kicker": ("Coinbase 帮助", "Coinbase Help"),
                            "title": ("Destination tags and memos", "Destination tags and memos"),
                            "desc": ("需要 Tag/Memo 的币种与填错后的处理。", "Coins needing a tag or memo, and what to do if it's wrong."),
                        },
                        {
                            "href": "https://help.coinbase.com/en/coinbase/getting-started/crypto-education/what-is-a-transaction-hash-hash-id",
                            "kicker": ("Coinbase 帮助", "Coinbase Help"),
                            "title": ("What is a transaction hash/hash ID?", "What is a transaction hash/hash ID?"),
                            "desc": ("交易哈希能查什么、在 Coinbase 哪里看。", "What a hash shows and where to find it on Coinbase."),
                        },
                        {
                            "href": "https://ethereum.org/en/developers/docs/blocks/",
                            "kicker": ("ethereum.org", "ethereum.org"),
                            "title": ("Blocks", "Blocks"),
                            "desc": ("12 秒 slot 与出块时间。", "The 12-second slot and block time."),
                        },
                        {
                            "href": "https://developer.bitcoin.org/devguide/block_chain.html",
                            "kicker": ("Bitcoin 开发者文档", "Bitcoin developer docs"),
                            "title": ("Block Chain", "Block Chain"),
                            "desc": ("每 2,016 个区块约两周的难度调整。", "Difficulty retargeting every 2,016 blocks, about two weeks."),
                        },
                        {
                            "href": "https://bitcoincore.org/en/faq/optin_rbf/",
                            "kicker": ("Bitcoin Core", "Bitcoin Core"),
                            "title": ("Opt-in RBF FAQ", "Opt-in RBF FAQ"),
                            "desc": ("RBF 的作用、前提与 CPFP。", "What RBF does, its conditions, and CPFP."),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 Crypto 优惠", "All crypto deals"),
        "deal": ("相关详情", "Related details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}


# ---------------------------------------------------------------- 常青指南页：GitHub 学生包申请被拒（2026-12-07）
# 文章式指南（layout=prose）：结论 → 资格（docs.github.com）→ 被拒常见原因（docs.github.com 排障页）→ 学校邮箱要求 →
# 姓名、所在位置与拍照（GitHub 社区维护者发布的官方申请 FAQ）→ 重新申请 → 提醒与待核实 → 站内相关 → 来源。
# 事实只取 GitHub 官方页（2026-12-07 实读）：docs.github.com「Apply to GitHub Education as a student」（学位或文凭课程、
# 年满 13 岁、个人账号、四类证明）与「Solving problems with your GitHub Education access」（材料不清或日期不符、未验证域名、
# 宽松邮箱政策、邮箱已被用过、不合格身份、重申步骤、不可转移），github.com/orgs/community/discussions/111352
# （GitHub Education 维护者的申请 FAQ：须核实在校区附近或属可核实的远程学习项目、远程学生附带官方注明日期的远程学习证明、
# 现场拍照而非上传、账单信息与证明上的姓名准确、重申前检查账单信息与双重验证、只有改过资料才重申、通过后 72 小时内生效）。
# 「PDF 不被接受」在 docs 页面现行版本未见原文，写待核实；「无等待期 / 可立即重申」无官方出处，删去；
# 不写 VPN / 代理建议，所在位置只按 GitHub 的说法写。
GUIDE_GITHUB_STUDENT_REJECTED: dict = {
    "slug": "github-student-pack-rejected",
    "topic": ("开发者福利", "Developer perks"),
    "layout": "prose",
    "cat": "software",
    "icon": "software",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "h1": (
        "GitHub 学生包申请被拒：常见原因与重新申请前要改的地方",
        "GitHub Student Developer Pack Rejected: Common Reasons and What to Fix Before Reapplying",
    ),
    "seo_title": (
        "GitHub 学生包被拒：原因与改法 · 羊毛情报局",
        "GitHub Student Pack Rejected? Reasons and Fixes",
    ),
    "desc": (
        "GitHub Student Developer Pack 申请被拒，多半是证明材料没有清晰日期、学校邮箱域名未验证、姓名与账单信息不一致，"
        "或无法核实你在校区附近、又没有远程学习证明。本文按 GitHub 官方文档与申请 FAQ 逐条写清资格、被拒原因和重新申请"
        "前要改的地方。",
        "GitHub Student Developer Pack denied? Undated proof, unverified school email, name mismatch or campus location. "
        "Eligibility, reasons and fixes from GitHub's docs.",
    ),
    "kicker": ("开发者福利 · GitHub", "DEVELOPER PERKS · GITHUB"),
    "crumb": ("GitHub 学生包申请被拒", "GitHub Student Pack rejected"),
    "lead": (
        "GitHub Student Developer Pack 的审核大部分是自动的，被拒邮件会列出具体原因，比如证明材料看不到日期、姓名对不上、"
        "看起来不在学校附近。照着原因改，比原样再交一次有用得多。下面先确认你符不符合资格，再按 GitHub 官方文档列出的"
        "原因逐条对照。",
        "GitHub Student Developer Pack reviews are largely automatic, and the rejection lists specific reasons, such "
        "as no visible date on your proof, a name that doesn't match or not appearing to be near campus. Fixing the "
        "stated reason works far better than resubmitting the same thing. First check you're eligible, then go "
        "through the reasons GitHub documents one by one.",
    ),
    "read_note": (
        "docs.github.com 与 GitHub Education 社区维护者发布的申请 FAQ，2026-12-07 读取；未写明的标待核实。",
        "docs.github.com and the application FAQ posted by GitHub Education's community maintainers, read 7 Dec "
        "2026; anything not stated is marked unverified.",
    ),
    "meta_note": ("GitHub 官方文档", "GitHub docs"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("GitHub Education 学生申请与被拒处理", "GitHub Education student applications and rejections"),
    "card": {
        "icon": "software",
        "kicker": ("开发者福利", "DEVELOPER PERKS"),
        "title": (
            "GitHub 学生包被拒：原因与改法",
            "GitHub Student Pack rejected: reasons and fixes",
        ),
        "desc": (
            "资格、带日期的证明、学校邮箱、姓名与校区位置 →",
            "Eligibility, dated proof, school email, name and campus →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：照着被拒原因改，再重新申请", "The short answer: fix the stated reason, then reapply"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("最常见", "Most common"),
                            "v": (
                                "证明材料模糊、看不到至少一个日期，或日期不符合资格要求；GitHub 要求重申时换一份清楚显示至少"
                                "一个日期的学生证、成绩单或其他在读证明。",
                                "Proof that's blurry, shows no date or shows dates that don't fit. GitHub asks for a "
                                "school ID, transcript or other proof that clearly shows at least one date.",
                            ),
                        },
                        {
                            "k": ("另外两项", "Two more"),
                            "v": (
                                "姓名：账单信息和证明上的姓名要准确，别用变体或昵称。位置：GitHub 要能核实你在校区附近，或属于"
                                "可核实的远程学习项目。",
                                "Name: your billing information and the name on your proof must be accurate, without "
                                "variations or nicknames. Location: GitHub must be able to verify you're near campus or "
                                "in a verifiable distance learning programme.",
                            ),
                        },
                        {
                            "k": ("重申前", "Before reapplying"),
                            "v": (
                                "GitHub 的 FAQ 说只在改过资料、证明或申请内容后再申请，并先检查账单信息和双重验证。",
                                "GitHub's FAQ says reapply only after changing your profile, proof or application, and "
                                "check billing information and two-factor authentication first.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "eligible",
            "short": ("资格", "Eligibility"),
            "h2": ("先确认资格", "First, check you're eligible"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("谁符合", "Who qualifies"),
                            "text": (
                                "就读于授予学位或文凭的项目（高中、学院、大学或在家教育），能提供当前在读证明，拥有 GitHub "
                                "个人账号，年满 13 岁。",
                                "Enrolled in a degree- or diploma-granting programme (high school, college, university "
                                "or homeschool), able to prove current student status, with a GitHub personal account, "
                                "and at least 13.",
                            ),
                        },
                        {
                            "b": ("谁不符合", "Who doesn't"),
                            "text": (
                                "只上不属于 GitHub Campus Program、也不授予学位或文凭的非正式课程；所读学位在本学期结束；"
                                "未满 13 岁。编程学校或训练营加入 GitHub Campus Program 后，学生才有资格。",
                                "Informal programmes outside the GitHub Campus Program that grant no degree or diploma; "
                                "a degree ending this academic session; under 13. Coding school or bootcamp students "
                                "qualify once the school joins the GitHub Campus Program.",
                            ),
                        },
                        {
                            "b": ("可用的证明", "Accepted proof"),
                            "text": (
                                "带当前在读日期的学生证照片、课表、成绩单、在读或学籍证明信。",
                                "A photo of your school ID with a current enrollment date, your class schedule, your "
                                "transcript, or an affiliation or enrollment verification letter.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "reasons",
            "short": ("被拒原因", "Reasons"),
            "h2": ("GitHub 文档列出的被拒原因", "Rejection reasons in GitHub's docs"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("材料不清楚", "Unclear documents"),
                            "text": (
                                "图片里的日期或课表不符合资格要求，或无法清楚看出当前在读身份、图片模糊。重申时上传能清楚显示"
                                "至少一个日期的学生证、成绩单或其他在读证明。",
                                "Dates or schedules in the image don't fit the criteria, or the image doesn't clearly "
                                "show current status or is blurry. Reapply with a school ID, transcript or other proof "
                                "clearly showing at least one date.",
                            ),
                        },
                        {
                            "b": ("学校邮箱域名未验证", "Unverified email domain"),
                            "text": (
                                "学校邮箱的域名未经验证时需要额外证明，同样附上带日期的在读材料。",
                                "If your school email domain is unverified, GitHub needs more proof; add a dated "
                                "document.",
                            ),
                        },
                        {
                            "b": ("学校发邮箱的政策宽松", "Lax school email policy"),
                            "text": (
                                "学校在学生缴费注册前就发邮箱时，邮箱本身不足以证明，要补带日期的材料；对域名有疑问可请学校 IT "
                                "联系 GitHub。",
                                "If the school issues email before paid enrollment, the address alone isn't enough; add "
                                "dated proof, and ask school IT to contact GitHub about the domain if needed.",
                            ),
                        },
                        {
                            "b": ("学校邮箱已被用过", "Email already used"),
                            "text": (
                                "同一个学校邮箱已为另一个 GitHub 账号申请过，就不能再用。GitHub 条款不允许一人持有多个个人账号，"
                                "有多个的要合并，保留拿到优惠的那个。",
                                "An academic email already used for another GitHub account can't be reused. GitHub's "
                                "terms don't allow more than one personal account; merge them and keep the one that "
                                "got the discount.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "email",
            "short": ("学校邮箱", "School email"),
            "h2": ("被要求学校邮箱时怎么办", "When the application asks for a school email"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "GitHub 的审核按学校区别处理：系统发现同校近期申请者用学校邮箱验证成功后，之后同校申请者也必须用学校邮箱。",
                        "GitHub tailors verification per school: once recent applicants from your school verified "
                        "with an academic email, later applicants from that school must use one too.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("先在账号里添加并验证", "Add and verify it first"),
                            "text": (
                                "申请前把学校邮箱加到 GitHub 账号并完成验证；邮箱要全小写，不要用加号别名（如 "
                                "user+school@example.com），必要时在 Settings > Emails 删除后重新添加。",
                                "Add and verify the academic email on your account before applying; keep it lowercase "
                                "and don't use plus-addressing (such as user+school@example.com). If needed, delete and "
                                "re-add it under Settings > Emails.",
                            ),
                        },
                        {
                            "b": ("学校不发邮箱", "School has no email"),
                            "text": (
                                "提供学校网页或学校抬头信等官方文件说明这一政策，再重新申请。",
                                "Provide official documentation, such as a school webpage or a letter on school "
                                "letterhead, explaining the policy, then reapply.",
                            ),
                        },
                        {
                            "b": ("域名不被识别", "Domain not recognised"),
                            "text": (
                                "联系 GitHub Education Support，写明学校全称、官网地址和你要用的邮箱域名。",
                                "Contact GitHub Education Support with the school's full name, website URL and the "
                                "domain you're using.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "faq",
            "short": ("姓名与位置", "Name and location"),
            "h2": ("姓名、所在位置与拍照：申请 FAQ 怎么说", "Name, location and photos: what the application FAQ says"),
            "lead": (
                "以下出自 GitHub Education 社区维护者发布的 Student Developer Pack 申请 FAQ。",
                "From the Student Developer Pack application FAQ posted by GitHub Education's community maintainers.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("姓名", "Name"),
                            "text": (
                                "账单信息和学籍材料上的身份信息要准确，不要用名字变体或昵称；材料经过翻译时，账号上的姓名可能"
                                "也要和译文一致。",
                                "Your billing information and the identification on your proof must be accurate, "
                                "without name variations or nicknames; with a translated document, your account name "
                                "may need to match the translation.",
                            ),
                        },
                        {
                            "b": ("所在位置", "Location"),
                            "text": (
                                "GitHub 必须能核实你在校区附近，或属于可核实的远程学习项目；在学校里申请成功率最高，浏览器询问"
                                "时要允许获取位置。远程学生重申时附上官方、注明日期、写明远程学习的证明。",
                                "GitHub must be able to verify you're near your campus or in a verifiable distance "
                                "learning programme; applying from campus works best, and allow the browser's location "
                                "prompt. Distance learners should attach official, dated proof of distance learning when "
                                "they reapply.",
                            ),
                        },
                        {
                            "b": ("学校信息有误", "School details wrong"),
                            "text": (
                                "认为学校的域名或校区位置信息有误，向 Education Support 提交工单，选「My selected school has "
                                "incorrect or incomplete information」，并附上证据。",
                                "If the school's domains or campus location are wrong, open an Education Support ticket "
                                "with \"My selected school has incorrect or incomplete information\" and include "
                                "evidence.",
                            ),
                        },
                        {
                            "b": ("现场拍照", "Live photos"),
                            "text": (
                                "GitHub 要求提交证明的现场照片而不是上传文件；提示「证明已被使用过」时，重新拍一张。一张照片里可以"
                                "放多份材料，例如学生证加注明日期的课表；非英文材料可与打印的英文译文并排拍。",
                                "GitHub asks for a live photo of your proof rather than an upload; if told the proof was "
                                "used before, take a new one. One photo can hold several documents, such as an ID card "
                                "next to a dated schedule; non-English proof can sit beside a typed English translation.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "reapply",
            "short": ("重新申请", "Reapply"),
            "h2": ("重新申请的步骤", "How to reapply"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {"text": ("登录 GitHub 账号。", "Sign in to your GitHub account.")},
                        {
                            "text": (
                                "打开 Education benefits 设置，在 GitHub Education 下点 Start an application。",
                                "Open your Education benefits settings and click Start an application under GitHub "
                                "Education.",
                            ),
                        },
                        {
                            "text": (
                                "按被拒原因改好资料和证明后填写表单，点 Submit application。",
                                "Fix your details and proof for the stated reasons, complete the form and click Submit "
                                "application.",
                            ),
                        },
                        {
                            "text": (
                                "通过后到 GitHub Education 门户领取权益；FAQ 说验证成功后 72 小时内生效。",
                                "Once approved, use your benefits from the GitHub Education portal; the FAQ says they "
                                "activate within 72 hours of verification.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("优惠不能转移", "Discounts can't be transferred"),
                    "text": (
                        "学生权益不能从一个账号转到另一个；到期后仍符合资格可以再申请，但部分合作方优惠不能续期。",
                        "Benefits can't move between accounts. When access expires you can reapply if still "
                        "eligible, though some partner offers can't renew.",
                    ),
                },
            ],
        },
        {
            "key": "caution",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("PDF 文件", "PDF files"),
                            "text": (
                                "FAQ 要求现场拍照而非上传，但 docs 现行页面没有「不接受 PDF」的原话，待核实。",
                                "The FAQ asks for a live photo rather than an upload, but the current docs don't say "
                                "PDFs are rejected in those words (unverified).",
                            ),
                        },
                        {
                            "b": ("重申间隔", "Waiting between attempts"),
                            "text": (
                                "官方没写被拒后要等多久才能再申请，只说改过资料再申请；「可立即重申」一类说法没有官方出处。",
                                "GitHub doesn't state a waiting period, only that you should reapply after making "
                                "changes; claims that you can reapply immediately have no official source.",
                            ),
                        },
                        {
                            "b": ("材料要真实", "Use genuine documents"),
                            "text": (
                                "只提交学校出具的真实材料；修改或伪造证明违反 GitHub 条款。",
                                "Submit only genuine documents issued by your school; altering proof breaks GitHub's "
                                "terms.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "学生包通过后能领什么，以及 JetBrains 的学生授权，见下面两条详情。",
                        "What the pack includes once approved, and JetBrains' student licence, are in the entries "
                        "below.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "github-student-pack",
                            "kicker": ("详情页", "Detail page"),
                            "title": ("GitHub Student Developer Pack", "GitHub Student Developer Pack"),
                            "desc": ("学生包包含的工具与领取方式。", "What the pack includes and how to claim it."),
                        },
                        {
                            "kind": "deal",
                            "id": "jetbrains-student-pack",
                            "kicker": ("详情页", "Detail page"),
                            "title": ("JetBrains 学生包：全家桶免费", "JetBrains student pack: all IDEs free"),
                            "desc": ("JetBrains 学生授权的申请条件。", "Eligibility for JetBrains' student licence."),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源与参考", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://docs.github.com/en/education/about-github-education/github-education-for-students/apply-to-github-education-as-a-student",
                            "kicker": ("GitHub Docs", "GitHub Docs"),
                            "title": ("Apply to GitHub Education as a student", "Apply to GitHub Education as a student"),
                            "desc": ("资格、可用证明、学校邮箱要求与申请步骤。", "Eligibility, accepted proof, school email rules and steps."),
                        },
                        {
                            "href": "https://docs.github.com/en/education/about-github-education/github-education-for-students/solving-problems-with-your-github-education-access",
                            "kicker": ("GitHub Docs", "GitHub Docs"),
                            "title": (
                                "Solving problems with your GitHub Education access",
                                "Solving problems with your GitHub Education access",
                            ),
                            "desc": ("被拒常见原因、不合格身份、转移与续期。", "Common rejection reasons, ineligibility, transfers and renewal."),
                        },
                        {
                            "href": "https://github.com/orgs/community/discussions/111352",
                            "kicker": ("GitHub Education 社区（维护者）", "GitHub Education community (maintainer)"),
                            "title": (
                                "Student Developer Pack Application + Copilot Student FAQs",
                                "Student Developer Pack Application + Copilot Student FAQs",
                            ),
                            "desc": ("校区位置与远程学习、现场拍照、姓名与 72 小时生效。", "Campus location and distance learning, live photos, names and 72-hour activation."),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部软件优惠", "All software deals"),
        "deal": ("相关详情", "Related details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}


# ---------------------------------------------------------------- 常青指南页：TopCashback 返现没追踪到，怎么补登（2026-12-07）
# 文章式指南（layout=prose），英区与美区合一页：结论 → 英美差异小表 → 先等 7 天 → 英区：提交、时限、处理时长、
# Compare 保险、被拒后的 Declined Cashback Claim → 美区：提交、超 100 天、处理时长、6 个月未付可关闭 → 提高追踪率
# （英区官方清单）→ 提醒与待核实 → 站内相关 → 来源。事实只取 TopCashback 官方页（2026-12-07 实读）：
# 英区 help/why-didnt-my-purchase-track、lodge-a-missing-cashback-claim、i-have-lodged-...-to-process、
# why-hasnt-my-cashback-tracked-to-my-account、why-has-my-cashback-been-declined；美区 help/transaction-not-showing、
# over-100-days-claim、missing-cash-back-claim 与 topcashback.com/terms（2025-03 版：人工补登 6 个月未付可关闭；
# 部分商家按含税/运费金额计、部分不含）。关闭 VPN 等追踪建议照 TopCashback 英区原话并注明出处（站长已同意保留）。
# 草稿里的菜单路径、「填不含 VAT/运费的小计」、「先加购物车会丢单」、礼品卡付款、「99%」、点名其他返现插件删去；
# 英区页面写有「不直接回复 claim nudge」，按站长删除清单未写入（见交付报告）。表格行 id 仅英区一行挂
# topcashback-uk-signup-10（check_schema 要求表格带站内条目），美区无同产品条目。不放推广 / 邀请链接。
GUIDE_TCB_MISSING_CLAIM: dict = {
    "slug": "topcashback-missing-cashback-claim",
    "topic": ("返现与返利", "Cashback"),
    "layout": "prose",
    "cat": "bank",
    "icon": "bank",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "h1": (
        "TopCashback 返现没追踪到：英区与美区怎么提交补登申请",
        "TopCashback Didn't Track Your Cashback: Missing Claims on the UK and US Sites",
    ),
    "seo_title": (
        "TopCashback 返现没到账：英区美区补登 · 羊毛情报局",
        "TopCashback Missing Cashback Claim: UK and US Sites",
    ),
    "desc": (
        "TopCashback 下单后返现迟迟不出现，英区和美区都是先等 7 天，再提交 Missing Cashback Claim。本文按两站官方帮助页"
        "写清提交时限（通常约 100 天）、处理要多久、被拒后怎么申诉，以及英区官方列出的提高追踪成功率的做法。",
        "TopCashback cashback not showing? Wait 7 days, then file a Missing Cashback Claim. Deadlines, processing times "
        "and declines on the UK and US sites.",
    ),
    "kicker": ("返现与返利 · TopCashback", "CASHBACK · TOPCASHBACK"),
    "crumb": ("TopCashback 返现补登", "TopCashback missing cashback claim"),
    "lead": (
        "通过 TopCashback 下单，几天后收益页还是空的，这在返现站很常见：商家或其联盟网络没把这笔订单回传过来。英区"
        "（topcashback.co.uk）和美区（topcashback.com）是两个独立站点，但处理思路一样：先等 7 天，再在账户里提交"
        "补登申请，把订单信息交给商家核实。下面先用一张小表列出两站的差别，再分开讲。",
        "You bought through TopCashback and days later your earnings page is still empty. It's common on cashback "
        "sites: the retailer or its affiliate network hasn't reported the order. The UK site (topcashback.co.uk) and "
        "the US site (topcashback.com) are separate, but the approach is the same: wait 7 days, then submit a claim "
        "from your account so the retailer can check the order. A small table shows how the two sites differ, then "
        "each gets its own section.",
    ),
    "read_note": (
        "TopCashback 英区与美区官方帮助页及美区条款，2026-12-07 读取；各商家时限以其返现页条款为准。",
        "TopCashback's official UK and US help pages and US terms, read 7 Dec 2026; each retailer's limits are in its "
        "offer terms.",
    ),
    "meta_note": ("TopCashback 官方帮助页", "TopCashback help pages"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("TopCashback 返现补登（Missing Cashback Claim）", "TopCashback Missing Cashback Claims"),
    "card": {
        "icon": "bank",
        "kicker": ("返现攻略", "CASHBACK GUIDE"),
        "title": (
            "TopCashback 返现没追踪到：英区美区补登",
            "TopCashback missing cashback: UK and US claims",
        ),
        "desc": (
            "等 7 天、约 100 天时限、处理时长与被拒申诉 →",
            "The 7-day wait, ~100-day limit, timings and declines →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：等 7 天，再补登", "The short answer: wait 7 days, then claim"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("何时提交", "When to claim"),
                            "v": (
                                "英区和美区都写明：交易最多 7 天才会出现，超过 7 天仍没有，再提交 Missing Cashback Claim。",
                                "Both sites say transactions can take up to 7 days to appear; if it's still missing "
                                "after that, submit a Missing Cashback Claim.",
                            ),
                        },
                        {
                            "k": ("别拖", "Don't wait too long"),
                            "v": (
                                "多数商家的补登时限约为购买后 100 天，具体写在该商家返现页的条款里。",
                                "Most retailers allow claims for about 100 days from purchase; the exact limit is in "
                                "the retailer's terms on its offer page.",
                            ),
                        },
                        {
                            "k": ("要有耐心", "Be patient"),
                            "v": (
                                "英区说通常 1–3 个月，美区说 2–3 个月，都要等商家和联盟网络核实。",
                                "The UK site says usually 1 to 3 months and the US site 2 to 3 months, while the "
                                "retailer and its network check the order.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "compare",
            "short": ("英美差异", "UK vs US"),
            "h2": ("英区与美区的差别", "How the UK and US sites differ"),
            "blocks": [
                {
                    "t": "table",
                    "key": "tcb-uk-us",
                    "caption": (
                        "按两站官方帮助页与美区条款整理（2026-12-07）；具体商家的时限以其返现页条款为准。",
                        "From each site's help pages and the US terms (7 Dec 2026); a retailer's own limits are in "
                        "its offer terms.",
                    ),
                    "head": [
                        ("站点", "Site"),
                        ("多久后可补登", "Claim after"),
                        ("提交时限", "Claim window"),
                        ("处理时长与说明", "Processing and notes"),
                        ("来源", "Source"),
                    ],
                    "rows": [
                        {
                            "id": "topcashback-uk-signup-10",
                            "name": ("TopCashback 英区", "TopCashback UK"),
                            "value": ("7 天", "7 days"),
                            "gate": ("通常约 100 天；表单选不了日期就开工单", "Usually about 100 days; ticket if the form won't take the date"),
                            "region": (
                                "每隔几周分批提交，通常 1–3 个月；Compare 车险/家财险 8 周、宠物险 12 周才追踪",
                                "Sent in batches every few weeks, usually 1 to 3 months; Compare car/home insurance "
                                "tracks in 8 weeks, pet in 12",
                            ),
                            "src": [
                                {
                                    "href": "https://www.topcashback.co.uk/help/lodge-a-missing-cashback-claim/",
                                    "label": ("英区帮助", "UK help"),
                                },
                            ],
                        },
                        {
                            "name": ("TopCashback 美区", "TopCashback US"),
                            "value": ("7 天", "7 days"),
                            "gate": ("超过 100 天有时不能受理，可联系争取例外", "Over 100 days may not be reviewed; ask about exceptions"),
                            "region": (
                                "通常 2–3 个月；人工补登 6 个月仍未获商家支付，TopCashback 保留关闭的权利",
                                "Usually 2 to 3 months; TopCashback may close a manual claim the retailer still hasn't "
                                "paid after six months",
                            ),
                            "src": [
                                {
                                    "href": "https://www.topcashback.com/help/missing-cash-back-claim/",
                                    "label": ("美区帮助", "US help"),
                                },
                            ],
                        },
                    ],
                },
            ],
        },
        {
            "key": "uk",
            "short": ("英区", "UK"),
            "h2": ("英区：提交、时限与处理", "UK: submitting, limits and processing"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("提交", "Submitting"),
                            "text": (
                                "超过 7 天仍未追踪，在帮助页的 Lodge Missing Cashback Claim 入口提交，填写订单信息供 TopCashback "
                                "转给商家；信息有误可能导致被拒。",
                                "If it hasn't tracked after 7 days, use the Lodge Missing Cashback Claim link on the help "
                                "page and give your order details for TopCashback to send to the retailer; wrong details "
                                "can get the claim rejected.",
                            ),
                        },
                        {
                            "b": ("超过约 100 天", "Past about 100 days"),
                            "text": (
                                "多数商家时限约为购买后 100 天，写在商家返现页条款里。表单选不了你的购买日期时，提交工单，"
                                "TopCashback 会问商家和联盟网络还能否受理。",
                                "Most retailers allow about 100 days, stated in the offer terms. If the form won't let "
                                "you pick your purchase date, open a support ticket and TopCashback will check whether "
                                "the retailer and network can still accept it.",
                            ),
                        },
                        {
                            "b": ("为什么慢", "Why it's slow"),
                            "text": (
                                "提交后先检查表单是否完整，缺订单号或邮箱会联系你补；补登每隔几周分批发出，发出时会通知你；之后"
                                "等联盟网络和商家处理，通常 1–3 个月，有时更久。",
                                "TopCashback first checks the form and contacts you if the order number or email is "
                                "missing. Claims go out in batches every few weeks, with a message when yours is sent; "
                                "then the network and retailer process it, usually in 1 to 3 months, sometimes longer.",
                            ),
                        },
                        {
                            "b": ("Compare 保险追踪更慢", "Compare insurance tracks later"),
                            "text": (
                                "经 TopCashback Compare 买保险：厢式车、摩托车、汽车、家财险要 8 周，宠物险 12 周；旅行险、能源、"
                                "宽带、手机最多 7 天。",
                                "Insurance through TopCashback Compare: van, motorbike, car and home take 8 weeks, pet "
                                "12 weeks; travel, energy, broadband and mobile up to 7 days.",
                            ),
                        },
                        {
                            "b": ("误关了申请", "Closed a claim by mistake"),
                            "text": ("提交工单说明是哪一条，TopCashback 会重新打开。", "Open a ticket naming the claim and it will be reopened."),
                        },
                    ],
                },
            ],
        },
        {
            "key": "declined",
            "short": ("英区被拒", "UK declines"),
            "h2": ("英区：返现被划掉（Declined）怎么办", "UK: what to do when cashback is declined"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "返现被划掉，表示商家认定这笔不符合返现条件；有时也会显示为可提现但金额 £0.00。TopCashback 不一定"
                        "知道原因，官方列出的常见原因如下。",
                        "Crossed-out cashback means the retailer marked the purchase ineligible; sometimes it shows as "
                        "available to pay out at £0.00. TopCashback isn't always told why; these are the common "
                        "reasons it lists.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("订单有变动", "Order changes"),
                            "text": ("取消、修改或退回全部或部分订单。", "Cancelling, amending or returning all or part of the order."),
                        },
                        {
                            "b": ("用了未列出的优惠码", "Unlisted codes"),
                            "text": (
                                "使用了 TopCashback 页面没显示的优惠券、折扣或促销码。",
                                "Using a voucher, discount or promo code not shown on TopCashback.",
                            ),
                        },
                        {
                            "b": ("没有在线完成购买", "Not completed online"),
                            "text": (
                                "只拿报价或访问不下单、用保存或续期的报价成交、改为电话下单。",
                                "Only getting a quote or visiting without buying, using a saved or renewed quote, or "
                                "finishing by phone.",
                            ),
                        },
                        {
                            "b": ("不满足商家条款", "Retailer terms"),
                            "text": (
                                "不符合商家的返现排除项与条款，或优惠仅限新客；TopCashback 也可能不是你下单前最后访问的网站。",
                                "Not meeting the retailer's exclusions and terms, or a new-customer-only offer; or "
                                "TopCashback wasn't the last site you visited before buying.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("不同意可以申诉", "You can challenge it"),
                    "text": (
                        "认为不该被拒，在同一个补登入口提交 Declined Cashback Claim，请 TopCashback 代你向商家申诉。",
                        "If you disagree, submit a Declined Cashback Claim from the same claims page and TopCashback will "
                        "challenge it with the retailer.",
                    ),
                },
            ],
        },
        {
            "key": "us",
            "short": ("美区", "US"),
            "h2": ("美区：提交、超 100 天与处理", "US: submitting, past 100 days and processing"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("先自查", "Check first"),
                            "text": (
                                "交易最多 7 天才出现。超过 7 天，先确认下单前刚从 TopCashback.com 点进商家，并且没用 TopCashback "
                                "未认可的其他优惠券或促销；都没问题就在账户里提交 Missing Cash Back Claim。",
                                "Transactions can take up to 7 days. After that, confirm you clicked through "
                                "TopCashback.com just before buying and used no coupons or promotions TopCashback hadn't "
                                "approved; if all is fine, file a Missing Cash Back Claim from your account.",
                            ),
                        },
                        {
                            "b": ("超过 100 天", "Over 100 days"),
                            "text": (
                                "受商家规则限制，超过 100 天的购买有时无法受理，但仍可以联系，TopCashback 可能按商家政策例外处理；"
                                "近期被拒且已超 100 天的，同样可以发送详情。",
                                "Retailer rules sometimes stop claims older than 100 days, but you can still get in "
                                "touch and TopCashback may make exceptions under the retailer's policy, including for "
                                "recently declined purchases.",
                            ),
                        },
                        {
                            "b": ("处理时长", "Processing time"),
                            "text": (
                                "TopCashback 检查信息后提交给商家的联盟网络调查，需要两到三个月，期间会通知进展。",
                                "TopCashback checks the claim and sends it to the retailer's affiliate network, which "
                                "takes two to three months; it keeps you updated.",
                            ),
                        },
                        {
                            "b": ("条款里的规则", "What the terms say"),
                            "text": (
                                "补登获付时金额可能低于预期，可以提出疑问；人工补登 6 个月仍未获商家支付，TopCashback 保留关闭的权利。"
                                "条款还写明返现确认可能要购买后 30 天以上，且有的商家按含税、含运费金额计算，有的不含。",
                                "A paid claim may come in lower than expected, which you can query; TopCashback may close "
                                "a manual claim unpaid after six months. The terms also say confirmation can take 30 days "
                                "or more, and some retailers include tax and delivery in the cashback base while others "
                                "don't.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "tips",
            "short": ("提高追踪率", "Better tracking"),
            "h2": ("下次怎么减少丢单：英区官方清单", "Fewer missed orders next time: the UK site's checklist"),
            "lead": (
                "以下是 TopCashback 英区帮助页「Why didn't my purchase track?」列出的做法，照原意转述。",
                "These come from the UK help page \"Why didn't my purchase track?\", paraphrased.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("关掉干扰追踪的软件", "Turn off software that blocks tracking"),
                            "text": (
                                "TopCashback 的原话：关闭 VPN、广告拦截和隐私软件，它们可能让商家认不出你来自 TopCashback。",
                                "In TopCashback's words: disable VPNs, ad blockers and privacy software, as they can stop "
                                "the retailer recognising your visit from TopCashback.",
                            ),
                        },
                        {
                            "b": ("浏览器与缓存", "Browser and cache"),
                            "text": (
                                "尽量用 Google Chrome（TopCashback 测试中追踪成功率最高）；购物前清除缓存和 Cookie。",
                                "Use Google Chrome where possible (highest tracking rate in TopCashback's testing), and "
                                "clear cache and cookies before shopping.",
                            ),
                        },
                        {
                            "b": ("只留一个返现或优惠券插件", "One cashback or voucher extension"),
                            "text": (
                                "用 TopCashback 插件时，退出其他返现或优惠券插件，免得点击记录被覆盖。",
                                "If you use the TopCashback extension, log out of other cashback or coupon extensions so "
                                "they don't override your click.",
                            ),
                        },
                        {
                            "b": ("点击后立即下单", "Buy straight after clicking"),
                            "text": (
                                "下单前才从 TopCashback 点进去，中途不访问其他网站或比价站；只开一个商家标签页；从空购物车开始。",
                                "Click through just before buying without visiting other sites or comparison sites; "
                                "keep one retailer tab open; start with an empty basket.",
                            ),
                        },
                        {
                            "b": ("多单各点一次", "One click per order"),
                            "text": (
                                "分几单下时，每单之前都要点一次 Get Cashback；下单前看商家返现页条款确认符合条件。",
                                "For several orders, click Get Cashback before each one, and check the offer terms first.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "caution",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("美区的追踪建议", "US tracking tips"),
                            "text": (
                                "上面的清单出自英区帮助页；美区帮助页只写了刚点击后下单、不用未认可优惠券两条，其余是否同样适用待核实。",
                                "The checklist is from the UK help page; the US page only mentions clicking through just "
                                "before buying and avoiding unapproved coupons, so the rest is unverified for the US.",
                            ),
                        },
                        {
                            "b": ("结果由商家决定", "The retailer decides"),
                            "text": (
                                "美区条款写明，TopCashback、商家或其追踪机构的决定为最终决定；补登成功与否、金额多少都不保证。",
                                "The US terms say the decision of TopCashback, the retailer or its tracking agent is "
                                "final; neither success nor the amount is guaranteed.",
                            ),
                        },
                        {
                            "b": ("其他站点", "Other sites"),
                            "text": (
                                "本文只讲英区和美区；澳区等其他 TopCashback 站点规则以各自帮助页为准。",
                                "This page covers the UK and US sites only; other TopCashback sites have their own help "
                                "pages.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "站内三篇 TopCashback 实操都要等追踪，丢单时按本文补登；英区新会员注册奖励见条目页。",
                        "Our three TopCashback walkthroughs all depend on tracking; if an order goes missing, claim as "
                        "described here. The UK new-member bonus is in its entry.",
                    ),
                },
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "guide",
                            "slug": "topcashback-asda-mobile-uk-esim",
                            "kicker": ("英区返现攻略", "UK CASHBACK GUIDE"),
                            "title": ("Asda Mobile £5/3GB：返 £14，净约 £9", "Asda Mobile £5/3GB: £14 back, about £9 net"),
                            "desc": ("Confused.com Sim Only 渠道 →", "Through Confused.com Sim Only →"),
                        },
                        {
                            "kind": "guide",
                            "slug": "topcashback-lebara-uk-esim",
                            "kicker": ("英区返现攻略", "UK CASHBACK GUIDE"),
                            "title": ("Lebara £1.48：两单拿回 £26", "Lebara at £1.48: £26 back on two orders"),
                            "desc": ("Uswitch 与 Confused.com 各一单 →", "One order on each route →"),
                        },
                        {
                            "kind": "guide",
                            "slug": "topcashback-lyca-mobile-us",
                            "kicker": ("美区返现攻略", "US CASHBACK GUIDE"),
                            "title": ("Lyca 18GB $7.50：$32 返现怎么拿", "Lyca 18GB at $7.50: claim $32 back"),
                            "desc": ("注册、点对套餐、关续费、等追踪 →", "Sign up, pick the plan, stop renewal, wait →"),
                        },
                        {
                            "kind": "deal",
                            "id": "topcashback-uk-signup-10",
                            "kicker": ("详情页", "Detail page"),
                            "title": ("TopCashback UK 新会员 £10 注册奖励", "TopCashback UK £10 new-member bonus"),
                            "desc": ("活动条件与时间（已结束条目）。", "Conditions and dates (ended offer)."),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源与参考", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://www.topcashback.co.uk/help/why-didnt-my-purchase-track/",
                            "kicker": ("TopCashback 英区", "TopCashback UK"),
                            "title": ("Why didn't my purchase track?", "Why didn't my purchase track?"),
                            "desc": ("7 天后补登与提高追踪率的清单。", "The 7-day rule and the tracking checklist."),
                        },
                        {
                            "href": "https://www.topcashback.co.uk/help/lodge-a-missing-cashback-claim/",
                            "kicker": ("TopCashback 英区", "TopCashback UK"),
                            "title": ("I need to submit a missing cashback claim", "I need to submit a missing cashback claim"),
                            "desc": ("提交入口、约 100 天时限与超期开工单。", "Where to claim, the ~100-day limit and tickets."),
                        },
                        {
                            "href": "https://www.topcashback.co.uk/help/i-have-lodged-a-missing-cashback-claim-why-is-it-taking-so-long-for-you-to-process/",
                            "kicker": ("TopCashback 英区", "TopCashback UK"),
                            "title": (
                                "I have lodged a 'missing cashback' claim; why is it taking so long for you to process?",
                                "I have lodged a 'missing cashback' claim; why is it taking so long for you to process?",
                            ),
                            "desc": ("分批提交与通常 1–3 个月。", "Batches and the usual 1 to 3 months."),
                        },
                        {
                            "href": "https://www.topcashback.co.uk/help/why-hasnt-my-cashback-tracked-to-my-account/",
                            "kicker": ("TopCashback 英区", "TopCashback UK"),
                            "title": ("Why hasn't my cashback tracked to my account?", "Why hasn't my cashback tracked to my account?"),
                            "desc": ("Compare 保险 8 周与 12 周的追踪时间。", "Compare insurance tracking at 8 and 12 weeks."),
                        },
                        {
                            "href": "https://www.topcashback.co.uk/help/why-has-my-cashback-been-declined/",
                            "kicker": ("TopCashback 英区", "TopCashback UK"),
                            "title": ("Why has my cashback been declined?", "Why has my cashback been declined?"),
                            "desc": ("被拒常见原因与 Declined Cashback Claim。", "Common decline reasons and the Declined Cashback Claim."),
                        },
                        {
                            "href": "https://www.topcashback.com/help/transaction-not-showing/",
                            "kicker": ("TopCashback 美区", "TopCashback US"),
                            "title": (
                                "Why is my transaction not showing on my Earnings page?",
                                "Why is my transaction not showing on my Earnings page?",
                            ),
                            "desc": ("7 天与未认可优惠券。", "The 7 days and unapproved coupons."),
                        },
                        {
                            "href": "https://www.topcashback.com/help/over-100-days-claim/",
                            "kicker": ("TopCashback 美区", "TopCashback US"),
                            "title": (
                                "Can I still submit a claim if my purchase is over 100 days old?",
                                "Can I still submit a claim if my purchase is over 100 days old?",
                            ),
                            "desc": ("超过 100 天的处理方式。", "What happens past 100 days."),
                        },
                        {
                            "href": "https://www.topcashback.com/help/missing-cash-back-claim/",
                            "kicker": ("TopCashback 美区", "TopCashback US"),
                            "title": (
                                "What happens after I submit a Missing Cash Back Claim?",
                                "What happens after I submit a Missing Cash Back Claim?",
                            ),
                            "desc": ("提交后的流程与两到三个月。", "The process and two to three months."),
                        },
                        {
                            "href": "https://www.topcashback.com/terms/",
                            "kicker": ("TopCashback 美区条款", "TopCashback US terms"),
                            "title": ("Terms and Conditions", "Terms and Conditions"),
                            "desc": ("人工补登 6 个月未付可关闭、返现确认时间。", "Closing manual claims after six months, confirmation timing."),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部银行/汇款优惠", "All banking deals"),
        "deal": ("相关详情", "Related details"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}
# ---------------------------------------------------------------- 限时指南页：POVNOMAD 2026 圣诞 eSIM 抽奖（2026-12-07）
# 事实只取 POVNOMAD 官方活动页 /en/advent-calendar/ 与《Advent Calendar 2026: Terms of
# Participation》（As of 3 December 2026，德语版有法律效力），2026-12-07 两页全文实读：
# 11-30 起报名、12/1–24 每天一次、12/24 12:00（Europe/Berlin）截止；18+；一人一邮箱；
# 概率三列（1–23 日 / 24 日 / 24 日且满 7 个参与日）与总量 250/79/56/28/28/3＝444 张；
# 每日上限 1–23 日 10/3/2/1/1（17 张）、24 日 20/10/10/5/5/3（53 张）；附录 1 居住地 37 国
# （欧盟 27 + 冰岛/列支敦士登/挪威 + 瑞士、土耳其、美国、摩纳哥、直布罗陀、根西、泽西，无英国、
# 无任何亚洲国家）；附录 2 旅行国 57 / 50GB 32 / 非 EU-EEA 居民可加选 33 个 EU/EEA 国（摩纳哥除外）；
# 1/31 前选国、14 天内送达、送达后 120 天内激活；收藏账户上限 20GB、12/24 12:00–1/31 23:59 兑换；
# 礼物码 +1GB（满 7 天 +3GB），3/31 前在 App 用、限 3GB 以上国家/欧洲套餐。
# 期望值与分布是本站按条款概率算的（每次独立、未扣每日上限，正文写明口径）；不发邀请链接。
GUIDE_POVNOMAD_XMAS: dict = {
    "slug": "povnomad-advent-calendar",
    "topic": ("eSIM 流量", "eSIM data"),
    "layout": "prose",
    "cat": "esim",
    "icon": "esim",
    "published": "2026-12-07",
    "verified": "2026-12-07",
    "end": "2026-12-24",
    "ended_t": ("这场抽奖已经在 2026-12-24 12:00 结束", "This draw closed on 24 December 2026"),
    "ended_b": (
        "转盘不再开奖，没在 1 月 31 日前选目的地国家的奖品按条款作废。POVNOMAD 常驻的 100MB/7 天免费试用还在，"
        "入口在本页「站内相关」。",
        "The wheel is closed, and prizes not assigned to a destination country by 31 January are forfeited under the "
        "terms. POVNOMAD's standing 100MB/7-day free trial is still live under Related on this page.",
    ),
    "h1": (
        "POVNOMAD 2026 圣诞 eSIM 抽奖：参与地区、每日中奖率与兑奖期限",
        "POVNOMAD's 2026 Christmas eSIM Draw: Who Can Enter, Daily Odds and Claim Deadlines",
    ),
    "seo_title": (
        "POVNOMAD 圣诞 eSIM 抽奖：94.2% 空奖、12/24 截止",
        "POVNOMAD Advent eSIM Draw: 94.2% Blank, Ends 24 Dec",
    ),
    "desc": (
        "POVNOMAD 圣诞转盘送 444 张旅行 eSIM，截止 12/24，只有 37 个居住国能参加。本页核对六档概率、每日上限与兑奖期限，并算清 24 天期望。",
        "POVNOMAD gives away 444 travel eSIMs, one spin a day until 24 Dec. Only 37 residence countries can enter; odds, "
        "daily caps, deadlines and expected value.",
    ),
    "kicker": ("限时活动 · eSIM 抽奖", "LIMITED-TIME PRIZE DRAW"),
    "crumb": ("POVNOMAD 圣诞 eSIM 抽奖", "POVNOMAD advent eSIM draw"),
    "lead": (
        "POVNOMAD 从 12 月 1 日起每天开一扇门，转一次轮盘，奖品是 1–50GB 的旅行 eSIM，全球一共 444 张。不用买、不用绑卡，"
        "代价是每天一次点击和很高的空奖率：平日 94.2% 什么都转不到。这篇按官方条款逐条核对参与资格、六档概率、每天的上限"
        "和兑奖时间线，再算清「每天 10 秒」到底值不值。",
        "From 1 December POVNOMAD opens one door a day: a single spin, a travel eSIM of 1 to 50GB, 444 of them in total "
        "worldwide. No purchase and no card, but a high chance of nothing — 94.2% on a normal day. This page checks the "
        "eligibility list, the six prize tiers, the daily caps and the claim timeline against the official terms, then "
        "works out what ten seconds a day is actually worth.",
    ),
    "read_note": (
        "POVNOMAD 官方活动页与《Advent Calendar 2026 参与条款》（2026-12-03 版，德语版为准），2026-12-07 逐页读取；"
        "名单与数字都按官方原文核对，期望值由本站按条款概率计算。",
        "POVNOMAD's official advent calendar page and its 2026 terms of participation (version of 3 December 2026, "
        "German version binding), both read in full on 7 December 2026; lists and figures follow the official text, and "
        "the expected values are our own calculation from the published odds.",
    ),
    "meta_note": ("POVNOMAD 官方活动页与条款", "POVNOMAD's page and terms"),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("POVNOMAD 2026 圣诞 eSIM 抽奖", "POVNOMAD 2026 advent eSIM draw"),
    "card": {
        "icon": "esim",
        "kicker": ("限时攻略 · 圣诞抽奖", "LIMITED-TIME GUIDE"),
        "title": (
            "POVNOMAD 圣诞 eSIM 抽奖：37 国可参与、94.2% 空奖",
            "POVNOMAD advent eSIM draw: 37 countries, 94.2% blank",
        ),
        "desc": (
            "参与地区、六档概率、24 天期望与兑奖期限 →",
            "Who can enter, the odds, 24 days of spins and the deadlines →",
        ),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：能参加的只有 37 国，平日九成四空奖", "The short answer: 37 countries, 94.2% blank"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("谁能参加", "Who can enter"),
                            "v": (
                                "只限 37 个居住国：欧盟 27 国加冰岛、列支敦士登、挪威，再加瑞士、土耳其、美国、摩纳哥、"
                                "直布罗陀、根西、泽西。英国、加拿大、澳大利亚和整个亚洲都不在名单上——住这些地方的人"
                                "注册就过不了。",
                                "Only 37 countries of residence: the 27 EU states plus Iceland, Liechtenstein and Norway, "
                                "then Switzerland, Turkey, the USA, Monaco, Gibraltar, Guernsey and Jersey. The UK, "
                                "Canada, Australia and all of Asia are absent, so residents there cannot sign up.",
                            ),
                        },
                        {
                            "k": ("给什么", "What you get"),
                            "v": (
                                "444 张旅行 eSIM：1GB 250 张、3GB 79 张、5GB 56 张、10GB 28 张、20GB 28 张，50GB 只有 "
                                "3 张且只在 12 月 24 日。纯数据、没有号码，不能转让、不折现。",
                                "444 travel eSIMs: 250 at 1GB, 79 at 3GB, 56 at 5GB, 28 each at 10GB and 20GB, and just "
                                "three 50GB cards on 24 December only. Data only, no phone number, not transferable "
                                "and no cash alternative.",
                            ),
                        },
                        {
                            "k": ("中奖率", "The odds"),
                            "v": (
                                "每次转盘的概率固定：平日 1GB 4%、3GB 1%、5GB 0.5%、10GB 0.2%、20GB 0.1%，空奖 94.2%；"
                                "24 日整体抬高，参与满 7 天再翻倍。",
                                "Every spin has a fixed chance: 4% for 1GB, 1% for 3GB, 0.5% for 5GB, 0.2% for 10GB "
                                "and 0.1% for 20GB on a normal day, with 94.2% for nothing. The final day raises all "
                                "of them, and seven days of participation doubles them again.",
                            ),
                        },
                        {
                            "k": ("每天 10 秒值不值", "Is ten seconds a day worth it"),
                            "v": (
                                "按名义概率，24 天全转的期望约 3.7GB，参与满 7 天约 4.2GB；78% 的人（满 7 天 82%）至少"
                                "中一次，但一半人总共不超过 2GB，中到 10GB 以上的只有约 8%–10%。顺手一转可以，指望它省下"
                                "买流量的钱不现实。",
                                "At the published odds, spinning all 24 days is worth about 3.7GB in expectation, or "
                                "4.2GB with seven days of participation. 78% (82%) of players win at least once, but half of all "
                                "players end with 2GB or less and only about 8–10% ever land a 10GB or larger prize. "
                                "Fine as a habit, not a way to avoid buying data.",
                            ),
                        },
                        {
                            "k": ("截止与兑奖", "Deadlines"),
                            "v": (
                                "2026-12-24 12:00 德国时间（北京、香港、新加坡 19:00）停转；中奖后最晚 2027-01-31 "
                                "选目的地国家，逾期作废；eSIM 在选国后 14 天内邮件送达，送达后 120 天内要激活。",
                                "Spinning stops at 12:00 German time on 24 December 2026 (19:00 in Beijing, Hong Kong "
                                "and Singapore). Prizes must be assigned to a destination country by 31 January 2027 or "
                                "they are forfeited; the eSIM then arrives by email within 14 days and has to be "
                                "activated within 120 days of delivery.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "who",
            "short": ("参与资格", "Eligibility"),
            "h2": ("参与资格：37 个居住国，一个亚洲国家都没有", "Eligibility: 37 countries of residence, none in Asia"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "条款附录 1 列出 37 个居住国，报名时和每次转盘都会校验。中奖后选奖品国时还要填一次居住国，"
                        "填了不能改，并适用于这个邮箱之后的所有奖品；如果填错且能被证明，只能联系客服。",
                        "Annex 1 of the terms lists 37 countries of residence, checked when you sign up and on every "
                        "spin. When you choose a prize country you state your residence once; it cannot be changed "
                        "afterwards, applies to every later prize on that email, and a demonstrably wrong entry can "
                        "only be fixed through support.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("欧盟 27 国", "The 27 EU states"),
                            "text": (
                                "奥地利、比利时、保加利亚、克罗地亚、塞浦路斯、捷克、丹麦、爱沙尼亚、芬兰、法国、德国、"
                                "希腊、匈牙利、爱尔兰、意大利、拉脱维亚、立陶宛、卢森堡、马耳他、荷兰、波兰、葡萄牙、"
                                "罗马尼亚、斯洛伐克、斯洛文尼亚、西班牙、瑞典。",
                                "Austria, Belgium, Bulgaria, Croatia, Cyprus, Czechia, Denmark, Estonia, Finland, France, "
                                "Germany, Greece, Hungary, Ireland, Italy, Latvia, Lithuania, Luxembourg, Malta, the "
                                "Netherlands, Poland, Portugal, Romania, Slovakia, Slovenia, Spain and Sweden.",
                            ),
                        },
                        {
                            "b": ("欧洲经济区其余三国", "The rest of the EEA"),
                            "text": (
                                "冰岛、列支敦士登、挪威。",
                                "Iceland, Liechtenstein and Norway.",
                            ),
                        },
                        {
                            "b": ("名单里的非欧盟国家", "Non-EU countries on the list"),
                            "text": (
                                "瑞士、土耳其、美国，以及摩纳哥、直布罗陀、根西、泽西。",
                                "Switzerland, Turkey and the USA, plus Monaco, Gibraltar, Guernsey and Jersey.",
                            ),
                        },
                        {
                            "b": ("明确不在名单", "Explicitly not on the list"),
                            "text": (
                                "英国、加拿大、澳大利亚、新西兰、日本、韩国、新加坡、马来西亚、泰国、中国内地、香港、"
                                "台湾、印度、巴西等。条款只允许名单内国家的人参加，本站不给规避建议。",
                                "The UK, Canada, Australia, New Zealand, Japan, South Korea, Singapore, Malaysia, "
                                "Thailand, mainland China, Hong Kong, Taiwan, India, Brazil and others. The terms allow "
                                "only residents of the listed countries; we give no workaround advice.",
                            ),
                        },
                        {
                            "b": ("年龄与账号", "Age and accounts"),
                            "text": (
                                "18 岁以上，一人一个邮箱；主办方本人、员工及亲属不参加。",
                                "18 or over, one email address per person; the organiser, its staff and their "
                                "relatives are excluded.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("中文读者里能参加的是少数", "Most Chinese-speaking readers cannot enter"),
                    "text": (
                        "名单完全由欧洲国家、美国、土耳其和几个欧洲属地组成：住在德国、法国、荷兰、西班牙、爱尔兰、"
                        "瑞士、美国的华人可以参加，回中国、香港、日本、新加坡旅行时都能用上奖品；住在中国内地、香港、"
                        "台湾、新加坡、马来西亚的人只能看规则，转不了轮盘。",
                        "The list is made up entirely of European countries, the USA, Turkey and a few European "
                        "territories: Chinese speakers living in Germany, France, the Netherlands, Spain, Ireland, "
                        "Switzerland or the USA can enter and use a prize on a trip to mainland China, Hong Kong, Japan "
                        "or Singapore; readers in mainland China, Hong Kong, Taiwan, Singapore or Malaysia can only "
                        "read the rules.",
                    ),
                },
            ],
        },
        {
            "key": "how",
            "short": ("参与方式", "How to take part"),
            "h2": ("参与方式：一个邮箱、一天一次、同日同结果", "How it works: one email, one spin a day, one result"),
            "blocks": [
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "11 月 30 日起在活动页填邮箱报名，勾选 18 岁以上并接受条款，再点邮件里的确认链接。"
                                "用 POVNOMAD App 参加的人用账号邮箱自动算已确认，不用再点。",
                                "From 30 November, enter your email on the calendar page, confirm you are 18 or over "
                                "and accept the terms, then click the confirmation link in the email. Participants "
                                "using the POVNOMAD app count as confirmed on their account email, with no extra link.",
                            ),
                        },
                        {
                            "text": (
                                "每天 0:00（德国时间，北京、香港、新加坡 07:00）开一扇新门，读完当天的旅行小贴士"
                                "就可以转轮盘。一天只有一次，同一天换设备再转还是同一个结果。",
                                "At 00:00 German time (07:00 in Beijing, Hong Kong and Singapore) a new door opens; "
                                "read the day's travel tip and spin. One spin per day: spinning again the same day, "
                                "even on another device, returns the same result.",
                            ),
                        },
                        {
                            "text": (
                                "结果当下显示，也会发邮件。中奖后当天 23:59 前选「立即兑换」或「存入收藏」；什么都不选，"
                                "默认存进收藏账户。",
                                "The result appears immediately and arrives by email. By 23:59 that day, choose "
                                "\"redeem now\" or \"collect\"; if you choose nothing, the prize goes into your "
                                "collection account by default.",
                            ),
                        },
                        {
                            "text": (
                                "想要 24 日的翻倍，24 日之前至少转过 6 天——24 日当天也算一个参与日，系统按已确认的邮箱"
                                "自动计数，不用申请。",
                                "For the doubled odds on 24 December you need at least six earlier spin days; the 24th "
                                "itself counts as a participation day, and the system counts them per confirmed email "
                                "with nothing to apply for.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("没确认邮箱就中奖，奖品只保留到当天 23:59", "An unconfirmed win lasts only until 23:59"),
                    "text": (
                        "先确认邮箱再转最稳；万一先中了，立刻去点确认链接。过了当天 23:59 奖品作废，而且这张不再计入"
                        "当天各档的上限。",
                        "Confirm the email before spinning where you can; if you win first, click the confirmation link "
                        "straight away. After 23:59 that day the prize is forfeited and no longer counts against the "
                        "day's caps.",
                    ),
                },
            ],
        },
        {
            "key": "odds",
            "short": ("概率与上限", "Odds and caps"),
            "h2": ("概率与上限：六档奖项、每天送完即止", "The odds: six tiers, daily caps, first come first served"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "轮盘上 8 个扇区一样大，动画只是表演：结果在轮子转之前就由服务器定好，扇区大小和概率无关。"
                        "下面按奖项列三列概率——平日、24 日、24 日且参与满 7 天。",
                        "The wheel has eight equal segments and the animation is theatre: the server decides the result "
                        "before the wheel turns, and segment size says nothing about the odds. Each prize below shows "
                        "three figures: a normal day, 24 December, and 24 December with seven days of participation.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("1 GB", "1 GB"),
                            "text": (
                                "平日 4%、24 日 8%、满 7 天 16%；全球共 250 张，平日每天最多 10 张，24 日最多 20 张。",
                                "4% on a normal day, 8% on 24 December, 16% with seven days; 250 in total, at most 10 a "
                                "day on normal days and 20 on 24 December.",
                            ),
                        },
                        {
                            "b": ("3 GB", "3 GB"),
                            "text": (
                                "平日 1%、24 日 3%、满 7 天 6%；全球共 79 张，平日每天最多 3 张，24 日最多 10 张。",
                                "1%, 3% and 6%; 79 in total, at most 3 a day on normal days and 10 on 24 December.",
                            ),
                        },
                        {
                            "b": ("5 GB", "5 GB"),
                            "text": (
                                "平日 0.5%、24 日 2%、满 7 天 4%；全球共 56 张，平日每天最多 2 张，24 日最多 10 张。",
                                "0.5%, 2% and 4%; 56 in total, at most 2 a day on normal days and 10 on 24 December.",
                            ),
                        },
                        {
                            "b": ("10 GB", "10 GB"),
                            "text": (
                                "平日 0.2%、24 日 1%、满 7 天 2%；全球共 28 张，平日每天最多 1 张，24 日最多 5 张；"
                                "每人最多中一次 10GB 及以上。",
                                "0.2%, 1% and 2%; 28 in total, at most 1 a day on normal days and 5 on 24 December; "
                                "each person can win one prize of 10GB or more in total.",
                            ),
                        },
                        {
                            "b": ("20 GB", "20 GB"),
                            "text": (
                                "平日 0.1%、24 日 0.5%、满 7 天 1%；全球共 28 张，平日每天最多 1 张，24 日最多 5 张；"
                                "同样每人限一次 10GB 及以上。",
                                "0.1%, 0.5% and 1%; 28 in total, at most 1 a day on normal days and 5 on 24 December, "
                                "and the same one-per-person rule applies.",
                            ),
                        },
                        {
                            "b": ("50 GB", "50 GB"),
                            "text": (
                                "只在 24 日：0.2%，满 7 天 0.4%；全球只有 3 张，24 日当天最多 3 张，不能存进收藏账户。",
                                "24 December only: 0.2%, or 0.4% with seven days; just three in total, all on the final "
                                "day, and it cannot be collected.",
                            ),
                        },
                        {
                            "b": ("空奖", "Nothing"),
                            "text": (
                                "平日 94.2%、24 日 85.3%、满 7 天 70.6%。",
                                "94.2% on a normal day, 85.3% on 24 December and 70.6% with seven days.",
                            ),
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": (
                        "每天每档送完即止：转到当天已经没有余量的档，结果按空奖算，所以实际中奖率只会比标称低。轮盘下方"
                        "会显示当天还剩什么；如果总预算提前送完，整场活动停止发奖。1、3、5GB 可以反复中，10GB 及以上"
                        "每人只中一次——之后转到那几档同样是空奖，但每天仍然可以继续转。",
                        "Once a tier is given out for the day it cannot be won again: a spin that lands on it ends "
                        "without a prize, so the real hit rate is lower than the published figures. The page shows "
                        "what is left below the wheel, and if the overall budget runs out early the draw stops paying "
                        "out. 1, 3 and 5GB can be won repeatedly; 10GB and above are once per person, after which "
                        "landing on those tiers again is also a blank, though you can keep spinning.",
                    ),
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("标称概率没扣每日上限", "The published odds ignore the daily caps"),
                    "text": (
                        "444 张是全球总量，平日一天只有 17 张、24 日 53 张。热门时段落在已经送完的档，概率表上那一格"
                        "再高也拿不到。",
                        "The 444 cards are a worldwide total, and a normal day releases only 17 of them (53 on 24 "
                        "December). When a tier is already gone, its figure in the odds table no longer helps you.",
                    ),
                },
            ],
        },
        {
            "key": "math",
            "short": ("算一笔账", "The maths"),
            "h2": ("算一笔账：24 天全转，期望 3.7GB", "The maths: 24 days of spins, 3.7GB in expectation"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "把 24 天当作 24 次独立转盘，按官方概率算：平日每次期望 0.135GB，24 日 0.57GB，参与满 7 天 "
                        "1.14GB。这里没有扣每日上限，所以是理论上限值，实际会略低。",
                        "Treating the 24 days as 24 independent spins at the published odds, a normal spin is worth "
                        "0.135GB in expectation, the final day 0.57GB, and 1.14GB with seven days of participation. "
                        "The daily caps are not deducted here, so these are upper bounds.",
                    ),
                },
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("24 天全转的期望总量", "Expected total over 24 days"),
                            "v": (
                                "约 3.7GB；参与满 7 天约 4.2GB。",
                                "About 3.7GB, or about 4.2GB with seven days of participation.",
                            ),
                        },
                        {
                            "k": ("一次都没中", "Winning nothing at all"),
                            "v": (
                                "21.6%；满 7 天 17.9%。",
                                "21.6%, or 17.9% with seven days.",
                            ),
                        },
                        {
                            "k": ("至少中一次", "Winning at least once"),
                            "v": (
                                "78.4%；满 7 天 82.1%。",
                                "78.4%, or 82.1% with seven days.",
                            ),
                        },
                        {
                            "k": ("中到 10GB 以上", "Landing 10GB or more"),
                            "v": (
                                "约 8.3%；满 7 天约 9.8%。10GB 及以上每人只算一次，所以这基本就是「中一次大奖」的概率。",
                                "About 8.3%, or 9.8% with seven days. Since 10GB and above are once per person, this is "
                                "effectively the chance of one big prize.",
                            ),
                        },
                        {
                            "k": ("总量中位数", "Median total"),
                            "v": (
                                "2GB——一半的人 24 天下来不超过 2GB，四分之三的人不超过 5GB。",
                                "2GB: half of all players finish with 2GB or less, and three in four with 5GB or less.",
                            ),
                        },
                        {
                            "k": ("只转 24 日一次", "Spinning only on 24 December"),
                            "v": (
                                "期望 0.57GB（满 7 天 1.14GB），中奖概率 14.7%（满 7 天 29.4%）——单次性价比最高的一天。",
                                "0.57GB in expectation (1.14GB with seven days) and a 14.7% chance of a prize (29.4% "
                                "with seven days) — by far the best single day.",
                            ),
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": (
                        "换成时间：24 天每天 10 秒，总共约 4 分钟，期望换 3.7GB 旅行流量，大概是一趟短途旅行查地图、"
                        "发消息、叫车的量。值得顺手一转，但不值得为它改行程，更不值得开多个邮箱——那会被判操纵，连已经"
                        "中到的奖品一起作废。",
                        "In time: 24 days at ten seconds each is about four minutes for 3.7GB of travel data in "
                        "expectation — roughly maps, messages and a taxi app on a short trip. Worth doing in passing, "
                        "not worth rearranging a trip for, and definitely not worth extra email addresses, which count "
                        "as manipulation and forfeit prizes already won.",
                    ),
                },
            ],
        },
        {
            "key": "claim",
            "short": ("中奖之后", "After a win"),
            "h2": ("中奖之后：立即兑换还是攒进收藏账户", "After a win: redeem now or collect"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "中奖不等于马上有 eSIM。当天 23:59 前决定：立即兑换，或者存进收藏账户攒着换一张大的。",
                        "A win is not an eSIM yet. By 23:59 on the day of the prize you choose: redeem it now, or "
                        "collect it towards one larger eSIM.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("立即兑换", "Redeem now"),
                            "text": (
                                "进入选目的地国家的流程，选好后 14 天内邮件收到二维码和安装说明。",
                                "You go straight to choosing a destination country, and the QR code with instructions "
                                "arrives by email within 14 days.",
                            ),
                        },
                        {
                            "b": ("收藏账户", "Collection account"),
                            "text": (
                                "1–20GB 的奖品可以攒，账户上限 20GB；会超过上限的那张不入账，只能单独兑换；50GB 不能存。",
                                "Prizes of 1 to 20GB can be collected up to a 20GB balance; a prize that would push it "
                                "over is not added and has to be redeemed on its own; 50GB cannot be collected.",
                            ),
                        },
                        {
                            "b": ("一次性兑换", "One redemption"),
                            "text": (
                                "收藏账户只能在 2026-12-24 12:00 到 2027-01-31 23:59 之间兑换一次，换一张不低于账户"
                                "总量的 eSIM；兑换后不能再往里加，之后中的只能单独兑。",
                                "The collection account can be redeemed once, between 12:00 on 24 December 2026 and "
                                "23:59 on 31 January 2027, for one eSIM of at least the collected volume. After that "
                                "nothing more can be added and later prizes are redeemed individually.",
                            ),
                        },
                        {
                            "b": ("作废规则", "Forfeiture"),
                            "text": (
                                "没在 1 月 31 日前兑换，余额作废；被取消资格的人连账户一起作废。",
                                "Unredeemed balances are forfeited after 31 January, and an excluded participant "
                                "loses the account as well.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("攒着更实用，但别忘在旅行之后", "Collecting is smarter, if you remember it"),
                    "text": (
                        "四张 1GB 攒成一张 4GB，比四张各自过期有用；代价是最早也要 12 月 24 日中午才能兑换，"
                        "而且 1 月底不兑就归零。",
                        "Four 1GB wins collected into one 4GB eSIM beat four separate 1GB ones, but the balance cannot be "
                        "redeemed before noon on 24 December and vanishes if left past the end of January.",
                    ),
                },
            ],
        },
        {
            "key": "country",
            "short": ("选目的地", "Choosing a country"),
            "h2": ("选目的地：奖品是「某个国家」的 eSIM，不是全球通票", "Choosing a country: one destination, not a global pass"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "奖品只能用于一张清单里的旅行国家：1、3、5、10、20GB 可选 57 国，50GB 只有 32 国。居住国自己"
                        "永远不能选。",
                        "A prize works in one travel country from a fixed list: 57 countries for 1, 3, 5, 10 and 20GB, "
                        "and 32 for 50GB. Your own country of residence can never be chosen.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("57 国清单", "The 57-country list"),
                            "text": (
                                "含中国内地、香港、澳门、日本、韩国、新加坡、台湾、泰国、越南、马来西亚、美国、英国、"
                                "瑞士、土耳其、加拿大、墨西哥、印度、巴西、澳大利亚等。",
                                "It includes mainland China, Hong Kong, Macau, Japan, South Korea, Singapore, Taiwan, "
                                "Thailand, Vietnam, Malaysia, the USA, the UK, Switzerland, Turkey, Canada, Mexico, "
                                "India, Brazil and Australia, among others.",
                            ),
                        },
                        {
                            "b": ("50GB 的 32 国", "The 32 countries for 50GB"),
                            "text": (
                                "有香港、新加坡、韩国、英国、美国、瑞士、土耳其、澳大利亚、新西兰，没有中国内地、日本、"
                                "加拿大、台湾和任何欧盟国家。",
                                "Hong Kong, Singapore, South Korea, the UK, the USA, Switzerland, Turkey, Australia and "
                                "New Zealand are in; mainland China, Japan, Canada, Taiwan and every EU country are out.",
                            ),
                        },
                        {
                            "b": ("欧盟/EEA 加选", "The EU/EEA add-on"),
                            "text": (
                                "住非欧盟/EEA 的人（摩纳哥除外）还能从 33 个欧盟/EEA 国家里挑，所以美国居民可以选德国、"
                                "法国、西班牙；住欧盟/EEA 的人反过来不能选这些国家。",
                                "Residents outside the EU/EEA (except Monaco) can also pick from 33 EU/EEA countries, so "
                                "a US resident may choose Germany, France or Spain; residents inside the EU/EEA cannot "
                                "choose any of them.",
                            ),
                        },
                        {
                            "b": ("有效期", "Validity"),
                            "text": (
                                "1、3、5GB 在选国家时显示；10GB 15 天，日本、中国内地、加拿大、阿联酋、墨西哥 30 天；"
                                "20GB、50GB 30 天。都从在目的地第一次联网开始算。",
                                "1, 3 and 5GB show their validity next to each country; 10GB lasts 15 days, or 30 in "
                                "Japan, mainland China, Canada, the UAE and Mexico; 20GB and 50GB last 30 days. Every "
                                "period starts with the first connection in the destination.",
                            ),
                        },
                        {
                            "b": ("设备", "Device"),
                            "text": (
                                "要一台支持 eSIM 且没有运营商锁的手机；奖品只有流量，没有电话号码。",
                                "You need an eSIM-capable phone that is not carrier-locked; the prize is data only, "
                                "with no phone number.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "gift",
            "short": ("+1GB 码", "The +1GB code"),
            "h2": ("人人都有的 +1GB 码：不是奖品，是下次购买的加量", "The +1GB code everyone gets, and how it grows"),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "确认邮箱的人人都有一个人码，和中不中奖无关：下次在 POVNOMAD App 买 3GB 以上的国家 eSIM（或"
                        "欧洲 eSIM）时，多送 1GB 和 7 天有效期；参与满 7 天，码升级成 +3GB 和 15 天。",
                        "Everyone who confirms an email gets a personal code whether or not they win: on a later "
                        "purchase of a country eSIM of 3GB or more (or the Europe eSIM) in the POVNOMAD app it adds 1GB "
                        "and 7 days of validity, and after seven participation days it becomes +3GB and 15 days.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("用掉期限", "Deadline"),
                            "text": (
                                "2027-03-31 前在 App 的优惠码栏用掉；eBay、Amazon 买的套餐不能用。",
                                "Use it in the app's voucher field by 31 March 2027; plans bought on eBay or Amazon do "
                                "not qualify.",
                            ),
                        },
                        {
                            "b": ("限制", "Limits"),
                            "text": (
                                "一人一次、一单一张；不能和其他优惠码叠加（POV Credits 可以）；不适用于 1GB、不限量、"
                                "日包、其他区域与全球套餐、充值和续期。",
                                "Once per person and one eSIM per purchase; it cannot be combined with other voucher "
                                "codes (POV Credits are fine); it does not apply to 1GB plans, unlimited or daily plans, "
                                "other regional and global plans, top-ups or extensions.",
                            ),
                        },
                        {
                            "b": ("升级只看兑换时的天数", "The tier is fixed at redemption"),
                            "text": (
                                "先用掉 +1GB，之后再满 7 天也不会补 +2GB；想拿 +3GB 就等攒够 7 天再兑换。",
                                "Redeem the +1GB early and the later seven days add nothing; if you want +3GB, wait "
                                "until you have seven participation days.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("这是整场活动里最确定的东西", "The most certain part of the whole promotion"),
                    "text": (
                        "不用中奖、不用先花钱就能拿到，只要确认邮箱；但真想用上，还是得买一个 3GB 以上的套餐，所以"
                        "它只是折扣，不是免费流量。",
                        "It needs no win and no upfront payment, only a confirmed email; but to use it you still have "
                        "to buy a plan of 3GB or more, so it is a discount rather than free data.",
                    ),
                },
            ],
        },
        {
            "key": "faq",
            "short": ("常见问题", "FAQ"),
            "h2": ("常见问题", "Common questions"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("住香港、新加坡或内地能参加吗？", "Can I enter from Hong Kong, Singapore or mainland China?"),
                            "v": (
                                "不能。37 个居住国里没有任何亚洲国家，注册时就要过居住地校验。用 VPN 伪装居住地属于"
                                "条款禁止的操纵行为，本站不给做法。",
                                "No. None of the 37 countries is in Asia and residence is checked at sign-up. Faking it "
                                "with a VPN is manipulation under the terms, and we do not describe how.",
                            ),
                        },
                        {
                            "k": ("多开几个邮箱能提高机会吗？", "Do extra email addresses improve my chances?"),
                            "v": (
                                "不能。一个邮箱一天一次、同一天同结果；同一设备和网络每天能转的地址数也有限。多邮箱、"
                                "地址变体、异常设备都会进人工复核，确认后取消资格、奖品作废。",
                                "No. One email gets one spin and one result a day, and a single device or connection can "
                                "only spin a limited number of addresses. Multiple addresses, variants and unusual "
                                "devices go to manual review, and a confirmed case forfeits prizes.",
                            ),
                        },
                        {
                            "k": ("买 POVNOMAD 的套餐能提高中奖率吗？", "Does buying a POVNOMAD plan raise my odds?"),
                            "v": (
                                "不能。条款写明参加免费、无需购买，购买也不提高中奖机会。",
                                "No. The terms say entry is free, no purchase is necessary, and a purchase does not "
                                "improve your chances.",
                            ),
                        },
                        {
                            "k": ("同一天再转一次会有不同结果吗？", "Will a second spin today give a different result?"),
                            "v": (
                                "不会。还是同一个结果，也不算新的参与日。",
                                "No. It returns the same result and does not count as another participation day.",
                            ),
                        },
                        {
                            "k": ("中奖邮件没收到怎么办？", "What if the prize email never arrives?"),
                            "v": (
                                "先查垃圾箱和促销分类，再确认报名时填的邮箱。条款把邮箱正确、可达的责任放在参与者身上，"
                                "邮件没到，确认与兑奖的期限照走。",
                                "Check spam and promotions, then the address you signed up with. The terms put the "
                                "responsibility for a correct, reachable address on the participant, and the deadlines "
                                "keep running if an email does not arrive.",
                            ),
                        },
                        {
                            "k": ("奖品能转给朋友或折现吗？", "Can I give the prize away or take cash?"),
                            "v": (
                                "不能。奖品不可转让、不折现、不能交换，收藏账户里的也一样。",
                                "No. Prizes are not transferable, cannot be paid out in cash or exchanged, and the same "
                                "applies to the collection account.",
                            ),
                        },
                        {
                            "k": ("24 日的翻倍怎么触发？", "How do I get the doubled odds on 24 December?"),
                            "v": (
                                "24 日之前至少转过 6 天，24 日当天再转就自动按翻倍那一列算，不用申请；24 日当天本身"
                                "也算一个参与日。",
                                "Spin on at least six days before 24 December, then spin on the 24th: the doubled column "
                                "applies automatically, with nothing to apply for, and the 24th counts as a "
                                "participation day itself.",
                            ),
                        },
                        {
                            "k": ("活动会提前结束吗？", "Can the promotion end early?"),
                            "v": (
                                "会。主办方可以因技术故障、操纵或法律原因取消或更改活动；已经发出的奖品仍然有效，"
                                "作弊被取消资格的除外。总预算提前送完时，轮盘也会停止发奖。",
                                "Yes. The organiser may cancel or change the promotion for technical faults, "
                                "manipulation or legal reasons; prizes already allocated stay valid except where "
                                "someone is excluded for cheating. The wheel also stops paying out if the budget runs "
                                "out early.",
                            ),
                        },
                        {
                            "k": ("这和 POVNOMAD 的免费试用是一回事吗？", "Is this the same as POVNOMAD's free trial?"),
                            "v": (
                                "不是。抽奖是圣诞限时活动；常规的 100MB/7 天试用是另一条产品线，站内条目写着 "
                                "2027-01-01 起改收 €1.49。",
                                "No. The draw is a Christmas promotion; the standing 100MB/7-day trial is a separate "
                                "offer, and our entry for it records a €1.49 charge from 1 January 2027.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "unverified",
            "short": ("提醒与待核实", "Caveats"),
            "h2": ("提醒与待核实", "Caveats and open questions"),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("居住地怎么校验", "How residence is checked"),
                            "text": (
                                "条款只说报名和每次转盘都会校验，没写看 IP、看账号资料还是看奖品国的自填居住地，待核实。",
                                "The terms say residence is checked at sign-up and on every spin but not how — IP, "
                                "account details or the self-declared country at prize time — so this is unverified.",
                            ),
                        },
                        {
                            "b": ("奖品的网络与合作方", "Network and partners"),
                            "text": (
                                "每个国家用固定的合作网络，可能更换；页面没有列出具体运营商，待核实。",
                                "Each country uses a set partner network that may change; the page does not name the "
                                "operators, so this is unverified.",
                            ),
                        },
                        {
                            "b": ("送达时间", "Delivery time"),
                            "text": (
                                "只有「选国后 14 天内」的上限，通常更早，没有承诺的具体天数。",
                                "There is only a 14-day upper bound after choosing the country, usually sooner, with "
                                "no promised number of days.",
                            ),
                        },
                        {
                            "b": ("每日余量按哪个时区刷新", "When the daily stock resets"),
                            "text": (
                                "页面说轮盘下方会显示当天余量，但没写按哪个时区刷新；所有时间都是德国时间，按德国"
                                "时间理解最稳。",
                                "The page shows what is left today below the wheel but does not say which time zone "
                                "the stock resets on; every stated time is German time, so that is the safe reading.",
                            ),
                        },
                        {
                            "b": ("时区换算", "Time zones"),
                            "text": (
                                "12 月是 CET，比北京、香港、新加坡晚 7 小时：每天 0:00 开门对应本地 07:00，"
                                "12/24 12:00 截止对应本地 19:00。",
                                "December is CET, seven hours behind Beijing, Hong Kong and Singapore: doors open at "
                                "07:00 local and the draw closes at 19:00 local on 24 December.",
                            ),
                        },
                        {
                            "b": ("条款语言", "Which language binds"),
                            "text": (
                                "德语版有法律效力，英文版是翻译；两边的名单与数字目前一致。主办方是德国萨尔布吕肯的 "
                                "POVNOMAD（Daniel Fraidych），Apple、Google、Meta、TikTok 都不是赞助方。",
                                "The German version is legally binding and the English one is a translation; both "
                                "currently agree on lists and figures. The organiser is POVNOMAD (Daniel Fraidych) in "
                                "Saarbrücken, Germany; Apple, Google, Meta and TikTok are not sponsors.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "sources",
            "short": ("来源", "Sources"),
            "h2": ("来源与参考", "Sources"),
            "blocks": [
                {
                    "t": "refs",
                    "items": [
                        {
                            "href": "https://povnomad.com/en/advent-calendar/",
                            "kicker": ("POVNOMAD 官方", "POVNOMAD"),
                            "title": ("Advent Calendar 2026", "Advent Calendar 2026"),
                            "desc": (
                                "转盘入口、奖项与中奖率表、旅行国家清单、收藏卡进度与 +1GB 礼物码。",
                                "The wheel, the prize and odds table, travel-country lists, the collector card and "
                                "the +1GB gift code.",
                            ),
                        },
                        {
                            "href": "https://povnomad.com/en/advent-calendar-terms/",
                            "kicker": ("参与条款", "Terms"),
                            "title": (
                                "Advent Calendar 2026: Terms of Participation",
                                "Advent Calendar 2026: Terms of Participation",
                            ),
                            "desc": (
                                "2026-12-03 版：居住国名单（附录 1）、每日与总量上限、兑奖与送达期限、礼物码规则。",
                                "Version of 3 December 2026: the residence list in Annex 1, daily and total caps, "
                                "claim and delivery deadlines, and the gift-code rules.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "related",
            "short": ("站内相关", "Related"),
            "h2": ("站内相关", "Related on this site"),
            "blocks": [
                {
                    "t": "links",
                    "items": [
                        {
                            "kind": "deal",
                            "id": "povnomad-free-try-esim",
                            "kicker": ("站内条目", "On the site"),
                            "title": (
                                "POVNOMAD 免费试用 eSIM：100MB/7 天、52 个目的地含中国内地",
                                "POVNOMAD free trial eSIM: 100MB for 7 days in 52 destinations",
                            ),
                            "desc": (
                                "不用抽奖的常青免费档，2026-12-31 前 €0 →",
                                "The evergreen free tier without the wheel, €0 until 31 December 2026 →",
                            ),
                        },
                        {
                            "kind": "guide",
                            "slug": "free-esim-trials",
                            "kicker": ("同类指南", "RELATED GUIDE"),
                            "title": (
                                "2026 免费 eSIM 盘点：常青免费流量怎么领、代价是什么",
                                "Best Free eSIM Trials in 2026: What You Get and What It Costs",
                            ),
                            "desc": (
                                "不靠运气的免费流量都在这份清单里 →",
                                "The free data that does not depend on luck →",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "cta": {
        "main": ("看全部 eSIM 优惠", "All eSIM deals"),
        "deal": ("POVNOMAD 试用条目", "POVNOMAD trial entry"),
        "home": ("回首页", "Home"),
    },
    "modified": "2026-12-07",
}
