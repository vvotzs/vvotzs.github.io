# AGENTS.md — BrickSub（英文游戏攻略站）

本仓库是 <https://bricksub.com> 的全部源码：英文游戏攻略站，覆盖 29 个日历游戏（Ananta / Armatus /
Danganronpa 2x2 / Fate/EXTRA Record / Forza Horizon 6（PS5，无 Steam appid）/ Metroid Ravenous
（Switch 2，无 Steam appid）/ Stranger Than Heaven / TankRat / Titan Quest II / Tropico 7 / Until Dawn 2
（PS5，无 Steam appid）/ Warhammer 40,000: Dark Heresy / Witchbrook / Metro 2039 / Romancing SaGa 3:
Destinies United / Outward 2 / Fleshinsane / Tomb Raider: Legacy of Atlantis / Persona 4 Revival / Fable / Atelier Karia:
The Night Kingdom & the Guide of Memories / State of Decay 3 / Kirby and the World Beyond / Wo Long 2: Wings of
Ember / Gundam Rogue Orbit / Grave Seasons / Road Kings / The Duskbloods（Switch 2，无 Steam appid）/
007 First Light（Switch 2，无 Steam appid）），另有日历外单独覆盖的 Ragnarok Online 3（不计入 29）。Hugo 构建，GitHub Actions 发布到 GitHub Pages。
2026-12-18 从 PaperMod 指南站重构而来，已在 `main` 上线。

## 目录

```
hugo.toml                      站点配置（无 theme；29 个游戏 section + 发售日历 /games/；停用 taxonomies/RSS）
content/games/_index.md        /games/ 发售日历（按周汇总 29 个游戏的发售时间）
content/stranger-than-heaven/  hub (_index.md) + 9 篇（3 篇 Prologue Demo + launch guides）
content/ananta/                hub + 5 篇
content/titan-quest-2/         hub + 7 篇（含 patch-notes、player-count）
content/witchbrook/            hub + 5 篇
content/armatus/               hub + 4 篇
content/tropico-7/             hub + 4 篇
content/danganronpa-2x2/       hub + 3 篇
content/fate-extra-record/     hub + 3 篇
content/warhammer-40000-dark-heresy/  hub + 3 篇
content/tankrat/               hub + 2 篇
content/about.md               /about/  ·  privacy.md /privacy/  ·  contact.md /contact/
data/games.json                29 个游戏的 AppID（主机独占为 null）/ 发售时间 / 价格 / 平台等基础资料
data/players/<slug>.json       每小时 Steam 在线人数快照（steam-players.yml 写入）
data/steam_prices.json         每日 Steam 各区价格快照（steam-prices.yml 写入）
data/steam/<slug>.json         各游戏 Steam 商店元数据
layouts/                       baseof / index(首页卡片) / _default/section(游戏 Hub) / _default/single(攻略与普通页)
layouts/partials/              header / footer / game-card / extend_head / ad-slot / ad-slot-call
layouts/shortcodes/ad.html     正文里的广告格 {{< ad >}}
assets/ads/                    **广告片段（从 scripts/build_site.py 原样抽出，别手改）**
static/assets/css/site.css     全站样式（白底 #fff、#141414 文字、#B91C1C 强调；手机广告位 min-height 288px）
static/assets/js/countdown.js  倒计时（读 data-release-utc）
static/                        ads.txt、robots.txt、CNAME、验证文件、consent.min.css/js、图标
old-urls.txt                   重构前线上 + 旧双语站的全部旧 URL（2031 条，供 CF 301）
scripts/                       fetch_steam.py / fetch_steam_prices.py（Steam 数据工作流）；
                               papermod_ads.py --check、release_intel_gate.py --check 是 CI 校验，其余旧脚本保留备查
```

## 构建与发布

```bash
hugo --cleanDestinationDir                  # 本地构建（Hugo 0.172.3 extended；不要用 --minify：会把广告 JS 改写，破坏「一字不改」）
python3 scripts/papermod_ads.py --check     # 校验 assets/ads/* 与 build_site.py 一致（CI 也跑）
python3 scripts/release_intel_gate.py --check  # 保留页 ≥3 条已确认事实（CI 也跑）
```

- 推 `main` → `.github/workflows/hugo.yml` → `hugo --gc --baseURL "https://bricksub.com/"` → 发布 `public/`。
  **CI 已去掉 `--minify`**：Hugo 的压缩器会改写内联广告 JS（变量名/括号），必须在构建产物里逐字保留。
