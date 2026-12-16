"""局部截图：滚到指定元素再拍视口，用来逐块看样式（提示框 / 相关指南 / 页脚 / 工具页）。"""
import subprocess, sys, time, pathlib
from playwright.sync_api import sync_playwright

OUT = pathlib.Path("/workspace/handoffs/🎨-用-hugo-papermod-重建纯英文-bricksub-指南站/shots")
OUT.mkdir(parents=True, exist_ok=True)
PORT = "8768"

shots = [
    ("guides/change-wise-wisetag/", ".bs-chat", "chat-390", 390, 844, 2),
    ("guides/lloyds-online-banking-blocked/", ".bs-callout", "callout-390", 390, 844, 2),
    ("guides/lloyds-online-banking-blocked/", ".bs-related", "related-390", 390, 844, 2),
    ("guides/lloyds-online-banking-blocked/", ".footer", "footer-390", 390, 844, 2),
    ("search/", "main", "search-390", 390, 844, 2),
    ("guides/esim-activation-code-qr-code/", ".esimqr", "tool-390", 390, 844, 2),
    ("guides/esim-activation-code-qr-code/", ".esimqr", "tool-1440", 1440, 900, 1),
    ("tags/", "main", "tags-1440", 1440, 900, 1),
    ("about/", "main", "about-390", 390, 844, 2),
]

srv = subprocess.Popen([sys.executable, "-m", "http.server", PORT, "--bind", "127.0.0.1"],
                       cwd="/workspace/pm-hugo/public", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for path, sel, name, w, h, dpr in shots:
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=dpr)
            pg.goto(f"http://127.0.0.1:{PORT}/{path}?noga=1", wait_until="load")
            pg.wait_for_timeout(700)
            el = pg.query_selector(sel)
            if el:
                el.scroll_into_view_if_needed()
                pg.wait_for_timeout(400)
            else:
                print("MISS", name, sel)
            pg.screenshot(path=str(OUT / f"{name}.png"))
            pg.close()
        b.close()
finally:
    srv.terminate()
print("ok", OUT)
