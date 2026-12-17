"""构建后自检：页数、语言、广告代码、死链、sitemap、旧地址跳转、UI 用词。任何一条不过 exit 1。

2026-12-16 站长「guide 改 articles」：文章从 /guides/<slug>/ 搬到 /articles/<slug>/，
旧地址（/guides/<slug>/ 与 /en/guides/<slug>/）靠每篇 front matter 的 aliases 跳转；
本站自己的 UI 里不再出现 Guides（顶栏改 Articles、面包屑 Home » Articles、相关块 Related articles）。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
CJK = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]")

fail: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(("PASS  " if ok else "FAIL  ") + name + (f"  {detail}" if detail else ""))
    if not ok:
        fail.append(name)


def _is_article_page(p: Path) -> bool:
    """public/articles/<slug>/index.html 里既有真文章页，也有 alias 跳转页（meta refresh），后者不算"""
    return "http-equiv=refresh" not in p.read_text(encoding="utf-8", errors="ignore")


articles = sorted(p.parent.name for p in (PUB / "articles").glob("*/index.html") if _is_article_page(p))
src_articles = sorted(p.stem for p in (ROOT / "content" / "articles").glob("*.md") if p.stem != "_index")
check("文章页数 = 源文件数", len(articles) == len(src_articles), f"{len(articles)} 篇 / 源 {len(src_articles)}")

# 分页（2026-12-16 站长拍板每页 15 篇；2026-12-17 首页改 MUO 版式后适配）：
# 首页第 1 页 = 头条 1 + Latest 5 + Spotlight 3 + 信息流 6（全部取 $paginator.Pages，正好 15 篇），
# 第 2 页起 = 每页 15 篇、最后一页放余数；/articles/ 同规则。检查口径不变：每页篇数对、页间零重复、
# 合起来覆盖全部文章、翻页逐页相接（首页第 1 页的「下一页」是 See More 按钮，其余是 Next »）。
# 首页第 1 页下方的分类区块（.mu-cats）与侧栏 Recently Checked 是推荐位，不算分页内容，先切掉再统计。
PAGE_SIZE = 15
expected_pages = (len(articles) + PAGE_SIZE - 1) // PAGE_SIZE
MU_CARD = re.compile(r'<article class="?mu-card mu-(?:cover|list|big|feed)"?>(.*?)</article>', re.S)


def listing_slugs(t: str) -> list[str]:
    """按文档顺序取「分页内容」里的文章 slug（MUO 卡片：cover / list / big / feed）。"""
    slugs = []
    for body in MU_CARD.findall(t.split("mu-cats")[0]):
        m = re.search(r'href=["\']?(?:https?://bricksub\.com)?/articles/([^/"\' >]+)/', body)
        if m:
            slugs.append(m.group(1))
    return slugs


for label, base in (("首页", ""), ("/articles/", "articles/")):
    seen_links: list[str] = []
    page_bad: list[str] = []
    for i in range(1, expected_pages + 1):
        p = PUB / (f"{base}page/{i}/index.html" if i > 1 else f"{base}index.html")
        if not p.exists():
            page_bad.append(f"缺第{i}页")
            continue
        t = p.read_text(encoding="utf-8", errors="ignore")
        slugs = listing_slugs(t)
        want = PAGE_SIZE if i < expected_pages else len(articles) - PAGE_SIZE * (expected_pages - 1)
        seen_links.extend(slugs)
        nxt = re.search(r'<a class="?(?:next|mu-btn)"? href=["\']?([^"\' >]+)', t)
        if i < expected_pages:
            ok_next = bool(nxt) and nxt.group(1).rstrip("/").endswith(f"{base}page/{i + 1}")
        else:
            ok_next = re.search(r'<a class="?next"? href=', t) is None
        if len(slugs) != want or len(set(slugs)) != want or not ok_next:
            page_bad.append(f"第{i}页 {len(slugs)}篇(去重{len(set(slugs))})/{want} next={bool(nxt)}")
    dup = len(seen_links) - len(set(seen_links))
    check(f"{label}每页 {PAGE_SIZE} 篇分页（{expected_pages} 页覆盖全部 {len(articles)} 篇，翻页逐页相接）",
          not page_bad and dup == 0 and set(seen_links) == set(articles),
          "; ".join(page_bad[:3]) or f"{len(set(seen_links))} 篇、跨页重复 {dup} 篇")

for page in ["about", "privacy", "disclosure", "search", "archives", "tags", "articles"]:
    check(f"/{page}/", (PUB / page / "index.html").exists())
check("/sitemap.xml", (PUB / "sitemap.xml").exists())
check("/robots.txt", (PUB / "robots.txt").exists())
check("/ads.txt", (PUB / "ads.txt").read_text().strip().startswith("google.com, pub-6092071115962598"),
      (PUB / "ads.txt").read_text().strip())
for f in ["googleb403ab28aa8c2b3e.html", "e4ecde03aa1a475c932d455016e9b95b.txt", "BingSiteAuth.xml", "CNAME"]:
    check(f"根文件 {f}", (PUB / f).exists())

# 广告代码：逐字比对生成片段
sample = (PUB / "articles" / articles[0] / "index.html").read_text(encoding="utf-8")
check("AdSense loader 原样在内", "adsbygoogle.js?client=ca-pub-6092071115962598" in sample)
check("同意默认值 41 个地区 denied", sample.count('"AT","BE","BG"') == 1 and '"RU"' in sample)
check("广告位 4414926028", 'data-ga-slot="4414926028"' in sample or "data-ga-slot=4414926028" in sample)
check("防屏蔽标签", "fundingchoicesmessages.google.com/i/pub-6092071115962598?ers=1" in sample)
check("CF beacon", "f0bf781ae01a42b3b256774125d28cb2" in sample)
check("CSP meta", "Content-Security-Policy" in sample)
check("noga 开关", "noga" in sample and "__dhNoGA" in sample)
check("addebug 开关（noga 优先那句只剩 return）",
      bool(re.search(r"if\(!\w+\)return;if\(window\.__dhNoGA\)return;", sample)))

# 调试代码：站长 2026-12-16 令——console.info 与 ?gah 实验全部删净
pages = list(PUB.rglob("*.html"))
std = [str(p.relative_to(PUB)) for p in pages if "console.info" in p.read_text(encoding="utf-8", errors="ignore")]
check("全站零 console.info", not std, ", ".join(std[:3]))
gah = [str(p.relative_to(PUB)) for p in pages
       if re.search(r"__dhGah|\[\?&\]gah=|data-gah", p.read_text(encoding="utf-8", errors="ignore"))]
check("全站零 ?gah 实验残留（__dhGah / gah= / data-gah）", not gah, ", ".join(gah[:3]))

# 每个文章页都有且只有一个广告格
no_ad = [g for g in articles if "ga-box" not in (PUB / "articles" / g / "index.html").read_text(encoding="utf-8")]
check("每篇文章都有广告格", not no_ad, ",".join(no_ad[:3]))
two_ad = [g for g in articles
          if (PUB / "articles" / g / "index.html").read_text(encoding="utf-8").count("<ins") > 0]
check("静态 HTML 里不预置 ins（injectAd 才建）", not two_ad)

# 广告位摆法（站长 2026-12-16 批准）：首页 / 列表页 0 个，文章页 2–3 个，每页只有一份 __dhGa 定义
home_html = (PUB / "index.html").read_text(encoding="utf-8")
check("首页无广告格", 'class="ga-slot"' not in home_html and "class=ga-slot" not in home_html)
slot_counts = {}
for g in articles:
    t = (PUB / "articles" / g / "index.html").read_text(encoding="utf-8")
    slot_counts[g] = (t.count('class="ga-slot"') + t.count("class=ga-slot"))
bad_count = {g: n for g, n in slot_counts.items() if not 2 <= n <= 3}
check("每篇文章 2–3 个广告格", not bad_count, str(list(bad_count.items())[:3]))
multi_def = [g for g in articles
             if (PUB / "articles" / g / "index.html").read_text(encoding="utf-8").count("window.__dhGa=window.__dhGa||") != 1]
check("每页只有一份 __dhGa 定义", not multi_def, ",".join(multi_def[:3]))
check("列表页无广告格", "ga-slot" not in (PUB / "articles" / "index.html").read_text(encoding="utf-8"))

# 广告格可用高度：border-box 258 − padding 6 − border 2 = 250，300×250 素材才放得下
css_files = list((PUB / "assets" / "css").glob("stylesheet*.css"))
css = css_files[0].read_text(encoding="utf-8") if css_files else ""
check("广告格 258px（净高 250）", "height:258px" in css.replace(" ", ""), css_files[0].name if css_files else "无样式表")
check("首页 intro 块收成紧凑版（min-height:auto）",
      bool(re.search(r"\.first-entry\{[^}]*min-height:auto", css.replace(" ", ""))))

# 中文残留：只看页面上真正显示的内容（去掉 <script>/<style>）与 CSS / JSON / sitemap。
cjk_files = []
shown_zh = 0
for p in PUB.rglob("*"):
    if not p.is_file():
        continue
    if p.suffix == ".js":
        continue
    if p.suffix == ".html":
        text = p.read_text(encoding="utf-8", errors="ignore")
        text = re.sub(r"<script.*?</script>", "", text, flags=re.S)
        text = re.sub(r"<style.*?</style>", "", text, flags=re.S)
    elif p.suffix in (".xml", ".json", ".txt", ".css"):
        text = p.read_text(encoding="utf-8", errors="ignore")
    else:
        continue
    m = CJK.search(text)
    if m:
        cjk_files.append((p.relative_to(PUB).as_posix(), text[max(0, m.start() - 30):m.start() + 30]))
for js in (PUB / "assets" / "js").glob("*.js"):
    shown_zh += len(CJK.findall(js.read_text(encoding="utf-8", errors="ignore")))
check("页面/样式/索引里零中文", not cjk_files, str(cjk_files[:3]))
print(f"INFO  组件脚本里的中英文案：{shown_zh} 个汉字（consent.min.js 等组件脚本）")

# UI 用词：本站自己的界面里不再出现 Guides（文章正文里引用的旧词不在检查范围）
check("顶栏有 Articles 链接", re.search(r"href=[\"']?https?://bricksub\.com/articles/[\"']?[^>]*>\s*<span>Articles", home_html) is not None or ">Articles<" in home_html)
check("顶栏无 Guides", ">Guides<" not in home_html)
check("面包屑新口径（文章页显示 Articles）", "Articles</a>" in sample)
check("无 Related guides 标题", all("Related guides" not in (PUB / "articles" / g / "index.html").read_text(encoding="utf-8")
                                   for g in articles))
related_pages = [g for g in articles if "bs-related" in (PUB / "articles" / g / "index.html").read_text(encoding="utf-8")]
check("相关文章块标题是 Related articles",
      bool(related_pages) and all("<h2>Related articles</h2>" in (PUB / "articles" / g / "index.html").read_text(encoding="utf-8")
                                  for g in related_pages), f"{len(related_pages)} 篇有相关块")
check("首页 intro 不重复 BrickSub 大标题（无空 h1）",
      "<h1></h1>" not in home_html and "<h1><" not in home_html)

# 死链
broken = set()
for p in PUB.rglob("*.html"):
    text = p.read_text(encoding="utf-8", errors="ignore")
    for m in re.finditer(r'(?:href|src)=["\']?(/[^"\' >]*)', text):
        u = m.group(1).split("#")[0].split("?")[0]
        if not u or u == "/":
            continue
        rel = u.lstrip("/")
        if (PUB / rel).exists() or (PUB / rel / "index.html").exists():
            continue
        broken.add(u)
check("站内无死链", not broken, ", ".join(sorted(broken)[:5]))

# 旧站不该留的路径 + 新旧地址
sm = (PUB / "sitemap.xml").read_text(encoding="utf-8")
locs = re.findall(r"<loc>([^<]+)</loc>", sm)
check("sitemap 无 /en/ 与 /d/", not [u for u in locs if "/en/" in u or "/d/" in u], str([u for u in locs if "/en/" in u or "/d/" in u][:3]))
check("sitemap 无 /guides/", not [u for u in locs if "/guides/" in u], str([u for u in locs if "/guides/" in u][:3]))
check("sitemap 文章数对", len([u for u in locs if "/articles/" in u and not u.endswith("/articles/")]) == len(articles),
      f"{len([u for u in locs if '/articles/' in u])} 条含 /articles/")
check("sitemap 有 /articles/ 列表页", any(u.rstrip("/").endswith("/articles") for u in locs))

# 旧地址跳转页（Hark 2026-12-16 NO-GO 的 blocker ①）：英文旧址与旧中文址都要接到新文章
missing_alias = []
for g in articles:
    for old in (f"en/guides/{g}", f"guides/{g}"):
        alias = PUB / old / "index.html"
        if not alias.exists() or f"url=https://bricksub.com/articles/{g}/" not in alias.read_text(encoding="utf-8"):
            missing_alias.append(old)
check("每篇都有 /en/guides/<slug>/ 与 /guides/<slug>/ 旧址跳转", not missing_alias, ", ".join(missing_alias[:4]))
check("/en/guides/ 旧列表页跳首页", "url=https://bricksub.com/" in (PUB / "en" / "guides" / "index.html").read_text(encoding="utf-8"))
check("/guides/ 旧列表页跳首页", "url=https://bricksub.com/" in (PUB / "guides" / "index.html").read_text(encoding="utf-8"))
check("下线页 /guides/esim-activation-code-qr-code/ 跳首页",
      "url=https://bricksub.com/" in (PUB / "guides" / "esim-activation-code-qr-code" / "index.html").read_text(encoding="utf-8"))
check("下线文章 /guides/bank-bonus-roundup-2026-12/ 跳首页",
      all("url=https://bricksub.com/" in (PUB / old / "index.html").read_text(encoding="utf-8")
          for old in ("guides/bank-bonus-roundup-2026-12", "en/guides/bank-bonus-roundup-2026-12")))
check("旧列表页翻页址 /guides/page/2–6/ 与 /en/guides/page/2–6/ 跳新列表页",
      all((PUB / f"{pre}/page/{i}/index.html").exists()
          and "url=https://bricksub.com/articles/" in (PUB / f"{pre}/page/{i}/index.html").read_text(encoding="utf-8")
          for pre in ("guides", "en/guides") for i in range(2, 7)))
check("/en/ 跳转页指回首页", "url=https://bricksub.com/" in (PUB / "en" / "index.html").read_text(encoding="utf-8"))

# 搜索索引
idx = json.loads((PUB / "index.json").read_text(encoding="utf-8"))
check("搜索索引含全部文章", len([d for d in idx if "/articles/" in d["permalink"]]) == len(articles), f"{len(idx)} 条")

print()
print("RESULT:", "ALL PASS" if not fail else f"{len(fail)} FAILED")
sys.exit(0 if not fail else 1)
