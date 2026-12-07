"""本地冒烟测试：用无头浏览器加载游戏，等待 canvas 渲染并截图。"""
from playwright.sync_api import sync_playwright
import sys, time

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
    page.on("console", lambda m: errors.append(f"{m.type}: {m.text}") if m.type in ("error",) else None)
    page.on("requestfailed", lambda r: failed.append(f"{r.url} :: {r.failure}"))
    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    try:
        page.wait_for_selector("#world canvas", timeout=60000)
        print("canvas: OK")
    except Exception as e:
        print("canvas: MISSING", e)
    time.sleep(8)
    print("title:", page.title())
    print("canvas count:", page.locator("#world canvas").count())
    print("loading overlay class:", page.locator("#first-load").get_attribute("class") if page.locator("#first-load").count() else "n/a")
    page.screenshot(path="smoke.png", full_page=False)
    print("errors:", len(errors))
    for e in errors[:15]: print("  ", e)
    print("failed requests:", len(failed))
    for f in failed[:20]: print("  ", f)
    browser.close()
