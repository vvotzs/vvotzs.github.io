# AGENTS.md — BrickSub（纯英文指南站）

本仓库是 <https://bricksub.com> 的全部源码：**纯英文技术/工具/账号类指南站**，
Hugo + [PaperMod](https://github.com/adityatelange/hugo-PaperMod) 构建，GitHub Actions 发布到 GitHub Pages。
没有条目库、没有中文站、没有 `/en/` 前缀——2026-12-16 从原来的 Python 静态生成（`scripts/build_site.py`）整体迁过来。

## 目录

```
hugo.toml                    站点配置（PaperMod 参数、菜单、分页、taxonomies）
content/_index.md            首页（PaperMod homeInfo + 指南列表）
content/guides/<slug>.md     指南正文（Hugo 页面，网址 /guides/<slug>/）
content/guides/_index.md     /guides/ 列表页（noindex，首页已列全）
content/about.md             /about/   （AdSense 合规页）
content/privacy.md           /privacy/
content/disclosure.md        /disclosure/
content/search.md            /search/  （PaperMod 内置搜索，索引是 /index.json）
content/archives.md          /archives/
layouts/                     覆盖主题的模板：baseof / single / extend_head / extend_footer / 引用块钩子
layouts/_default/_markup/render-blockquote.html   提示框与客服对话（> [!NOTE] / [!WARNING] / [!CHAT]）
layouts/shortcodes/tool-esim-qr.html              eSIM QR 工具（正文里写 {{< tool-esim-qr >}}）
assets/css/extended/         PaperMod 的扩展样式（品牌变量 / 广告格 / 指南组件）
assets/ads/                  **广告片段（从 scripts/build_site.py 原样抽出，别手改）**
assets/tool/esim-qr.html     QR 工具本体 markup
static/                      原样发布的文件：ads.txt、robots.txt、CNAME、验证文件、assets/css|js|img、插图
themes/PaperMod/             主题（v8.0，vendor 进仓库；下面「主题改动」列了唯一的三处补丁）
scripts/papermod_migrate.py  旧内容 → Hugo 页的迁移脚本（读 origin/main 原文，可重复跑）
scripts/papermod_ads.py      从 build_site.py 抽出 AdSense 片段 → assets/ads/
scripts/build_site.py 等     旧 Python 管线：**保留但不再运行**（md_deals / maintain_deals / plan_round /
                             dedup_audit / esim_fetch / esim_pages 同理），只作历史参考
.github/workflows/hugo.yml   构建 + 发布（main 推送即上线）
.github/workflows/daily-rebuild.yml  已停用（触发器注释、job 上 if: false），保留备查
```

## 构建与发布

```bash
hugo --minify                 # 本地构建到 public/（Hugo extended ≥ 0.146；CI 用 0.172.3）
hugo server                   # 本地预览
python3 scripts/papermod_ads.py --check   # 校验 assets/ads/*.html 与 build_site.py 是否一致（CI 也跑）
```

- 推 `main` → `.github/workflows/hugo.yml` → `hugo --minify` → 发布 `public/`。
  仓库 Settings → Pages 的 Source 必须是 **GitHub Actions**（不是 Deploy from a branch）。
- `public/` 是产物，不进仓库（见 `.gitignore`）。
- 手机发文：`content/guides/<slug>.md` 直接在 GitHub 网页/客户端改（Pages CMS 的 `.pages.yml`
  2026-12-16 已删，后台表单不再维护；要恢复手机表单得按新 front matter 重写一份）。

## 广告代码：一个字都不许改

站长原话「广告代码千万不能动」。AdSense 的 `<head>` 片段（`ca-pub-6092071115962598`、Consent Mode v2 地区默认值、
`?noga=1` 调试开关、`adsbygoogle.js` loader、防广告屏蔽 `fundingchoicesmessages`、Cloudflare beacon、CSP）
与广告格脚本（`4414926028` / `window.__dhGa` 的 injectAd 逻辑）**不是手写在 Hugo 里的**：

1. 唯一事实源仍是 `scripts/build_site.py` 里的 `adsense_head()`、`security_meta()`、`ga_unit()`、`_GA_PUSH_JS`。
2. `python3 scripts/papermod_ads.py` 用 ast 把那几个定义原样取出来执行，写出
   `assets/ads/ads-head.html`（进 `<head>`）与 `assets/ads/ad-slot.html`（一个广告格 + 内联脚本）。
3. Hugo 侧只有 `layouts/partials/extend_head.html` 与 `layouts/partials/ad-slot.html` 两行 `readFile ... | safeHTML`。
4. `scripts/papermod_ads.py --check` 在 CI 里跑：片段与源不一致就构建失败。

要改广告行为，改 `build_site.py` 里那几个函数，再重跑生成脚本；不要动 `assets/ads/*.html`。
GA4（`G-6VNXQT4Z4Y`）由 `static/assets/js/consent.min.js` 按同意状态唯一加载，同样别在页面里另贴 gtag。

## 内容写法（指南）

- 正文是 Markdown。第一段是导语；`##` 大标、`###` 小标；`- **小标签**：说明` 是要点；`1. ` 是步骤。
- 提示框：`> [!NOTE]` 或 `> [!WARNING]`，下一行 `> **小标题**：正文` → 渲染成 `.bs-callout`。
- 客服对话：`> [!CHAT] 标题`，之后每轮一段（空行 `>` 分隔），每轮第一行 `Me:` / `Support:`。
- 图片：单独一行 `![说明](/assets/guides/uploads/x.jpg)`，图上传到 `static/assets/guides/uploads/`。
- eSIM QR 工具：正文里单独一行 `{{< tool-esim-qr >}}`（页面会自动带上工具 CSS/JS）。
- front matter：`title`、`description`、`date`（**必须能解析：`2026-12-16` 或带秒的 `2026-12-16T21:00:00+08:00`**）、
  `lastmod`、`verified`、`category`、`tags`、`answer`（标题下的短答案框）、`read_note`（文末来源说明）、
  `related`（指南 slug 数组）。
- 不要加表格（站长明令：手机不好读）；对比信息写成「条目名 + 小标签」的圆点清单。
- 站内链接写 `/guides/<slug>/`，**不要**写 `/en/...`，也不再有条目页 `/d/...`。

## 红线（沿用站长历次拍板）

- 不删功能、不动别人的东西：URL/slug 发布后不改（`/guides/<slug>/` 一旦上线就固定）。
- 隐私：订单号、姓名、邮箱、手机号不上公网。
- 测试流量不许污染 GA/AdSense：所有自动化访问带 `?noga=1`；给站长的链接**不要**带 `?noga=1`。
- 改模板/样式前先出 diff 送 Hark 审，过了再推；改动面最小。
- 根目录 `googleb403ab28aa8c2b3e.html`（Search Console 验证）、`e4ecde03aa1a475c932d455016e9b95b.txt`（IndexNow key）、
  `ads.txt`、`BingSiteAuth.xml`、`CNAME` 不许删，已在 `static/` 里原样发布。

## 主题改动（PaperMod v8.0，只有这三处）

Hugo 0.146 起模板引擎不再容忍旧写法，vendored 主题补了：

1. `layouts/partials/templates/{opengraph,twitter_cards,schema_json}.html`：
   `partial "partials/templates/_funcs/get-page-images"` → 去掉多余的 `partials/` 前缀。
2. `layouts/partials/templates/{opengraph,twitter_cards}.html`：删掉调用已被移除的 `site.Social` 的分支。

升级主题时把这三处重打一遍，或者换成同时支持新 Hugo 的版本。

## 迁移记录（2026-12-16）

- `scripts/papermod_migrate.py` 从 `origin/main` 的 `content/guides/*.md`（中英双语源）生成 51 篇英文 Hugo 页：
  只留英文 `title_en` / `description_en` / `answer_en` / `read_note_en` 与 `body_en`；
  `/d/` 条目链接改成纯文字（条目页已删）、`/en/guides/` 改成 `/guides/`；
  `tool: game-toc` 的日期树目录去掉（条目页没了，它没有落点）。
- 三篇「条目汇总型」指南不再上线：`bank-bonus-roundup-2026-12`、`ai-startup-credits`、
  `aws-free-tier-extra-100-credits`（站长 2026-12-16 追加删除），其他指南里指向它们的 `related` 也一并清掉。
