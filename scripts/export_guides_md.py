"""一次性：把 i18n.py 里 30 篇手写指南（GUIDE_* 字典）导出成 content/guides/<slug>.md（2026-12-07）。

站长拍板「统一是最小的代价适配 CMS」：内容只映射到 md_guides.py 已支持的 Markdown 写法，
中文正文与 body_en 由同一份结构生成，保证 md_guides._same_shape 通过（英文页不会被悄悄丢掉）。
映射规则（每条在 --report 里逐篇列出）：
  · answer 结论表：在「先说结论」「常见问题」节里写成全粗体清单（md_guides._answerize 还原成结论表）；
    其他节里的结论表 → 粗体清单
  · table 对照表 → 说明一段 + 粗体清单（第一列粗体，有条目 id 的链到详情页；其余各列「列名：值」用「；」连）
  · sponsor 推广按钮 → 来源式链接项 - [按钮文字](链接)：说明
  · quote 客服对话 → 提示框
  · steps 里的 say（原话）→ 接在该步文字后
  · 节导语 lead → 节首普通段落；节的 key / short / jump 不保留（锚点改 sec-s<n>，目录全部列出）
  · links 的 kicker 小字、table 的来源列不保留
  · 榜单式两篇（free-esim-trials / free-ai-api-credits）：对比表 → 一节粗体清单；items → 粗体清单
    「- **[品牌](/d/id/)**：额度，门槛」；changes → 粗体清单；caveats → 提示框一节；count_note 丢弃
用法：python3 scripts/export_guides_md.py [--write] [--report]
只能在并入前的代码上跑（GUIDE_* 字典已从 i18n.py 删除；需要时 git checkout 42203865cf -- scripts/i18n.py scripts/build_site.py scripts/common.py）。
"""
from __future__ import annotations

import sys as _sys

if __name__ == "__main__" and "--legacy" not in _sys.argv:
    raise SystemExit("export_guides_md.py 是 2026-12-07 的一次性迁移脚本，当前代码上已不能运行；"
                     "确需在旧版本上重跑请加 --legacy（见文件开头说明）。")

import json
import re
import sys
from pathlib import Path

sys.argv, _ARGS = sys.argv[:1], sys.argv[1:]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_site as B  # noqa: E402
import md_guides as M  # noqa: E402
from i18n import U as UI  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "guides"
DEALS = {d["id"]: d for d in json.loads((ROOT / "data" / "deals.json").read_text())}
DEALS_EN = json.loads((ROOT / "data" / "deals_en.json").read_text())

ROLE_H2 = {
    "faq": ("常见问题", "FAQ"),
    "caution": ("提醒与待核实", "Caveats and open questions"),
    "sources": ("来源与参考", "Sources"),
    "related": ("站内相关", "Related on this site"),
}
SEP = ("：", ": ")
JOIN = ("；", "; ")


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip()


def flat(t: str, lang: int) -> str:
    """一个字段内的 \\n\\n 分段并成一段（Markdown 的列表项 / 提示框只能一段）。"""
    return re.sub(r"\s*\n+\s*", "" if lang == 0 else " ", t).strip()


def esc(t: str) -> str:
    return re.sub(r"([\\*_`\[\]])", r"\\\1", t)


def esc_line(t: str) -> str:
    t = esc(t)
    if re.match(r"^[-+>#!]", t):
        t = "\\" + t
    m = re.match(r"^(\d+)([.)])", t)
    if m:
        t = m.group(1) + "\\" + t[len(m.group(1)):]
    return t


def href_ok(h: str) -> str:
    return h.replace(" ", "%20").replace("(", "%28").replace(")", "%29")


class Log:
    def __init__(self):
        self.items: dict[str, list[str]] = {}

    def add(self, slug, msg):
        lst = self.items.setdefault(slug, [])
        if msg not in lst:
            lst.append(msg)


LOG = Log()


def brand_of(item: dict, did: str) -> tuple[str, str]:
    if item.get("brand"):
        return tuple(item["brand"])
    d = DEALS.get(did, {})
    zh = B.brand_name(d, DEALS_EN.get(did, {}), False)
    en = B.brand_name(d, DEALS_EN.get(did, {}), True)
    return zh, en


