"""全站一致性体检（站长 2026-12-16「新版网站一定要统一」+「全站一个中文都不能有」）。

逐项过 public/：
1. 品牌大小写：只允许 BrickSub；Bricksub / BRICKSUB / Deal Hunter / 羊毛情报局 一律算失败
2. 中文残留：HTML 全文（含内联脚本）、XML、JSON、CSS、TXT 逐个扫 CJK 与中文标点
3. 旧站残留：萌ICP / icp.gov.moe / 二维码工具（esim-activation-code-qr-code / tool-esim-qr / esimqr）
4. 统一性：每种页面（首页 / 指南 / 搜索 / 归档 / 标签 / 合规页 / 404）的 <header>、<footer>、
   样式表、字体与配色变量必须完全一致

广告片段的例外单独计数（那部分站长明令「一字不能动」）。
"""
from __future__ import annotations

import collections
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"

CJK = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff01-\uff5e]+")
BRAND_BAD = ["Bricksub", "BRICKSUB", "brickSub", "Deal Hunter", "DEAL HUNTER", "羊毛情报局"]

fails: list[str] = []


def report(name: str, ok: bool, detail: str = "") -> None:
    print(("PASS  " if ok else "FAIL  ") + name + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(name)


ads = (ROOT / "assets" / "ads").glob("*.html")
ads_text = "".join(p.read_text(encoding="utf-8") for p in ads)
ads_runs = set(CJK.findall(ads_text))

# ---------- 1. 品牌大小写 ----------
brand_hits = collections.Counter()
for p in PUB.rglob("*"):
    if not p.is_file() or p.suffix not in (".html", ".xml", ".json", ".txt", ".webmanifest"):
        continue
    t = p.read_text(encoding="utf-8", errors="ignore")
    for bad in BRAND_BAD:
        n = t.count(bad)
        if n:
            brand_hits[f"{p.relative_to(PUB)}:{bad}"] = n
report("品牌只有 BrickSub（无 Bricksub / Deal Hunter / 羊毛情报局）", not brand_hits,
       str(list(brand_hits.items())[:4]))

HOME_TITLES = collections.Counter()
for p in (PUB / "articles").glob("*/index.html"):
    t = p.read_text(encoding="utf-8", errors="ignore")
    if "http-equiv=refresh" in t:
        continue
    m = re.search(r"<title>(.*?)</title>", t, re.S)
    if m:
        HOME_TITLES[m.group(1).count("BrickSub")] += 1
report("文章页 title 统一以 BrickSub 结尾", set(HOME_TITLES) == {1}, str(dict(HOME_TITLES)))

# ---------- 2. 中文残留 ----------
cjk_hits: dict[str, list[str]] = {}
for p in PUB.rglob("*"):
    if not p.is_file() or p.suffix not in (".html", ".xml", ".json", ".css", ".txt", ".js", ".webmanifest"):
        continue
    t = p.read_text(encoding="utf-8", errors="ignore")
    runs = set(CJK.findall(t))
    if not runs:
        continue
    cjk_hits[str(p.relative_to(PUB))] = sorted(runs)[:3]
report("全站零中文（含内联脚本与广告片段）", not cjk_hits, str(list(cjk_hits.items())[:4]))
if cjk_hits:
    print(f"INFO  含中文的文件 {len(cjk_hits)} 个，示例 {list(cjk_hits.items())[:3]}")

# ---------- 3. 旧站残留 ----------
leftovers = []
for p in PUB.rglob("*"):
    if not p.is_file() or p.suffix not in (".html", ".xml", ".json", ".txt", ".css", ".js"):
        continue
    t = p.read_text(encoding="utf-8", errors="ignore")
    for bad in ("icp.gov.moe", "萌ICP", "tool-esim-qr", "esimqr", "esim-qr.min", "qrcode.min", "jszip"):
        if bad in t:
            leftovers.append(f"{p.relative_to(PUB)}:{bad}")
report("无萌ICP / 二维码工具残留", not leftovers, str(leftovers[:5]))
qr_dirs = list((PUB / "guides").glob("esim-activation-code-qr-code/index.html"))
report("二维码工具页只剩跳转页", all("http-equiv=refresh" in q.read_text(encoding="utf-8") for q in qr_dirs),
       f"{len(qr_dirs)} 个")

# ---------- 3.5 UI 用词（站长 2026-12-16「guide 改 articles」）----------
# 只看本站自己的界面：顶栏菜单、面包屑、相关块标题、列表页标题。文章正文里引用的旧词不在检查范围。
nav_hits = []
for p in (PUB / "articles").glob("*/index.html"):
    t = p.read_text(encoding="utf-8", errors="ignore")
    if "http-equiv=refresh" in t:
        continue
    if ">Guides<" in t or 'href=/guides/' in t:
        nav_hits.append(p.parent.name)
report("顶栏 / 文章页无 Guides 链接", not nav_hits, ", ".join(nav_hits[:3]))
home_t = (PUB / "index.html").read_text(encoding="utf-8")
menu = re.search(r"<nav class=nav>.*?</nav>", home_t, re.S).group(0)
menu_items = [re.sub(r"^https?://[^/]+", "", u) for u in re.findall(r"<a href=[\"']?([^\"\' >]+)", menu)]
report("顶栏 5 个菜单项（Articles / Tags / Archive / About / Search）",
       [u for u in menu_items if u in ("/articles/", "/tags/", "/archives/", "/about/", "/search/")] ==
       ["/articles/", "/tags/", "/archives/", "/about/", "/search/"], str(menu_items[:8]))
no_rel = [p.parent.name for p in (PUB / "articles").glob("*/index.html")
          if "Related guides" in p.read_text(encoding="utf-8", errors="ignore")]
report("无 Related guides 标题", not no_rel, ", ".join(no_rel[:3]))

# ---------- 4. 统一性 ----------
SAMPLES = {
    "home": "index.html",
    "article": "articles/lloyds-online-banking-blocked/index.html",
    "search": "search/index.html",
    "archive": "archives/index.html",
    "tag": "tags/ai-tools/index.html",
    "about": "about/index.html",
    "privacy": "privacy/index.html",
    "disclosure": "disclosure/index.html",
    "404": "404.html",
}
parts = collections.defaultdict(dict)
for name, rel in SAMPLES.items():
    t = (PUB / rel).read_text(encoding="utf-8", errors="ignore")
    # 顶栏里只有「当前页菜单项高亮」（span class=active）会随页面变，比一致性时先去掉
    parts["header"][name] = re.sub(r"\s*class=active", "",
                                   re.search(r"<header class=header>.*?</header>", t, re.S).group(0))
    parts["footer"][name] = re.search(r"<footer class=footer>.*?</footer>", t, re.S).group(0)
    parts["style"][name] = re.search(r'href=([^ >]*stylesheet[^ >]*)', t).group(1)
    parts["footlinks"][name] = re.search(r"<div class=bs-foot-links>.*?</div>", t, re.S).group(0)

for key, label in (("header", "顶栏"), ("footer", "页脚"), ("style", "样式表"), ("footlinks", "页脚链接")):
    distinct = {v for v in parts[key].values()}
    report(f"{label}在 9 类页面完全一致", len(distinct) == 1, f"{len(distinct)} 种")

css_file = list((PUB / "assets" / "css").glob("stylesheet*.css"))[0].read_text(encoding="utf-8")
for token, want in (("--mo-accent:#b91c1c", "砖红点缀"), ("--theme:#ffffff", "白底"),
                    ("--entry:#f7f7f7", "卡片底"), ("--border:#e5e5e5", "细边框")):
    report(f"配色变量 {want}", token.replace(" ", "") in css_file.replace(" ", ""))

print()
print("RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAILED")
sys.exit(0 if not fails else 1)
