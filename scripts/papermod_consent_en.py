#!/usr/bin/env python3
"""consent.min.js 的英文版。

原文件是中英成对的（按 <html data-lang> 选文案）；纯英文站不需要中文那一半，
站长要求「全站一个中文都不能有」，所以留下 en 字典、删掉 zh 字典，并把面板里的
「隐私政策」链接从 /en/privacy/ 指到 /privacy/（新站只有一份合规页）。

只做这两处字符串改动，逻辑一行没动；不剥注释（早期版本剥注释会弄坏 JS 里的正则字面量）。
跑法：python3 scripts/papermod_consent_en.py
源文件：assets/js/consent.js 编译产物 static/assets/js/consent.min.js
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DST = ROOT / "static" / "assets" / "js" / "consent.min.js"
CJK = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff01-\uff5e]")


def main() -> int:
    if not DST.exists():
        print("缺少 static/assets/js/consent.min.js", file=sys.stderr)
        return 1
    t = DST.read_text(encoding="utf-8")
    i = t.find("zh:{")
    if i >= 0:
        j, depth = i + 3, 0
        while j < len(t):
            c = t[j]
            if c in "\"'":
                q = c
                j += 1
                while j < len(t) and t[j] != q:
                    if t[j] == "\\":
                        j += 1
                    j += 1
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        end = j + 1
        if end < len(t) and t[end] == ",":
            end += 1
        t = t[:i] + t[end:]
    t = t.replace('PRIVACY_HREF=(LANG==="en"?"/en":"")+"/privacy/";', 'PRIVACY_HREF="/privacy/";')
    # 纯英文站：不留「回退到中文」的分支（Hark 2026-12-16 建议写死）
    t = t.replace('LANG=root.getAttribute("data-lang")==="en"?"en":"zh";', 'LANG="en";')
    left = CJK.findall(t)
    if left:
        print(f"仍有中文字符 {len(left)} 个", file=sys.stderr)
        return 1
    DST.write_text(t, encoding="utf-8")
    print(f"OK：{DST.relative_to(ROOT)} 只留 en 字典，无中文（{len(t)} 字节）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
