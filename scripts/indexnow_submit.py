#!/usr/bin/env python3
"""羊毛情报局 — IndexNow 提交（Bing 等）。

按站点自己的 sitemap 分片取全部 URL，过滤掉不该推的地址后分批 POST 给
`https://api.indexnow.org/indexnow`，并打印每批的 HTTP 状态码。

    python3 scripts/indexnow_submit.py                # 推全站（按 sitemap 分片）
    python3 scripts/indexnow_submit.py --dry-run      # 只统计 / 列出前几条，不发请求
    python3 scripts/indexnow_submit.py --urls u1 u2   # 只推指定 URL（相对或绝对都行）
    python3 scripts/indexnow_submit.py --endpoint https://www.bing.com/indexnow  # 换端点（Bing 自家入口）

规则：
  · `/404.html` 带 noindex，推它只会让搜索引擎多抓一遍无效页，永远排除；
  · 任何以 `indexnow-` 开头的临时 JSON / 非站点路径一律跳过；
  · IndexNow 单次请求上限 10,000 条，这里按 1,000 条一批，稳妥且便于看状态码。
"""
from __future__ import annotations

import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://bricksub.com"
KEY = "e4ecde03aa1a475c932d455016e9b95b"
ENDPOINT = "https://api.indexnow.org/indexnow"
BATCH = 1000

_LOC_RE = re.compile(r"<loc>\s*(.*?)\s*</loc>", re.S)


def sitemap_urls() -> list[str]:
    """按 sitemap 索引列出的分片读取全部 <loc>（不含索引自身的那几行）。"""
    out: list[str] = []
    index = ROOT / "sitemap.xml"
    shards: list[Path] = []
    if index.exists():
        for loc in _LOC_RE.findall(index.read_text(encoding="utf-8")):
            name = loc.rstrip("/").rsplit("/", 1)[-1]
            p = ROOT / name
            if name.endswith(".xml") and p.exists():
                shards.append(p)
    if not shards:
        shards = sorted(ROOT.glob("sitemap-[0-9]*.xml"))
    for shard in shards:
        out += _LOC_RE.findall(shard.read_text(encoding="utf-8"))
    return out


def clean(urls: list[str]) -> list[str]:
    seen: set[str] = set()
    keep: list[str] = []
    for u in urls:
        u = u.strip()
        if not u:
            continue
        if u.startswith("/"):
            u = SITE + u
        if not u.startswith(("https://bricksub.com/", "http://bricksub.com/", "https://www.bricksub.com/")):
            continue
        path = re.sub(r"^https?://[^/]+", "", u)
        if path.startswith("/404") or "indexnow-" in path:
            continue
        if u in seen:
            continue
        seen.add(u)
        keep.append(u)
    return keep


def submit(urls: list[str], endpoint: str = ENDPOINT) -> int:
    fails = 0
    for i in range(0, len(urls), BATCH):
        chunk = urls[i:i + BATCH]
        body = json.dumps(
            {
                "host": "bricksub.com",
                "key": KEY,
                "keyLocation": f"{SITE}/{KEY}.txt",
                "urlList": chunk,
            },
            ensure_ascii=False,
        ).encode()
        req = urllib.request.Request(
            endpoint, data=body, method="POST",
            headers={"Content-Type": "application/json; charset=utf-8"},
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                code = resp.status
        except urllib.error.HTTPError as exc:  # 200/202 之外都算失败
            code = exc.code
        except Exception as exc:  # 网络问题
            print(f"  批次 {i // BATCH + 1}：请求失败 {exc}")
            fails += 1
            continue
        ok = code in (200, 202)
        if not ok:
            fails += 1
        print(f"  批次 {i // BATCH + 1}：{len(chunk)} 条 → HTTP {code}{'' if ok else '（失败）'}")
    return fails


def main() -> None:
    args = sys.argv[1:]
    dry = "--dry-run" in args
    endpoint = ENDPOINT
    if "--endpoint" in args:
        endpoint = args[args.index("--endpoint") + 1]
    if "--urls" in args:
        raw = args[args.index("--urls") + 1:]
    else:
        raw = sitemap_urls()
    urls = clean(raw)
    print(f"待提交 {len(urls)} 个 URL（已排除 /404.html 与临时文件）")
    if dry:
        for u in urls[:10]:
            print("  " + u)
        return
    fails = submit(urls, endpoint)
    print("全部提交成功" if not fails else f"{fails} 个批次失败")
    if fails:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
