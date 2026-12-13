#!/usr/bin/env python3
"""Fast Lanczos export for M3 pathway + adult referral boards."""
from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
ASSETS = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets"
)
OUT = ROOT / "images"

STEPS = [
    ("m3-path-1-overview-master.jpg", "m3-path-1-overview"),
    ("m3-path-2-pharmacist-master.jpg", "m3-path-2-pharmacist"),
    ("m3-adult-1-rule-master.jpg", "m3-adult-1-rule"),
    ("m3-adult-2-routes-master.jpg", "m3-adult-2-routes"),
    ("m3-adult-3-childhood-dx-master.jpg", "m3-adult-3-childhood-dx"),
    ("m3-adult-4-why-now-master.jpg", "m3-adult-4-why-now"),
]

TARGET_FULL = 2717
WIDTHS = [1080, 2160]


def polish(im: Image.Image) -> Image.Image:
    im = ImageEnhance.Sharpness(im).enhance(1.2)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    return im.filter(ImageFilter.UnsharpMask(radius=1.1, percent=90, threshold=2))


def save(im: Image.Image, stem: str, width: int | None, fmt: str):
    work = im.convert("RGB")
    if width and work.width != width:
        h = int(round(work.height * (width / work.width)))
        work = work.resize((width, h), Image.Resampling.LANCZOS)
    if fmt == "JPEG":
        path = OUT / f"{stem}.jpg"
        work.save(path, "JPEG", quality=92, optimize=True, progressive=True)
    else:
        path = OUT / f"{stem}.webp"
        work.save(path, "WEBP", quality=90, method=6)
    print(" ", path.name, work.size)


def export_stem(master: Image.Image, stem: str):
    full = master
    if full.width > TARGET_FULL:
        h = int(round(full.height * (TARGET_FULL / full.width)))
        full = full.resize((TARGET_FULL, h), Image.Resampling.LANCZOS)
    # Upscale small masters to ~2160+ before export if needed
    if full.width < 2160:
        scale = 2160 / full.width
        full = full.resize(
            (2160, int(round(full.height * scale))), Image.Resampling.LANCZOS
        )
        full = polish(full)
    save(full, f"{stem}-full", min(TARGET_FULL, full.width), "WEBP")
    for w in WIDTHS:
        save(full, f"{stem}-{w}", w, "JPEG")
        save(full, f"{stem}-{w}", w, "WEBP")


def main():
    OUT.mkdir(exist_ok=True)
    for src_name, stem in STEPS:
        src = ASSETS / src_name
        if not src.exists():
            print("MISSING", src)
            continue
        im = polish(Image.open(src).convert("RGB"))
        print("===", stem, im.size)
        export_stem(im, stem)
    print("done")


if __name__ == "__main__":
    main()
