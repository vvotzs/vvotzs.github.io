#!/usr/bin/env python3
"""从 scripts/build_site.py 抽出**原样**的 AdSense 片段，生成 Hugo 站点用的静态片段文件。

站长原话「广告代码千万不能动」，所以这里不重写、不手抄：
- 用 ast 只取需要的那几个模块级定义（常量 + adsense_head / security_meta / ga_unit），
  按源码顺序 exec 一遍，再调用它们生成字符串；
- 输出 assets/ads/ads-head.html（<head> 里的同意默认值 + noga + loader + 防屏蔽 + CF beacon + CSP）
  与 assets/ads/ad-slot.html（一个广告格的 markup + window.__dhGa 那段注入脚本）；
- Hugo 侧只负责 {{ readFile }} 原样贴进页面，Go 模板不会碰里面的 JS 花括号。

跑法：python3 scripts/papermod_ads.py [--check]
  --check 只比对，不写文件（复核用）。
"""
from __future__ import annotations

import ast
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "scripts" / "build_site.py"
OUT_HEAD = ROOT / "assets" / "ads" / "ads-head.html"
OUT_SLOT = ROOT / "assets" / "ads" / "ad-slot.html"
OUT_CALL = ROOT / "assets" / "ads" / "ad-slot-call.html"

# 生成两份片段要用到的名字（它们内部引用到的常量由脚本自动补全）
SEEDS = ("adsense_head", "security_meta", "ga_unit", "GA_DEFAULT_SLOT", "_GA_PUSH_CALL_JS")

# 站长 2026-12-16「纯英文站」：广告片段里的中文注释与 console 文案全部换成英文，
# 逻辑、client、slot、ins 结构、consent 默认值、noga 开关一个字都不动。
# 只翻字符串字面量与删注释，不碰任何语句。
TRANSLATIONS = {
    # ads-head（noga / addebug 两段内联）—— 2026-12-16 站长令：addebug 的 console.info 调试广播已从
    # build_site.py 里删干净，旧的正文格尺寸实验开关整段也已删除，这里不再需要那几句的译文。
    # __dhGa 注入脚本
    " → is-ga-dead（整格收起）": " -> is-ga-dead (whole slot hidden)",
    " 已应用（格子 ": " applied (slot ",
    "15s loader 未完成": "15s loader not finished",
    "5s 无 data-ad-status": "5s with no data-ad-status",
    "injectAd 失败：ins 挂不上": "injectAd failed: cannot attach ins",
    "injectAd：建 ins slot=": "injectAd: created ins slot=",
    "onload 后 4s 无 data-ad-status": "4s after onload with no data-ad-status",
    "push 报错": "push error",
    "px / 格子 ": "px / slot ",
    "px → 收边距到 ": "px -> tightened to ",
    "px（广告照常展示）": "px (ad still shown)",
    "不收起（addebug 常显）：": "not hiding (addebug keeps it visible): ",
    "撤掉矮素材收边距：": "reverted short-creative tightening: ",
    "收起 is-ga-dead：": "hide is-ga-dead: ",
    "无 iframe": "no iframe",
    "矮素材：素材 ": "short creative: creative ",
    "空填充：filled 但素材高 ": "empty fill: filled but creative height ",
    "素材变高": "creative grew",
    "素材已出现但无状态 ": "creative present but no status ",
    "，整格收起": ", whole slot hidden",
    "）": ")",
}

CJK_RE = __import__("re").compile(r"[\u4e00-\u9fff\u3000-\u303f\uff01-\uff5e]")


def englishize(snippet: str) -> str:
    """删掉中文注释、把剩下的中文 console 文案换成英文；结果里不该再有中文。"""
    import re
    snippet = re.sub(r"/\*.*?\*/", "", snippet, flags=re.S)
    for zh, en in sorted(TRANSLATIONS.items(), key=lambda kv: -len(kv[0])):
        snippet = snippet.replace(zh, en)
    left = CJK_RE.findall(snippet)
    if left:
        raise SystemExit(f"广告片段里仍有中文：{''.join(dict.fromkeys(left))[:60]}")
    return snippet


