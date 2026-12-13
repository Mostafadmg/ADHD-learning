#!/usr/bin/env python3
"""Re-export skills (2px aspect) and ask from Real-ESRGAN masters; bump HTML."""
from __future__ import annotations

import re
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
ASSETS = Path(r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets")
OUT = ROOT / "images"
INDEX = ROOT / "index.html"
STEMS = [
    "m2-models-2-skills",
    "m2-models-3-ask",
]
TARGET_FULL = 4096
WIDTHS = [1080, 2160]


def resize_to_width(im: Image.Image, width: int) -> Image.Image:
    w, h = im.size
    if w == width:
        return im.convert("RGB")
    nh = int(round(h * (width / float(w))))
    arr = np.array(im.convert("RGB"))
    if w > width:
        cur = cv2.resize(arr, (width, nh), interpolation=cv2.INTER_AREA)
    else:
        cur = cv2.resize(arr, (width, nh), interpolation=cv2.INTER_LANCZOS4)
    out = Image.fromarray(cur)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=110, threshold=2))
    out = ImageEnhance.Contrast(out).enhance(1.02)
    out = ImageEnhance.Sharpness(out).enhance(1.05)
    return out


def export(stem: str):
    master = Image.open(ASSETS / f"{stem}-realesrgan-x4.png").convert("RGB")
    print(f"{stem} master {master.size}", flush=True)
    full = resize_to_width(master, TARGET_FULL)
    full.save(OUT / f"{stem}-full.jpg", "JPEG", quality=94, optimize=True, progressive=True)
    full.save(OUT / f"{stem}-full.webp", "WEBP", quality=92, method=6)
    full.save(OUT / f"{stem}-4k.png", "PNG", optimize=True)
    print(f"  full {full.size}", flush=True)
    sizes = {}
    for w in WIDTHS:
        work = resize_to_width(master, w)
        work.save(OUT / f"{stem}-{w}.jpg", "JPEG", quality=94, optimize=True, progressive=True)
        work.save(OUT / f"{stem}-{w}.webp", "WEBP", quality=92, method=6)
        sizes[w] = work.size
        print(f"  {w} {work.size} { (OUT / f'{stem}-{w}.jpg').stat().st_size // 1024 }KB", flush=True)
    return sizes[1080]


def bump_html(stems, ver=8):
    html = INDEX.read_text(encoding="utf-8")
    n = 0
    for stem in stems:
        html2, c = re.subn(
            rf"(images/{re.escape(stem)}-(?:1080|2160|full)\.(?:jpg|webp))\?v=\d+",
            rf"\1?v={ver}",
            html,
        )
        n += c
        html = html2
        # width/height on the primary img
        wh = Image.open(OUT / f"{stem}-1080.jpg").size
        html2, c2 = re.subn(
            rf'(src="images/{re.escape(stem)}-2160\.jpg\?v={ver}"[^>]*?width=")(\d+)(" height=")(\d+)(")',
            rf"\g<1>{wh[0]}\g<3>{wh[1]}\g<5>",
            html,
        )
        html = html2
        n += c2
    INDEX.write_text(html, encoding="utf-8")
    print(f"bumped {n} html bits to v={ver}", flush=True)


def main():
    for stem in STEMS:
        export(stem)
    bump_html(STEMS + [
        "m2-models-4-brown",
        "m2-models-5-activation",
        "m2-models-6-focus",
        "m2-models-7-effort",
        "m2-models-8-emotion",
        "m2-models-9-memory",
        "m2-models-10-action",
    ], ver=8)
    # also unify pause to v=8 if present
    html = INDEX.read_text(encoding="utf-8")
    html2, c = re.subn(
        r"(images/m2-models-1-pause-(?:1080|2160|full)\.(?:jpg|webp))\?v=\d+",
        r"\1?v=8",
        html,
    )
    INDEX.write_text(html2, encoding="utf-8")
    print(f"pause bumps {c}", flush=True)
    print("FIX EXPORTS DONE", flush=True)


if __name__ == "__main__":
    main()