# ---------------------------------------------------------------- 结构：节 = (h2 对, [块])
# 块：("p", 对) / ("list", [(b对, text对, id)]) / ("steps", [对]) / ("tip", warn, 标题对, 文字对)
#     ("links", [(kind, target, 标题对, 说明对)]) kind ∈ deal / guide / ref / ("img", src, 说明对)
def conv_block(slug: str, b: dict, sec_role: str) -> list[tuple]:
    t = b["t"]
    P = lambda pair: (pair[0], pair[1])  # noqa: E731
    if t == "p":
        z, e_ = B._gd_paras(b["text"][0]), B._gd_paras(b["text"][1])
        if len(z) == len(e_):
            return [("p", (a, c)) for a, c in zip(z, e_)]
        LOG.add(slug, "段落的中英分段数不同，合成一段")
        return [("p", (flat(b["text"][0], 0), flat(b["text"][1], 1)))]
    if t == "answer":
        if sec_role not in ("answer", "faq"):
            LOG.add(slug, "正文节里的结论表 → 粗体清单")
        return [("list", [(P(r["k"]), P(r["v"]), None) for r in b["rows"]])]
    if t == "list":
        return [("list", [(P(it["b"]), P(it["text"]), it.get("id")) for it in b["items"]])]
    if t == "steps":
        out = []
        for it in b["items"]:
            z, e_ = it["text"]
            if it.get("say"):
                LOG.add(slug, "步骤里的客服原话（say）接在该步文字后")
                z, e_ = f"{z}「{it['say'][0]}」", f'{e_} "{it["say"][1]}"'
            out.append((z, e_))
        return [("steps", out)]
    if t == "tip":
        return [("tip", b.get("icon") == "warn", P(b["title"]), P(b["text"]))]
    if t == "quote":
        LOG.add(slug, "客服对话（quote）→ 提示框")
        z = " ".join(f"{'我' if m.get('who') == 'me' else '客服'}：{m['en']}（{m['zh']}）" for m in b["msgs"])
        e_ = " ".join(f"{'Me' if m.get('who') == 'me' else 'Support'}: {m['en']}" for m in b["msgs"])
        return [("tip", False, P(b["caption"]), (z, e_))]
    if t == "sponsor":
        LOG.add(slug, "推广按钮（sponsor）→ 链接项「- [按钮文字](链接)：说明」（失去 aff 标签与 rel=sponsored）")
        return [("links", [("ref", b["href"], P(b["label"]), P(b["note"]))])]
    if t == "links":
        items = []
        for it in b["items"]:
            if it.get("kicker") and it["kicker"][0]:
                LOG.add(slug, "站内链接卡片的小字（kicker）不保留")
            if it["kind"] == "deal":
                items.append(("deal", it["id"], P(it["title"]), P(it.get("desc") or ("", ""))))
            elif it["kind"] == "guide":
                items.append(("guide", it["slug"], P(it["title"]), P(it.get("desc") or ("", ""))))
            else:
                raise SystemExit(f"{slug}: links kind {it['kind']} 未处理")
        return [("links", items)]
    if t == "refs":
        items = []
        for it in b["items"]:
            if it.get("kicker") and it["kicker"][0]:
                LOG.add(slug, "来源链接的小字（kicker）不保留")
            h = it["href"]
            items.append(("ref", h if isinstance(h, str) else h[0], P(it["title"]), P(it.get("desc") or ("", ""))))
        return [("links", items)]
    if t == "table":
        LOG.add(slug, "对照表（table）→ 说明段 + 粗体清单（列名：值，用「；」连；来源列不保留）")
        head = b["head"]
        rows = []
        for r in b["rows"]:
            cells = [(head[1], r["value"]), (head[2], r["gate"]), (head[3], r["region"])]
            z = JOIN[0].join(f"{h[0]}{SEP[0]}{v[0]}" for h, v in cells if v and v[0])
            e_ = JOIN[1].join(f"{h[1]}{SEP[1]}{v[1]}" for h, v in cells if v and v[1])
            rows.append((P(r["name"]), (z, e_), r.get("id")))
        out = []
        if b.get("caption"):
            out.append(("p", P(b["caption"])))
        out.append(("list", rows))
        return out
    if t == "img":
        if tuple(b["alt"]) != tuple(b["caption"]):
            LOG.add(slug, "插图的替代文字改用图片说明（Markdown 只有一处文字）")
        return [("img", b["src"], P(b["caption"] if b["caption"][0] else b["alt"]))]
    raise SystemExit(f"{slug}: 未知块 {t}")


