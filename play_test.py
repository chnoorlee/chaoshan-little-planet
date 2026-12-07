"""进入游戏、移动、验证英文与缘圆状态，并抓取截图。"""
from playwright.sync_api import sync_playwright
import time, json

errors, failed = [], []
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", headless=True, args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    pg.emulate_media(reduced_motion="reduce")
    pg.on("console", lambda m: errors.append(f"{m.type}: {m.text}") if m.type == "error" else None)
    pg.on("requestfailed", lambda r: failed.append(f"{r.url} :: {r.failure}"))

    pg.goto("http://127.0.0.1:8080/?skipintro=1&lang=zh", wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_selector("#world canvas", timeout=90000)
    time.sleep(4)

    # 游戏自己的开始按钮（#ui 内）
    btns = pg.locator("#ui button").all_text_contents()
    print("ui buttons:", [x.strip() for x in btns if x.strip()][:10])
    start = pg.locator("#ui button", has_text="出门去")
    print("start buttons:", start.count())
    start.first.click()
    time.sleep(3)
    pg.screenshot(path="shot_ingame_1.png")

    # 移动
    pg.keyboard.down("w")
    time.sleep(2.5)
    pg.keyboard.up("w")
    time.sleep(1)
    pg.screenshot(path="shot_ingame_2.png")

    # 模拟六人齐，打开面板
    pg.evaluate("""() => localStorage.setItem('chaoshan:story:v1', JSON.stringify({version:2, recruited:['ahong','ahao','ayan','ahai','ajuan','arui'], found:[], flags:['intro'], scores:{}, nickname:'', fullname:'', things:[], badges:[], visited:[], seen:[]}))""")
    time.sleep(1.2)
    pg.click(".gj-tab")
    time.sleep(0.8)
    print("lit:", pg.locator(".gj-thread.gj-lit").count(), "seal:", pg.locator(".gj-seal").count())
    pg.screenshot(path="shot_fate_full.png")
    pg.click(".gj-close")
    time.sleep(0.5)

    # 英文：直接写入语言并重载（EN 药丸只在标题页显示）
    pg.evaluate("localStorage.setItem('chaoshan:language:v1','en'); sessionStorage.removeItem('gj:prologue:seen')")
    pg.goto("http://127.0.0.1:8080/?lang=en", wait_until="domcontentloaded")
    pg.wait_for_selector(".gj-prologue.gj-show", timeout=60000)
    time.sleep(3.5)
    print("prologue lang:", pg.locator(".gj-title").inner_text())
    pg.screenshot(path="shot_prologue_en.png")
    pg.click(".gj-begin")
    time.sleep(1.5)
    pg.click(".gj-tab")
    time.sleep(0.8)
    pg.screenshot(path="shot_fate_en.png")

    print("errors:", len(errors))
    for e in errors[:10]: print("  ", e)
    print("failed:", len(failed))
    for f in failed[:10]: print("  ", f)
    b.close()
