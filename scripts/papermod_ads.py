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
    return head.strip() + "\n", slot.strip() + "\n", call.strip() + "\n"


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
