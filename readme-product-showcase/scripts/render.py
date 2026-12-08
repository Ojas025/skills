#!/usr/bin/env python3
import io
import pathlib
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

if len(sys.argv) != 3:
    raise SystemExit("usage: render.py assets.html output-directory")

source = pathlib.Path(sys.argv[1]).resolve()
output = pathlib.Path(sys.argv[2])
output.mkdir(parents=True, exist_ok=True)
shots, snippets, warnings = [], [], []

with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    for theme, suffix in (("light", ""), ("dark", "-dark")):
        page = browser.new_page(viewport={"width": 1000, "height": 800}, device_scale_factor=2, color_scheme=theme)
        page.on("requestfailed", lambda request: warnings.append(f"failed to load {request.url}"))
        page.goto(source.as_uri())
        page.evaluate("document.fonts.ready")
        warnings += page.evaluate("[...document.fonts].filter(f=>f.status==='error').map(f=>'font failed: '+f.family)")
        elements = page.query_selector_all("[data-asset]")
        if not elements:
            raise SystemExit("no [data-asset] elements found")
        for element in elements:
            name, alt = element.get_attribute("data-asset"), element.get_attribute("data-alt")
            image = Image.open(io.BytesIO(element.screenshot(omit_background=True)))
            path = output / f"{name}{suffix}.webp"
            image.save(path, quality=92, method=6)
            shots.append((theme, image))
            if suffix:
                continue
            width = round(image.width / 2)
            if not alt:
                warnings.append(f"{name}: no data-alt")
            if width > 880:
                warnings.append(f"{name}: {width}px wide, over 880")
            if path.stat().st_size > 300_000:
                warnings.append(f"{name}: over 300 KB")
            small = element.evaluate("""(root,w)=>{const s=Math.min(1,360/w);return [root,...root.querySelectorAll('*')]
              .filter(e=>[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))
              .map(e=>parseFloat(getComputedStyle(e).fontSize)*s).filter(v=>v<11)}""", width)
            if small:
                warnings.append(f"{name}: text shrinks to {min(small):.1f}px on a phone (min 11)")
            snippets.append(f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{output.as_posix()}/{name}-dark.webp">\n  <img src="{output.as_posix()}/{name}.webp" alt="{(alt or name).replace(chr(34), "&quot;")}" width="{width}">\n</picture>')
        page.close()
    browser.close()

tiles = []
for theme, image in shots:
    width = min(360, image.width // 2)
    height = round(image.height * width / image.width)
    tile = Image.new("RGBA", (360, height + 16), "#0d1117" if theme == "dark" else "#ffffff")
    tile.alpha_composite(image.convert("RGBA").resize((width, height)), ((360 - width) // 2, 8))
    tiles.append(tile)
sheet = Image.new("RGBA", (360, sum(tile.height for tile in tiles)))
y = 0
for tile in tiles:
    sheet.paste(tile, (0, y))
    y += tile.height
sheet.save(output / "_phone.png")
print("\n\n".join(snippets))
for warning in dict.fromkeys(warnings):
    print(f"WARN {warning}", file=sys.stderr)