- Steam 数据自动更新：`.github/workflows/steam-players.yml` 每小时 :17 UTC 抓在线人数写入 `data/players/`，
  `.github/workflows/steam-prices.yml` 每天 06:23 UTC 抓价格写入 `data/steam_prices.json`；
  工作流用 `GITHUB_TOKEN` 推送的提交不会触发 `push` 工作流，所以推送成功后各自 `gh workflow run hugo.yml`
  派发一次发布（`workflow_dispatch` 不受该限制），站点自动重建上线。
- `public/` 是产物，不进仓库（见 `.gitignore`）。

## 广告代码：一个字都不许改

站长原话「广告代码千万不能动」。`assets/ads/ads-head.html`、`ad-slot.html`、`ad-slot-call.html`
由 `scripts/papermod_ads.py` 从 `scripts/build_site.py` 原样抽出（`--check` 在 CI 跑）。
Hugo 侧只有 `layouts/partials/extend_head.html` 与 `ad-slot*.html` 的 `readFile ... | safeHTML`，
不要手改 `assets/ads/*.html`。GA4（`G-6VNXQT4Z4Y`）由 `static/assets/js/consent.min.js` 按同意状态加载。
页脚保留 `[data-consent-open]` 的 Cookie settings 按钮与 `<html data-consent-required="1">`。
广告行为要改：改 `scripts/build_site.py` 再跑 `python3 scripts/papermod_ads.py`。

生产域名闸门（2026-12-20）：只有 `location.hostname` 为 `bricksub.com` / `www.bricksub.com`（不区分大小写）时才加载 AdSense、FundingChoices 并注入广告格；本地预览（`127.0.0.1`、`localhost`、`*.github.io` 等）在 `ads-head.html` 的 `_NOGA_INLINE` 与 `ad-slot.html` 的 `window.__dhGa` 两处都直接走禁广告分支（等价 `?noga=1`），不发广告请求、`.ga-slot` 被摘除。

## 内容写法（游戏攻略）

- 只写官方公布的信息：publisher/developer 新闻页、官方站点、官方商店页（PS Store / Xbox / Steam）。
  未公布项明确写 **Not yet announced**，不猜测；不抄 wiki/攻略站。
- 每篇 front matter：`title`（搜索问句，页面 H1 用）、`seo_title`（HTML `<title>` 用，含 `| BrickSub` 后缀时全串 ≤ 60 字符，超了就不加后缀）、`description`、`date`、`lastmod`、`version`（游戏版本/状态）、
  `weight`、`group`、`related`（同游戏 3 个 slug）、`answer`（Short answer 框）、`sources`（官方 URL 列表）。
- 每篇页面自动带：breadcrumb + Hub 链接、版本/状态胶囊、`Last updated` 日期、Sources、3 篇相关攻略；
  广告格 3 个内容流位（Short answer 下方、正文里的 `{{< ad >}}`、文末）＋桌面右侧粘性侧栏（≥1140px），每页只有一份 `window.__dhGa` 定义（Short answer 下方那格；其余只调 `ad-slot-call.html`）。
- Hub 页顶部主视觉用 Steam header 图 `static/images/games/<slug>-header.webp`（460×215，
  `_index.md` 的 `header_image/header_alt/header_credit` 字段），并作为该游戏 Hub + 全部攻略页的
  `og:image` / `twitter:image`（`summary_large_image`）；非游戏页用 `static/images/og-default.png`。
- 正文无表格（沿用站长旧规；pilot 数据模块的表格除外）；要点用列表；链接写站内根路径 `/<game>/<page>/`。
- 新游戏：新建 `content/<slug>/_index.md`（含 order/release_utc/release_display/status/platforms/publisher/genre）
  → 首页与 Hub 自动出现。

## 红线（沿用站长历次拍板）

- 不删功能、不动别人的东西：已上线 URL 发布后不改；本次重构旧 URL 全部导出在 `old-urls.txt`（CF 301 用）。
- 隐私：订单号、姓名、邮箱、手机号不上公网。
- 测试流量不许污染 GA/AdSense：所有自动化访问带 `?noga=1`；给站长的链接**不要**带 `?noga=1`。
- 根目录 `googleb403ab28aa8c2b3e.html`（Search Console 验证）、`e4ecde03aa1a475c932d455016e9b95b.txt`（IndexNow key）、
  `ads.txt`、`BingSiteAuth.xml`、`CNAME` 不许删，已在 `static/` 里原样发布。
- 发布前先给预览截图（手机 390 + 桌面 1440）。