def sec_role(key: str) -> str:
    return B.PROSE_GUIDE_ROLES.get(key, "body")


def prose_sections(slug: str, g: dict) -> list[tuple]:
    secs = []
    for sec in g["sections"]:
        role = sec_role(str(sec["key"]))
        if sec.get("jump") is False and role == "body":
            LOG.add(slug, "原本不进目录的正文节（jump=False）现在进目录")
        if role == "answer" and not sec["h2"][0].startswith("先说结论"):
            LOG.add(slug, f"结论节「{sec['h2'][0]}」不以「先说结论」开头 → 按正文节渲染，结论表 → 粗体清单")
            role = "body"
        h2 = ROLE_H2.get(role, tuple(sec["h2"]))
        if role == "answer" and not h2[1].startswith("The short answer"):
            h2 = (h2[0], h2[1])
        blocks = []
        if sec.get("lead"):
            LOG.add(slug, "节导语（sec lead，灰色小字）→ 节首普通段落")
            blocks.append(("p", tuple(sec["lead"])))
        for b in sec.get("blocks", []):
            blocks += conv_block(slug, b, role)
        secs.append((role, h2, blocks))
    return secs


def legacy_sections(slug: str, g: dict) -> list[tuple]:
    LOG.add(slug, "榜单式旧版式 → 文章式（对比表、条目清单、近期变动、底部提醒全部改成标准块）")
    secs = []
    tb = g["table"]
    rows = []
    for r in tb["rows"]:
        d = DEALS[r["id"]]
        head = tb["head"]
        if tb.get("region"):
            reg = tuple(r["region"]) if r.get("region") else ("—", "—")
        else:
            cn = d.get("cn_usable")
            k = "gd_cn_ended" if d["id"] == "firsty-free-esim-global" else (
                "gd_cn" if cn is True else "gd_cn_no" if cn is False else "")
            reg = tuple(UI[k]) if k else ("—", "—")
            if reg[0].startswith(head[3][0]) and len(reg[0]) > len(head[3][0]):
                reg = (reg[0][len(head[3][0]):], reg[1])
        cells = [(head[1], tuple(r["value"])), (head[2], tuple(r["gate"])), (head[3], reg), (head[4], tuple(r["life"]))]
        z = JOIN[0].join(f"{h[0]}{SEP[0]}{v[0]}" for h, v in cells)
        e_ = JOIN[1].join(f"{h[1]}{SEP[1]}{v[1]}" for h, v in cells)
        rows.append((brand_of(r, r["id"]), (z, e_), r["id"]))
    secs.append(("body", tuple(tb["h2"]), [("p", tuple(tb["lead"])), ("p", tuple(tb["caption"])), ("list", rows)]))
    for sec in g["sections"]:
        key = str(sec["key"])
        role = sec_role(key)
        blocks = []
        if sec.get("lead"):
            blocks.append(("p", tuple(sec["lead"])))
        if sec.get("type") == "prose":
            for b in sec["blocks"]:
                blocks += conv_block(slug, b, role)
        elif key == "changes":
            items = []
            for c in sec["changes"]:
                items.append(((f"{c['when']} {c['label'][0]}", f"{c['when']} {c['label'][1]}"),
                              tuple(c["text"]), c["id"]))
            blocks.append(("list", items))
        else:
            items = []
            for it in sec["items"]:
                bz, be = brand_of(it, it["id"])
                items.append(((bz, be), (f"{it['value'][0]}，{it['gate'][0]}", f"{it['value'][1]}, {it['gate'][1]}"), it["id"]))
            blocks.append(("list", items))
        secs.append((role, ROLE_H2.get(role, tuple(sec["h2"])), blocks))
    cav = g.get("caveats")
    if cav:
        blocks = [("tip", c["icon"] == "warn", tuple(c["t"]), tuple(c["b"])) for c in cav["items"]]
        secs.append(("caution", ROLE_H2["caution"], blocks))
    return secs


