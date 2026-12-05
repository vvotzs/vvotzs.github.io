#!/usr/bin/env python3
"""羊毛情报局 — 结构化数据体检（JSON-LD）。

构建产物里每一段 `<script type="application/ld+json">` 都必须是合法 JSON，
而且关键类型的字段要齐：

  · 详情页（`d/<id>/`、`en/d/<id>/`）：必须有 WebPage + BreadcrumbList；2026-12-05 起**不得**出现
    Product / Offer（优惠不是在售商品，GSC 商家信息会报缺运费 / 退货政策）；
    有参与步骤的页面还必须有 HowTo（name / description / step[] 每步为 HowToStep + text）；
  · 全站：任何页面都不得出现 Product / Offer；BreadcrumbList 每项 item 必须以 https://bricksub.com/ 开头；
  · 分类目录页（`category/<slug>/`、`en/category/<slug>/`）：CollectionPage + ItemList；
  · 常青指南页（`guides/<slug>/`、`en/guides/<slug>/`）：Article + BreadcrumbList；
    带对比表（`.gd-table`）的榜单式指南还必须有 ItemList（推荐条目逐条带 position / name /
    url 指向站内详情页）；两种指南都不得出现 Product / Offer。
  · 首页（`/`、`/en/`）：WebSite + ItemList。

为什么单独一个脚本：手写模板里少一个逗号、某个字段拼出了 `</script>`、
或者 HowTo 只在部分页面生成，肉眼看不出来，Google 那边却是静默不收录。
build_site.py 每次构建都会调用 `check_jsonld()`，不通过直接拒绝发布；
也可以单独跑：

    python3 scripts/check_schema.py          # 体检现有产物
    python3 scripts/check_schema.py --list   # 顺便列出每页的结构化数据类型
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

BREADCRUMB_PREFIX = "https://bricksub.com/"

_LD_RE = re.compile(
    r'<script type="application/ld\+json">(.*?)</script>', re.S
)


_DESC_RE = re.compile(r'<meta name="description" content="([^"]*)"')
_DATE_RE = re.compile(
    r"20\d\d-\d\d-\d\d|\b\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* 20\d\d"
)
# 截止 / 起止日属于优惠事实，允许写进描述；核验日、「某天仍在线」这类会过期的日期不允许
_DEADLINE_CUE = re.compile(r"(至|截至|截止|到|前|起|until|till|through|ends?|by|before|from)\s*$", re.I)


def desc_date_issues(root: Path = ROOT) -> tuple[list[str], list[str]]:
    """meta description 里写死的日期（2026-12-05 审计 M3）。

    返回 (errors, warnings)：指南 / 分类 / 首页 / 归档 / 合规页出现非截止类日期 → error（构建失败）；
    详情页里的日期多是活动起止日（事实），只统计为 warning，供人工抽查。
    """
    errors: list[str] = []
    warnings: list[str] = []
    for page in sorted(root.glob("**/index.html")):
        rel = page.relative_to(root).as_posix()
        if rel.startswith(("scripts/", "docs/", "content/", "reports/", ".")):
            continue
        m = _DESC_RE.search(page.read_text(encoding="utf-8"))
        if not m:
            continue
        text = m.group(1)
        for hit in _DATE_RE.finditer(text):
            if _DEADLINE_CUE.search(text[max(0, hit.start() - 12): hit.start()]):
                continue
            msg = f"{rel}：meta description 写死了日期 {hit.group(0)}（改从 verified 渲染或删掉）"
            (warnings if rel.startswith(("d/", "en/d/")) else errors).append(msg)
            break
    return errors, warnings


def ld_blocks(page_html: str) -> list[str]:
    return _LD_RE.findall(page_html)


def _types(node: object) -> set[str]:
    """递归收集一段 JSON-LD 里出现的所有 @type。"""
    found: set[str] = set()
    if isinstance(node, dict):
        t = node.get("@type")
        if isinstance(t, str):
            found.add(t)
        elif isinstance(t, list):
            found.update(str(x) for x in t)
        for value in node.values():
            found |= _types(value)
    elif isinstance(node, list):
        for value in node:
            found |= _types(value)
    return found


# eligibleRegion / ineligibleRegion 只允许 ISO 3166-1 alpha-2 与四个区域代号
_ISO_ALPHA2 = re.compile(r"^[A-Z]{2}$")
_ISO_DT = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}([+-]\d{2}:\d{2}|Z)$")
_HTML_ENTITY = re.compile(r"&(?:[a-zA-Z]+|#\d+);")
_REGION_TOKENS = {"EEA", "EU", "APAC", "ASIA", "SEA"}


def _region_errors(node: dict) -> list[str]:
    errs: list[str] = []
    for key in ("eligibleRegion", "ineligibleRegion"):
        if key not in node:
            continue
        value = node[key]
        if not isinstance(value, list) or not value:
            errs.append(f"Offer 的 {key} 必须是非空数组")
            continue
        for code in value:
            if not isinstance(code, str) or not (
                _ISO_ALPHA2.match(code) or code in _REGION_TOKENS
            ):
                errs.append(f"Offer 的 {key} 出现非法地区代号 {code!r}")
    both = set(node.get("eligibleRegion") or []) & set(node.get("ineligibleRegion") or [])
    if both:
        errs.append(f"Offer 的 eligibleRegion 与 ineligibleRegion 重复：{sorted(both)}")
    return errs


_CURRENCY = re.compile(r"^[A-Z]{3}$")


def _price_errors(node: dict, label: str) -> list[str]:
    """price 必须是非负数字（不能是字符串 / 布尔），priceCurrency 必须是 ISO 4217 三位大写。"""
    errs: list[str] = []
    if "price" not in node:
        errs.append(f"{label} 缺字段 price")
    else:
        price = node["price"]
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            errs.append(f"{label} 的 price 不是数字：{price!r}")
        elif price < 0 or price != price:
            errs.append(f"{label} 的 price 不合法：{price!r}")
    cur = node.get("priceCurrency")
    if not cur:
        errs.append(f"{label} 缺字段 priceCurrency")
    elif not isinstance(cur, str) or not _CURRENCY.match(cur):
        errs.append(f"{label} 的 priceCurrency 不是 ISO 4217 代码：{cur!r}")
    return errs


def _offer_errors(node: dict) -> list[str]:
    errs: list[str] = []
    for key in ("name", "description", "url", "availability"):
        if not str(node.get(key) or "").strip():
            errs.append(f"Offer 缺字段 {key}")
    errs += _price_errors(node, "Offer")
    spec = node.get("priceSpecification")
    if spec is not None:
        if not isinstance(spec, dict):
            errs.append("Offer 的 priceSpecification 不是对象")
        else:
            errs += _price_errors(spec, "priceSpecification")
    valid_from = str(node.get("validFrom") or "").strip()
    if not valid_from:
        errs.append("Offer 缺字段 validFrom")
    elif not _ISO_DT.match(valid_from):
        errs.append(f"Offer 的 validFrom 不是 ISO-8601：{valid_from!r}")
    until = str(node.get("priceValidUntil") or "").strip()
    if until and not _ISO_DT.match(until):
        errs.append(f"Offer 的 priceValidUntil 不是 ISO-8601：{until!r}")
    # 两个时间都带同一个 +08:00 偏移，按字符串比较就是按时间先后比较
    if until and valid_from and _ISO_DT.match(until) and _ISO_DT.match(valid_from):
        if valid_from[:10] > until[:10]:
            errs.append(f"Offer 的 validFrom（{valid_from[:10]}）晚于 priceValidUntil（{until[:10]}）")
    area = node.get("areaServed")
    if isinstance(area, str) and len(area) > 50:
        errs.append(f"Offer 的 areaServed 不是简明区服（{len(area)} 字）：{area[:30]!r}…")
    errs += _region_errors(node)
    return errs


def _product_errors(node: dict) -> list[str]:
    """Product.category 必须是纯文本英文层级路径（`Software > AI Tools`）。

    Google 会因为中文分类名或 HTML 实体（`&gt;`）报 Invalid value in field "category"，
    所以这里硬性要求 ASCII、带 ` > ` 分隔且不含实体。
    """
    errs: list[str] = []
    cat = str(node.get("category") or "").strip()
    if not cat:
        errs.append("Product 缺字段 category")
    elif _HTML_ENTITY.search(cat) or "<" in cat or ">" in cat.replace(" > ", ""):
        errs.append(f"Product 的 category 含 HTML 实体 / 标签：{cat!r}")
    elif " > " not in cat:
        errs.append(f"Product 的 category 不是层级路径：{cat!r}")
    elif not cat.isascii():
        errs.append(f"Product 的 category 含非 ASCII 字符：{cat!r}")
    offers = node.get("offers")
    if not isinstance(offers, list) or not offers:
        errs.append("Product 没有 offers 数组")
    return errs


def _howto_errors(node: dict) -> list[str]:
    errs: list[str] = []
    for key in ("name", "description"):
        if not str(node.get(key) or "").strip():
            errs.append(f"HowTo 缺字段 {key}")
    steps = node.get("step")
    if not isinstance(steps, list) or not steps:
        return errs + ["HowTo 没有 step 数组"]
    for i, step in enumerate(steps, start=1):
        if not isinstance(step, dict):
            errs.append(f"HowTo 第 {i} 步不是对象")
            continue
        if step.get("@type") != "HowToStep":
            errs.append(f"HowTo 第 {i} 步 @type 不是 HowToStep")
        if not str(step.get("text") or "").strip():
            errs.append(f"HowTo 第 {i} 步缺 text")
    return errs


def _guide_itemlist_errors(node: dict) -> list[str]:
    """指南页的 ItemList：每条都要能落到一个站内详情页（`/d/<id>/` 或 `/en/d/<id>/`）。

    - 元素必须是 ListItem，position 从 1 连续递增；
    - name 非空，url 是 https 绝对地址且路径里带 `/d/`；
    - numberOfItems 若写了就必须等于实际条数，url 不能重复（重复等于把同一家数了两遍）。
    """
    errs: list[str] = []
    elems = node.get("itemListElement")
    if not isinstance(elems, list) or not elems:
        return ["ItemList 的 itemListElement 为空"]
    declared = node.get("numberOfItems")
    if declared is not None and declared != len(elems):
        errs.append(f"ItemList 的 numberOfItems={declared} 与实际 {len(elems)} 条不符")
    seen: set[str] = set()
    for i, el in enumerate(elems, start=1):
        if not isinstance(el, dict):
            errs.append(f"ItemList 第 {i} 条不是对象")
            continue
        if el.get("@type") != "ListItem":
            errs.append(f"ItemList 第 {i} 条 @type 不是 ListItem")
        if el.get("position") != i:
            errs.append(f"ItemList 第 {i} 条 position 不是 {i}（{el.get('position')!r}）")
        if not str(el.get("name") or "").strip():
            errs.append(f"ItemList 第 {i} 条缺 name")
        url = str(el.get("url") or "")
        if not url.startswith("https://"):
            errs.append(f"ItemList 第 {i} 条的 url 不是 https 绝对地址：{url!r}")
        elif "/d/" not in url:
            errs.append(f"ItemList 第 {i} 条的 url 没指向详情页：{url!r}")
        elif url in seen:
            errs.append(f"ItemList 第 {i} 条的 url 重复：{url}")
        seen.add(url)
    return errs


def _guides_index_itemlist_errors(node: dict) -> list[str]:
    """指南汇总页的 ItemList：每条指向一篇文章式页面（`/guides/<slug>/` 或 `/en/guides/<slug>/`）。

    与指南正文的 ItemList 不同，这里列的是指南本身而不是优惠条目，所以 url 必须带 `/guides/`
    且不能指回汇总页自己；position 连续、name 非空、url 不重复。
    """
    errs: list[str] = []
    elems = node.get("itemListElement")
    if not isinstance(elems, list) or not elems:
        return ["ItemList 的 itemListElement 为空"]
    declared = node.get("numberOfItems")
    if declared is not None and declared != len(elems):
        errs.append(f"ItemList 的 numberOfItems={declared} 与实际 {len(elems)} 条不符")
    seen: set[str] = set()
    for i, el in enumerate(elems, start=1):
        if not isinstance(el, dict):
            errs.append(f"ItemList 第 {i} 条不是对象")
            continue
        if el.get("@type") != "ListItem":
            errs.append(f"ItemList 第 {i} 条 @type 不是 ListItem")
        if el.get("position") != i:
            errs.append(f"ItemList 第 {i} 条 position 不是 {i}（{el.get('position')!r}）")
        if not str(el.get("name") or "").strip():
            errs.append(f"ItemList 第 {i} 条缺 name")
        url = str(el.get("url") or "")
        if not url.startswith("https://"):
            errs.append(f"ItemList 第 {i} 条的 url 不是 https 绝对地址：{url!r}")
        elif "/guides/" not in url:
            errs.append(f"ItemList 第 {i} 条的 url 没指向指南页：{url!r}")
        elif not url.rstrip("/").split("/guides/")[-1]:
            errs.append(f"ItemList 第 {i} 条的 url 指回了汇总页自己：{url!r}")
        elif url in seen:
            errs.append(f"ItemList 第 {i} 条的 url 重复：{url}")
        seen.add(url)
    return errs


def _walk_type(node: object, wanted: str) -> list[dict]:
    """从一段 JSON-LD 里找出所有 @type == wanted 的对象。"""
    out: list[dict] = []
    if isinstance(node, dict):
        t = node.get("@type")
        if t == wanted or (isinstance(t, list) and wanted in t):
            out.append(node)
        for value in node.values():
            out += _walk_type(value, wanted)
    elif isinstance(node, list):
        for value in node:
            out += _walk_type(value, wanted)
    return out


def check_jsonld(
    root: Path = ROOT,
    expected_howto: dict[str, bool] | None = None,
    expected_offer: dict[str, str] | None = None,
) -> list[str]:
    """扫全部生成的 HTML，返回错误列表（空列表 = 全部通过）。

    expected_offer：保留参数以兼容调用方；2026-12-05 起详情页一律不得有 Product / Offer，不再按免费 / 付费区分。
    """
    expected = expected_howto or {}
    offer_kind = expected_offer or {}
    errors: list[str] = []

    pages: list[Path] = []
    for rel in ("index.html", "en/index.html"):
        p = root / rel
        if p.exists():
            pages.append(p)
    for pattern in ("d/*/index.html", "en/d/*/index.html", "category/*/index.html", "en/category/*/index.html"):
        pages += sorted(root.glob(pattern))
    # 归档列表页：/archive/ 与 /en/archive/
    for rel in ("archive/index.html", "en/archive/index.html"):
        p = root / rel
        if p.exists():
            pages.append(p)
    # 合规页：/about/ /privacy/ /disclosure/ 与 /en/ 下的三份
    for slug in ("about", "privacy", "disclosure"):
        for rel in (f"{slug}/index.html", f"en/{slug}/index.html"):
            p = root / rel
            if p.exists():
                pages.append(p)
    # 常青指南页：/guides/<slug>/ 与 /en/guides/<slug>/，以及两张汇总页
    for rel in root.glob("guides/*/index.html"):
        pages.append(rel)
    for rel in root.glob("en/guides/*/index.html"):
        pages.append(rel)
    for rel in ("guides/index.html", "en/guides/index.html"):
        p = root / rel
        if p.exists():
            pages.append(p)

    if not pages:
        return ["没有找到任何 HTML 产物（先跑 build_site.py）"]

    for page in pages:
        rel = page.relative_to(root).as_posix()
        text = page.read_text(encoding="utf-8")
        # data/redirects.json 生成的旧地址跳转占位页（noindex + meta refresh）没有结构化数据
        if rel.startswith(("d/", "en/d/")) and 'http-equiv="refresh"' in text and "noindex" in text:
            continue
        blocks = ld_blocks(text)
        if not blocks:
            errors.append(f"{rel}：没有任何 application/ld+json")
            continue
        objects: list[dict] = []
        for i, raw in enumerate(blocks, start=1):
            try:
                parsed = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"{rel} 第 {i} 段 JSON-LD 不是合法 JSON：{exc}")
                continue
            for node in parsed if isinstance(parsed, list) else [parsed]:
                if isinstance(node, dict) and "schema.org" not in str(node.get("@context", "")):
                    errors.append(f"{rel} 第 {i} 段 JSON-LD 缺 schema.org 的 @context")
                objects.append(node)

        types: set[str] = set()
        for node in objects:
            types |= _types(node)

        # 全站：任何页面都不得输出 Product / Offer（2026-12-05 GSC 商家信息报错）
        for banned in ("Product", "Offer"):
            if banned in types and not rel.startswith(("d/", "en/d/")):
                errors.append(f"{rel}：不应带 {banned} 结构化数据")
        # 全站：BreadcrumbList 每一项的 item 必须是 https://bricksub.com/ 开头的完整网址
        # （2026-12-05 GSC 面包屑报错：首页项曾是相对地址 "/" / "/en/"）。没有 item 的末项不查。
        for crumb in [n for node in objects for n in _walk_type(node, "BreadcrumbList")]:
            elems = crumb.get("itemListElement")
            for el in elems if isinstance(elems, list) else []:
                if not isinstance(el, dict) or "item" not in el:
                    continue
                item = el["item"]
                url = item.get("@id", "") if isinstance(item, dict) else str(item or "")
                if not url.startswith(BREADCRUMB_PREFIX):
                    errors.append(
                        f"{rel}：BreadcrumbList 第 {el.get('position')} 项的 item 不是完整网址：{url!r}"
                    )

        if rel.startswith(("d/", "en/d/")):
            # 2026-12-05 GSC「商家信息」：优惠详情页不是在售商品，不得出现 Product / Offer，
            # WebPage.mainEntity 也不能再指向 #product。
            for banned in ("Product", "Offer"):
                if banned in types:
                    errors.append(f"{rel}：详情页不应带 {banned} 结构化数据")
            for page_node in [n for node in objects for n in _walk_type(node, "WebPage")]:
                main = page_node.get("mainEntity")
                ref = main.get("@id", "") if isinstance(main, dict) else ""
                if ref.endswith("#product"):
                    errors.append(f"{rel}：WebPage.mainEntity 仍指向 #product")
            if "WebPage" not in types:
                errors.append(f"{rel}：缺 WebPage")
            howtos = [n for node in objects for n in _walk_type(node, "HowTo")]
            if expected.get(rel) and not howtos:
                errors.append(f"{rel}：有参与步骤但没有 HowTo 结构化数据")
            for howto in howtos:
                errors += [f"{rel}：{msg}" for msg in _howto_errors(howto)]
            if "BreadcrumbList" not in types:
                errors.append(f"{rel}：缺 BreadcrumbList")
        elif rel.split("/")[0] in ("about", "privacy", "disclosure") or (
            rel.startswith("en/") and rel.split("/")[1] in ("about", "privacy", "disclosure")
        ):
            # 合规页只要一段 WebPage + BreadcrumbList（没有列表、没有 Offer）
            for wanted in ("WebPage", "BreadcrumbList"):
                if wanted not in types:
                    errors.append(f"{rel}：缺 {wanted}")
        elif rel in ("guides/index.html", "en/guides/index.html"):
            # 指南汇总页：CollectionPage + ItemList + BreadcrumbList，不挂 Article（它只是目录），
            # 也不得出现 Product / Offer。
            for wanted in ("CollectionPage", "ItemList", "BreadcrumbList"):
                if wanted not in types:
                    errors.append(f"{rel}：缺 {wanted}")
            for banned in ("Product", "Offer", "Article"):
                if banned in types:
                    errors.append(f"{rel}：指南汇总页不应带 {banned} 结构化数据")
            lists = [n for node in objects for n in _walk_type(node, "ItemList")]
            for lst in lists:
                errors += [f"{rel}：{msg}" for msg in _guides_index_itemlist_errors(lst)]
        elif "/guides/" in rel or rel.startswith("guides/"):
            # 指南页：Article + BreadcrumbList 是通用要求。榜单式指南（页面上有 .gd-table）
            # 必须带 ItemList；文章式指南（如 Wise Wisetag 操作页）没有可列的榜单，不硬塞。
            for wanted in ("Article", "BreadcrumbList"):
                if wanted not in types:
                    errors.append(f"{rel}：缺 {wanted}")
            for banned in ("Product", "Offer"):
                if banned in types:
                    errors.append(f"{rel}：指南页不应带 {banned} 结构化数据")
            if 'class="gd-table"' in text and "ItemList" not in types:
                errors.append(f"{rel}：有对比表但缺 ItemList 结构化数据")
            lists = [n for node in objects for n in _walk_type(node, "ItemList")]
            for lst in lists:
                errors += [f"{rel}：{msg}" for msg in _guide_itemlist_errors(lst)]
        elif "/category/" in rel or rel.startswith("category/") or rel in (
            "archive/index.html", "en/archive/index.html"
        ):
            for wanted in ("CollectionPage", "ItemList", "BreadcrumbList"):
                if wanted not in types:
                    errors.append(f"{rel}：缺 {wanted}")
            lists = [n for node in objects for n in _walk_type(node, "ItemList")]
            for lst in lists:
                if not isinstance(lst.get("itemListElement"), list) or not lst["itemListElement"]:
                    errors.append(f"{rel}：ItemList 的 itemListElement 为空")
        else:
            for wanted in ("WebSite", "ItemList"):
                if wanted not in types:
                    errors.append(f"{rel}：缺 {wanted}")

    errors += desc_date_issues(root)[0]
    return errors


def expected_howto(deals: list[dict], en_map: dict) -> dict[str, bool]:
    """哪些详情页应当带 HowTo：中文看 steps，英文看翻译（缺翻译时回退中文）。"""
    out: dict[str, bool] = {}
    for deal in deals:
        deal_id = deal["id"]
        out[f"d/{deal_id}/index.html"] = bool(deal.get("steps"))
        en_steps = en_map.get(deal_id, {}).get("steps") or deal.get("steps")
        out[f"en/d/{deal_id}/index.html"] = bool(en_steps)
    return out


# 需要花钱的两类门槛（与 build_site.PAID_COSTS 一致）
PAID_COSTS = ("需要充值", "需要交易量")


def expected_offer(deals: list[dict]) -> dict[str, str]:
    """每个详情页应有的报价形态：免费 / 试用 / 邀请类 → "free"，需要充值 / 交易量 → "paid"。"""
    out: dict[str, str] = {}
    for deal in deals:
        kind = "paid" if str(deal.get("cost") or "") in PAID_COSTS else "free"
        out[f"d/{deal['id']}/index.html"] = kind
        out[f"en/d/{deal['id']}/index.html"] = kind
    return out


def main() -> None:
    list_mode = "--list" in sys.argv
    deals = json.loads((ROOT / "data" / "deals.json").read_text(encoding="utf-8"))
    en_map = json.loads((ROOT / "data" / "deals_en.json").read_text(encoding="utf-8")) \
        if (ROOT / "data" / "deals_en.json").exists() else {}
    errors = check_jsonld(ROOT, expected_howto(deals, en_map), expected_offer(deals))
    if list_mode:
        for page in sorted(ROOT.glob("d/*/index.html"))[:1] + sorted(ROOT.glob("category/*/index.html"))[:1]:
            text = page.read_text(encoding="utf-8")
            kinds: set[str] = set()
            for raw in ld_blocks(text):
                try:
                    kinds |= _types(json.loads(raw))
                except json.JSONDecodeError:
                    kinds.add("（解析失败）")
            print(f"  {page.relative_to(ROOT).as_posix()}：{', '.join(sorted(kinds))}")
    date_warn = desc_date_issues(ROOT)[1]
    if date_warn:
        print(f"  ! 详情页描述里带日期（多为活动起止日，仅提示）：{len(date_warn)} 页，例 {date_warn[0]}")
    if errors:
        print(f"结构化数据体检未通过：{len(errors)} 个问题", file=sys.stderr)
        for line in errors[:40]:
            print("  · " + line, file=sys.stderr)
        raise SystemExit(1)
    total = len(list(ROOT.glob("d/*/index.html"))) + len(list(ROOT.glob("en/d/*/index.html")))
    cats = len(list(ROOT.glob("category/*/index.html"))) + len(list(ROOT.glob("en/category/*/index.html")))
    guides = len(list(ROOT.glob("guides/*/index.html"))) + len(list(ROOT.glob("en/guides/*/index.html")))
    print(
        f"JSON-LD 全部合法：{total} 个详情页（WebPage + Breadcrumb + HowTo，无 Product/Offer）、{cats} 个分类目录页、"
        f"{guides} 个常青指南页（Article + Breadcrumb）、2 个指南汇总页（CollectionPage + ItemList）、"
        f"2 个归档列表页、2 个首页"
    )


if __name__ == "__main__":
    main()
