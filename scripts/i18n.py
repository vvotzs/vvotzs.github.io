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
    "stat_active_hint": ("不含 {d} 天内即将截止的 {n} 条", "Excludes the {n} ending within {d} days"),
    "stat_expiring": ("即将截止", "Ending"),
    "stat_archived": ("已归档", "Archived"),
    # 胶囊组正下方那行 10px 小字：说明站内排序是 AI 综合打分的结果（不另起区块）
    "stat_rank_note": ("排序由 AI 综合打分生成", "Ranked by AI scoring"),
    "lang_switch": ("EN", "中文"),
    "lang_switch_aria": ("切换为英文版", "Switch to Chinese"),
    # 首屏
    "hero_h1": ("羊毛情报局•全球免费资源与优惠情报", "Deal Hunter"),
    "hero_tag": ("全球优惠人工核验 · 每日更新",
                 "Verified global deals · updated daily"),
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
    "mod_cloud_desc": ("永久免费实例、新人体验金、免费域名与黑五主机折扣，部署前先看清到期、回收与绑卡验证规则。",
                       "Always-free instances, trial credits, free domains and Black Friday hosting; check expiry, reclamation and card-verification rules first."),
    "mod_esim": ("全球 eSIM 指南", "Global eSIM Guide"),
    "mod_esim_desc": ("免费试用与首单折扣，每条都标出可用国家或地区与注册限制——先试网，再买大套餐。",
                      "Free trials and first-order discounts, each with its usable countries and sign-up limits — test the network before buying a big plan."),
    "mod_software": ("软件与数字服务", "Software & Digital Services"),
    "mod_software_desc": ("学生免费计划、开发者礼包、黑五订阅折扣与其他数字服务优惠。",
                          "Student plans, developer packs, Black Friday subscription deals and other digital services."),
    "mod_archive": ("怀旧小屋·已结束活动", "Nostalgia Corner · Ended offers"),
    "mod_archive_desc": ("已过期活动全部保留供查档，可按截止时间翻看历史优惠。",
                         "Every expired offer is kept for reference, latest end date first."),
    "mod_empty": ("该分类暂无符合条件的优惠", "No offers match here yet"),
    # 首页每个分类只内联前 25 条，其余走分类目录页；锚文本里带分类名（头部关键词），
    # 既是给读者的去路，也是给分类页的一条站内锚文本。英文页不得出现中文。
    "see_all": ("查看全部 {n} 条 · {name} →", "View all {n} · {name} →"),
    # 2026-12-02 同行排版 + 当晚二次调整：句尾不再带「·」（Zov：中间那个点删掉），
    # 前缀与「分类名 →」之间只靠空格分隔；手机端两者各占一行、各自居中。
    "see_all_pre": ("查看全部 {n} 条", "View all {n}"),
    "see_all_aria": ("打开分类页：{name}", "Open the {name} category page"),
    # 板块全库条数超过首页内联上限时，把「没展开的条数」直接写进同一颗胶囊：
    # 「还有 56 条没展开 · 查看全部 80 条 →」。窄屏要单行，所以这句不带分类名（分类名留在 aria 里）。
    "see_more": ("还有 {m} 条没展开", "{m} more not shown"),
    "see_all_n": ("查看全部 {n} 条 →", "View all {n} →"),
    # 归档区超过内联上限时的一句说明（当前只有 4 条过期活动，平时不出现）
    "pager_prev": ("上一页", "Previous page"),
    "pager_next": ("下一页", "Next page"),
    # 卡片
    "see_official": ("见官方活动页", "See the official offer page"),
    "detail_open": ("详情", "Details"),
    "detail_expand": ("展开详情", "Expand details"),
    "detail_collapse": ("收起详情", "Collapse details"),
    "go_full": ("原文链接", "Source"),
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
    "dp_back": ("返回首页", "Back to home"),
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
        "已归档：活动已于 {d} 结束，本页内容仅作查档参考，官方入口可能已失效。",
        "Archived: this offer ended on {d}. Details are kept for reference and the official page may no longer work.",
    ),
    "dp_facts_status": ("状态", "Status"),
    "dp_facts_deadline": ("截止时间", "Deadline"),
    "dp_facts_period": ("活动时间", "Period"),
    "dp_facts_check": ("核验状态", "Verification"),
    "dp_facts_cost": ("参与门槛", "Requirement"),
    "dp_facts_value": ("实际价值", "Actual value"),
    "dp_highlight": ("亮点", "Highlight"),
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
    "gd_count": ("{n} 条在效免费 eSIM · 逐家可点进详情页", "{n} live free eSIM offers, each with its own page"),
    "gd_detail": ("站内详情页", "Detail page"),
    "gd_cn": ("大陆可用", "CN OK"),
    "gd_cn_no": ("不可用", "No"),
    "gd_cn_ended": ("12/4 起停用", "Off from 4 Dec"),
    "gd_note_label": ("提醒", "Watch out"),
    "gd_cta_cat": ("看全部 eSIM 优惠", "All eSIM deals"),
    "gd_cta_archive": ("已结束的免费 eSIM", "Ended free eSIMs"),
    "gd_cta_home": ("回首页", "Home"),
    "gd_table_hint": ("← 左右滑动看完整表格", "Swipe sideways for all columns →"),
    # 指南汇总页 /guides/ 与 /en/guides/（2026-12-03 新增）：全部常青指南的父级页面
    "gi_crumb": ("实操指南", "Guides"),
    "gi_kicker": ("常青指南 · 2026", "EVERGREEN GUIDES · 2026"),
    "gi_title": (
        "实操指南与避坑攻略：免费 eSIM、返现与 AI 额度怎么领 · 羊毛情报局",
        "Verified Guides & Playbooks: eSIM, Cashback and AI Credits · Deal Hunter",
    ),
    "gi_desc": (
        "羊毛情报局的全部实操指南：免费 eSIM 盘点、TopCashback 美区与英区返现、Wise Wisetag 修改、"
        "免费 AI API 额度。每篇都按官方页面逐条核验，写清额度、真实门槛、失败原因与替代方案，"
        "点进去就能照着做。",
        "Every Deal Hunter playbook in one place: free eSIM trials, TopCashback cashback in the US and "
        "UK, changing a Wise Wisetag and free AI API credits, each checked against official pages.",
    ),
    "gi_h1": ("实操指南与避坑攻略", "Verified Guides & Playbooks"),
    "gi_lead": (
        "五篇常青指南，都是照着官方页面一步步核验过的：能领多少、真正的门槛在哪、别人卡在哪一步、"
        "以及规则变了怎么办。挑一篇你手上正要做的，点进去照做即可。",
        "Five evergreen playbooks, each walked through against the official pages: what you get, where "
        "the real limits are, where other people get stuck, and what to do when the rules change.",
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
    "gi_cta_archive": ("已结束活动查档", "Ended offers archive"),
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
    "foot_guides": ("实操指南", "Guides"),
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
    "dp_deadline_left": ("{d} 截止 · 剩 {n} 天", "Ends {d} · {n} days left"),
    "dp_deadline_only": ("{d} 截止", "Ends {d}"),
    "dp_deadline_ended": ("已于 {d} 结束", "Ended {d}"),
    # 页脚
    "foot_brand": ("羊毛情报局 · © {y}", "Deal Hunter · © {y}"),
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
    "aff_badge": ("推广", "Aff"),
    "aff_badge_full": ("推广链接", "Affiliate link"),
    "aff_note": (
        "本条目含推广链接；通过它注册或下单不会增加你的费用。",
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
            "限时折扣，逐条核验后收录，标清实际到手价值、可用地区与截止时间。列表按 AI 综合打分排序，"
            "涵盖 API 额度、订阅减免与新品首发活动。",
            "AI Tools & Credits: free tiers, student plans and discounts for ChatGPT, Gemini, Claude, Cursor and "
            "Copilot, each verified with value and deadline.",
        ),
    },
    "bank": {
        # 2026-12-03：bank 定成 6 个业务小节（开户 / 券商与投资 / 数字钱包与支付 / 跨境汇款 /
        # 返利平台与信用卡 / 更多…），H1、title、lead、desc 里把「券商与投资」「数字钱包」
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
        "title": ("免费 VPS、云服务与免费域名优惠大全：体验金、免费域名、黑五主机折扣 · 羊毛情报局",
                  "Free VPS, cloud and domain deals: trials & hosting · Deal Hunter"),
        "lead": (
            "全球 VPS · 云 · 域名收录永久免费实例、新人体验金、免费域名与建站礼包、黑五主机折扣，覆盖 Oracle、"
            "AWS、GCP、Azure、Hetzner、Cloudflare、Cloudflare Registrar、Namecheap 等主流云、主机与域名商，"
            "写清配额、续费、到期与回收规则。",
            "Global VPS, Cloud & Domains collects always-free instances, trial credits, free domains and starter "
            "site bundles, and Black Friday hosting deals from Oracle, AWS, GCP, Azure, Hetzner, Cloudflare, "
            "Namecheap and more — with quotas, renewal, expiry and reclamation rules spelled out.",
        ),
        "desc": (
            "全球 VPS · 云 · 域名：永久免费实例、新人体验金、免费域名与建站礼包、黑五主机折扣，覆盖 Oracle、AWS、"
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
            "软件与数字服务收录学生免费计划、开发者礼包、黑五订阅折扣与其他数字服务优惠，覆盖 JetBrains、"
            "Notion、Figma、GitHub 等常用工具，写清资格审核与续期方式。",
            "Software & Digital Services collects student plans, developer packs, Black Friday subscription deals "
            "and other digital services from JetBrains, Notion, Figma, GitHub and more, with eligibility checks "
            "and renewal rules.",
        ),
        "desc": (
            "软件与数字服务：学生免费计划、开发者礼包、黑五订阅折扣与其他数字服务优惠，覆盖 JetBrains、Notion、"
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
        {
            "key": "free",
            "h2": ("免费额度与 API Credits（免绑卡优先）", "Free credits and API allowances"),
            "lead": (
                "注册就送 token / credits 的大模型平台与 AI 应用，按可预期到手价值排序，并标明是否需要绑卡、"
                "会不会自动转按量计费。",
                "Model platforms and AI apps that hand out tokens or credits on sign-up, ordered by realistic "
                "value, with a note on whether a card is required.",
            ),
        },
        {
            "key": "student",
            "h2": ("学生与教育优惠（免费 Pro / 校园认证）", "Student and education plans"),
            "lead": (
                "用学校邮箱或在读证明就能免费或大幅折扣拿到 ChatGPT Plus、GitHub Copilot、JetBrains "
                "这类订阅；认证有效期、续期方式与毕业后失效的规则写在每条卡片里。",
                "Free or heavily discounted ChatGPT Plus, GitHub Copilot, JetBrains and similar subscriptions "
                "with a school email or proof of enrolment; each card notes how long verification lasts.",
            ),
        },
        {
            "key": "coding",
            "h2": ("编程与智能体工具（Cursor / Copilot / Devin）", "Coding and agent tools"),
            "lead": (
                "AI 编程助手与自动化 Agent 的免费额度、试用期和 API 抵扣，适合先在自己的仓库里跑一遍，"
                "再决定要不要订阅。",
                "Free tiers, trials and API credits for AI coding assistants and autonomous agents — try them "
                "on your own repo before paying for a subscription.",
            ),
        },
        # 2026-12-03 Zov：「近期截止」整节从全站删掉（AI / 云 / Crypto / 软件 / 银行一致），
        # 专题只按业务划分，不再让时间维度把条目从业务小节里抽走。
        {
            "key": "deposit",
            "h2": ("需要充值、交易量或邀请的 AI 优惠", "Deals with a deposit or invite requirement"),
            "lead": (
                "充值返赠、邀请奖励与年付折扣：先看清门槛与追回条件，再决定要不要为它开新账号。",
                "Top-up bonuses, referral rewards and annual discounts — check the threshold and clawback terms "
                "before opening a new account for them.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多 AI 工具与智能代理", "More AI tools and agents"),
            "lead": (
                "其余仍在进行中的 AI 相关优惠，区内按综合打分排序。",
                "Everything else still live in this category, ordered by our combined score.",
            ),
        },
    ],
    "esim": [
        {
            "key": "free",
            "h2": ("免费试用流量（0 元领卡）", "Free trial data"),
            "lead": (
                "新用户注册就能领的免费流量，多数不需要当场充值；留意是否需要绑定支付方式、是否需要首单消费。",
                "Trial data you can claim as a new user, usually without paying up front — watch for a required "
                "payment method or a first purchase.",
            ),
        },
        {
            "key": "china",
            "h2": ("中国大陆可用的 eSIM", "eSIM plans usable in mainland China"),
            "lead": (
                "明确覆盖中国大陆的方案（含需要充值、邀请或交易量才拿到的），与只能境外使用、或需中国区账号注册的方案分开列；"
                "免费档不重复列在这里，都在上面「免费试用流量」一节，卡片带绿色「大陆可用」印章。港澳台与内地漫游差别较大。",
                "Plans that explicitly cover mainland China (including ones needing a top-up, invite or volume), kept "
                "apart from overseas-only plans and China-region accounts. Free ones are not repeated here — they sit in "
                "the free-trial section above and carry the green mainland-China seal. Hong Kong, Macau and Taiwan behave "
                "differently from the mainland.",
            ),
        },
        {
            "key": "euicc",
            "h2": ("eUICC 兼容与写卡（实体 eSIM 卡）", "eUICC compatibility"),
            "lead": (
                "把 eSIM 写进实体 eUICC 卡插到普通卡槽的方案，含「可写入 / 会被拒 / 需 EID 白名单」的实测结论。",
                "Writing an eSIM profile into a physical eUICC card, with hands-on results: works, blocked, or "
                "needs an EID whitelist.",
            ),
        },
        {
            "key": "destinations",
            "h2": ("按目的地挑卡：美国 / 日本 / 欧洲 / 东南亚", "Pick by destination"),
            "lead": (
                "卡片上的「适用地区」就是这张卡的官方覆盖清单；跨区使用会回落漫游网络、限速或加价。",
                "The coverage listed on each card is what the operator officially supports; using it outside that "
                "list falls back to roaming, throttles or costs more.",
            ),
        },
        {
            "key": "deposit",
            "h2": ("首单折扣与需要充值的 eSIM", "First-order discounts and top-ups"),
            "lead": (
                "首单立减、充值返赠与长期套餐的年付折扣，先算清「每 GB 单价」再决定。",
                "First-order cuts, top-up bonuses and annual plans — compare cost per GB before deciding.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多 eSIM 方案", "More eSIM plans"),
            "lead": (
                "其余仍在进行中的 eSIM 优惠，区内按综合打分排序。",
                "Everything else still live, ordered by our combined score.",
            ),
        },
    ],
    "bank": [
        {
            "key": "signup",
            "h2": ("开户奖励（Checking / Savings 现金奖励）", "Account sign-up bonuses"),
            "lead": (
                "开美国或其他地区银行账户就能拿的现金奖励，多数要求入金一笔、留存 60–90 天并完成若干笔刷卡；"
                "卡片上的金额是按最低门槛估算的到手值。",
                "Cash bonuses for opening a US or overseas bank account; most require a deposit, a 60–90 day "
                "balance and a few card transactions — the amount shown is the realistic payout.",
            ),
        },
        {
            "key": "brokerage",
            "h2": ("券商与投资开户（股票 / ISA / 碎股）", "Brokerage & Investing Bonuses"),
            "lead": (
                "券商与投资平台的开户礼与推荐奖励：美股碎股、ISA / SIPP 账户返现、按入金金额分档的现金奖励；"
                "留意入金门槛、持仓留存期（多数 3–12 个月）与提现 / 账户管理费。",
                "Opening bonuses and referral rewards at brokers and investment platforms: US fractional "
                "shares, ISA / SIPP cashback and deposit-tiered bonuses — mind the deposit minimum, the "
                "holding period (usually 3–12 months) and withdrawal or account fees.",
            ),
        },
        {
            # 2026-12-03 Zov：第 3 节从「虚拟卡与 U 卡返现」扩成「数字钱包与支付」，
            # 把数字钱包 / BNPL / 移动支付（PayPal、Klarna、Clearpay、Satispay、手机八达通）
            # 和原来的 U 卡、虚拟卡放在同一节；key 仍叫 ucard，锚点 #sec-ucard 不变。
            "key": "ucard",
            "h2": ("数字钱包与支付（U 卡 / 虚拟卡 / 先买后付）", "Digital Wallets, Virtual Cards & Payments"),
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
            "h2": ("跨境汇款（Wise / Remitly / Sendwave）",
                   "Cross-Border Transfers & Remittances (Wise / Remitly / Sendwave)"),
            "lead": (
                "首笔免手续费、汇率与到账时间的差别；注意汇款金额下限、到账时间与地区限制。",
                "First-transfer fee waivers, exchange rates and delivery times — mind the amount minimum, "
                "payout time and regional limits.",
            ),
        },
        {
            "key": "cashback",
            "h2": ("返利平台与信用卡奖励（Cashback & Cards）", "Cashback portals and credit card bonuses"),
            "lead": (
                "现金返利网与信用卡开卡礼：Quidco、TopCashback、ShopBack 这类返现平台的新会员与推荐奖励，"
                "以及刷满消费门槛换现金、积分或里程的信用卡开卡礼；到账方式与年费写在每条卡片里。",
                "Cashback portals such as Quidco, TopCashback and ShopBack, plus credit card sign-up bonuses "
                "paid in cash, points or miles — payout method and annual fee sit on each card.",
            ),
        },
        # 2026-12-03 Zov：「近期截止」整节删掉——bank 只按业务划分 6 节，
        # 不再让时间维度把开户 / 钱包 / 汇款条目从业务节里抽走。
        {
            "key": "more",
            "h2": ("更多银行、返利与汇款优惠", "More banking, cashback & transfer deals"),
            "lead": (
                "其余仍在进行中的银行与跨境相关优惠，区内按综合打分排序。",
                "Everything else still live in this category, ordered by our combined score.",
            ),
        },
    ],
    "cloud": [
        {
            "key": "always",
            "h2": ("永久免费实例与免费套餐", "Always-free instances and free tiers"),
            "lead": (
                "AWS、GCP、Oracle、Cloudflare 这类「永久免费」额度：写清配额、闲置回收与绑卡验证规则，"
                "长期挂着也不会突然扣费。",
                "Always-free allowances from AWS, GCP, Oracle and Cloudflare, with quotas, idle reclamation and "
                "card-verification rules spelled out.",
            ),
        },
        {
            "key": "credits",
            "h2": ("云厂商体验金与试用额度", "Trial credits"),
            "lead": (
                "新账号注册送的体验金与 startup credits，注意有效期（常见 30–90 天）与是否要求企业资质。",
                "Trial and startup credits for new accounts — mind the validity window (usually 30–90 days) and "
                "whether a registered company is required.",
            ),
        },
        {
            "key": "hosting",
            "h2": ("VPS 主机折扣与黑五活动", "VPS hosting deals and Black Friday"),
            "lead": (
                "KVM 与独立服务器的年付折扣、黑五特价，按机房位置、带宽与续费价对比，别只看首年价。",
                "Annual KVM and dedicated-server discounts, compared by location, bandwidth and renewal price — "
                "not just the first-year figure.",
            ),
        },
        {
            "key": "domain",
            "h2": ("域名注册 / CDN / 对象存储", "Domain registrations, CDN and object storage"),
            "lead": (
                "首年低价与免费域名、可接 Cloudflare 的二级域、CDN 流量与对象存储额度：看清新后缀的真实续费价、"
                "能否转出与注册商保留权，再决定把主站押不押上去。",
                "Cheap first-year and free domains, subdomains that can sit behind Cloudflare, plus CDN and "
                "object storage allowances — check the real renewal price, transfer-out rules and registrar "
                "reserve rights before putting a main site on one.",
            ),
        },
        # 2026-12-03 Zov：「近期截止」整节从全站删掉（AI / 云 / Crypto / 软件 / 银行一致），
        # 专题只按业务划分，不再让时间维度把条目从业务小节里抽走。
        {
            "key": "more",
            "h2": ("更多云与主机资源", "More cloud and hosting resources"),
            "lead": (
                "其余仍在进行中的云与主机优惠，区内按综合打分排序。",
                "Everything else still live, ordered by our combined score.",
            ),
        },
    ],
    "crypto": [
        {
            "key": "exchange",
            "h2": ("交易所新人奖励与开户金", "Exchange sign-up rewards"),
            "lead": (
                "注册、入金、完成一笔交易就能拿的现金或代币奖励，写清 KYC 等级、交易量门槛与提现条件。",
                "Cash or token rewards for signing up, depositing and trading once, with KYC level, volume "
                "thresholds and withdrawal rules stated.",
            ),
        },
        {
            "key": "airdrop",
            "h2": ("空投任务与积分计划", "Airdrop quests and points programs"),
            "lead": (
                "测试网任务、积分计划与空投快照，含是否要持币、是否要交互 gas，以及「积分不等于代币」的兑换规则。",
                "Testnet quests, points programs and airdrop snapshots, including whether you must hold tokens or "
                "pay gas, and how points convert to tokens.",
            ),
        },
        {
            "key": "trading",
            "h2": ("交易赛、模拟盘与返佣活动", "Trading competitions and rebates"),
            "lead": (
                "模拟盘比赛、合约交易赛与手续费返佣：多数不需要真钱，但排名奖集中在头部，按参与成本判断值不值得花时间。",
                "Paper-trading contests, futures competitions and fee rebates — most need no real money, but "
                "prizes concentrate at the top.",
            ),
        },
        # 2026-12-03 Zov：「近期截止」整节从全站删掉（AI / 云 / Crypto / 软件 / 银行一致），
        # 专题只按业务划分，不再让时间维度把条目从业务小节里抽走。
        {
            "key": "more",
            "h2": ("更多 Crypto 优惠", "More crypto deals"),
            "lead": (
                "其余仍在进行中的 Crypto 相关优惠，区内按综合打分排序。",
                "Everything else still live, ordered by our combined score.",
            ),
        },
    ],
    "software": [
        {
            "key": "student",
            "h2": ("学生免费计划（.edu 认证）", "Student plans"),
            "lead": (
                "用校园邮箱或学籍证明免费拿 JetBrains、Notion、Figma、GitHub 等学生包，含认证渠道与续期频率。",
                "Free JetBrains, Notion, Figma and GitHub student packs with a campus email or enrolment proof, "
                "including how verification and renewal work.",
            ),
        },
        {
            "key": "developer",
            "h2": ("开发者礼包与开源权益", "Developer packs and open-source perks"),
            "lead": (
                "开发者计划、开源项目赞助与 API 免费额度：看看仓库活跃度、License 与是否需要公开展示的要求。",
                "Developer programs, open-source sponsorship and free API quotas — check the repository activity, "
                "licence and public-display requirements.",
            ),
        },
        {
            "key": "subscription",
            "h2": ("订阅折扣与年付优惠（黑五）", "Subscription and annual discounts"),
            "lead": (
                "年付、黑五与优惠码，标出续费价与取消窗口，避免第二年按原价续订。",
                "Annual plans, Black Friday cuts and promo codes, with renewal pricing and cancellation windows "
                "so the second year does not renew at full price.",
            ),
        },
        {
            "key": "free",
            "h2": ("免费软件与免费额度", "Genuinely free software"),
            "lead": (
                "真免费（不是试用）的软件与云服务额度，含功能限制与商用许可。",
                "Software and service allowances that are genuinely free rather than trials, with their limits "
                "and commercial-use terms.",
            ),
        },
        # 2026-12-03 Zov：「近期截止」整节从全站删掉（AI / 云 / Crypto / 软件 / 银行一致），
        # 专题只按业务划分，不再让时间维度把条目从业务小节里抽走。
        {
            "key": "more",
            "h2": ("更多软件与数字服务", "More software and digital services"),
            "lead": (
                "其余仍在进行中的软件与服务优惠，区内按综合打分排序。",
                "Everything else still live, ordered by our combined score.",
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
            "q": ("黑五的 VPS 续费会涨价吗？", "Will Black Friday VPS prices rise at renewal?"),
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
            "q": ("黑五折扣续费会恢复原价吗？", "Will Black Friday discounts renew at full price?"),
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
        "免费 eSIM 越送越少、规则越改越勤。本页只收还在线的常青免费档，按新人零门槛试用、"
        "看广告换流量、会员与银行卡捆绑、近期变动四类拆开，逐家写清额度、真实门槛与大陆可用情况，"
        "并附一眼看懂的选择对比表与三条提醒；最后核验 2026-12-03。",
        "Free eSIM trials keep shrinking. Sign-up trials, ad-for-data, card bundles and recent changes, "
        "with real limits, mainland coverage and a comparison table.",
    ),
    "kicker": ("常青指南 · 2026", "Evergreen guide · 2026"),
    "lead": (
        "免费 eSIM 越送越少、规则越改越勤：有人把 500MB 砍到 250MB，有人直接停掉 26 个目的地。"
        "这一页只收还在线的常青免费档，逐家写清能领多少、要付出什么、什么时候会变，并直接链到站内详情页。",
        "Free eSIM allowances keep shrinking: one brand halved its gift data, another just switched off 26 "
        "destinations. This page keeps only evergreen offers that are still live, with what you get, what it "
        "really costs and what may change, each linked to its own detail page.",
    ),
    "read_note": (
        "额度与门槛取自官方页面和本站核验记录；同品牌只列最值得领的一档。",
        "Allowances and limits come from official pages and our own checks; where a brand has several tiers, "
        "only the most useful one is listed.",
    ),
    # 分类页「更多...」顶部的入口卡文案（2026-12-03）：内容跟着指南走，卡片不另写一份。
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
                "No card and nothing to buy first, usually just an email address. The cost is a small "
                "allowance, one claim per user, and the pull to top up once it runs out.",
            ),
            "items": [
                {
                    "id": "roamless-free-trial-500mb",
                    "value": ("$1.25 ≈ 500MB", "$1.25 = 500MB"),
                    "gate": (
                        "装卡激活后自动到账，不绑卡、额度不过期；一张 Global eSIM 覆盖 200+ 目的地。",
                        "Credited once the eSIM is installed and active, no card, no expiry; one Global "
                        "eSIM covers 200+ destinations.",
                    ),
                    "note": (
                        "500MB 是按目的地单价折算的上限，单价高的地方更少；用完不会自动扣费，余额不足才断网。",
                        "500MB is the best case at the cheapest rates, so expensive destinations get less; "
                        "nothing is charged automatically, the line just stops when the balance runs out.",
                    ),
                },
                {
                    "id": "nomad-trial-esim",
                    "value": ("1GB / 3 天", "1GB / 3 days"),
                    "gate": (
                        "76 个热门目的地，免绑卡、可开热点，App 内一键装，最多提前 15 天安装。",
                        "76 popular destinations, no card, hotspot allowed, one-tap install in the app, "
                        "and you can install up to 15 days ahead.",
                    ),
                    "note": (
                        "领了试用就没有首购折扣；1GB 只够导航和聊天。",
                        "Claiming the trial gives up the first-purchase discount; 1GB covers maps and chat only.",
                    ),
                },
                {
                    "id": "eskimo-free-esim",
                    "value": ("250MB · 不过期", "250MB, no expiry"),
                    "gate": (
                        "注册时在「推荐或礼品代码」里填 FREE250MB，126 国通用、不要信用卡。",
                        "Enter FREE250MB in the referral or gift-code field at sign-up; works in 126 "
                        "countries and needs no credit card.",
                    ),
                    "note": (
                        "官方档位已从 500MB 降到 250MB，旧码 FREE500MB 已撤下；用老用户邀请码注册还能再领 "
                        "500MB，两张叠着用。",
                        "The official allowance fell from 500MB to 250MB and the old FREE500MB code is gone; "
                        "registering with a referral code adds another 500MB on top.",
                    ),
                },
                {
                    "id": "gigsky-free-esim",
                    "value": ("100MB / 7 天", "100MB / 7 days"),
                    "gate": (
                        "125 国、免绑卡、一人一次；持合格 Visa 卡可另领 1–3GB（见下文绑定权益）。",
                        "125 countries, no card, one per user; a qualifying Visa card adds 1-3GB (see the "
                        "bundle section below).",
                    ),
                    "note": (
                        "100MB 只够验证能不能联网，别把它当主力流量。",
                        "100MB only proves the connection works; do not treat it as a main data plan.",
                    ),
                },
                {
                    "id": "povnomad-free-try-esim",
                    "value": ("100MB / 7 天", "100MB / 7 days"),
                    "gate": (
                        "€0 领取、只填邮箱，52 个单国套餐里含中国内地与香港，不含美国与欧盟主要国家。",
                        "Claim it for EUR 0 with just an email; the 52 single-country plans include mainland "
                        "China and Hong Kong but not the US or major EU countries.",
                    ),
                    "note": (
                        "2026-12-31 前免费，2027-01-01 起改 €1.49；国内直连可能选不了中国，需换支持地区的 IP。",
                        "Free until 31 Dec 2026, then EUR 1.49 from 1 Jan 2027; from mainland networks China "
                        "may not be selectable, so use an IP from a supported region.",
                    ),
                },
                {
                    "id": "redbull-mobile-free-esim",
                    "value": ("1.1GB · 约 1 年", "1.1GB, about a year"),
                    "gate": (
                        "注册送 100MB，再在 App 设置里填码 TRAVELDEALZ 领 1GB，免绑卡、免 KYC。",
                        "Sign-up grants 100MB, then enter TRAVELDEALZ in the app settings for another 1GB, "
                        "with no card and no KYC.",
                    ),
                    "note": (
                        "码是社区流传、官方没公示，随时可能失效；纯数据无号码，约 6 个月不用会失效。",
                        "The code circulates in the community and is not published officially, so it can stop "
                        "working; it is data-only, has no number and lapses after about six months of non-use.",
                    ),
                },
                {
                    "id": "gohub-free-trial-esim",
                    "value": ("300MB / 1 天", "300MB / 1 day"),
                    "gate": (
                        "新用户 App 内直接领，不绑卡，亚洲 12 国任选一地、含中国内地。",
                        "Claim inside the app as a new user, no card, for one of 12 Asian destinations "
                        "including mainland China.",
                    ),
                    "note": (
                        "1 天从落地首次联网起算、不是安装时间；300MB 只够打车、导航和发消息。",
                        "The day starts at the first connection on arrival, not at install; 300MB covers a "
                        "ride, maps and messages only.",
                    ),
                },
                {
                    "id": "privjet-free-esim-1gb-74",
                    "value": ("1GB / 7 天", "1GB / 7 days"),
                    "gate": (
                        "包机平台的一次性免费卡：App 内领取，手机号要 WhatsApp 或语音验号、不收虚拟号，"
                        "74 国可选、不绑卡。",
                        "A one-off card from a private-jet platform: claim in the app, confirm your number "
                        "by WhatsApp or a voice call (virtual numbers rejected), 74 countries, no card.",
                    ),
                    "note": (
                        "每天每国限量、热门目的地常当天领完；领后 7 天内必须安装，落地起 7 天有效，"
                        "还要勾选接收其营销信息。",
                        "Quotas per country mean popular destinations run out the same day; install within "
                        "7 days of claiming and it runs 7 days from arrival, and you must accept its "
                        "marketing messages.",
                    ),
                },
                {
                    "id": "jetfi-mgm-free-esim",
                    "brand": ("JetFi", "JetFi"),
                    "value": ("1GB / 24 小时", "1GB / 24 hours"),
                    "gate": (
                        "App 内用邮箱注册（别用 Google 登录）并填邀请码，新会员得一张 110 国任选一地的"
                        "免费券与全站 7 折券。",
                        "Register by email in the app (not with Google) and enter an invite code; new "
                        "members get one free eSIM for any of 110 countries plus 30% off sitewide.",
                    ),
                    "note": (
                        "流量按目的地分档：日韩中港澳美 1GB、台湾与欧洲 500MB、海湾与墨西哥 300MB；"
                        "券要在 12-31 前兑换，落地起算 24 小时。",
                        "The allowance depends on destination: 1GB for Japan, Korea, China, Hong Kong, "
                        "Macau and the US, 500MB for Taiwan and Europe, 300MB for the Gulf and Mexico; "
                        "redeem by 31 Dec and the 24 hours start on arrival.",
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
                "No money and no card, but you come back daily to watch an ad, check in or tap a reward. "
                "Allowances are small and throttled, which suits an emergency or a network test.",
            ),
            "items": [
                {
                    "id": "firsty-free-esim-global",
                    "value": ("360MB / 天", "360MB a day"),
                    "gate": (
                        "看 1 条广告 20MB，日限 18 条，限速 1Mbps；余额最多存 200MB、7 天有效。",
                        "20MB per ad, 18 ads a day, capped at 1Mbps; up to 200MB can be banked and stays "
                        "valid for 7 days.",
                    ),
                    "note": (
                        "2026-12-04 起中国内地、埃及、沙特、阿联酋等 26 地停用，已攒的流量也连不上；"
                        "注册号码须来自支持国家。",
                        "From 4 Dec 2026 Firsty Free stops working in mainland China, Egypt, Saudi Arabia, "
                        "the UAE and 22 other places, and banked data stops there too; the sign-up number "
                        "must come from a supported country.",
                    ),
                },
                {
                    "id": "instabridge-free-esim-us",
                    "value": ("首月 1GB + 美国号", "1GB first month + US number"),
                    "gate": (
                        "每月 1,000 分钟通话 + 1,000 条短信；之后看广告约 50MB/支、小游戏 15MB/天。",
                        "1,000 minutes and 1,000 texts a month; after that ads pay about 50MB each and "
                        "daily mini-games add 15MB.",
                    ),
                    "note": (
                        "要美国地址与一张卡验卡（不扣款），只在美国本土用，不含热点。",
                        "Needs a US address and a card for verification (no charge); it works only inside "
                        "the US and includes no hotspot.",
                    ),
                },
                {
                    "id": "roam-app-quest-free-esim",
                    "value": ("≈700MB 一次", "About 700MB once"),
                    "gate": (
                        "注册 500MB + 首次打卡 100MB + 看完一条广告 100MB，180+ 国纯数据、免绑卡。",
                        "500MB for signing up, 100MB for the first hotspot check-in and 100MB for the first "
                        "ad, all data-only in 180+ countries with no card.",
                    ),
                    "note": (
                        "任务额度官方随时可调；带奥地利号码的 Premium eSIM 不在免费范围。",
                        "The task rewards can change at any time; the Premium eSIM with an Austrian number "
                        "is not part of the free offer.",
                    ),
                },
                {
                    "id": "airnova-checkin-esim-balance",
                    "value": ("签到攒余额", "Check-in credit"),
                    "gate": (
                        "每天在 App 签到送余额，攒够抵旅行套餐；87 个目的地，含中国内地（$4.50 起）。",
                        "A daily in-app check-in adds credit that offsets a travel plan; 87 destinations "
                        "including mainland China (from $4.50).",
                    ),
                    "note": (
                        "签到额度与兑换门槛官网没公开，只能进 App 看，别当确定收益；余额不能提现。",
                        "The check-in amount and the redemption threshold are not published, so check inside "
                        "the app and do not count it as certain; the balance cannot be withdrawn.",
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
                "These free offers hang on something you already hold: a Visa card, a membership tier, "
                "or an eSIM you buy first.",
            ),
            "items": [
                {
                    "id": "plaza-premium-smart-traveller-free-1gb",
                    "brand": ("环亚通 Smart Traveller", "Plaza Premium Smart Traveller"),
                    "value": ("1GB 全球", "1GB global"),
                    "gate": (
                        "免费注册环亚机场贵宾室会员，在 Smart Traveller App 首页横幅选目的地领取，"
                        "另送 150 积分与贵宾室加时 1 小时。",
                        "Join the Plaza Premium lounge programme for free, then claim from the eSIM banner "
                        "on the Smart Traveller app home screen; 150 points and an extra lounge hour come "
                        "with it.",
                    ),
                    "note": (
                        "覆盖国家官网没列，站内按「未确认大陆漫游」处理；要 12-31 前注册并激活，"
                        "首页横幅不显示多半是领完或该地区不开放。",
                        "The country list is not published, so we do not mark mainland China; sign up and "
                        "activate by 31 Dec, and a missing banner usually means the quota is gone or the "
                        "region is excluded.",
                    ),
                },
                {
                    "id": "kolet-virgin-atlantic-free-esim",
                    "brand": ("Kolet × 维珍航空", "Kolet x Virgin Atlantic"),
                    "value": ("1GB / 约 2 天", "1GB, about 2 days"),
                    "gate": (
                        "从维珍航空合作页进，装 Kolet App 用邮箱注册并过手机号验证，免费领 1GB，"
                        "覆盖 190 国。",
                        "Start from the Virgin Atlantic partner page, install the Kolet app, register by "
                        "email and pass phone verification for 1GB across 190 countries.",
                    ),
                    "note": (
                        "同一台设备只能领一次、重装无效；站内共收录 7 条航司/出行联名"
                        "（维珍、法荷航、印航、菲航、Omio、FlixBus、Thomas Cook），额度都是 1GB。",
                        "One claim per device and reinstalling does not reset it; we track 7 airline and "
                        "travel co-brands (Virgin, Air France-KLM, Air India, Philippine Airlines, Omio, "
                        "FlixBus, Thomas Cook), all 1GB.",
                    ),
                },
                {
                    "id": "holafly-always-on-1gb-monthly",
                    "value": ("每月 1GB", "1GB a month"),
                    "gate": (
                        "先买任一 Holafly eSIM 并保留安装，主套餐到期后每 30 天自动送 1GB。",
                        "Buy any Holafly eSIM and keep it installed; once the main plan ends, 1GB arrives "
                        "automatically every 30 days.",
                    ),
                    "note": (
                        "不能热点、不滚存，删卡即失效；覆盖 150+ 目的地含中国内地。",
                        "No hotspot, no rollover and it dies with the eSIM; it covers 150+ destinations "
                        "including mainland China.",
                    ),
                },
                {
                    "id": "gigsky-visa-complimentary-data",
                    "value": ("1–3GB / 15 天", "1-3GB / 15 days"),
                    "gate": (
                        "在 GigSky App 内用本人 Visa 卡验资格，按发卡地与卡等级给量，部分目的地 7 天无限。",
                        "Verify your own Visa card inside the GigSky app; the amount depends on the issuing "
                        "country and card tier, and some destinations get 7 days unlimited.",
                    ),
                    "note": (
                        "须为 GigSky 新用户，每卡一次；2026-12-01 起 U.S. Bank Altitude Connect 降回 1GB/15 天。",
                        "Must be a new GigSky user, once per card; from 1 Dec 2026 the U.S. Bank Altitude "
                        "Connect tier dropped back to 1GB for 15 days.",
                    ),
                },
                {
                    "id": "flexiroam-mastercard-gdr-3gb",
                    "brand": ("FlexiRoam × Mastercard", "FlexiRoam x Mastercard"),
                    "value": ("3GB / 15 天", "3GB / 15 days"),
                    "gate": (
                        "在 gdr.flexiroam.com 输 16 位万事达卡号验资格（约 $1 预授权，随后释放），"
                        "通过后在 App 里领 3GB。",
                        "Check your 16-digit Mastercard at gdr.flexiroam.com (about a $1 hold, released "
                        "later), then claim 3GB in the app.",
                    ),
                    "note": (
                        "World Elite 等合格卡才有 3GB/15 天；每卡每自然年 1 次、当年必须激活；"
                        "卡号输错两次可能锁账号。",
                        "Only qualifying cards such as World Elite get 3GB for 15 days; once per card per "
                        "calendar year and it must be activated that year; two wrong card entries can lock "
                        "the account.",
                    ),
                },
                {
                    "id": "travelgoogoo-visa-free-esim-apac",
                    "brand": ("Travelgoogoo × Visa", "Travelgoogoo x Visa"),
                    "value": ("1–2GB 全球", "1-2GB global"),
                    "gate": (
                        "用亚太地区发行的合格 Visa 卡在兑换页输 16 位卡号、过 $1 验卡预授权，按卡等级给 "
                        "1–2GB 全球加同量亚太流量。",
                        "Enter the 16-digit number of a qualifying Asia-Pacific Visa on the redemption "
                        "page and pass a $1 card check for 1-2GB global plus the same amount of APAC data, "
                        "by card tier.",
                    ),
                    "note": (
                        "Infinite 2GB+2GB、Signature 1GB+1GB、Platinum 1GB 全球；只认亚太发卡，欧美卡无效，"
                        "额度以兑换页显示为准（有人看到 $10 预授权）。",
                        "Infinite gets 2GB plus 2GB, Signature 1GB plus 1GB and Platinum 1GB global; the "
                        "card must be issued in Asia-Pacific, Western cards fail, and the tier shown at "
                        "redemption decides (some saw a $10 hold).",
                    ),
                },
                {
                    "id": "trip-com-member-free-esim",
                    "value": ("1GB/3天起", "From 1GB / 3 days"),
                    "gate": (
                        "白金 1×1GB、钻石 1×3GB、黑钻 8×3GB，只能在 Trip.com App 内下单套用。",
                        "Platinum gets 1x1GB, Diamond 1x3GB and Black Diamond 8x3GB, redeemable only when "
                        "ordering in the Trip.com app.",
                    ),
                    "note": (
                        "白金要 8 笔订单满 US$1,000、钻石累计 US$10,000；免费包覆盖 70+ 国家，不含大陆。",
                        "Platinum needs 8 orders totalling $1,000 and Diamond $10,000 in spend; the free "
                        "packs cover 70+ countries but not mainland China.",
                    ),
                },
                {
                    "id": "klook-rewards-free-esim",
                    "value": ("500MB–3GB 券", "500MB-3GB voucher"),
                    "gate": (
                        "注册即得 500MB/1 天，黄金 2×1GB、白金 2×3GB，要在买合格 eSIM 时抵扣。",
                        "500MB for one day on sign-up, Gold 2x1GB and Platinum 2x3GB, redeemed against a "
                        "qualifying eSIM purchase.",
                    ),
                    "note": (
                        "券不能单独当流量卡；等级到期即失效、不结转。",
                        "The voucher is not a standalone data card; it expires with the tier and does not roll over.",
                    ),
                },
                {
                    "id": "opera-android-free-esim-3gb",
                    "value": ("3GB / 3 天", "3GB / 3 days"),
                    "gate": (
                        "Opera 安卓版里点头像 → eSIM → Claim now，不填邮箱、不绑卡，落地连网才计时。",
                        "In Opera for Android open the avatar, then eSIM, then Claim now, with no email and "
                        "no card; the clock starts at the first local connection.",
                    ),
                    "note": (
                        "只发给 11 个市场定位的用户；47 个目的地不含海湾国家，需 Google Play 版 Opera、Android 10+。",
                        "Only users located in 11 markets get it; the 47 destinations exclude the Gulf, and "
                        "it needs the Google Play build of Opera on Android 10 or newer.",
                    ),
                },
                {
                    "id": "jetpac-eterna-free-esim",
                    "value": ("每年 4×100MB", "4x100MB a year"),
                    "gate": (
                        "一次领取长期有效，每满 2 个月再领 100MB；WhatsApp、地图、Uber、Grab 免流。",
                        "Claim once and it stays valid; another 100MB unlocks every two months, and "
                        "WhatsApp, maps, Uber and Grab do not use the allowance.",
                    ),
                    "note": (
                        "限美英澳加德西意荷新法 10 国用户，注册要当地手机号接码；纯数据、不能当本国流量。",
                        "Limited to users in 10 countries (US, UK, Australia, Canada, Germany, Spain, Italy, "
                        "Netherlands, New Zealand, France) with a local number for the code; data-only and "
                        "not for use at home.",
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
                "Free tiers are the first thing to change quietly. These are the differences found in this "
                "round of checks, worth a second look before you travel.",
            ),
            "changes": [
                {
                    "when": "2026-12-04",
                    "label": ("生效", "Takes effect"),
                    "id": "firsty-free-esim-global",
                    "text": (
                        "Firsty Free 在中国内地、埃及、沙特、阿联酋等 26 地停用，看广告不再给流量、已攒的也连不上；"
                        "港澳不在调整内。20MB/条、日限 18 条、1Mbps、余额上限 200MB 不变。",
                        "Firsty Free stops working in mainland China, Egypt, Saudi Arabia, the UAE and 22 "
                        "other destinations: ads no longer earn data and banked data will not connect there. "
                        "Hong Kong and Macau are not part of the change. The 20MB per ad, 18 ads a day, "
                        "1Mbps and 200MB cap stay as they are.",
                    ),
                },
                {
                    "when": "2026-05-06",
                    "label": ("已结束", "Ended"),
                    "id": "sim-local-free-trial-500mb",
                    "text": (
                        "Sim Local 公告免费试用结束，官网与 App 都没有领取入口；网传区域码 EXPERTASIA "
                        "2026-12-03 结账实测已失效。",
                        "Sim Local announced the end of its free trial, and neither the site nor the app has "
                        "a claim entry any more; the circulating EXPERTASIA code failed at checkout on "
                        "3 Dec 2026.",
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
                        "POVNOMAD's trial moves from EUR 0 to EUR 1.49, so place the order before 31 Dec 2026 "
                        "to get it free.",
                    ),
                },
                {
                    "when": "2026-12-01",
                    "label": ("口径变", "Changed"),
                    "id": "redbull-mobile-free-esim",
                    "text": (
                        "Red Bull MOBILE 改为纯数据产品，不再配奥地利号段，收不到任何验证码。",
                        "Red Bull MOBILE is now data-only with no Austrian number, so it cannot receive any "
                        "verification code.",
                    ),
                },
                {
                    "when": "2026-12-01",
                    "label": ("降档", "Downgraded"),
                    "id": "gigsky-visa-complimentary-data",
                    "text": (
                        "GigSky×Visa 的 U.S. Bank Altitude Connect 档从 5GB/15 天降回通用 1GB/15 天。",
                        "The GigSky x Visa tier for U.S. Bank Altitude Connect fell from 5GB for 15 days back "
                        "to the standard 1GB for 15 days.",
                    ),
                },
                {
                    "when": "2026-11-26",
                    "label": ("降档", "Downgraded"),
                    "id": "eskimo-free-esim",
                    "text": (
                        "Eskimo 官方免费档从 500MB 降到 250MB，旧码 FREE500MB 已从官方页撤下。",
                        "Eskimo cut its official free allowance from 500MB to 250MB and removed the old "
                        "FREE500MB code from its page.",
                    ),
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
            "At the same allowance, compare the strings before the gigabytes: no-card offers first, "
            "hotspot support is a bonus, and anything valid for a few days is for arrival day only.",
        ),
        "caption": (
            "按住法从易到难排；「大陆」列按站内判据：允许在线开卡且漫游清单含中国内地。",
            "Ordered from the easiest claim to the most conditional; the Mainland column follows our "
            "rule: online activation allowed and mainland China in the roaming list.",
        ),
        "head": (("品牌", "Brand"), ("额度", "Allowance"), ("门槛 / 代价", "Strings attached"), ("大陆", "Mainland"), ("有效期", "Validity")),
        "rows": [
            {"id": "roamless-free-trial-500mb", "value": ("$1.25≈500MB", "$1.25 = 500MB"), "gate": ("激活即到账，不绑卡", "Credits on activation, no card"), "life": ("不过期", "No expiry")},
            {"id": "nomad-trial-esim", "value": ("1GB", "1GB"), "gate": ("免绑卡，可热点", "No card, hotspot"), "life": ("3 天", "3 days")},
            {"id": "eskimo-free-esim", "value": ("250MB", "250MB"), "gate": ("填码 FREE250MB", "Code FREE250MB"), "life": ("不过期", "No expiry")},
            {"id": "gigsky-free-esim", "value": ("100MB", "100MB"), "gate": ("免绑卡，一人一次", "No card, once"), "life": ("7 天", "7 days")},
            {"id": "povnomad-free-try-esim", "value": ("100MB", "100MB"), "gate": ("只填邮箱，含中国内地", "Email only, includes China"), "life": ("7 天", "7 days")},
            {"id": "redbull-mobile-free-esim", "value": ("1.1GB", "1.1GB"), "gate": ("社区码 TRAVELDEALZ", "Code TRAVELDEALZ"), "life": ("约 1 年", "About a year")},
            {"id": "gohub-free-trial-esim", "value": ("300MB", "300MB"), "gate": ("App 内领，免绑卡", "In-app claim, no card"), "life": ("1 天", "1 day")},
            {"id": "privjet-free-esim-1gb-74", "value": ("1GB", "1GB"), "gate": ("WhatsApp 验号，免绑卡", "WhatsApp check, no card"), "life": ("7 天", "7 days")},
            {"id": "jetfi-mgm-free-esim", "brand": ("JetFi", "JetFi"), "value": ("1GB", "1GB"), "gate": ("邮箱注册填邀请码", "Email sign-up, invite code"), "life": ("24 小时", "24 hours")},
            {"id": "firsty-free-esim-global", "value": ("360MB/天", "360MB/day"), "gate": ("看广告，限速 1Mbps", "Ads, 1Mbps"), "life": ("余额 7 天", "Bank 7 days")},
            {"id": "instabridge-free-esim-us", "value": ("首月 1GB", "1GB first month"), "gate": ("美国地址+验卡，带美国号", "US address, card check, US number"), "life": ("按账期", "Per cycle")},
            {"id": "roam-app-quest-free-esim", "value": ("≈700MB", "About 700MB"), "gate": ("注册+打卡+广告", "Sign-up, check-in, ad"), "life": ("不过期", "No expiry")},
            {"id": "airnova-checkin-esim-balance", "value": ("签到余额", "Check-in credit"), "gate": ("签到，细则未公开", "Check-ins, rules unpublished"), "life": ("按套餐", "Per plan")},
            {"id": "plaza-premium-smart-traveller-free-1gb", "brand": ("环亚通 Smart Traveller", "Plaza Premium Smart Traveller"), "value": ("1GB", "1GB"), "gate": ("免费注册会员", "Free membership"), "life": ("一次性", "One-off")},
            {"id": "kolet-virgin-atlantic-free-esim", "brand": ("Kolet × 维珍航空", "Kolet x Virgin Atlantic"), "value": ("1GB", "1GB"), "gate": ("邮箱注册+手机验证", "Email plus phone check"), "life": ("约 2 天", "About 2 days")},
            {"id": "holafly-always-on-1gb-monthly", "value": ("1GB/月", "1GB/month"), "gate": ("先买任一 eSIM", "Buy any eSIM first"), "life": ("每 30 天", "Every 30 days")},
            {"id": "gigsky-visa-complimentary-data", "value": ("1–3GB", "1-3GB"), "gate": ("合格 Visa 卡", "Qualifying Visa"), "life": ("15 天", "15 days")},
            {"id": "flexiroam-mastercard-gdr-3gb", "brand": ("FlexiRoam × Mastercard", "FlexiRoam x Mastercard"), "value": ("3GB", "3GB"), "gate": ("合格万事达卡", "Qualifying Mastercard"), "life": ("15 天", "15 days")},
            {"id": "travelgoogoo-visa-free-esim-apac", "brand": ("Travelgoogoo × Visa", "Travelgoogoo x Visa"), "value": ("1–2GB", "1-2GB"), "gate": ("亚太发行 Visa 卡", "Asia-Pacific Visa"), "life": ("365 天", "365 days")},
            {"id": "trip-com-member-free-esim", "value": ("1GB/3天起", "From 1GB/3d"), "gate": ("白金及以上会员", "Platinum or above"), "life": ("3–5 天", "3-5 days")},
            {"id": "klook-rewards-free-esim", "value": ("500MB–3GB", "500MB-3GB"), "gate": ("注册/等级券，需买 eSIM", "Tier voucher, with purchase"), "life": ("1–7 天", "1-7 days")},
            {"id": "opera-android-free-esim-3gb", "value": ("3GB", "3GB"), "gate": ("11 个市场专属", "11 markets only"), "life": ("3 天", "3 days")},
            {"id": "jetpac-eterna-free-esim", "value": ("100MB×4/年", "100MB x4/year"), "gate": ("10 国手机号接码", "Local number in 10 countries"), "life": ("长期", "Long-term")},
        ],
    },
    "caveats": {
        "key": "checks",
        "short": ("提醒", "Checks"),
        "h2": ("领之前先看清这三件事", "Three things to check before you claim"),
        "items": [
            {
                "icon": "info",
                "t": ("纯数据，没有号码", "Data only, no number"),
                "b": (
                    "除 Instabridge 带 +1 美国号外，上面这些免费档都是纯流量：收不到银行、微信、Telegram 的登录验证码。"
                    "需要号码就另配一张保号卡，别拿旅行 eSIM 当主号。",
                    "Apart from Instabridge with its +1 US number, every free offer here is data-only: no bank, "
                    "WeChat or Telegram verification codes. Keep a separate number if you need one and do not "
                    "use a travel eSIM as your main line.",
                ),
            },
            {
                "icon": "esim",
                "t": ("云开与大陆漫游门槛", "Cloud activation and mainland roaming"),
                "b": (
                    "站内「大陆可用」的判据只有两条：允许在线开卡（云开），且漫游清单含中国内地。可用不等于能翻墙，"
                    "多数官网没说明数据是否绕开本地网络限制；国行手机多数不支持 eSIM，要写进实体 eUICC 卡。",
                    "Our mainland-China mark needs two things: the brand allows online activation and its "
                    "roaming list includes mainland China. Working there does not mean it bypasses local "
                    "network restrictions, most sites do not say, and most China-market phones need a "
                    "physical eUICC card to hold the profile.",
                ),
            },
            {
                "icon": "warn",
                "t": ("非货币代价", "The non-cash cost"),
                "b": (
                    "限一次、限速 1Mbps、每天看广告、余额 7 天过期、领了试用就没有首购折扣，这些都是成本。免费档还随时"
                    "可能改名单，Firsty 的 26 地停用就是最近的例子，出发前回官网再核一次。",
                    "One claim per user, a 1Mbps cap, daily ads, data that expires in 7 days and losing the "
                    "first-purchase discount are all costs. Free tiers also change their lists without notice, "
                    "as Firsty just did in 26 places, so recheck the official page before you travel.",
                ),
            },
        ],
    },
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
        "Wisetag 不能自定义，但可以在 Wise App 内找客服重新生成：按名、姓或短名加随机数字三选一，"
        "改完永久不可逆。中文姓名账号会拿到随机字母，解法是在同一段对话里先请客服把姓名改成拉丁字符；"
        "附客服原话、操作路径与改前要算清的连带影响。",
        "Wise won't customise your @Wisetag, but support can regenerate it from your name plus a "
        "random number — permanently. Here's how, and the Chinese-name fix.",
    ),
    "kicker": ("Wise 实操 · 2026 实测", "WISE HOW-TO · TESTED 2026"),
    "crumb": ("Wise Wisetag 怎么改", "Change your Wisetag"),
    "lead": (
        "Wisetag 就是别人在 Wise 里给你打钱时用的 @ 标签。不少人都想把它改成自己写得顺的样子——"
        "官方的答案是：不能自定义，但可以请客服重新生成一个，代价是旧的永久作废。这一页把 App 里的"
        "操作路径、客服会让你从哪三种格式里选、以及中文姓名账号会踩的坑一次写清，事实来自官方帮助"
        "中心与 2026-12-03 的客服对话实测。",
        "Your Wisetag is the @handle other Wise users type to send you money. You can't choose what it says, "
        "but support can generate a new one from your first name, last name or a shortened name, plus a "
        "random number — and the change is permanent. This walkthrough covers the in-app route, what support "
        "will ask, and the Chinese-name problem we hit in testing on 3 December 2026.",
    ),
    "read_note": (
        "事实来源：Wise Help Centre 的 Wisetag 与个人资料两篇帮助页，以及 2026-12-03 三张 Chat with Wise "
        "Support 实测截图；客服口径会随地区与账户状态调整，动手时以当次对话为准。",
        "Sources: the Wise Help Centre pages on Wisetags and personal details, plus three Chat with Wise "
        "Support screenshots from 3 December 2026. Support wording shifts with region and account status, "
        "so follow the chat in front of you when you actually do it.",
    ),
    "meta_note": (
        "官方帮助中心 + 2026-12-03 三张客服对话实测",
        "Official help pages + three support chats from 3 Dec 2026",
    ),
    "jump_aria": ("本页目录", "On this page"),
    "card": {
        "icon": "bank",
        "kicker": ("Wise 实操指南", "WISE HOW-TO"),
        "title": ("Wisetag 改不了？找客服重生成", "Wisetag stuck? Ask support to remake it"),
        "desc": ("三选一格式、不可逆的代价、中文名先改拉丁字母 →", "Three formats, a permanent change, the Chinese-name fix →"),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：能改，但只有一种改法", "The short answer: yes, but only one way"),
            "lead": (
                "不用发邮件、不用提交表单，在 App 里跟客服说一句就行；改出来的样子你没法挑。",
                "No email and no form — one message in the app does it. You just don't get to choose how it looks.",
            ),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("能不能自定义", "Custom handle?"),
                            "v": (
                                "不能。官方原话是 “We don't offer custom Wisetags”：@ 后面的名字不能自己写。",
                                "No. Wise's own wording is “We don't offer custom Wisetags” — you can't type the name "
                                "after the @.",
                            ),
                        },
                        {
                            "k": ("那怎么改", "So how?"),
                            "v": (
                                "在 App 内联系客服，发一句 “I would like to change my Wisetag.”，客服会按名、"
                                "姓或短名，加一串随机数字重新生成。",
                                "Message support in the app with “I would like to change my Wisetag.” They regenerate "
                                "it from your first name, last name or a shortened name, plus a random number.",
                            ),
                        },
                        {
                            "k": ("代价", "The catch"),
                            "v": (
                                "永久不可逆。客服原话：“This change is permanent, and you won't be able to restore "
                                "your previous Wisetag.”",
                                "It's permanent. Support's wording: “This change is permanent, and you won't be able "
                                "to restore your previous Wisetag.”",
                            ),
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": (
                        "数字也是随机的，挑不了 8888 这种好记的组合；客服动手前会先让你确认想要的格式。",
                        "The number is random too — no picking 8888 — and support asks you to confirm the format "
                        "before changing anything.",
                    ),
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
                                "打开 Wise App，点底部 Payments，在 Payment Tools 里能看到自己的 @Wisetag；"
                                "也可以点左上角头像/首字母，顺手确认 Wisetag 处于开启状态。",
                                "Open the Wise app, tap Payments at the bottom and find your @Wisetag under Payment "
                                "Tools. Your picture or initials top-left show it too — check the toggle is on "
                                "while you're there.",
                            ),
                        },
                        {
                            "text": (
                                "点左上角头像打开账户菜单，选 Help（帮助与支持），滑到底部点 Contact us。",
                                "Tap your picture top-left to open the account menu, choose Help, scroll to the "
                                "bottom and tap Contact us.",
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
                                "按客服提示选名、姓或短名，确认「永久不可逆」后等它改完，回来在 Payments → "
                                "Payment Tools 看新标签。",
                                "Pick first name, last name or the shortened name when asked, confirm that it's "
                                "permanent, then check Payments → Payment Tools for the new tag.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("改完先把新标签发出去", "Send the new tag out first"),
                    "text": (
                        "新标签会同时出现在 Payment Tools 和你的资料页。旧的 @ 已经作废，把新链接或二维码"
                        "重新发给要给你打钱的人，别等对方打不进来才发现。",
                        "The new tag shows up in Payment Tools and on your profile. The old one is gone, so "
                        "re-send the new link or QR code to anyone who pays you — don't wait for a failed "
                        "transfer to notice.",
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
                        "如果 Wise 账号的姓名是中文字符，按名或姓生成的 Wisetag 不会是拼音，而是一串随机字母"
                        "加数字。客服在实测对话里的解释与解法，原文如下：",
                        "If the name on your Wise account is in Chinese characters, a first-name or last-name "
                        "Wisetag comes out as random letters and numbers, not pinyin. Here is what support said "
                        "in our test chat, verbatim:",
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
                            "en": "You can't customize your Wisetag, but you can update it on your personal "
                            "account. The new Wisetag will be generated from your first name, last name, or a "
                            "shortened version of your name, plus a random number.",
                            "zh": "Wisetag 不能自定义，但个人账户可以更新。新的 Wisetag 会从你的名、姓或名字的"
                            "缩写生成，再加一个随机数字。",
                        },
                        {
                            "who": "them",
                            "en": "This change is permanent, and you won't be able to restore your previous "
                            "Wisetag.",
                            "zh": "这个更改是永久的，旧的 Wisetag 无法恢复。",
                        },
                        {
                            "who": "them",
                            "en": "It seems that because your name is in Chinese character so the system shows "
                            "random latter and number instead.",
                            "zh": "看起来是因为你的姓名是中文字符，所以系统给出来的是随机字母加数字。",
                        },
                        {
                            "who": "them",
                            "en": "There is a solution for this matter, is to change your name from chinese "
                            "character to latin character. If you want I can assist you to change it into latin "
                            "character.",
                            "zh": "这个问题有解法：把姓名从中文字符改成拉丁字符。需要的话我可以帮你改。",
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": (
                        "所以顺序很重要：先在同一段对话里把姓名改成与证件一致的拉丁写法，再让客服重生成 "
                        "Wisetag。反过来做，你只会再拿到一串随机字母。",
                        "So the order matters: get the name changed to the Latin spelling on your ID first, in "
                        "the same chat, then ask for the Wisetag. The other way round just earns you another "
                        "string of random letters.",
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
                                "按客服要求上传证件。Wise 的法定姓名不能自己在 App 里改（字段是灰的），官方"
                                "流程是由客服核对改名文件与新证件；证件还没验证过的，只交新证件即可。",
                                "Upload whatever ID they ask for. A legal name can't be edited in the app — the "
                                "field is greyed out — so Wise handles it after checking your documents: a "
                                "name-change document plus your new ID, or just the new ID if it hasn't been "
                                "verified yet.",
                            ),
                        },
                        {
                            "text": (
                                "名字改好后，再请客服按名或姓生成 Wisetag。",
                                "Once the name is updated, ask them to generate the Wisetag from your first or "
                                "last name.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("拉丁写法必须与证件一致", "Spell it exactly as on your ID"),
                    "text": (
                        "Wise 用法定姓名做实名核验、发卡、开税票和收款。为了标签好读而写一个和护照对不上"
                        "的名字，之后的验证和收款核对都可能被卡；不确定就照护照资料页抄，字母一个都别改。",
                        "Wise uses your legal name for verification, your card, tax invoices and payments. A "
                        "prettier spelling that doesn't match your passport will trip up verification and "
                        "incoming transfers later; copy it from the passport data page and don't change a "
                        "single letter.",
                    ),
                },
            ],
        },
        {
            "key": "before",
            "short": ("改前算账", "Before you confirm"),
            "h2": ("按下确认之前，先算清这几笔账", "Before you confirm, weigh these costs"),
            "lead": (
                "Wisetag 挂在你的收付款身份上，不只是个昵称。",
                "A Wisetag sits on your payment identity, not just your profile.",
            ),
            "blocks": [
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("旧标签永久作废", "The old tag is gone"),
                            "text": (
                                "客服明确写了 permanent：改完旧 @ 无法恢复，之前发出去的旧链接和二维码都要重发。",
                                "Support calls the change permanent: the previous @ can't be restored, so every "
                                "old link or QR code you handed out needs replacing.",
                            ),
                        },
                        {
                            "b": ("只能三选一", "Three formats only"),
                            "text": (
                                "名、姓、短名，各配一个随机数字。不能挑数字、不能加符号，也不保证比现在的短。",
                                "First name, last name or a shortened name, each with a random number. No picking "
                                "the digits, no symbols, and no promise it gets shorter.",
                            ),
                        },
                        {
                            "b": ("个人账户适用", "Personal accounts"),
                            "text": (
                                "客服原话限定 personal account。企业账户的 Wisetag 不一定走同一套流程，先问清楚。",
                                "Support's wording covers personal accounts. Business accounts may not follow the "
                                "same process, so ask before you start.",
                            ),
                        },
                        {
                            "b": ("姓名一动，全账户跟着动", "A name change follows you"),
                            "text": (
                                "Wise 卡、税票、转账收款人看到的都是法定姓名；改名可能触发重新核验，跨境收款方"
                                "核对也会看到新写法。",
                                "Your Wise card, tax invoices and the name payers see all use the legal name; "
                                "changing it can trigger re-verification.",
                            ),
                        },
                        {
                            "b": ("只是别人搜不到你？先看开关", "Can't be found? Check the toggle"),
                            "text": (
                                "Wisetag 默认可被发现，但可能被自己关掉。先在资料页确认它是开启状态，不一定"
                                "要改标签。",
                                "Wisetags are discoverable by default but can be switched off. Make sure yours is "
                                "on before blaming the tag.",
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
            "lead": (
                "改完要收钱，这两页用得上。",
                "Once it works, these two pages help.",
            ),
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
                        {
                            "kind": "cat",
                            "slug": "bank",
                            "kicker": ("专题页", "Category"),
                            "title": ("银行 · U 卡 · 跨境汇款", "Banking, cards and transfers"),
                            "desc": (
                                "海外账户、虚拟卡与汇款优惠，按综合打分排序。",
                                "Offshore accounts, virtual cards and transfer deals, ranked by our score.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "caveats": {
        "key": "checks",
        "short": ("提醒", "Checks"),
        "h2": ("三条底线", "Three lines not to cross"),
        "items": [
            {
                "icon": "info",
                "t": ("截图是 2026-12-03 的，不是永久规则", "Chat wording is not policy"),
                "b": (
                    "客服话术会随地区、账户状态和政策调整；真要动手时，以当次对话和官方帮助页为准。",
                    "Support scripts change with region, account status and policy. When you actually do it, "
                    "follow that day's chat and the official help page.",
                ),
            },
            {
                "icon": "warn",
                "t": ("别为了标签改身份", "Don't reshape your identity for a handle"),
                "b": (
                    "姓名必须与证件一致。为了好看编一个拼写，出事的是实名核验、收款和报税。",
                    "Your name has to match your documents. A nicer spelling breaks verification, incoming "
                    "payments and tax reporting.",
                ),
            },
            {
                "icon": "send",
                "t": ("改完主动通知收款方", "Tell payers yourself"),
                "b": (
                    "旧标签不可恢复，别人存着旧链接就找不到你；改完把新标签逐个发过去。",
                    "The old tag can't be restored, so anyone holding the old link simply won't find you. Send "
                    "the new one out.",
                ),
            },
        ],
    },
    "cta": {
        "main": ("看全部银行/汇款优惠", "All banking deals"),
        "deal": ("Wise 邀请详情", "Wise invite details"),
        "home": ("回首页", "Home"),
    },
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
        "免费 AI API 额度越送越少。本页只收 2026-12-03 仍在线的 9 个常青额度，按免绑卡 5 家与"
        "需卡或中国区实名 4 家拆开，逐家写清能领多少、要不要绑卡、多久过期，附首屏对比表、"
        "$0 搭 AI Agent 的组合用法与三条 FAQ，每家都标注最后核验日期。",
        "Nine free AI API credits still live in December 2026, split into no-card and card-or-ID "
        "tiers, with real limits, expiry dates and a $0 agent stack.",
    ),
    "kicker": ("常青指南 · 2026", "EVERGREEN GUIDE · 2026"),
    "lead": (
        "AI 平台送额度的活动一波接一波，但多数是「一次性、要绑卡、几周就过期」。这一页只收 "
        "2026-12-03 仍在线的 9 个常青 API 额度，把你真正要付的代价写清楚，并直接链到站内详情页。",
        "AI platforms keep handing out credits, but most are one-off, card-gated or gone within weeks. "
        "This page keeps only the nine evergreen API allowances still live on 3 December 2026, with "
        "the strings attached spelled out and a link to each detail page.",
    ),
    "read_note": (
        "额度与门槛取自官方页面和本站核验记录；同品牌只列最值得领的一档。",
        "Allowances and limits come from official pages and our own checks; where a brand has several "
        "tiers, only the most useful one is listed.",
    ),
    "crumb": ("2026 免费 AI API 额度", "Free AI API credits 2026"),
    "count_note": (
        "{n} 条在效 API 额度 · {b} 个平台，逐家可点进详情页",
        "{n} live API allowances from {b} platforms, each with its own page",
    ),
    # 分类页「更多...」顶部的入口卡文案（2026-12-03）：与指南同一口径，卡片不另写一份。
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
            "先看要不要绑卡，再看有效期：免卡、每月重置的排前面；一次性或要实名的，"
            "按你能不能在窗口内用完来选。",
            "Check the strings before the dollar value: no-card and monthly-resetting first, one-off "
            "or ID-gated offers only if you can use them inside the window.",
        ),
        "caption": (
            "按门槛从易到难排；「地区」列写官方可注册范围，中国区两条要大陆手机号或微信小程序账号。",
            "Ordered from the easiest claim to the most conditional; the Region column follows the "
            "official sign-up scope, and the two China offers need a mainland number or a WeChat "
            "mini-program account.",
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
                "这 5 家只要邮箱或 GitHub 登录，不填卡号也不会产生扣费；代价是额度一次性、"
                "有有效期，或者每天限次数。",
                "An email or GitHub login is all these five need, and with no card there is no surprise "
                "charge. The cost is a one-off allowance, a hard expiry date, or a daily request cap.",
            ),
            "items": [
                {
                    "id": "nebius-builder-program-credits",
                    "value": ("$125 组合", "$125 bundle"),
                    "gate": (
                        "官方页免费入会：填姓名、邮箱、公司与在建项目，完成邮箱双重验证后发额度码。",
                        "Join free on the official page with your name, email, company and project, then "
                        "pass email double opt-in to get the credit codes.",
                    ),
                    "note": (
                        "条款只承诺 Token Factory 与 Tavily 各 $25 即时发放，AI Cloud 与 Toloka 按资格另发；"
                        "一次性邮箱直接拒、同 IP 每 24 小时限一次，额度 90 天过期且限原型与实验用途。",
                        "The terms only promise the $25 Token Factory and $25 Tavily codes on sign-up, with "
                        "AI Cloud and Toloka granted by eligibility; disposable email is refused, one signup "
                        "per IP every 24 hours, credits expire in 90 days and are for prototypes only.",
                    ),
                },
                {
                    "id": "e2b-hobby-100-sandbox-credits",
                    "value": ("$100 一次性", "$100 one-off"),
                    "gate": (
                        "邮箱或 GitHub 注册 Hobby 免费档，不绑卡；单次沙盒最长 1 小时、最多 10 个并发，"
                        "按运行秒数从额度里扣。",
                        "Sign up for the free Hobby tier with email or GitHub, no card; a sandbox runs up to "
                        "one hour, 10 run at once, and usage is billed per second out of the credit.",
                    ),
                    "note": (
                        "它卖的是给 AI Agent 跑代码的沙盒，不能当 VPS 常驻；额度用完即停、不会自动扣费，"
                        "Pro 档 $150/月才有 24 小时与 100 并发。早前流传的「20 并发」已过时。",
                        "These are sandboxes for agents to run code in, not a VPS to keep services on; the "
                        "credit just stops when spent, and the $150 Pro tier is what buys 24-hour sessions "
                        "and 100 concurrent sandboxes. The 20-concurrency figure circulating earlier is stale.",
                    ),
                },
                {
                    "id": "gladia-50-eur-credit",
                    "value": ("€50（≈312 小时）", "€50 (about 312 h)"),
                    "gate": (
                        "邮箱或 Google 注册即到账，不绑卡；按 0.16€/小时约 312 小时 Solaria-3 异步转写，"
                        "实时档约 73 小时。",
                        "Credit lands after an email or Google sign-up, no card; at €0.16 an hour that is "
                        "about 312 hours of async Solaria-3 transcription, or about 73 hours real-time.",
                    ),
                    "note": (
                        "一次性额度、一年内有效不续；自助版默认把音频用于模型训练，传敏感录音前先在"
                        "个人资料里关掉。",
                        "One-off credit, valid a year and never renewed; self-serve accounts opt audio into "
                        "model training by default, so switch that off in your profile before uploading "
                        "anything sensitive.",
                    ),
                },
                {
                    "id": "openrouter-qwen4-max-free",
                    "value": ("$0 多模型", "$0 models"),
                    "gate": (
                        "Google 或 GitHub 登录建 API Key，模型名带 :free 即可调用；20 次/分钟、每天 50 次，"
                        "UTC 0 点重置。",
                        "Sign in with Google or GitHub, create an API key and call any model whose id ends in "
                        ":free; 20 requests a minute, 50 a day, reset at 00:00 UTC.",
                    ),
                    "note": (
                        "同一批还有 Ling 3.2 Flash、ERNIE-5.5 Flash 与 Flint 1.1；买过 $10 额度后每日上限"
                        "升到 1,000 次，免费端点随时可能下架或改价。",
                        "Ling 3.2 Flash, ERNIE-5.5 Flash and Flint 1.1 sit on the same shelf; buying $10 of "
                        "credit raises the daily cap to 1,000, and any free endpoint can vanish or change "
                        "price without notice.",
                    ),
                },
                {
                    "id": "exa-api-40-credits-codes",
                    "value": ("每月 $10＋$40 码", "$10/mo + $40 codes"),
                    "gate": (
                        "注册后在 Billing 依次兑 EXA20FREEBUFF 与 EXA20FIRESHIP 各 $20，同账号可叠；"
                        "Free 档本身每月 $10。",
                        "After signing up, redeem EXA20FREEBUFF and then EXA20FIRESHIP under Billing for $20 "
                        "each on the same account; the Free tier itself is $10 a month.",
                    ),
                    "note": (
                        "两个码是社区创作码，可能随时失效或到上限；有账号被要求先验证一张非预付卡，"
                        "虚拟卡常失败；完成 onboarding 另送 $10。",
                        "Both codes come from the community, so they can expire or hit a cap any day; some "
                        "accounts must verify a non-prepaid card first, which virtual cards often fail, and "
                        "finishing onboarding adds another $10.",
                    ),
                },
            ],
        },
        {
            "key": "card",
            "short": ("需卡/实名", "Card/ID"),
            "h2": ("要绑卡或中国区实名的 4 家", "Four that need a card or a Chinese ID"),
            "lead": (
                "这 4 家额度更大，但要么填卡号才发放，要么要大陆手机号与实名、微信小程序账号；"
                "先把账单页和弹窗勾选看清楚再领。",
                "These four are bigger, but each asks for something first: a payment method before credit "
                "is granted, a mainland phone with real-name verification, or a WeChat mini-program "
                "account. Read the billing page and the pop-up checkboxes before you claim.",
            ),
            "items": [
                {
                    "id": "isaacus-100-api-credits",
                    "value": ("$100", "$100"),
                    "gate": (
                        "注册 Isaacus Platform 并添加付款方式后立即到账，发放时不扣费；额度 2 个月内用完。",
                        "Register on the Isaacus platform, add a payment method and $100 lands at once, "
                        "without a charge; spend it within two months.",
                    ),
                    "note": (
                        "偏英文法律语料：Kanon Embedder/Reranker、分类与抽取，按 token 计费 "
                        "$0.35–$3.50/百万，通用任务未必划算。",
                        "Built for English legal text: Kanon Embedder and Reranker, classification and "
                        "extraction at $0.35 to $3.50 per million tokens, which rarely pays off on general tasks.",
                    ),
                },
                {
                    "id": "firmable-dev-250-credit",
                    "value": ("$250（1,000 credits）", "$250 (1,000 credits)"),
                    "gate": (
                        "发布周内新建 Firmable 开发者账号即得，1 credit = $0.25，一个公司或人物档案扣 1 "
                        "credit；之后注册只有 $100。",
                        "Create a Firmable developer account during launch week for $250, where 1 credit is "
                        "$0.25 and one company or person profile costs 1 credit; later accounts get $100.",
                    ),
                    "note": (
                        "官方没写发布周截止日，随时可能结束；每月另补 40 credits 当月清零，与 App 席位额度"
                        "不互通。",
                        "The official page gives no launch-week end date, so it can close any day; a monthly "
                        "40 credits lapses at month end and does not mix with app-seat credit.",
                    ),
                },
                {
                    "id": "iflytek-spark-x26-1b-free-tokens",
                    "brand": ("讯飞星火", "iFlytek"),
                    "value": ("10 亿 Tokens", "1B tokens"),
                    "gate": (
                        "大陆手机号注册讯飞星辰 MaaS 并实名，在模型广场 Spark-X2.6 详情页领取；31 天有效、"
                        "每号一次。",
                        "Register on iFlytek Spark MaaS with a mainland number, complete real-name "
                        "verification and claim on the Spark-X2.6 page; valid 31 days, once per account.",
                    ),
                    "note": (
                        "领取弹窗默认勾选「用完转按量计费」，不取消会扣费；额度只覆盖 Spark-X2.6"
                        "（293B MoE、1M 上下文），用完转 ¥0.9/百万输入。",
                        "The claim dialog ticks automatic pay-as-you-go by default, so untick it or you will be "
                        "billed once the credit runs out; it only covers Spark-X2.6, a 293B MoE with 1M "
                        "context, then CNY 0.9 per million input tokens.",
                    ),
                },
                {
                    "id": "tencent-cloudbase-miniprogram-ai-pack",
                    "brand": ("腾讯云开发 CloudBase", "Tencent CloudBase"),
                    "value": ("10 亿 Token＋10 万张图", "1B tokens + 100k images"),
                    "gate": (
                        "微信小程序管理员在公众平台「行业能力 → 小程序成长计划」报名，一个小程序号一次，"
                        "2026-12-31 前。",
                        "A WeChat mini-program admin signs up in the console under industry capabilities, "
                        "once per mini-program account, before 31 December 2026.",
                    ),
                    "note": (
                        "额度只在小程序端、云函数/云托管抵扣；11/24 起在 Web SDK、第三方 API 或直连 HTTP "
                        "会改扣套餐；hy4-preview 12/7、HY-Image-3.0-Plus 12/1 下线。",
                        "Credit only covers mini-program, cloud-function and cloud-run calls; since 24 November "
                        "a Web SDK, third-party API or direct HTTP call draws on your paid plan instead; "
                        "hy4-preview retires on 7 December and HY-Image-3.0-Plus on 1 December.",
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
                "上面 9 家不必全领。把「想、搜、跑、听」四件事分别用免费额度顶上，一个能自己查资料、"
                "写代码、转写录音的 Agent 就能零成本跑起来。",
                "You do not need all nine. Give the agent a brain, a search tool, a place to run code and a "
                "way to hear audio, and it runs all year at no cost.",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "四家全部免绑卡：OpenRouter 当大脑，Exa 负责查资料，E2B 给它一个能跑代码的沙盒，"
                        "Gladia 处理录音与会议音频。一年下来账单是 $0，唯一的成本是你的时间。",
                        "All four need no card: OpenRouter is the brain, Exa supplies search, E2B gives it a "
                        "sandbox to run code in, and Gladia handles audio. The bill for a year is $0; the "
                        "only cost is your time.",
                    ),
                },
                {
                    "t": "list",
                    "items": [
                        {
                            "b": ("大脑：OpenRouter 的 :free 路由", "Brain: OpenRouter's :free router"),
                            "text": (
                                "Qwen4-Max、Hy4 Flash、Ling 3.2 Flash 轮着用，每天 50 次够跑通流程；"
                                "1M 上下文能把整篇文档塞进去。",
                                "Rotate Qwen4-Max, Hy4 Flash and Ling 3.2 Flash; 50 calls a day is enough to "
                                "build and test a workflow, and 1M context swallows a whole document.",
                            ),
                        },
                        {
                            "b": ("检索：Exa 的 Search 与 Contents", "Search: Exa's Search and Contents"),
                            "text": (
                                "按语义找人、找公司、找原文，Lite 搜索约 $4/千次；每月 $10 加两个 $20 码，"
                                "够一个小型 Agent 跑几个月。",
                                "Find people, companies and source pages by meaning, with Lite search around $4 "
                                "per thousand calls; $10 a month plus two $20 codes covers months of light use.",
                            ),
                        },
                        {
                            "b": ("手脚：E2B 沙盒", "Hands: the E2B sandbox"),
                            "text": (
                                "要让 Agent 真执行代码，就给它一个最长 1 小时、10 并发的沙盒；$100 按秒计费，"
                                "跑几百次小任务也够。",
                                "When the agent must actually run code, give it a sandbox good for an hour at a "
                                "time with 10 in parallel; $100 billed per second covers hundreds of small runs.",
                            ),
                        },
                        {
                            "b": ("耳朵：Gladia 转写", "Ears: Gladia transcription"),
                            "text": (
                                "会议录音、播客、视频字幕都能转，€50 约 312 小时，100+ 语种并带说话人分离。",
                                "Meetings, podcasts and video subtitles all transcribe; €50 is about 312 hours, "
                                "across 100+ languages with speaker diarization.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("一次性额度当试跑预算", "Treat one-off credits as a trial budget"),
                    "text": (
                        "Nebius、E2B、Gladia 都是一次性额度，用完就停；长期跑要靠每月重置的 Exa 与每天"
                        "重置的 OpenRouter 免费次数。真要上线接客，再换付费端点，别把业务压在没有 SLA 的"
                        "免费档上。",
                        "Nebius, E2B and Gladia are one-off allowances that simply stop when spent; long runs "
                        "lean on Exa's monthly reset and OpenRouter's daily free calls. Once real users depend "
                        "on it, move to a paid endpoint rather than sitting on a free tier with no SLA.",
                    ),
                },
            ],
        },
        {
            "key": "faq",
            "type": "prose",
            "short": ("FAQ", "FAQ"),
            "h2": ("三个常被问到的点", "Three questions we get every week"),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("这些额度会自动续期或扣费吗？", "Do these credits renew or charge me?"),
                            "v": (
                                "免绑卡那 5 家不会产生账单：Nebius 90 天、E2B 一次性、Gladia 一年，到期就是"
                                "停用；Exa 的 $10 每月 1 日重置，OpenRouter 的免费次数按 UTC 每天重置。"
                                "真正会扣钱的只有两条：Isaacus 要先绑卡才发额度，讯飞星火的领取弹窗默认勾选"
                                "「用完转按量计费」，不取消就会按量扣费。",
                                "The five no-card offers cannot bill you: Nebius lasts 90 days, E2B is one-off, "
                                "Gladia a year, and when they end the API just stops. Exa's $10 resets on the "
                                "first of each month and OpenRouter's free calls reset every UTC day. Only two "
                                "can charge you: Isaacus needs a card before credit is granted, and iFlytek's "
                                "claim dialog ticks pay-as-you-go by default.",
                            ),
                        },
                        {
                            "k": ("为什么网上流传的额度和你们写的不一样？", "Why do other sites quote different limits?"),
                            "v": (
                                "免费额度改得比想象中勤：E2B 早前流传 20 个并发，官方定价页现在是 10；"
                                "OpenRouter 的免费模型几乎每周增减；讯飞的 10 亿 Tokens 只有 31 天有效期。"
                                "本站每条都标了最后核验日期，改数据时这份指南一起回核；数字对不上，以官方"
                                "定价页当天的说法为准。",
                                "Free allowances change faster than posts do: E2B was widely quoted at 20 "
                                "concurrent sandboxes and its pricing page now says 10, OpenRouter adds and drops "
                                "free models almost weekly, and the iFlytek billion tokens last 31 days. Every "
                                "entry here carries its last-checked date and this guide is rechecked with the "
                                "data; when a number disagrees, the official pricing page that day wins.",
                            ),
                        },
                        {
                            "k": ("中国区那两条普通人能领吗？", "Can I claim the two China offers?"),
                            "v": (
                                "讯飞星火要大陆手机号与身份证实名，一个号领一次；腾讯云开发那条要一个微信"
                                "小程序账号（个人主体也能注册），报名后额度只在小程序端与云函数/云托管抵扣，"
                                "不能当通用大模型 API 用。没有这两样就别为它折腾。",
                                "iFlytek needs a mainland phone number plus real-name verification, once per "
                                "account; the Tencent offer needs a WeChat mini-program account, which "
                                "individuals can register, and the credit only applies inside mini-program, "
                                "cloud-function and cloud-run calls, never as a general LLM API. Without those "
                                "two, skip them.",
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
}

# ---------------------------------------------------------------- 常青指南页：美区 TopCashback × Lyca Mobile（2026-12-03）
# Xz1 通过助理发来参考文章（lengchuan.cn 2026-10-26）并请 Zov 拍板「全做」，按站内文章式指南的
# 版式重写这一单。数字全部回核官方页面：TopCashback 美区 Lyca Mobile 商家页（$32、Online Purchase –
# First Purchase Only、One transaction per member、空购物车、100 天内 Missing Cash Back、返现不超过
# 订单金额）与 Lyca 官网 $33 High Data Plan（18GB、$7.50/30 天、促销价锁 6 个月、结算加 5% 监管费、
# 折扣价要求开启 Auto-Renewal）。邀请链接是 Xz1 的（trzosv），按站规 rel="sponsored noopener
# noreferrer" 并写明推广披露；本页 datePublished 早于 dateModified（Xz1 要求「日期写早几天」）。
GUIDE_TOPCASHBACK_LYCA_US: dict = {
    "slug": "topcashback-lyca-mobile-us",
    "topic": ("返现与返利", "Cashback"),
    "layout": "prose",
    "cat": "esim",
    "icon": "esim",
    "published": "2026-11-28",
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
        "TopCashback 美区把 Lyca Mobile 的佣金全额返给会员：18GB 套餐 $7.50/30 天、促销价锁 6 个月，"
        "商家页显示 $32 返现，扣掉首月等于净赚约 $24。这一页按「注册 → 点对那档套餐 → 关自动续费 → "
        "等追踪 → 100 天内申诉」拆成能照做的步骤，并把 One transaction per member、First Purchase Only、"
        "空购物车、5% 监管费与优惠码限制逐条写清；金额与规则随时会变，下单前以官方页面为准。",
        "TopCashback US pays $32 back on Lyca's 18GB plan at $7.50 per 30 days: sign up, pick that plan, "
        "stop renewal, track it and claim within 100 days.",
    ),
    "kicker": ("TopCashback 实操 · 美区", "TOPCASHBACK HOW-TO · US"),
    "crumb": ("美区 TopCashback × Lyca 返现", "TopCashback US × Lyca Mobile"),
    "lead": (
        "TopCashback 的模式很直接：商家付给它的佣金，它全额返给会员，所以一笔便宜套餐配上高比例返现，"
        "就能倒赚。Lyca Mobile 是美区最好上手的例子之一——18GB 套餐 $7.50/30 天、促销价锁 6 个月，"
        "TopCashback 商家页显示 $32 返现，扣掉首月仍有约 $24 的余量。这一页只写这一单要做的每一步和会"
        "撞上的规则；金额随活动浮动，动手前请再看一眼页面。",
        "TopCashback passes the whole merchant commission back to members, so a cheap plan plus a high "
        "cashback rate can turn a profit. Lyca Mobile is one of the easiest US examples: an 18GB plan at "
        "$7.50 per 30 days with the promo price held for six months, and $32 of cashback on the merchant "
        "page, leaving about $24 after the first month. This page is just the steps for this order and the "
        "rules it runs into; amounts move with each campaign, so check the page again before you buy.",
    ),
    "read_note": (
        "金额与规则取自 TopCashback 美区 Lyca Mobile 商家页与 Lyca 官网套餐页的最新口径；返现是否追踪、"
        "是否审核通过由平台与商家决定，本页只保证「页面上写的是什么」。",
        "Amounts and rules follow the TopCashback US Lyca Mobile merchant page and Lyca's own plan page as "
        "they stand now. Whether cashback tracks and is approved stays with the platform and the merchant; "
        "this page only reports what those pages say.",
    ),
    "meta_note": (
        "官方页面口径 · TopCashback 与 Lyca 均已核对",
        "Official page wording · TopCashback and Lyca both checked",
    ),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Lyca Mobile 返现", "Lyca Mobile cashback"),
    "card": {
        "icon": "esim",
        "kicker": ("美区返现攻略", "US CASHBACK GUIDE"),
        "title": ("Lyca 18GB $7.50：$32 返现怎么拿", "Lyca 18GB at $7.50: claim $32 back"),
        "desc": ("注册 → 点对套餐 → 关续费 → 等追踪，四步照做 →", "Sign up, pick the right plan, stop renewal, wait for tracking →"),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：付 $7.50，返 $32，净约 $24", "The short answer: pay $7.50, get $32 back"),
            "lead": (
                "先把账算清，再决定要不要开这一单。",
                "Do the maths first, then decide whether to place the order.",
            ),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("这一单要付多少", "What you pay"),
                            "v": (
                                "$7.50 是 18GB 套餐的首月价，Lyca 官网把它标成「促销价锁 6 个月」；"
                                "美区站点结算会另加 5% 监管费，实际扣款约 $7.88。",
                                "$7.50 is the first month of the 18GB plan, which Lyca labels a promo price "
                                "held for six months; the US checkout adds a 5% regulatory recovery fee, so "
                                "about $7.88 leaves your card.",
                            ),
                        },
                        {
                            "k": ("能返多少", "What comes back"),
                            "v": (
                                "商家页显示 $32；2026-10 的参考文章记的是 $32.32，同一条活动金额会随档期调整。",
                                "The merchant page shows $32; the October 2026 write-up recorded $32.32, and the "
                                "figure moves with each campaign.",
                            ),
                        },
                        {
                            "k": ("净收益", "Net result"),
                            "v": (
                                "约 $24（$32 − $7.88）。前提是返现正常追踪、商家审核通过；退款或没追踪上，"
                                "就等于白付一个月。",
                                "About $24 ($32 minus $7.88), provided the cashback tracks and is approved. A "
                                "refund or a missed track leaves you paying for a month you didn't need.",
                            ),
                        },
                        {
                            "k": ("适合谁", "Who it suits"),
                            "v": (
                                "需要一个美国号码收验证码、或者短期要多一点美国流量的人。卡对你没用，"
                                "只为返现下单并不划算。",
                                "Anyone who needs a US number for verification texts or a chunk of US data for "
                                "a few months. If the SIM is useless to you, cashback alone isn't a reason to "
                                "order.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("金额、套餐与活动位都会变", "Amounts, plans and promo slots all move"),
                    "text": (
                        "返现比例、套餐价和促销位由 TopCashback 与 Lyca 随时调整：参考文章 2026-10 写的是 "
                        "$32.32，本页核对时显示 $32，活动也可能直接下架。下单前请以两个官方页面实时显示的"
                        "套餐、价格与规则为准；也有读者反馈过下单后被退款、返现没追踪上。",
                        "TopCashback and Lyca change rates, plan prices and promo slots whenever they like: the "
                        "October 2026 write-up recorded $32.32, it showed $32 when we checked, and a campaign can "
                        "vanish. Go by the live plan, price and rules on both official pages before ordering; "
                        "readers have also reported refunded orders and cashback that never tracked.",
                    ),
                },
            ],
        },
        {
            "key": "signup",
            "short": ("注册 TCB", "Sign up"),
            "h2": ("第一步：注册 TopCashback 美区", "Step one: open a TopCashback US account"),
            "lead": (
                "返现要有账号才收得到，注册免费，三分钟。",
                "Cashback needs an account to land in, and joining is free.",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "TopCashback 把自己的模式写在页面上：商家付给它的佣金全额返给会员，它靠品牌合作与"
                        "推广位赚钱。所以「返现比套餐还贵」不是漏洞，而是它招揽会员的方式——也正因为如此，"
                        "金额会被随时调。",
                        "TopCashback states its model openly: it hands 100% of the merchant commission back to "
                        "members and earns from brand partnerships and promotions. Cashback worth more than the "
                        "plan isn't a loophole; it's how the site recruits members, and why the numbers keep "
                        "moving.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "先关掉广告拦截（AdGuard、uBlock、Brave Shields 都算），或直接开一个干净的"
                                "无痕窗口。返现靠 Cookie 认来源，被拦掉了就追踪不到。",
                                "Turn off ad blockers first — AdGuard, uBlock, Brave Shields all count — or use a "
                                "clean incognito window. Cashback is tracked by cookie, and a blocked one never "
                                "registers.",
                            ),
                        },
                        {
                            "text": (
                                "用邀请链接注册美区账号：邮箱、密码、验证邮箱。美区账号只处理美元单，"
                                "和英区账号不通用。",
                                "Register the US account through an invite link: email, password, confirm the "
                                "email. A US account only handles US orders and doesn't work on the UK site.",
                            ),
                        },
                        {
                            "text": (
                                "注册完搜 Lyca Mobile，确认商家页上能看到 $32 和那条 18GB 促销；看不到就先"
                                "别下单。",
                                "Then search Lyca Mobile and confirm the merchant page shows $32 and the 18GB "
                                "promo. If it doesn't, don't order yet.",
                            ),
                        },
                    ],
                },
                {
                    "t": "sponsor",
                    "label": ("通过邀请链接注册 TopCashback 美区", "Sign up at TopCashback US with the invite link"),
                    "href": "https://www.topcashback.com/ref/trzosv",
                    "note": (
                        "邀请链接：通过它注册，邀请人可能获得一笔奖励；你拿到的返现金额与下单价格不变。",
                        "Referral link: the inviter may earn a reward when you join through it; your cashback "
                        "and the price you pay are unchanged.",
                    ),
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("追踪到账 ≠ 能提现", "Tracked is not paid"),
                    "text": (
                        "下单后返现通常 7 天内出现在账号里，但要等退货期结束、商家确认后才变成可提现。"
                        "提现方式与门槛在账号的 Cash Out 页面。",
                        "Cashback usually appears in your account within seven days, but it only becomes "
                        "withdrawable once the returns window closes and the merchant confirms. Payout methods "
                        "and minimums sit on the Cash Out page in your account.",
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
                        "Lyca 商家页顶部是一颗很大的 Get Cash Back 按钮，点它直接落到 Lyca 首页——买到哪一档"
                        "全看首页当时怎么排，很容易变成 5GB 或无限量档，返现资格就和这条活动对不上。正确做法"
                        "是往下滑到「Lyca Mobile promotions」，点 “18GB Data Plan for $7.50/Month for 6 Months” "
                        "这一条，从它进购买流程。",
                        "At the top of the Lyca merchant page is a big Get Cash Back button that drops you on "
                        "Lyca's homepage, where the plan you end up with is whatever the homepage happens to "
                        "show — often the 5GB or unlimited tier, which doesn't match this offer. Instead, scroll "
                        "to the Lyca Mobile promotions block and start the purchase from the “18GB Data Plan "
                        "for $7.50/Month for 6 Months” link.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "确认购物车是空的：TopCashback 条款要求从空购物车开始下单，否则返现可能不认。",
                                "Start from an empty cart: TopCashback's terms require it, or the cashback may "
                                "not count.",
                            ),
                        },
                        {
                            "text": (
                                "从促销位进 Lyca，选 18GB（官网标题是 $33 High Data Plan，18GB、$7.50/30 天）；"
                                "结算时选 eSIM，二维码发邮箱，不用等邮寄。",
                                "Enter Lyca from that link and pick 18GB — Lyca titles it the $33 High Data Plan "
                                "at $7.50 per 30 days. Choose eSIM at checkout and the QR code arrives by email "
                                "instead of waiting for post.",
                            ),
                        },
                        {
                            "text": (
                                "填邮编、姓名、邮箱与收货地址，验证邮箱后付款；结算页会多一行 5% 监管费，"
                                "首月实付约 $7.88。",
                                "Enter a zip code, name, email and address, verify the email and pay; checkout "
                                "adds a 5% regulatory recovery fee, so the first month comes to about $7.88.",
                            ),
                        },
                        {
                            "text": (
                                "别用商家页之外找到的优惠码：条款明确排除未在 TopCashback 展示的 code，"
                                "用了可能整单没有返现。",
                                "Don't add a coupon found elsewhere: codes not shown on the TopCashback page are "
                                "excluded, and one can cost you the entire cashback.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("促销价挂在自动续费上", "The promo price rides on auto-renewal"),
                    "text": (
                        "Lyca 的套餐条款写明：要享受折扣价必须开启 Auto-Renewal，折扣只覆盖首月与页面标明的"
                        "续订次数；一旦关掉续费，后续月份恢复原价。返现只认这一单，所以只买首月的人不必为它"
                        "留着续费。",
                        "Lyca's plan terms say the discounted price requires auto-renewal to stay switched on "
                        "and covers the first 30 days plus the renewals listed on the page; switch it off and "
                        "later months revert to the full price. Cashback only looks at this one order, so a "
                        "single month doesn't need renewal left on.",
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
                                "在套餐设置里把 Auto-Renew 关掉，按提示确认「到期后不续订」；页面若只给客服"
                                "入口，就发消息写明只买首月、不要续费。",
                                "Switch Auto-Renew off in the plan settings and confirm it ends at expiry. If the "
                                "account only offers support, message them that you want the first month only.",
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
                    "t": "tip",
                    "icon": "info",
                    "title": ("只买首月，别顺手留 6 个月", "One month is usually enough"),
                    "text": (
                        "18GB 对一张备用卡不算小，用不上就只付首月。要长期用也行：6 个月 $45 减 $32 返现"
                        "约 $13，折合每月约 $2.2——前提是你真的用得上那些流量。",
                        "18GB is a lot for a backup line; if you won't use it, pay the first month and stop. "
                        "Keeping it isn't crazy either: six months at $45 minus $32 is about $13, roughly $2.20 "
                        "a month — if you actually use the data.",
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
                                "状态会停在 pending：要等商家确认（常与退货期挂钩）才变 payable，别把 pending "
                                "当到账。",
                                "It then sits at pending until the merchant confirms, which usually waits on the "
                                "returns window; pending is not paid.",
                            ),
                        },
                        {
                            "text": (
                                "完全没出现就提交 Missing Cash Back Claim：条款给的窗口是下单后 100 天内，"
                                "附订单号、下单时间、金额与确认邮件截图。",
                                "If nothing appears, file a Missing Cash Back Claim within the 100 days the terms "
                                "allow, with the order number, time, amount and a screenshot of the confirmation.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("退款、换套餐、乱用码都会被拒", "Refunds and stray coupons void it"),
                    "text": (
                        "退款、改套餐或用了未经 TopCashback 展示的优惠码，返现会被拒。参考文章的评论区里就有"
                        "人反馈下单后被退款。",
                        "Refunded orders, plan changes and orders using a coupon TopCashback doesn't list get "
                        "rejected — readers of the original write-up reported refunds after ordering.",
                    ),
                },
            ],
        },
        {
            "key": "rules",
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
                                "One transaction per member。参与过同一活动早期场次的账号不一定还有资格，"
                                "平台没写明会不会追溯旧单；没参与过的账号最稳。",
                                "One transaction per member. Accounts that joined an earlier round may not "
                                "qualify again, and the page doesn't say whether old orders count; an account "
                                "that never took part is the safe case.",
                            ),
                        },
                        {
                            "b": ("只认线上首单：", "Online first purchase only: "),
                            "text": (
                                "Online Purchase – First Purchase Only。门店、电话下单、非首单都不算。",
                                "Online Purchase – First Purchase Only: in-store, phone orders and repeat "
                                "purchases don't count.",
                            ),
                        },
                        {
                            "b": ("返现不超过订单金额：", "Cashback is capped at the order: "),
                            "text": (
                                "条款原文是 cash back cannot exceed the total purchase amount，所以最多也就"
                                "抵掉这一单。",
                                "The wording is that cash back cannot exceed the total purchase amount, so the "
                                "payout can't be worth more than this one order.",
                            ),
                        },
                        {
                            "b": ("订单与优惠码限制：", "Order and coupon limits: "),
                            "text": (
                                "$0 订单不给返现；只能用 TopCashback 页面上展示的优惠码；返现按商品价格算，"
                                "不含税费与运费。",
                                "A $0 order earns nothing, only coupons shown on the TopCashback page are "
                                "allowed, and cashback covers the item price without tax or shipping.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "next",
            "short": ("接着看", "Next"),
            "h2": ("接着看：英区那条返现线", "Next: the UK cashback route"),
            "lead": (
                "同一套玩法在英区还有一单，链接与账号都不通用。",
                "The same play exists in the UK, with its own links and accounts.",
            ),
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
                        {
                            "kind": "cat",
                            "slug": "bank",
                            "kicker": ("专题", "Category"),
                            "title": ("海外银行、返利与跨境汇款", "Banking, cashback and transfers"),
                            "desc": (
                                "返现平台、U 卡与汇款邀请奖励都在这一页。",
                                "Cashback sites, virtual cards and transfer invites in one place.",
                            ),
                        },
                        {
                            "kind": "cat",
                            "slug": "esim",
                            "kicker": ("专题", "Category"),
                            "title": ("免费 eSIM 与首单折扣", "Free eSIM data and first-order discounts"),
                            "desc": (
                                "想把这张卡换成零成本方案，先看这里。",
                                "If you'd rather pay nothing, start here.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "caveats": {
        "key": "checks",
        "short": ("提醒", "Notes"),
        "h2": ("四条提醒", "Four things to know"),
        "items": [
            {
                "icon": "warn",
                "t": ("时效性很强", "Time-sensitive by nature"),
                "b": (
                    "返现比例、套餐价与促销位都会变：2026-10 的 $32.32 到本页核对时已显示 $32，活动也可能"
                    "直接下架。本站随巡检更新，但动手前请以官方页面实时显示为准。",
                    "Rates, plan prices and promo slots move: $32.32 in October 2026 was showing as $32 when "
                    "we checked, and a campaign can disappear. We refresh this page as we check, but go by the "
                    "live pages before acting.",
                ),
            },
            {
                "icon": "info",
                "t": ("返现不保证到账", "Cashback isn't guaranteed"),
                "b": (
                    "追踪失败、商家拒付、订单退款都可能发生。把返现当成「可能到手的额外收益」，别为它透支"
                    "预算。",
                    "Tracking can fail, the merchant can decline, an order can be refunded. Treat cashback as a "
                    "possible bonus, not a reason to stretch a budget.",
                ),
            },
            {
                "icon": "info",
                "t": ("这是美区的一单", "It's a US order"),
                "b": (
                    "TopCashback 美区账号 + Lyca 美区站点，注册与结算按页面要求填美国地址与支付方式；"
                    "英区账号不适用这个金额。",
                    "A TopCashback US account on Lyca's US site, with the US address and payment the pages "
                    "ask for. A UK account doesn't get this amount.",
                ),
            },
            {
                "icon": "info",
                "t": ("号码不用会失效", "An idle number expires"),
                "b": (
                    "Lyca 的套餐条款写明 SIM 与号码连续 60 天不用就过期。把它当长期保号卡之前，先算清续费"
                    "成本，或者看站内的保号方案。",
                    "Lyca's terms say the SIM and number expire after 60 days of non-use. Before treating it "
                    "as a long-term number, work out the renewal cost.",
                ),
            },
        ],
    },
    "cta": {
        "main": ("看 eSIM 专题全部在效优惠", "All live eSIM deals"),
        "home": ("回首页", "Home"),
    },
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
    "published": "2026-11-28",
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
        "英区 TopCashback 上 Lebara 5GB 套餐 £1.48/月：走 Uswitch Mobile 返 £12、Confused.com 返 £14，"
        "两单各付 £1.48，合计返 £26。这一页把「关拦截开无痕 → 两个渠道各下一单 → 选 iPhone Air 拿 eSIM → "
        "国内模拟英国激活（WiFi Calling、5588、APN uk.lebara.mobi）→ MyLebara 关自动续费 → 追踪与 100 天"
        "申诉」整条链路写清，并列出 18 个月一笔、只认新客、新人 £10 只能 BACS 提现这些坑。",
        "Lebara's £1.48 5GB plan earns £12 via Uswitch and £14 via Confused.com on TopCashback UK: two "
        "orders, the eSIM, activation steps and stopping renewal.",
    ),
    "kicker": ("TopCashback 实操 · 英区", "TOPCASHBACK HOW-TO · UK"),
    "crumb": ("英区 TopCashback × Lebara 返现", "TopCashback UK × Lebara"),
    "lead": (
        "英区这单的性价比更高：Lebara 的 5GB 套餐优惠价 £1.48/月，TopCashback 上 Uswitch Mobile 与 "
        "Confused.com 两个比价渠道各给一笔 SIM 返现，两家返现加起来 £26，成本只有两份 £1.48。真正难的不是"
        "下单，是别掉追踪、把 eSIM 激活、再把自动续费关掉——这一页按顺序写这四件事。",
        "The UK version pays better: Lebara's 5GB plan runs at £1.48 a month on promo, and TopCashback's two "
        "comparison routes pay £12 from Uswitch Mobile and £14 from Confused.com. £26 back for two £1.48 "
        "orders. The hard parts aren't ordering — they're keeping the tracking, activating the eSIM and "
        "stopping the renewal, in that order.",
    ),
    "read_note": (
        "金额取自 TopCashback 英区两个商家页与 Uswitch 的 Lebara 报价；eSIM 激活与 APN 是参考文章与公开实测"
        "的写法，Lebara 官方口径仍要求在英国境内激活。",
        "Amounts come from the two TopCashback UK merchant pages and the Uswitch Lebara listing; the "
        "activation steps and APN follow the original write-up and public tests, while Lebara's official "
        "line still asks for activation inside the UK.",
    ),
    "meta_note": (
        "官方页面口径 · TopCashback 英区与 Uswitch 均已核对",
        "Official page wording · TopCashback UK and Uswitch both checked",
    ),
    "jump_aria": ("本页目录", "On this page"),
    "about": ("Lebara UK 返现", "Lebara UK cashback"),
    "card": {
        "icon": "esim",
        "kicker": ("英区返现攻略", "UK CASHBACK GUIDE"),
        "title": ("Lebara £1.48：两单拿回 £26", "Lebara at £1.48: £26 back on two orders"),
        "desc": ("Uswitch 与 Confused.com 各一单，附激活与关续费 →", "One order on each route, plus activation and renewal →"),
    },
    "sections": [
        {
            "key": "answer",
            "short": ("先说结论", "Answer"),
            "h2": ("先说结论：花 £2.96，返 £26", "The short answer: spend £2.96, get £26 back"),
            "lead": (
                "两单独立、两家渠道各认一笔，这就是所谓「双车」。",
                "Two separate orders, one per route — the double run.",
            ),
            "blocks": [
                {
                    "t": "answer",
                    "rows": [
                        {
                            "k": ("两单各付多少", "What each order costs"),
                            "v": (
                                "£1.48 是 Lebara 5GB 套餐的优惠月价：Uswitch 现在标「前 4 个月 £1.48，之后 "
                                "£4.95」（早前是前 3 个月，随活动变）。两单各付 £1.48，共 £2.96。",
                                "£1.48 is the promo monthly price of Lebara's 5GB plan: Uswitch currently shows "
                                "the first four months at £1.48 and £4.95 after that (three months in earlier "
                                "rounds). Two orders come to £2.96.",
                            ),
                        },
                        {
                            "k": ("能返多少", "What comes back"),
                            "v": (
                                "Uswitch Mobile 的 SIM Only 返 £12，Confused.com Sim Only 返 £14。8 月那篇写的 "
                                "£12.6 与 £17 已经下调；两笔独立，合计 £26。",
                                "Uswitch Mobile pays £12 for a SIM-only purchase and Confused.com Sim Only £14. "
                                "The August figures of £12.60 and £17 have come down; together they make £26.",
                            ),
                        },
                        {
                            "k": ("新人奖励", "New-member bonus"),
                            "v": (
                                "走邀请链接注册、账上攒到 £10 返现后通常另有一笔新人奖励（口径常见 £10），"
                                "但它一般只能 BACS 提到英国银行账户，没有英国卡就提不出来。",
                                "Joining through an invite link and reaching £10 of tracked cashback usually "
                                "brings a bonus (commonly £10), but it typically pays by BACS to a UK bank "
                                "account, so it's unreachable without one.",
                            ),
                        },
                        {
                            "k": ("净收益", "Net result"),
                            "v": (
                                "约 £23（£26 − £2.96）；新人奖励能提现的话上限约 £33。前提是两单都追踪成功、"
                                "被商家确认。",
                                "About £23 (£26 minus £2.96), up to roughly £33 if the bonus can be withdrawn, "
                                "provided both orders track and are approved.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("返现已经下调过一轮", "The rates have already been cut once"),
                    "text": (
                        "8 月那篇参考文写的是 £12.6 与 £17，现在两家显示 £12 与 £14；Lebara 的 £1.48 也"
                        "从前 3 个月改成前 4 个月。下单前先看两个商家页与 Uswitch 上的实时数字，别按旧文"
                        "算账。",
                        "The August write-up recorded £12.60 and £17; the two routes now show £12 and £14, and "
                        "Lebara's £1.48 window has moved from three months to four. Read the live figures on "
                        "both merchant pages and the Uswitch listing before you budget from an old article.",
                    ),
                },
            ],
        },
        {
            "key": "prep",
            "short": ("关拦截", "Stay tracked"),
            "h2": ("第一步：关拦截、开无痕、注册英区", "Step one: block nothing, browse clean, join the UK site"),
            "lead": (
                "英区这单最怕「掉追踪」：单下了，返现没记上。",
                "The UK run fails when the tracking drops: the order goes through and the cashback doesn't.",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "TopCashback 靠 Cookie 与跳转记住「这笔单是我带来的」。广告拦截插件、Brave 的 "
                        "Shields、以及一部分隐私扩展会把这段链路掐断，之后再申诉很麻烦。所以先做一个干净"
                        "环境：关掉所有拦截插件，或者开一个没装插件的无痕窗口，全程别中途换窗口。",
                        "TopCashback records that an order came from it through cookies and redirects. Ad "
                        "blockers, Brave Shields and some privacy extensions break that chain, and claims "
                        "afterwards are painful. Start clean: switch every blocker off, or open an incognito "
                        "window with none installed, and stay in it.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "关掉广告拦截与防跟踪扩展，或直接开无痕；别用装了拦截插件的浏览器。",
                                "Turn off ad and tracking blockers, or go incognito; don't use a browser with "
                                "blockers installed.",
                            ),
                        },
                        {
                            "text": (
                                "用邀请链接注册英区账号（邮箱、密码、验证邮箱），登录后确认账号里能看到 "
                                "Earnings 页。",
                                "Register the UK account through an invite link, confirm the email, then check "
                                "the Earnings page is there.",
                            ),
                        },
                        {
                            "text": (
                                "分别搜 Uswitch Mobile 与 Confused.com Sim Only，确认两个商家页都还挂着 SIM "
                                "返现。",
                                "Search Uswitch Mobile and Confused.com Sim Only and confirm both merchant "
                                "pages still offer SIM cashback.",
                            ),
                        },
                    ],
                },
                {
                    "t": "sponsor",
                    "label": ("通过邀请链接注册 TopCashback 英区", "Sign up at TopCashback UK with the invite link"),
                    "href": "https://www.topcashback.co.uk/ref/aisuvx",
                    "note": (
                        "邀请链接：通过它注册，邀请人可能获得一笔奖励；你拿到的返现金额与下单价格不变。",
                        "Referral link: the inviter may earn a reward when you join through it; your cashback "
                        "and the price you pay are unchanged.",
                    ),
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("两单要两个邮箱", "Two orders, two emails"),
                    "text": (
                        "Lebara 用邮箱识别账户，同一个邮箱下第二单会被当成老客户，拿不到新客价也拿不到返现。"
                        "第二单换一个没用过的邮箱（Gmail 加号别名通常也算同一个邮箱，别用）。",
                        "Lebara identifies accounts by email, so a second order on the same address counts as "
                        "an existing customer and loses both the price and the cashback. Use a fresh address "
                        "for the second order — plus-aliases often count as the same mailbox, so avoid them.",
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
                    "text": (
                        "先做 Uswitch 这单：从 TCB 商家页点 Get Cashback 跳过去，选 SIM Only deals，把 Lebara "
                        "5GB、£1.48/月 那一档找出来。",
                        "Start with Uswitch: press Get Cashback on the TopCashback merchant page, choose SIM Only "
                        "deals and find Lebara's 5GB plan at £1.48 a month.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "TCB 搜 Uswitch Mobile，进商家页点 Get Cashback（SIM Only Purchase £12）。",
                                "Search Uswitch Mobile on TopCashback and press Get Cashback for the £12 SIM-only "
                                "offer.",
                            ),
                        },
                        {
                            "text": (
                                "选 Compare SIM only deals，找到 Lebara Mobile 的 5GB、£1.48/月 档。",
                                "Choose Compare SIM only deals and find Lebara Mobile's 5GB plan at £1.48 a "
                                "month.",
                            ),
                        },
                        {
                            "text": (
                                "点 Buy now → Continue 跳到 Lebara 购买页；填写与付款见下一节。",
                                "Press Buy now then Continue to reach Lebara's checkout; the form and payment "
                                "are in the next section.",
                            ),
                        },
                    ],
                },
                {
                    "t": "p",
                    "text": (
                        "再做 Confused.com 这单：同样从 TCB 商家页跳转，换一个邮箱，流程一模一样。",
                        "Then the Confused.com order: the same redirect from TopCashback, a different email, "
                        "identical flow.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "TCB 搜 Confused.com，进 Sim Only 商家页点 Get Cashback（£14）。",
                                "Search Confused.com on TopCashback and press Get Cashback for £14 on the Sim "
                                "Only page.",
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
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("同一渠道 18 个月只算一笔", "One per route in 18 months"),
                    "text": (
                        "两个商家页都写着：同一会员账户 18 个月内只算一笔。所以「两车」必须走两个不同渠道；"
                        "在同一渠道重复下第二单不会再有返现。",
                        "Both merchant pages say one transaction per member account in 18 months. That's why the "
                        "double run needs two different routes; a second order on the same route pays nothing.",
                    ),
                },
            ],
        },
        {
            "key": "esim",
            "short": ("拿 eSIM", "Get the eSIM"),
            "h2": ("第三步：选 iPhone Air 拿 eSIM", "Step three: pick the iPhone Air option for an eSIM"),
            "lead": (
                "Lebara 的 eSIM 现在只给「用 iPhone Air / iPhone Duo 入网的新客」开，所以这一步要选 Yes。",
                "Lebara currently issues eSIMs only to new customers joining with an iPhone Air or iPhone "
                "Duo, so answer yes here.",
            ),
            "blocks": [
                {
                    "t": "p",
                    "text": (
                        "进 Lebara 购买页后会问到：Are you purchasing this Plan for iPhone Air?（iPhone Air 只"
                        "支持 eSIM）。选 Yes，走的就是 eSIM，二维码发到邮箱，不用等实体卡邮寄。",
                        "Lebara's checkout asks whether the plan is for an iPhone Air, a phone that only takes "
                        "eSIM. Answer yes and the QR code arrives by email instead of a plastic SIM in the post.",
                    ),
                },
                {
                    "t": "steps",
                    "items": [
                        {
                            "text": (
                                "填邮箱（收验证码与二维码用）、名、姓、密码。",
                                "Enter the email for the code and QR code, then first name, last name and a "
                                "password.",
                            ),
                        },
                        {
                            "text": (
                                "地址填一个真实存在的英国邮编（比价站会用它核对覆盖），门牌号写到能过校验即可。",
                                "Use a real UK postcode — the comparison site checks coverage with it — and any "
                                "house number that passes the form.",
                            ),
                        },
                        {
                            "text": (
                                "付款：英区 PayPal 或银行卡（AMEX / Mastercard / Visa）付 £1.48，成功后等邮件"
                                "里的 eSIM 二维码。",
                                "Pay £1.48 by UK PayPal or card (Amex, Mastercard, Visa) and wait for the eSIM QR "
                                "code by email.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("官方写的是「在英国激活」", "Officially: activate in the UK"),
                    "text": (
                        "Lebara 官方口径是新 eSIM 要在英国境内激活。有人在境内直接扫码也成功了（2026-11 的"
                        "公开实测），但这属于灰区：失败就走退款，或者找在英国的人帮忙激活。别把重要号码押在"
                        "这张卡上。",
                        "Lebara's official line is that a new eSIM has to be activated in the UK. Some users "
                        "report activating from abroad (a public test in November 2026), but that's a grey "
                        "area: if it fails, refund it or have someone in the UK activate it. Don't put an "
                        "important number on this line.",
                    ),
                },
            ],
        },
        {
            "key": "activate",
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
                                "Add the eSIM from the QR code, then switch on airplane mode and turn location "
                                "off.",
                            ),
                        },
                        {
                            "text": (
                                "连一个英国原生 IP 的 WiFi（英国家宽或英国手机热点都行，别用机房节点）。",
                                "Connect to Wi-Fi with a UK IP — a UK home line or a UK phone hotspot; avoid "
                                "datacentre VPN nodes.",
                            ),
                        },
                        {
                            "text": (
                                "在系统设置里给这张卡打开 WiFi Calling，等状态栏出现 WiFi Call 或 Lebara WiFi "
                                "Call。",
                                "Turn on Wi-Fi Calling for that line in system settings and wait for WiFi Call "
                                "or Lebara WiFi Call in the status bar.",
                            ),
                        },
                        {
                            "text": (
                                "拨 5588，听到语音提示后挂断，初始化就完成了。",
                                "Dial 5588, listen for the recorded message and hang up; that completes "
                                "initialisation.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "info",
                    "title": ("漫游没数据就手填 APN", "No data while roaming? Set the APN"),
                    "text": (
                        "在 APN 里手动加一条：名称 uk.lebara.mobi、用户名 wap、密码 wap。填完重启一次，"
                        "数据与短信验证码都靠它。",
                        "Add an APN by hand: name uk.lebara.mobi, username wap, password wap. Restart once "
                        "afterwards; data and verification texts depend on it.",
                    ),
                },
            ],
        },
        {
            "key": "renew",
            "short": ("关续费", "Stop renewal"),
            "h2": ("第五步：进 MyLebara 关掉自动续费", "Step five: stop auto-renewal in MyLebara"),
            "lead": (
                "£1.48 只在前几个月，之后是 £4.95，不用就一直扣。",
                "£1.48 lasts a few months, then £4.95 keeps charging until you stop it.",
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
                                "When it asks whether you're about to cancel the plan, choose Cancel Plan and "
                                "keep a screenshot.",
                            ),
                        },
                    ],
                },
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("关续费不影响返现", "Stopping renewal doesn't touch cashback"),
                    "text": (
                        "返现看的是「这一单成没成」，和套餐续不续费无关。只想要返现与一张能收码的卡，"
                        "买完就关。",
                        "Cashback looks at whether this order went through, not at whether the plan renews. If "
                        "you only want the cashback and a line that receives texts, switch it off straight "
                        "away.",
                    ),
                },
            ],
        },
        {
            "key": "track",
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
                                "下单后回 TCB 的 Earnings 看是否 tracked：两单应各出现一条（Uswitch £12、"
                                "Confused £14）。",
                                "Back on TopCashback's Earnings page, check both orders tracked — £12 from "
                                "Uswitch and £14 from Confused.",
                            ),
                        },
                        {
                            "text": (
                                "状态会停在 pending：条款写明要过 90 天验证期才推进，商家确认后才 payable。",
                                "They stay at pending: the terms give a 90-day validation period before the "
                                "merchant confirms and the cashback becomes payable.",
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
                {
                    "t": "tip",
                    "icon": "warn",
                    "title": ("新人 £10 提不出来也算 0", "A £10 bonus you can't withdraw is £0"),
                    "text": (
                        "新人奖励要账上攒到 £10 返现才发放，且只能 BACS 到英国银行账户；没有英国卡就等不到"
                        "这笔钱，算收益时按 0 计。",
                        "The new-member bonus only lands once £10 of cashback is tracked, and it pays by BACS "
                        "to a UK bank account. Without one, count it as zero.",
                    ),
                },
            ],
        },
        {
            "key": "rules",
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
                                "两个渠道都排除「已经是该运营商客户」的订单；手里已有 Lebara 号码的，"
                                "这一单不算。",
                                "Both routes exclude anyone already with the carrier, so an existing Lebara "
                                "number doesn't qualify.",
                            ),
                        },
                        {
                            "b": ("18 个月一笔：", "One per 18 months: "),
                            "text": (
                                "同一会员账户、同一渠道 18 个月内只算一笔，重复下单没有第二笔返现。",
                                "One transaction per member account on each route every 18 months; a repeat "
                                "order earns nothing.",
                            ),
                        },
                        {
                            "b": ("只认线上：", "Online only: "),
                            "text": (
                                "电话下单、线下门店与套餐升级都不算，必须是点过返现链接后在线完成的单。",
                                "Phone orders, shops and plan upgrades don't count; the order has to be completed "
                                "online after clicking through the cashback link.",
                            ),
                        },
                        {
                            "b": ("返现按商品价算：", "Cashback covers the item price: "),
                            "text": (
                                "不含增值税、运费与其他费用；用了未经 TCB 展示的优惠码可能整单作废。",
                                "Not VAT, delivery or other fees, and a coupon TopCashback doesn't list can void "
                                "the order.",
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "key": "next",
            "short": ("接着看", "Next"),
            "h2": ("接着看：美区那条线与长期保号", "Next: the US route and keeping the number"),
            "lead": (
                "这一单的卡只适合收码与短期流量；要长期保号看第三个入口。",
                "This line suits verification texts and short-term data; the third card covers keeping a "
                "number long-term.",
            ),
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
                        {
                            "kind": "cat",
                            "slug": "bank",
                            "kicker": ("专题", "Category"),
                            "title": ("海外银行、返利与跨境汇款", "Banking, cashback and transfers"),
                            "desc": (
                                "返现平台、U 卡与汇款邀请奖励都在这一页。",
                                "Cashback sites, virtual cards and transfer invites in one place.",
                            ),
                        },
                    ],
                },
            ],
        },
    ],
    "caveats": {
        "key": "checks",
        "short": ("提醒", "Notes"),
        "h2": ("四条提醒", "Four things to know"),
        "items": [
            {
                "icon": "warn",
                "t": ("金额已经变过一轮", "The numbers have already moved"),
                "b": (
                    "8 月是 £12.6 与 £17，现在 £12 与 £14；Lebara 的 £1.48 从 3 个月改到 4 个月。返现与"
                    "套餐价随时再动，动手前以官方页面为准。",
                    "August had £12.60 and £17; now it's £12 and £14, and Lebara's £1.48 window moved from "
                    "three months to four. Both can move again — go by the live pages.",
                ),
            },
            {
                "icon": "info",
                "t": ("返现要等 90 天验证", "Cashback waits out a 90-day check"),
                "b": (
                    "两家渠道的条款都写明 90 天验证期。pending 只是记上了，商家确认后才 payable；被拒也"
                    "有可能，尤其是同一运营商已有账户的单。",
                    "Both routes state a 90-day validation period. Pending only means it was recorded; the "
                    "merchant confirms before it's payable, and rejections happen, especially where the carrier "
                    "already has an account.",
                ),
            },
            {
                "icon": "info",
                "t": ("两个邮箱、两笔独立单", "Two emails, two separate orders"),
                "b": (
                    "两单共用邮箱会被当成同一个客户，新客价与返现一起丢；两单也分别追踪，一单失败不影响"
                    "另一单。",
                    "Sharing an email makes the second order look like an existing customer, losing both the "
                    "price and the cashback; each order tracks on its own, so one failure doesn't sink the "
                    "other.",
                ),
            },
            {
                "icon": "info",
                "t": ("激活是灰区，别押重要号码", "Activation is a grey area"),
                "b": (
                    "Lebara 官方要求英国境内激活，境内实测有人成功、也有人卡住；失败就申请退款或找人代激活。"
                    "把这张卡当收码备用号，别当主号。",
                    "Lebara officially wants activation in the UK; some tests from abroad work and some stall. "
                    "If it stalls, refund it or have someone activate it, and keep the line for verification "
                    "texts rather than as a main number.",
                ),
            },
        ],
    },
    "cta": {
        "main": ("看 eSIM 专题全部在效优惠", "All live eSIM deals"),
        "deal": ("Lebara 保号详情", "Lebara number-keeping details"),
        "home": ("回首页", "Home"),
    },
}

