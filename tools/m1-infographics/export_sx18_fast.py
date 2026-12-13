#!/usr/bin/env python3
"""Export Module 1 lesson 2 symptom boards (fast Lanczos)."""
from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
ASSETS = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets"
)
OUT = ROOT / "images"

# Unique boards only (image-44ac and image-60299 are duplicates of HI 1-2)
STEPS = [
    ("image-fe2b20a6-c715-403b-88a1-61228437e8bb.jpg", "m1-sx-ia-1-2"),
    ("image-a82dede5-ddf4-4a43-9477-13ab54186c6a.jpg", "m1-sx-ia-3-4"),
    ("image-bbc9d5b1-d7f2-4163-9349-30f96cb8bfdd.jpg", "m1-sx-ia-5-6"),
    ("image-20c64343-b002-44e0-b7c1-3bc14d1a4d69.jpg", "m1-sx-ia-7-9"),
    ("image-60299eb8-c007-437b-9615-e8eccbe1338c.jpg", "m1-sx-hi-1-2"),
    ("image-4d08d6ba-bce9-4ee0-94ad-85e73100dbcd.jpg", "m1-sx-hi-3-4"),
    ("image-a244cecf-8bfc-4b92-b9a1-98659085e1b8.jpg", "m1-sx-hi-5-6"),
    ("image-bb70d316-6a50-414f-8dff-51a72b4976da.jpg", "m1-sx-hi-7-9"),
    ("image-ed946b4b-d557-429f-a22a-1d56b35bcc03.jpg", "m1-sx-presentations"),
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
    if full.width < 2160:
        scale = 2160 / full.width
        full = polish(
            full.resize(
                (2160, int(round(full.height * scale))), Image.Resampling.LANCZOS
            )
        )
    if full.width > TARGET_FULL:
        h = int(round(full.height * (TARGET_FULL / full.width)))
        full = full.resize((TARGET_FULL, h), Image.Resampling.LANCZOS)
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