def _name_of(node: ast.stmt) -> str | None:
    if isinstance(node, ast.FunctionDef):
        return node.name
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        return node.targets[0].id
    if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
        return node.target.id
    return None


def collect(tree: ast.Module) -> list[ast.stmt]:
    """按源码顺序返回需要的模块级定义，递归补上它们引用到的名字。"""
    by_name: dict[str, ast.stmt] = {}
    for node in tree.body:
        name = _name_of(node)
        if name:
            by_name[name] = node

    wanted: set[str] = set()
    queue = list(SEEDS)
    while queue:
        name = queue.pop()
        if name in wanted or name not in by_name:
            continue
        wanted.add(name)
        for sub in ast.walk(by_name[name]):
            if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load) and sub.id in by_name:
                queue.append(sub.id)

    return [node for node in tree.body if _name_of(node) in wanted]


def build() -> tuple[str, str, str]:
    src = SRC.read_text(encoding="utf-8")
    nodes = collect(ast.parse(src))
    ns: dict[str, object] = {"__name__": "build_site_proxy", "html": html, "re": re}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(SRC), "exec"), ns)  # noqa: S102

    head = str(ns["adsense_head"]()) + "\n" + str(ns["security_meta"]())
    slot_inner = str(ns["ga_unit"]({"google": ns["GA_DEFAULT_SLOT"]}, True))
    slot = f'<aside class="ga-slot" aria-label="Advertisements">{slot_inner}</aside>'

    # 同一页第二个及以后的广告格：只自调用，不重复整段 __dhGa 定义（旧站 dedupe_ga_push 的同一做法）。
    # 广告位 / 标签 / 脚本尾巴与 ga_unit() 逐字一致，只是把 define 换成 _GA_PUSH_CALL_JS。
    call_js = str(ns["_GA_PUSH_CALL_JS"])
    call = (f'<aside class="ga-slot" aria-label="Advertisements">'
            f'<span class="ga-tag">Advertisements</span>'
            f'<div class="ga-box" data-ga-client="{ns["GA_CLIENT"]}" data-ga-slot="{ns["GA_DEFAULT_SLOT"]}"></div>'
            f'<script>{call_js}</script></aside>')
    # 2026-12-31 站长令：注释广告代码。loader/防屏蔽/广告格整段 HTML 注释（可恢复），
    # noga/consent/CSP/CF beacon 不是广告投放代码，保留。
    head_lines = []
    for line in head.strip().split("\n"):
        if "pagead2.googlesyndication.com/pagead/js/adsbygoogle.js" in line or "fundingchoicesmessages.google.com/i/" in line or "googlefcPresent" in line:
            line = "<!-- ad code commented out 2026-12-31: " + line + " -->"
        head_lines.append(line)
    head = "\n".join(head_lines)
    slot = "<!-- ad code commented out 2026-12-31: " + slot.strip() + " -->"
    call = "<!-- ad code commented out 2026-12-31: " + call.strip() + " -->"
    return (englishize(head.strip()) + "\n",
            englishize(slot.strip()) + "\n",
            englishize(call.strip()) + "\n")


def main() -> int:
    head, slot, call = build()
    if "--check" in sys.argv:
        ok = (OUT_HEAD.exists() and OUT_HEAD.read_text(encoding="utf-8") == head
              and OUT_SLOT.exists() and OUT_SLOT.read_text(encoding="utf-8") == slot
              and OUT_CALL.exists() and OUT_CALL.read_text(encoding="utf-8") == call)
        print("OK: 片段与 build_site.py 一致" if ok else "MISMATCH: 片段文件与 build_site.py 不一致，请重跑生成")
        return 0 if ok else 1
    OUT_HEAD.parent.mkdir(parents=True, exist_ok=True)
    OUT_HEAD.write_text(head, encoding="utf-8")
    OUT_SLOT.write_text(slot, encoding="utf-8")
    OUT_CALL.write_text(call, encoding="utf-8")
    print(f"写出 {OUT_HEAD.relative_to(ROOT)}（{len(head)} 字节）、{OUT_SLOT.relative_to(ROOT)}（{len(slot)} 字节）"
          f"与 {OUT_CALL.relative_to(ROOT)}（{len(call)} 字节）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