# ---------------------------------------------------------------- 合规页面（AdSense）
# /about/ /privacy/ /disclosure/ 各一中一英，纯静态生成：面包屑、canonical、hreflang、
# 一段 WebPage + BreadcrumbList 结构化数据。页脚只放一行「关于 · 隐私 · 披露」文字链接，
# 不往页脚里塞免责长句（Jun 的要求：页脚保持紧凑、不撑高）。
# 文案里的事实（纯静态无后端、无自有推广链接、投稿字段）跟实现一致，改实现时同步改这里。
LEGAL_UPDATED = "2026-12-03"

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
            "desc": (
                "羊毛情报局是纯静态站点，没有账号也没有后端数据库。本页完整说明本站当前使用的 Cookie 与本地存储、"
                "Google Analytics 4 统计、EU/EEA/UK GDPR 与加州 CCPA/CPRA 赋予你的权利、同意管理与随时撤回的方式，"
                "以及如何联系我们。"
            ),
            "h1": "隐私政策",
            "lead": "本页是纯静态站点：没有账号、没有后端存储；统计只用 Google Analytics 4，且在你允许之前不会加载。",
            "sections": [
                ("本站不收集登录信息", [
                    "羊毛情报局是纯静态站点：没有账号、没有登录，也没有后端数据库。所有页面在发布前就构建成 HTML，"
                    "浏览本站不需要注册，也不需要提交任何个人信息。",
                ]),
                ("当前实际使用的存储", [
                    "截至本页标注的更新日期，本站的第三方脚本只有 Google Analytics 4 一项，没有广告或其他追踪脚本；"
                    "它按下面「统计：Google Analytics 4」一节的规则加载，并在你允许统计时写入 _ga 与 _ga_6VNXQT4Z4Y 两份 Cookie。",
                    "浏览器里还会用到两处本地存储，都属于必要项：一是标签页级别的 sessionStorage（键名 ydj_last_sent），"
                    "只记录投稿按钮 5 秒防重复的发送时间，关闭标签页即清除；二是本站域名下的 localStorage"
                    "（键名 dh_consent_v1），只在你调整页脚「Cookie 设置」时写入，内容是必要项、统计与广告两个开关"
                    "的状态和同意时间。",
                    "这两处本地存储只存在于你的浏览器里，不会上传到本站（本站没有可以接收它们的服务器）。"
                    "清除浏览器数据即可一并删除。",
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
                    "_ga Cookie，下次刷新页面也不再加载。",
                    "用浏览器隐私模式或禁用本地存储时，本站照常可以阅读，只是同意选择不会跨页面保存（这类环境里"
                    "默认只加载必要项，不加载统计）。",
                ]),
                ("以后可能的广告", [
                    "目前站内没有任何广告脚本。如果以后投放 Google AdSense，它只会在你同意「广告」后加载，"
                    "Google 及其合作伙伴可能通过 Cookie 或类似技术，根据你此前对本站或其他网站的访问投放广告，"
                    "并收集页面、来源、设备类型与大致地区这类匿名数据。",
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
                    "本站不出售个人信息，也不为跨情境行为广告而共享（share）个人信息；过去 12 个月没有出售或共享，"
                    "也没有此类计划。本站不建立用户账号，不收集加州法律定义的敏感个人信息，也不掌握客户名单或支付信息。",
                    "加州居民有权：知情（我们收集的信息类别、来源与用途）、要求删除、要求更正、选择退出出售或共享、"
                    "限制敏感个人信息的使用，以及不因行使这些权利而受到歧视。由于本站不出售也不共享个人信息，"
                    "无需另行提供「Do Not Sell or Share My Personal Information」入口；如你仍希望提出请求，直接写信即可。",
                    "提出请求请写信到 vvotzs@gmail.com，标题写「CCPA request」，说明你想要知情、删除还是更正；"
                    "我们会在 45 天内答复，必要时再延长 45 天并说明原因。你也可以委托授权代理人提出请求，需要提供"
                    "书面授权。本站不面向 16 岁以下用户，也不会有意收集儿童的个人信息。",
                ]),
                ("投稿信息", [
                    "通过投稿表单或邮件投稿时，我们只会收到你填写的名称、链接、地区、说明，以及发件邮箱。这些信息"
                    "仅用于核验活动和必要时联系你，不会公开你的邮箱，也不会用于广告画像；投稿记录保留到核验完成并"
                    "归档后 24 个月，你可以随时来信要求提前删除。",
                ]),
                ("托管与跨境传输", [
                    "本站由 GitHub Pages 托管（GitHub, Inc.，美国）。访问时 GitHub 会按自己的日志政策处理 IP 地址、"
                    "请求时间等技术数据，这部分不受本站控制，详见 GitHub 隐私声明（docs.github.com/site-policy）。"
                    "如果这构成向美国传输数据，依据是提供你请求的页面所必需，或你对统计、广告的同意。",
                ]),
                ("外部链接", [
                    "站内链接指向品牌官网或社区原帖，这些网站的隐私做法由它们自己负责，请查看各自的隐私政策。",
                ]),
                ("政策更新", [
                    "本页顶部的日期是最后更新时间。如果以后开启统计或广告、或改变处理方式，我们会先更新本页并调整同意"
                    "设置，重大变更会在页首注明。",
                ]),
                ("联系", [
                    "隐私相关的问题、访问或删除请求，请写信到 vvotzs@gmail.com。",
                ]),
            ],
        },
        "en": {
            "title": "Privacy policy · Deal Hunter",
            "desc": (
                "Deal Hunter is a static site with no accounts. This policy covers cookies and storage, "
                "Google Analytics 4, GDPR and CCPA/CPRA rights, and consent choices."
            ),
            "h1": "Privacy policy",
            "lead": "A static site with no accounts and no server-side storage. Analytics is Google Analytics 4 only, and it follows your consent choice.",
            "sections": [
                ("No sign-in data", [
                    "Deal Hunter is a static site: there are no accounts, no sign-in and no backend database. Every page "
                    "is built as plain HTML before publishing, so reading the site needs no sign-up and no personal details.",
                ]),
                ("What we actually store", [
                    "As of the update date shown on this page, the only third-party script on the site is Google "
                    "Analytics 4: no advertising or other tracking scripts. It loads under the rules in Analytics: "
                    "Google Analytics 4 below, and when analytics is allowed it writes the _ga and _ga_6VNXQT4Z4Y cookies.",
                    "Two local values are used too, both necessary: a tab-level sessionStorage entry (key ydj_last_sent) "
                    "that only records when you last sent a submission, so the button ignores double taps for 5 seconds "
                    "and expires when the tab closes; and a localStorage entry on this site (key dh_consent_v1) written "
                    "only when you change Cookie Settings, holding the necessary flag, your analytics and ads switches, "
                    "and the time you chose.",
                    "Those two local values stay in your browser and are never uploaded here, because there is no server "
                    "to receive them. Clearing your browser data deletes them.",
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
                    "page load.",
                    "With private browsing or storage disabled the site still reads normally; your choice is just not "
                    "kept between pages, and in that case only necessary storage is used and analytics is not loaded.",
                ]),
                ("Ads, if we add them", [
                    "No advertising script runs on the site today. If Google AdSense ads are added later they will load "
                    "only after you allow ads; Google and its partners may then use cookies or similar technologies to "
                    "serve ads based on your earlier visits to this or other websites, and may collect anonymous data "
                    "such as page, referrer, device type and rough region.",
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
                    "We do not sell personal information, and we do not share it for cross-context behavioural "
                    "advertising; we have not done so in the past 12 months and have no plans to. The site has no user "
                    "accounts, collects no sensitive personal information as defined by California law, and holds no "
                    "customer lists or payment details.",
                    "California residents have the right to know (the categories of information collected, their sources "
                    "and purposes), to delete, to correct, to opt out of sale or sharing, to limit the use of sensitive "
                    "personal information, and not to be discriminated against for exercising these rights. Because we "
                    "neither sell nor share personal information, a separate Do Not Sell or Share My Personal "
                    "Information link is not required; you can still send a request by email.",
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
                ]),
                ("Hosting and international transfers", [
                    "The site is hosted on GitHub Pages (GitHub, Inc., United States). GitHub processes technical data "
                    "such as IP address and request time under its own logging policy, which is outside our control; see "
                    "the GitHub Privacy Statement (docs.github.com/site-policy). Where that amounts to a transfer to the "
                    "United States, it rests on providing the pages you requested or on your consent for analytics and "
                    "ads.",
                ]),
                ("External links", [
                    "Links here point to brand sites or community posts. Their privacy practices are their own; please "
                    "read their policies.",
                ]),
                ("Changes to this policy", [
                    "The date at the top of this page is the last update. If analytics or ads are switched on, or our "
                    "processing changes, we will update this page and the consent settings first, and note material "
                    "changes at the top.",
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
                "羊毛情报局的链接与收录规则：主链接指向官方活动页，部分活动或产品链接可能包含推广/返佣链接，"
                "一律标注「推广」并加 rel=sponsored，不增加你的任何费用；未标注的链接没有报酬关系，"
                "所有金额、资格、截止时间与发放条件都以品牌官网条款为准。"
            ),
            "h1": "链接与收录披露",
            "lead": "主链接指向官方活动页；带推广或返佣的链接一律标注「推广」并加 rel=sponsored，不增加你的费用。",
            "sections": [
                ("收录与链接", [
                    "站内条目的主链接是官方活动页。如果活动最早来自社区（论坛、Reddit、X 等），会额外给一个"
                    "「原文链接」指向那条原帖，方便你核对信息出处。",
                ]),
                ("推广与返佣链接", [
                    "部分活动或产品链接可能包含推广或返佣链接（Affiliate / Partner links）。通过这类链接注册、下单"
                    "或充值，品牌方可能向我们支付一笔佣金；这不会增加你的任何费用，也不改变活动本身的价格、额度、"
                    "资格或条款。",
                    "所有推广链接都会在条目里明确标注「推广 / Sponsored」，并带上 rel=\"sponsored noopener\"；"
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
                    "Every affiliate link is labelled Sponsored in the entry and marked rel=\"sponsored noopener\". "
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
