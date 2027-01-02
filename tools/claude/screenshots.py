#!/usr/bin/env python3
"""Takes the README's phone screenshots of the editor. See TOOLS.md.

Needs: pip install playwright && playwright install chromium
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
# File name, and the tab it shows.
SHOTS = [("characters", "chars"), ("unlocks", "unlocks"), ("save-and-install", "export")]


def main():
    """Opens the fully unlocked save and photographs each tab at phone size."""
    (ROOT / "screenshots").mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 412, "height": 840}, device_scale_factor=2)
        page.goto((ROOT / "index.html").as_uri())
        page.click("#btn-template")
        for name, tab in SHOTS:
            page.click(f"[data-tab={tab}]")
            if tab == "export":
                # Scroll past the file list to the install command, just under the sticky bar.
                page.evaluate("window.scrollBy(0, document.querySelector('#tab-export h2').getBoundingClientRect().top - 110)")
            page.screenshot(path=ROOT / f"screenshots/{name}.png")
        browser.close()


if __name__ == "__main__":
    main()
