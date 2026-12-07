"""移动端视口检查：加载、缘起、进入游戏、面板。"""
from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", headless=True, args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    ctx = b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.emulate_media(reduced_motion="reduce")
    pg.goto("https://chnoorlee.github.io/chaoshan-little-planet/?skipintro=1&lang=zh", wait_until="domcontentloaded", timeout=90000)
    pg.wait_for_selector("#world canvas", timeout=120000)
    time.sleep(5)
    pg.screenshot(path="mobile_title.png")
    # 开始
    btn = pg.locator("#ui button").filter(has_text="出门去")
    print("start buttons", btn.count())
    if btn.count():
        btn.first.click()
        time.sleep(3)
        pg.screenshot(path="mobile_game.png")
    # 缘面板
    pg.click(".gj-tab")
    time.sleep(0.8)
    print("panel", pg.locator(".gj-panel.gj-open").count())
    pg.screenshot(path="mobile_panel.png")
    b.close()
