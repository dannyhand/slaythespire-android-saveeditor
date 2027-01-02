#!/usr/bin/env python3
"""Makes the icon and link preview pictures from icons/icon.svg. See TOOLS.md.

Needs: pip install playwright pillow && playwright install chromium
"""
import io
import re
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ICON = (ROOT / "icons/icon.svg").read_text()

# Picture, size, small line, title, text, bottom line.
CARDS = [
    ("link-preview.png", (1200, 630), "Free browser tool", "Slay the Spire<br>Android Save Editor",
     "Unlock characters, cards, relics and Ascension&nbsp;20. Nothing is uploaded.", "dannyhand.us/sts"),
    ("link-preview-guide.png", (1200, 630), "Step-by-step guide", "Edit Slay the Spire Unlocks on&nbsp;Android",
     "Get past the locked save folder with Shizuku and aShell. No&nbsp;root needed.", "dannyhand.us/sts"),
    ("github-social-preview.png", (1280, 640), "Open source", "Slay the Spire<br>Android Save Editor",
     "Unlock characters, cards, relics and Ascension&nbsp;20 in your browser.", "dannyhand/slaythespire-android-saveeditor"),
]


def crop(svg, x, y, size):
    """Shows only a square part of the 512-unit drawing, so the art fills more of the picture."""
    return svg.replace('viewBox="0 0 512 512"', f'viewBox="{x} {y} {size} {size}"')


def tab_icon():
    """Returns the icon for browser tabs: closer in, with rounded corners."""
    background = '<rect id="bg" x="44" y="44" width="424" height="424" rx="86" fill'
    return crop(ICON.replace('<rect id="bg" width="512" height="512" fill', background), 44, 44, 424)


def tiny_icon():
    """Returns only the padlock, for 16 pixels, where the cards would be a blur."""
    lock = re.sub(r'<rect id="bg"[^>]*/>|<g id="cards".*<!-- End of cards -->', "", ICON, flags=re.S)
    return crop(lock, 122, 134, 292)


def art_only():
    """Returns the art on its own, with no background square."""
    return crop(re.sub(r'<rect id="bg"[^>]*/>', "", ICON), 44, 44, 424)


def card_html(small, title, text, foot):
    """Builds the page that is photographed for one link preview."""
    return f"""<style>
      * {{ box-sizing: border-box; margin: 0 }}
      body {{ width: 100vw; height: 100vh; overflow: hidden; display: flex; align-items: center; gap: 24px;
        padding: 0 40px 0 72px; color: #e8e0d6; font-family: Inter, system-ui, sans-serif;
        background: radial-gradient(circle at 80% 50%, #4a3520, #1f1a17 48%, #14110f); border-bottom: 14px solid #e0a23a }}
      main {{ flex: 1 }} svg {{ width: 470px; height: 470px; flex: none }}
      .small {{ font-size: 27px; font-weight: 600; color: #a89b8c }}
      h1 {{ font-size: 64px; line-height: 1.1; letter-spacing: -1.5px; color: #e0a23a; margin: 16px 0 24px }}
      .text {{ font-size: 32px; line-height: 1.4 }}
      .foot {{ font-size: 25px; font-weight: 600; color: #a89b8c; margin-top: 34px; white-space: nowrap }}
    </style><main><div class="small">{small}</div><h1>{title}</h1><div class="text">{text}</div>
    <div class="foot">{foot} &nbsp;·&nbsp; Unofficial</div></main>{art_only()}"""


def shoot(page, html, width, height, clear=False):
    """Draws HTML at an exact size and returns it as a Pillow image."""
    page.set_viewport_size({"width": width, "height": height})
    page.set_content("<!DOCTYPE html>" + html)
    return Image.open(io.BytesIO(page.screenshot(omit_background=clear)))


def draw_icon(page, svg, size, clear=False):
    """Draws an SVG icon as a square picture."""
    style = "<style>body{margin:0}svg{display:block;width:100vw;height:100vh}</style>"
    return shoot(page, style + svg, size, size, clear)


def main():
    """Writes every icon and link preview."""
    (ROOT / "img").mkdir(exist_ok=True)
    (ROOT / "favicon.svg").write_text(tab_icon())
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for name, size in [("icon-512", 512), ("icon-192", 192), ("apple-touch-icon", 180)]:
            draw_icon(page, ICON, size).convert("RGB").save(ROOT / f"icons/{name}.png", optimize=True)
        sizes = [draw_icon(page, svg, size, True).convert("RGBA")
                 for svg, size in [(tab_icon(), 48), (tab_icon(), 32), (tiny_icon(), 16)]]
        sizes[0].save(ROOT / "favicon.ico", sizes=[i.size for i in sizes], append_images=sizes[1:])
        for name, (w, h), *words in CARDS:
            shoot(page, card_html(*words), w, h).convert("RGB").save(ROOT / "img" / name, optimize=True)
        browser.close()


if __name__ == "__main__":
    main()
