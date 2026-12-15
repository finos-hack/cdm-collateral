"""Capture the screenshots of the clickable prototype UI used on the `screens` slide.

Usage: python capture_ui.py   (from any directory; writes images/ui-*.png next to this script)
Requires Python Playwright with a Chromium browser (set CHROME to a browser binary to use one not installed by Playwright).
Source: ui-prototype/clickable.html (test data, no backend).
"""
import os
import pathlib

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
src = (HERE.parent.parent.parent / "ui-prototype" / "clickable.html").as_uri()
out = HERE / "images"
out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROME"))
    pg = browser.new_page(viewport={"width": 1400, "height": 860}, device_scale_factor=1.5, color_scheme="light")
    pg.goto(src)
    pg.wait_for_timeout(1500)
    pg.screenshot(path=str(out / "ui-scenarios.png"))                        # scenario grid
    pg.evaluate("open('im-dispute', 3)")                                     # step 4 of the disputed IM call
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(out / "ui-consoles.png"))
    pg.evaluate("open('im-call', S['im-call'].steps.length)")                # IM call completed
    pg.wait_for_timeout(300)
    pg.locator(".timeline").screenshot(path=str(out / "ui-ledger.png"))     # off-chain and on-chain lanes
    browser.close()
print("wrote", out)
