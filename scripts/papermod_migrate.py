#!/usr/bin/env python3
"""content/guides/*.md（中英双语源）→ Hugo PaperMod 纯英文指南页（content/guides/<slug>.md）

一次性迁移脚本，2026-12-16。读的是 `origin/main` 里的原始 md（git show），不是工作区文件，
所以脚本可以重复跑、不会吃掉自己的产物。

转换规则（与 handoff 计划一致）：
- 头部只留英文：title_en / description_en / answer_en / read_note_en + date / verified / modified / category
- tag = 分类英文名（AI tools / Cloud / eSIM / Banking / Software），归档、标签页都靠它
- related_guides / related_guides_en → related（只留指南，不再有条目卡）
- deal: / deals: 整段丢掉（条目页在纯指南站不存在了）
- 正文里的 /en/d/<id>/ 与 /d/<id>/ 链接改纯文字（目标页已删除，留链接就是死链）
- /en/guides/<slug>/ → /guides/<slug>/
- `tool: esim-qr` → {{< tool-esim-qr >}} 短代码；`tool: game-toc` 连它上面那节空标题一起去掉
- 结尾「→ [details](/en/d/…)」这类跳条目的小尾巴直接去掉
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "guides"
REF = "origin/main"
# 2026-12-16 站长拍板：三篇“条目汇总型”里只删 bank-bonus-roundup-2026-12
# （它整篇是条目卡）；ai-startup-credits 与 aws-free-tier-extra-100-credits 保留，
# 里面的条目卡 / 限时促销卡按下面 DEAL_TAIL + DEAL_LINK 规则拆成纯文字。
EXCLUDE = {
    "bank-bonus-roundup-2026-12",     # 整篇条目卡
    "esim-activation-code-qr-code",   # 站长 2026-12-16「删了吧」：eSIM QR 工具整页下线
}

CAT_TAG = {
    "ai": "AI tools",
    "cloud": "Cloud",
    "esim": "eSIM",
    "bank": "Banking",
    "software": "Software",
    "crypto": "Crypto",
}

DEAL_LINK = re.compile(r"\[([^\]]*)\]\(/(?:en/)?d/[^)\s]*\)")
DEAL_TAIL = re.compile(r"\s*(?:→|->)\s*\[details\]\(/(?:en/)?d/[^)\s]*\)")
GUIDE_LINK = re.compile(r"\(/(?:en/)?guides/([^)\s]+)\)")
TOOL_ESIM = re.compile(r"(?m)^tool\s*[:：]\s*esim-qr\s*$")
TOOL_GAME = re.compile(r"(?m)^tool\s*[:：]\s*game-toc\s*$")


def git_show(path: str) -> str:
    return subprocess.run(
        ["git", "show", f"{REF}:{path}"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout


def list_guides() -> list[str]:
    out = subprocess.run(
        ["git", "ls-tree", "--name-only", f"{REF}", "content/guides/"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout.split()
    return [p for p in out if p.endswith(".md") and not p.endswith("README.md")]


def split_fm(text: str) -> tuple[dict, str]:
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        raise SystemExit("no front matter")
    return yaml.safe_load(m.group(1)) or {}, text[m.end():]


AD_MARK = "{{< ad >}}"


def insert_ads(text: str) -> str:
    """正文里插 2 个广告格（站长 2026-12-16 批准，照 MakeUseOf 的摆法）：
    第 1 格在导语 + 「先说结论」那一节之后，第 2 格在长文的中段（≥6 节才有），
    第 3 格由模板放在正文末尾、相关指南之前。首页与列表页不插。"""
    parts = re.split(r"(?m)^## ", text)
    intro, sections = parts[0], ["## " + p for p in parts[1:]]

    def join(chunks: list[str]) -> str:
        return "\n\n".join(c.strip("\n") for c in chunks if c.strip("\n"))

    if len(sections) >= 2:
        head, tail = sections[:1], sections[1:]
        blocks = [intro, *head, AD_MARK, *tail]
    else:
        blocks = [intro, AD_MARK, *sections]

    # 长文：在中段那节之前再插一格（跳过末尾的 Sources / Caveats / Related 三节）
    if len(sections) >= 6:
        mid = len(sections) // 2
        while mid > 2 and re.match(r"##\s+(Sources|Caveats|Related|FAQ)", sections[mid]):
            mid -= 1
        if mid >= 2:
            return _two_marks(intro, sections, mid)
    return join(blocks)


def _two_marks(intro: str, sections: list[str], mid: int) -> str:
    chunks = [intro, *sections[:1], AD_MARK, *sections[1:mid], AD_MARK, *sections[mid:]]
    return "\n\n".join(c.strip("\n") for c in chunks if c.strip("\n"))


def convert_body(body: str, slug: str) -> str:
    text = body.replace("\r\n", "\n")

    # 免费游戏日历：game-toc 是条目日期树，条目页删掉后这个目录没有目标了，
    # 连它上面那节标题一起收掉（正文自己的「按日期」小节还在下一节）。
    if TOOL_GAME.search(text):
        text = TOOL_GAME.sub("", text)
        text = re.sub(r"(?m)^## By date\s*\n\s*\n\s*$", "", text)

    # 条目链接：先收掉「→ details」小尾巴，再把手里的链接拆成纯文字
    text = DEAL_TAIL.sub("", text)
    text = DEAL_LINK.sub(lambda m: m.group(1), text)

    # 指南互链：去掉 /en/ 前缀
    text = GUIDE_LINK.sub(lambda m: f"(/guides/{m.group(1)})", text)

    # 指向已下线指南的链接（QR 工具页 / 汇总页）：拆成纯文字，不留死链
    for gone in EXCLUDE:
        text = re.sub(rf"\[([^\]]*)\]\(/guides/{re.escape(gone)}/\)", r"\1", text)

    # 其余 /en/ 站内链接（合规页等）
    text = re.sub(r"\(/en/(about|privacy|disclosure)/\)", r"(/\1/)", text)

    # 工具块
    text = TOOL_ESIM.sub("{{< tool-esim-qr >}}", text)

    # 收尾空白
    text = re.sub(r"[ \t]+$", "", text, flags=re.M)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    text = insert_ads(text)
    return text + "\n"


def norm_date(value: str) -> str:
    """2026-12-09 / 2026-12-09T06:34 / 2026-12-09T06:34+08:00 → Hugo 认得的写法
    （日期原样；带时间的补齐秒与时区，Hugo 只认 RFC3339）。"""
    v = (value or "").strip()
    m = re.fullmatch(r"(\d{4}-\d{2}-\d{2})", v)
    if m:
        return m.group(1)
    m = re.fullmatch(r"(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?(?:([+-]\d{2}:\d{2}))?", v)
    if m:
        sec = m.group(4) or "00"
        tz = m.group(5) or "+08:00"
        return f"{m.group(1)}T{m.group(2)}:{m.group(3)}:{sec}{tz}"
    return v


def build(slug: str, raw: str) -> tuple[str, dict]:
    fm, body_zh = split_fm(raw)
    body_en = (fm.get("body_en") or "").strip("\n")
    if not body_en:
        raise SystemExit(f"{slug}: 没有 body_en，纯英文站不能收")

    date = str(fm.get("date") or "")
    verified = str(fm.get("verified") or "") or date
    modified = str(fm.get("modified") or "") or verified

    related: list[str] = []
    for key in ("related_guides_en", "related_guides"):
        for item in fm.get(key) or []:
            # 已删除的条目汇总型指南、以及自己指自己，都不再出现在「相关指南」里
            if isinstance(item, str) and item not in related and item != slug and item not in EXCLUDE:
                related.append(item)

    meta = {
        "title": fm.get("title_en") or slug,
        "description": fm.get("description_en") or "",
        "date": norm_date(date),
        "lastmod": norm_date(modified),
        "verified": verified,
        "category": fm.get("category") or "",
        "tags": [CAT_TAG.get(str(fm.get("category") or ""), "Guides")],
        "answer": fm.get("answer_en") or "",
        "read_note": fm.get("read_note_en") or "",
        "related": related,
        # 旧英文站地址 /en/guides/<slug>/（已收录 53 条）→ 本站 /guides/<slug>/：
        # Hugo aliases 生成带 canonical + meta refresh 的跳转页，先顶住 404，Cloudflare 301 另做。
        "aliases": [f"/en/guides/{slug}/"],
    }
    header = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=10000).strip()
    # Hugo 只认裸日期 / RFC3339 字符串：'2026-12-09' 这种带引号的会被判 not a parsable date
    header = re.sub(
        r"^(date|lastmod): '([0-9]{4}-[0-9]{2}-[0-9]{2}(?:T[0-9:]+(?:[+-][0-9]{2}:[0-9]{2})?)?)'$",
        r"\1: \2",
        header,
        flags=re.M,
    )
    doc = f"---\n{header}\n---\n\n{convert_body(body_en, slug)}\n"
    return doc, meta


def main() -> int:
    paths = [p for p in list_guides() if Path(p).stem not in EXCLUDE]
    OUT.mkdir(parents=True, exist_ok=True)
    keep = {Path(p).stem for p in paths}
    # 上一轮写出来、这一轮不该存在的（例如后来追加删除的那三篇）
    for stale in OUT.glob("*.md"):
        if not stale.stem.startswith("_") and stale.stem not in keep:
            stale.unlink()
            print(f"删除 {stale.relative_to(ROOT)}")
    stats = []
    for path in paths:
        slug = Path(path).stem
        doc, meta = build(slug, git_show(path))
        (OUT / f"{slug}.md").write_text(doc, encoding="utf-8")
        stats.append((slug, meta["date"], len(doc)))
    print(f"写出 {len(stats)} 篇英文指南到 content/guides/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