# ---------------------------------------------------------------- 写 Markdown
def md_lines(secs, lead, lang: int) -> list[str]:
    out = [esc_line(flat(lead[lang], lang)), ""]
    for role, h2, blocks in secs:
        out += [f"## {h2[lang]}", ""]
        for b in blocks:
            k = b[0]
            if k == "p":
                out.append(esc_line(flat(b[1][lang], lang)))
            elif k == "list":
                for bp, tp, did in b[1]:
                    bt = flat(bp[lang], lang).rstrip("：:").rstrip()
                    tx = esc(flat(tp[lang], lang))
                    if bt:
                        lab = f"[{esc(bt)}]({'/en' if lang else ''}/d/{did}/)" if did else esc(bt)
                        out.append(f"- **{lab}**{SEP[lang]}{tx}" if tx else f"- **{lab}**")
                    else:
                        out.append(f"- {tx}")
            elif k == "steps":
                out += [f"{i}. {esc(flat(s[lang], lang))}" for i, s in enumerate(b[1], 1)]
            elif k == "tip":
                _, warn, tt, tx = b
                out.append("> [!WARNING]" if warn else "> [!NOTE]")
                ti = flat(tt[lang], lang)
                body = esc(flat(tx[lang], lang))
                out.append(f"> **{esc(ti)}**{SEP[lang]}{body}" if ti else f"> {body}")
            elif k == "links":
                for kind, target, tt, dd in b[1]:
                    pre = "/en" if lang else ""
                    href = {"deal": f"{pre}/d/{target}/", "guide": f"{pre}/guides/{target}/"}.get(kind) or href_ok(target)
                    d = esc(flat(dd[lang], lang))
                    if d[:1] in (":", "-"):  # 说明本身以 : / - 开头（如 :free 模型）：转义，免得被当成分隔符吃掉
                        d = "\\" + d
                    out.append(f"- [{esc(flat(tt[lang], lang))}]({href})" + (f"{SEP[lang]}{d}" if d else ""))
            elif k == "img":
                out.append(f"![{esc(flat(b[2][lang], lang))}]({b[1]})")
            out.append("")
    while out and not out[-1]:
        out.pop()
    return out


def q(v: str) -> str:
    return json.dumps(v, ensure_ascii=False)


def export(slug: str, g: dict) -> tuple[str, dict]:
    legacy = g.get("layout") != "prose"
    secs = legacy_sections(slug, g) if legacy else prose_sections(slug, g)
    published, verified, _ = B.guide_dates(g, DEALS, B.today_local().isoformat())
    if not g.get("published"):
        LOG.add(slug, f"发布日没写，按站内口径记 {published}")
    if legacy:
        LOG.add(slug, f"最后核验日由「引用条目最新核验日」改成固定值 {verified}")
    cat = g.get("cat") or "esim"
    crumb = tuple(g["crumb"]) if g.get("crumb") else tuple(UI["gd_crumb"])
    lead = (flat(g["lead"][0], 0), flat(g["lead"][1], 1))
    if "\n" in g["lead"][0] or "\n" in g["lead"][1]:
        LOG.add(slug, "导语原分两段，合成一段")
    if g.get("end"):
        LOG.add(slug, f"限时收尾字段 end/ended_t/ended_b（{g['end']} 后自动挂「活动已结束」提示）不保留")
    cta = (g.get("cta") or {}).get("main") or (g.get("cta") or {}).get("cat")
    if cta and tuple(cta) != (f"看全部{M.CAT_ZH[cat]}优惠", f"All {M.CAT_EN[cat]} deals"):
        LOG.add(slug, f"页底按钮文案「{cta[0]}」→ 统一的「看全部{M.CAT_ZH[cat]}优惠」")
    if g.get("about") and tuple(g["about"]) != tuple(g["h1"]):
        LOG.add(slug, "JSON-LD about 改用标题")
    fm = {
        "title": g["h1"][0], "url": slug, "description": g["desc"][0], "category": cat,
        "kicker": g["card"]["kicker"][0], "crumb": crumb[0], "date": published, "verified": verified,
        "modified": (g.get("modified") if str(g.get("modified") or "") > verified else ""),
        "draft": False, "seo_title": g["seo_title"][0], "topic": g["topic"][0],
        "card_title": g["card"]["title"][0], "card_desc": g["card"]["desc"][0],
        "read_note": (g.get("read_note") or ("", ""))[0],
        "title_en": g["h1"][1], "description_en": g["desc"][1], "kicker_en": g["card"]["kicker"][1],
        "crumb_en": crumb[1], "seo_title_en": g["seo_title"][1], "topic_en": g["topic"][1],
        "card_title_en": g["card"]["title"][1], "card_desc_en": g["card"]["desc"][1],
        "read_note_en": (g.get("read_note") or ("", ""))[1],
    }
    head = ["---"]
    for k, v in fm.items():
        if v == "" or v is None:
            continue
        if k in ("date", "verified", "modified"):
            head.append(f"{k}: {v}")
        elif isinstance(v, bool):
            head.append(f"{k}: {'true' if v else 'false'}")
        elif k in ("category", "url"):
            head.append(f"{k}: {v}")
        else:
            head.append(f"{k}: {q(v)}")
    head.append("body_en: |")
    head += [("  " + ln) if ln else "" for ln in md_lines(secs, lead, 1)]
    head.append("---")
    text = "\n".join(head) + "\n" + "\n".join(md_lines(secs, lead, 0)) + "\n"
    expect = {"fm": fm, "lead": lead, "secs": secs, "published": published, "verified": verified}
    return text, expect


