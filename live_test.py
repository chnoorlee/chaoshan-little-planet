"""线上 GitHub Pages 冒烟测试。"""
from playwright.sync_api import sync_playwright
import time

URL = "https://chnoorlee.github.io/chaoshan-little-planet/"
errors, failed = [], []
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", headless=True, args=["--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width":1280,"height":800})
    pg.emulate_media(reduced_motion="reduce")
    pg.on("console", lambda m: errors.append(f"{m.type}: {m.text}") if m.type == "error" else None)
    pg.on("requestfailed", lambda r: failed.append(f"{r.url} :: {r.failure}"))
    pg.goto(URL + "?skipintro=1&lang=en", wait_until="domcontentloaded", timeout=90000)
    pg.wait_for_selector("#world canvas", timeout=120000)
    time.sleep(6)
    print("title:", pg.title())
    print("canvas:", pg.locator("#world canvas").count())
    print("start:", pg.locator("#ui button", has_text="Head out").count())
    pg.locator("#ui button", has_text="Head out").first.click()
    time.sleep(3)
    pg.keyboard.down("w"); time.sleep(1.5); pg.keyboard.up("w")
    pg.screenshot(path="live_game.png")
    print("errors:", len(errors))
    for e in errors[:10]: print("  ", e)
    print("failed:", len(failed))
    for f in failed[:10]: print("  ", f)
    b.close()
