"""本地冒烟测试：加载游戏、检查 canvas / 控制台 / 资源，验证 Fate 主题层。"""
from playwright.sync_api import sync_playwright
import time

URL = "http://127.0.0.1:8080/"

errors, failed = [], []

with sync_playwright() as p:
    try:
        browser = p.chromium.launch(channel="msedge", headless=True,
            args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    except Exception:
        browser = p.chromium.launch(headless=True,
            args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    page.on("console", lambda m: errors.append(f"{m.type}: {m.text}") if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(f"{r.url} :: {r.failure}"))

    # 1) 跳过缘起，直接进游戏
    page.goto(URL + "?skipintro=1", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_selector("#world canvas", timeout=90000)
    print("canvas: OK")
    time.sleep(6)
    print("title:", page.title())
    print("canvas count:", page.locator("#world canvas").count())
    print("loading done:", page.locator("#first-load.done").count() > 0)
    print("start button:", page.locator("button", has_text="出门去").count())
    page.screenshot(path="smoke_title.png")

    # 2) 缘起 + 面板
    page.evaluate("sessionStorage.removeItem('gj:prologue:seen')")
    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_selector(".gj-prologue.gj-show", timeout=60000)
    print("prologue: OK")
    page.screenshot(path="smoke_prologue.png")
    page.click(".gj-begin")
    time.sleep(1.2)
    print("tab:", page.locator(".gj-tab").count())
    page.click(".gj-tab")
    time.sleep(0.8)
    print("panel open:", page.locator(".gj-panel.gj-open").count() > 0)
    print("threads:", page.locator(".gj-thread").count())
    page.screenshot(path="smoke_panel.png")

    # 3) 模拟招募 3 人，检查缘线点亮
    page.evaluate("""() => {
      localStorage.setItem('chaoshan:story:v1', JSON.stringify({version:2, recruited:['ahong','ahao','ayan'], found:[], flags:[], scores:{}, nickname:'', fullname:'', things:[], badges:[], visited:[], seen:[]}));
    }""")
    time.sleep(1.5)
    print("lit threads:", page.locator(".gj-thread.gj-lit").count())

    print("errors:", len(errors))
    for e in errors[:20]:
        print("  ", e)
    print("failed requests:", len(failed))
    for f in failed[:20]:
        print("  ", f)
    browser.close()