# ---------------------------------------------------------------- 核对：md_guides 读回来与预期逐字段一致
def check(slug: str, path: Path, ex: dict) -> list[str]:
    M._CACHE = None
    g = M.load_one(path, DEALS)
    errs = []
    if not g:
        return ["load_one 返回空"]
    if g["zh_only"]:
        errs.append("英文页被丢弃（_same_shape 不通过）")
    fm = ex["fm"]
    want = {
        "h1": (fm["title"], fm["title_en"]), "seo_title": (fm["seo_title"], fm["seo_title_en"]),
        "desc": (fm["description"], fm["description_en"]), "crumb": (fm["crumb"], fm["crumb_en"]),
        "topic": (fm["topic"], fm["topic_en"]), "lead": tuple(norm(x) for x in ex["lead"]),
    }
    if fm["read_note"]:
        want["read_note"] = (fm["read_note"], fm["read_note_en"])
    for k, v in want.items():
        if tuple(g[k]) != tuple(v):
            errs.append(f"{k}: {g[k]} != {v}")
    card = g["card"]
    if tuple(card["title"]) != (fm["card_title"], fm["card_title_en"]) or tuple(card["desc"]) != (fm["card_desc"], fm["card_desc_en"]) \
            or tuple(card["kicker"]) != (fm["kicker"], fm["kicker_en"]):
        errs.append(f"card: {card}")
    want_mod = max(ex["verified"], fm["modified"] or "")
    if g["published"] != ex["published"] or g["verified"] != ex["verified"] or g["modified"] != want_mod:
        errs.append(f"dates {g['published']} {g['verified']} {g['modified']}")
    got = g["sections"]
    if len(got) != len(ex["secs"]):
        errs.append(f"节数 {len(got)} != {len(ex['secs'])}: {[s['key'] for s in got]}")
        return errs
    for gs, (role, h2, blocks) in zip(got, ex["secs"]):
        r = B.PROSE_GUIDE_ROLES.get(gs["key"], "body")
        if r != role:
            errs.append(f"节「{h2[0]}」角色 {r} != {role}")
        if role in ("body", "answer") and tuple(gs["h2"]) != tuple(norm(x) for x in h2):
            errs.append(f"h2 {gs['h2']} != {h2}")
        exp = []
        for b in blocks:
            exp += expect_blocks(b, role)
        if len(exp) != len(gs["blocks"]):
            errs.append(f"节「{h2[0]}」块数 {[b['t'] for b in gs['blocks']]} != {[x[0] for x in exp]}")
            continue
        for gb, eb in zip(gs["blocks"], exp):
            d = cmp_block(gb, eb)
            if d:
                errs.append(f"节「{h2[0]}」{d}")
    return errs


