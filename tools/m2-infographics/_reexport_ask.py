#!/usr/bin/env python3
"""Re-export m2-models-3-ask from the good Real-ESRGAN master (was overwritten)."""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
ASSETS = Path(r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets")
OUT = ROOT / "images"
STEM = "m2-models-3-ask"
MASTER = ASSETS / f"{STEM}-realesrgan-x4.png"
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


def main():
    master = Image.open(MASTER)
    print(f"master {MASTER.name} {master.size}", flush=True)
    full = resize_to_width(master, TARGET_FULL)
    full.save(OUT / f"{STEM}-full.jpg", "JPEG", quality=94, optimize=True, progressive=True)
    full.save(OUT / f"{STEM}-full.webp", "WEBP", quality=92, method=6)
    full.save(OUT / f"{STEM}-4k.png", "PNG", optimize=True)
    print(f"wrote {STEM}-full {full.size}", flush=True)
    for w in WIDTHS:
        work = resize_to_width(master, w)
        work.save(OUT / f"{STEM}-{w}.jpg", "JPEG", quality=94, optimize=True, progressive=True)
        work.save(OUT / f"{STEM}-{w}.webp", "WEBP", quality=92, method=6)
        print(f"wrote {STEM}-{w} {work.size}", flush=True)
    print("ASK REEXPORT DONE", flush=True)


if __name__ == "__main__":
    main()
