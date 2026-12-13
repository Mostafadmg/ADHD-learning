#!/usr/bin/env python3
"""Render prefrontal poster.html at 4K via Chromium (recipe method)."""
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT_IMG = ROOT / "images"
HTML = HERE / "poster.html"
MASTER = HERE / "m2-brain-1-prefrontal-4k-master.png"

W, H = 864, 1152
SCALE = 3840 / H  # ~3.333 → 2880 x 3840


def render():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(
            viewport={"width": W, "height": H},
            device_scale_factor=SCALE,
        )
        page = context.new_page()
        page.goto(HTML.resolve().as_uri(), wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")
        page.wait_for_timeout(600)
        page.screenshot(path=str(MASTER), type="png", full_page=False, animations="disabled")
        browser.close()
    im = Image.open(MASTER)
    print("saved", MASTER.name, im.size, MASTER.stat().st_size)
    return im


def export(im: Image.Image):
    stem = "m2-brain-1-prefrontal"
    rgb = im.convert("RGB")
    # full / 4k
    rgb.save(OUT_IMG / f"{stem}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    rgb.save(OUT_IMG / f"{stem}-full.webp", "WEBP", quality=90, method=6)
    im.save(OUT_IMG / f"{stem}-4k.png", "PNG", optimize=True)
    print("full", rgb.size)
    for w, qj, qw in ((2160, 93, 90), (1080, 93, 90)):
        h = int(round(rgb.height * (w / rgb.width)))
        resized = rgb.resize((w, h), Image.Resampling.LANCZOS)
        resized.save(OUT_IMG / f"{stem}-{w}.jpg", "JPEG", quality=qj, optimize=True, progressive=True)
        resized.save(OUT_IMG / f"{stem}-{w}.webp", "WEBP", quality=qw, method=6)
        print(f"{w}", resized.size, (OUT_IMG / f"{stem}-{w}.jpg").stat().st_size)


def main():
    im = render()
    export(im)
    print("done")


if __name__ == "__main__":
    main()
