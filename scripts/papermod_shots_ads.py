"""广告位摆法截图：把 Google 的请求在浏览器层全部拦掉（不发真实广告请求），
再把 .is-ga-dead 强行显示出来，只为看「格子在哪、多大」。"""
import subprocess, sys, time, pathlib
from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/workspace/handoffs/🎨-用-hugo-papermod-重建纯英文-bricksub-指南站/shots")
OUT.mkdir(parents=True, exist_ok=True)
PORT = "8767"
BLOCK = ["adsbygoogle", "doubleclick", "googlesyndication", "googletagmanager",
         "google-analytics", "cloudflareinsights", "adtrafficquality", "fundingchoices"]


def block(route):
    url = route.request.url
    if any(k in url for k in BLOCK):
        route.abort()
    else:
        route.continue_()


subprocess.run(["/workspace/bin/hugo", "--minify", "--quiet", "-d", "/workspace/pm-hugo/.preview",
                "--baseURL", f"http://127.0.0.1:{PORT}/"], cwd="/workspace/pm-hugo", check=True)
srv = subprocess.Popen([sys.executable, "-m", "http.server", PORT, "--bind", "127.0.0.1"],
                       cwd="/workspace/pm-hugo/.preview", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, h, dpr, tag in [(390, 844, 2, "390"), (1440, 900, 1, "1440")]:
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=dpr)
            pg.route("**/*", block)
            pg.goto(f"http://127.0.0.1:{PORT}/guides/lloyds-online-banking-blocked/", wait_until="load")
            pg.wait_for_timeout(600)
            # 只为看清楚格子：样式上把「未填充收起」关掉（不改站点文件，仅本页注入）
            pg.add_style_tag(content=".ga-slot{display:block!important;outline:2px dashed #b91c1c;outline-offset:6px}"
                                     ".ga-slot.is-ga-dead{display:block!important}")
            pg.wait_for_timeout(300)
            print(tag, "slots:", pg.evaluate("() => document.querySelectorAll('.ga-slot').length"))
            pg.screenshot(path=str(OUT / f"guide-ads-{tag}-full.png"), full_page=True)
            # 逐格单独拍，方便看清位置
            for i, el in enumerate(pg.query_selector_all(".ga-slot"), 1):
                el.scroll_into_view_if_needed()
                pg.wait_for_timeout(200)
                pg.screenshot(path=str(OUT / f"guide-ads-{tag}-slot{i}.png"))
            pg.close()
        b.close()
finally:
    srv.terminate()
print("ok", OUT)
