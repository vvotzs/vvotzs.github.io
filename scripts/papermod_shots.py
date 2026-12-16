"""验收截图：390×844（手机）+ 1440×900（桌面），首页与一篇指南页，一律带 ?noga=1。

截图用的是**本地 baseURL**的另一份构建（.preview/）：正式构建的 canonical / 图标是
https://bricksub.com 的绝对地址，直接拿 public/ 起本地服务器，顶栏 logo 会去线上取、拍不出来。
"""
import subprocess, sys, time, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path("/workspace/pm-hugo")
PREVIEW = ROOT / ".preview"
PORT = "8766"
OUT = pathlib.Path("/workspace/handoffs/🎨-用-hugo-papermod-重建纯英文-bricksub-指南站/shots")
OUT.mkdir(parents=True, exist_ok=True)

subprocess.run(["/workspace/bin/hugo", "--minify", "--quiet", "-d", str(PREVIEW),
                "--baseURL", f"http://127.0.0.1:{PORT}/"], cwd=ROOT, check=True)

paths = [("", "home"), ("guides/lloyds-online-banking-blocked/", "guide-lloyds")]
sizes = [(390, 844, 2, "390"), (1440, 900, 1, "1440")]

srv = subprocess.Popen([sys.executable, "-m", "http.server", PORT, "--bind", "127.0.0.1"],
                       cwd=PREVIEW, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, h, dpr, tag in sizes:
            for path, name in paths:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=dpr)
                pg.goto(f"http://127.0.0.1:{PORT}/{path}?noga=1", wait_until="load")
                pg.wait_for_timeout(900)
                m = pg.evaluate("() => ({sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,"
                                " wide: [...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>document.documentElement.clientWidth+1)"
                                ".slice(0,6).map(e=>e.tagName+'.'+(e.className||'')+' '+Math.round(e.getBoundingClientRect().right))})")
                print(tag, name, m)
                pg.screenshot(path=str(OUT / f"{name}-{tag}.png"))
                pg.screenshot(path=str(OUT / f"{name}-{tag}-full.png"), full_page=True)
                pg.close()
        b.close()
finally:
    srv.terminate()

print("saved to", OUT)
