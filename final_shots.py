"""生成提交材料用的最终截图（中文标题/缘起/游戏内/缘线，英文缘线）。"""
from playwright.sync_api import sync_playwright
import time

BASE = "http://127.0.0.1:8080/"
OUT = "docs/media/"

with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", headless=True, args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    pg.emulate_media(reduced_motion="reduce")

    # 1. 标题页（中文）
    pg.goto(BASE + "?skipintro=1&lang=zh", wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_selector("#world canvas", timeout=90000)
    time.sleep(4)
    pg.screenshot(path=OUT + "title_zh.png")

    # 2. 缘起（中文）
    pg.evaluate("sessionStorage.removeItem('gj:prologue:seen')")
    pg.goto(BASE + "?lang=zh", wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_selector(".gj-prologue.gj-show", timeout=90000)
    time.sleep(1)
    pg.screenshot(path=OUT + "prologue_zh.png")
    pg.click(".gj-begin")
    time.sleep(1)

    # 3. 进入游戏并走一段
    pg.locator("#ui button", has_text="出门去").first.click()
    time.sleep(3)
    pg.keyboard.down("w"); time.sleep(2.2); pg.keyboard.up("w")
    pg.keyboard.down("d"); time.sleep(1.2); pg.keyboard.up("d")
    time.sleep(0.6)
    pg.screenshot(path=OUT + "gameplay_zh.png")

    # 4. 缘线全亮（中文）
    pg.evaluate("""() => localStorage.setItem('chaoshan:story:v1', JSON.stringify({version:2, recruited:['ahong','ahao','ayan','ahai','ajuan','arui'], found:[], flags:['intro'], scores:{}, nickname:'', fullname:'', things:[], badges:[], visited:[], seen:[]}))""")
    time.sleep(1)
    pg.click(".gj-tab"); time.sleep(0.6)
    pg.screenshot(path=OUT + "fate_zh.png")
    pg.click(".gj-close"); time.sleep(0.4)

    # 5. 英文缘起 + 缘线
    pg.evaluate("localStorage.setItem('chaoshan:language:v1','en'); sessionStorage.removeItem('gj:prologue:seen')")
    pg.goto(BASE + "?lang=en", wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_selector(".gj-prologue.gj-show", timeout=90000)
    time.sleep(1)
    pg.screenshot(path=OUT + "prologue_en.png")
    pg.click(".gj-begin"); time.sleep(1)
    pg.evaluate("""() => localStorage.setItem('chaoshan:story:v1', JSON.stringify({version:2, recruited:['ahong','ahao','ayan','ahai','ajuan','arui'], found:[], flags:['intro'], scores:{}, nickname:'', fullname:'', things:[], badges:[], visited:[], seen:[]}))""")
    time.sleep(1)
    pg.click(".gj-tab"); time.sleep(0.6)
    pg.screenshot(path=OUT + "fate_en.png")
    b.close()
print("done")