def NP(p, lang_flat=True):
    return (norm(flat(p[0], 0)), norm(flat(p[1], 1)))


def expect_blocks(b, role):
    k = b[0]
    if k == "p":
        return [("p", NP(b[1]))]
    if k == "list":
        rows = [(tuple(x.rstrip("：:").rstrip() for x in NP(bp)), NP(tp), did) for bp, tp, did in b[1]]
        if role in ("answer", "faq") and all(r[0][0] for r in rows):
            return [("answer", rows)]
        return [("list", rows)]
    if k == "steps":
        return [("steps", [NP(s) for s in b[1]])]
    if k == "tip":
        return [("tip", b[1], NP(b[2]), NP(b[3]))]
    if k == "links":
        site = [x for x in b[1] if x[0] in ("deal", "guide")]
        refs = [x for x in b[1] if x[0] == "ref"]
        out = []
        if site:
            out.append(("links", [(x[0], x[1], NP(x[2])) for x in site]))
        if refs:
            out.append(("refs", [(x[1], NP(x[2]), NP(x[3])) for x in refs]))
        return out
    if k == "img":
        return [("img", b[1], NP(b[2]))]
    raise ValueError(k)


def cmp_block(gb, eb):
    if gb["t"] != eb[0]:
        return f"块类型 {gb['t']} != {eb[0]}"
    t = eb[0]
    if t == "p" and tuple(gb["text"]) != eb[1]:
        return f"p {gb['text']} != {eb[1]}"
    if t in ("list", "answer"):
        items = gb["items"] if t == "list" else [{"b": r["k"], "text": r["v"]} for r in gb["rows"]]
        if t == "answer":
            pass
        for it, (bp, tp, did) in zip(items, eb[1]):
            gbp = tuple(x.rstrip("：:").rstrip() for x in it["b"])
            if gbp != bp or tuple(it["text"]) != tp:
                return f"{t} 项 {it['b']}/{it['text']} != {bp}/{tp}"
            if t == "list" and (it.get("id") or None) != (did if did in DEALS else None):
                return f"list id {it.get('id')} != {did}"
        if len(items) != len(eb[1]):
            return f"{t} 条数"
    if t == "steps" and [tuple(x["text"]) for x in gb["items"]] != eb[1]:
        return f"steps {gb['items']} != {eb[1]}"
    if t == "tip":
        if (gb["icon"] == "warn") != eb[1] or tuple(gb["title"]) != eb[2] or tuple(gb["text"]) != eb[3]:
            return f"tip {gb} != {eb}"
    if t == "links":
        got = [(it["kind"], it.get("id") or it.get("slug"), tuple(it["title"])) for it in gb["items"]]
        if got != eb[1]:
            return f"links {got} != {eb[1]}"
    if t == "refs":
        got = [(it["href"][0], tuple(it["title"]), tuple(it["desc"])) for it in gb["items"]]
        want = [(href_ok(h), tt, dd) for h, tt, dd in eb[1]]
        if got != want:
            return f"refs {got} != {want}"
    if t == "img":
        if gb["src"] != eb[1] or tuple(gb["caption"]) != eb[2]:
            return f"img {gb} != {eb}"
    return ""


def main():
    write = "--write" in _ARGS
    hand = {s: g for s, g in B.GUIDES.items() if g.get("source") != "md"}
    bad = 0
    for slug, g in hand.items():
        text, ex = export(slug, g)
        path = OUT / f"{slug}.md"
        tmp = Path("/tmp") / f"{slug}.md"
        tmp.write_text(text, encoding="utf-8")
        errs = check(slug, tmp, ex)
        if errs:
            bad += 1
            print(f"✗ {slug}")
            for x in errs[:8]:
                print("   ", x[:6000])
        elif write:
            path.write_text(text, encoding="utf-8")
        # 图片尺寸核对
        for _, _, blocks in ex["secs"]:
            for b in blocks:
                if b[0] == "img":
                    pass
    if "--report" in _ARGS:
        for slug in hand:
            print(f"## {slug}")
            for m in LOG.items.get(slug, []):
                print(f"  - {m}")
    print(f"{len(hand)} 篇，{bad} 篇核对不通过" + ("" if write else "（未写文件，加 --write 写入）"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
