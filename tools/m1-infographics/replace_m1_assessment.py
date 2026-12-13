#!/usr/bin/env python3
"""Replace M1 'How a diagnosis is made' board + ADHD 4K recipe (auto)."""
from __future__ import annotations

import re
import shutil
import sys
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
ASSETS = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets"
)
OUT = ROOT / "images"
sys.path.insert(0, str(ROOT / "adhd_4k_recipe"))
from super_resolve import make_session, save_outputs, super_resolve  # noqa: E402

SRC = ASSETS / "image-dd7f050e-2315-4210-aee0-d2828c1c19d3.jpg"
STEM = "m1-assessment-impairment"
V = 21
ALT = (
    "ADHD: when do symptoms become impairment? Three pillars — symptoms "
    "(real examples over time), settings (two or more contexts), and impairment "
    "(material interference with education, work, social life or daily function). "
    "Trait versus clinically important comparison, and a reminder that "
    "None/Mild/Moderate/Severe ratings are a discussion aid, not an automatic rule. "
    "DSM-5-TR and NICE NG87 teaching illustration."
)
TITLE = "When do symptoms become impairment?"


def downscale(im: Image.Image, width: int) -> Image.Image:
    w, h = im.size
    if w == width:
        return im.convert("RGB")
    nh = int(round(h * (width / float(w))))
    arr = cv2.resize(np.array(im.convert("RGB")), (width, nh), interpolation=cv2.INTER_AREA)
    out = Image.fromarray(arr)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=110, threshold=2))
    out = ImageEnhance.Contrast(out).enhance(1.02)
    return ImageEnhance.Sharpness(out).enhance(1.05)


def export_site(master: Image.Image) -> tuple[int, int]:
    full = master if master.width == 4096 else downscale(master, 4096)
    full.save(OUT / f"{STEM}-full.webp", "WEBP", quality=90, method=6)
    full.save(OUT / f"{STEM}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    full.save(OUT / f"{STEM}-4k.png", "PNG", optimize=True)
    if master.width != 4096:
        master.save(OUT / f"{STEM}-anime6b-native.png", "PNG", optimize=True)
    sizes = {}
    for w in (2160, 1080):
        im = downscale(master, w)
        im.save(OUT / f"{STEM}-{w}.jpg", "JPEG", quality=93, optimize=True, progressive=True)
        im.save(OUT / f"{STEM}-{w}.webp", "WEBP", quality=90, method=6)
        sizes[w] = im.size
        print(f"  site {w}", im.size, flush=True)
    return sizes[1080]


def patch_html(dim: tuple[int, int]):
    index = ROOT / "index.html"
    t = index.read_text(encoding="utf-8")
    iw, ih = dim
    # Replace the single-figure block inside How a diagnosis is made
    start = t.find('data-title="How a diagnosis is made"')
    if start < 0:
        raise SystemExit("lesson not found")
    end = t.find("</section>", start)
    chunk = t[start:end]
    fig = (
        f'<figure class="m1-pic m1-illustrated" id="m1-assessment-evidence" '
        f'data-title="{TITLE}">'
        f'<button type="button" class="ag-zoom-trigger" '
        f'aria-label="Enlarge illustration: {TITLE}" aria-haspopup="dialog">'
        f'<picture>'
        f'<source type="image/webp" '
        f'srcset="images/{STEM}-1080.webp?v={V} 1080w, '
        f'images/{STEM}-2160.webp?v={V} 2160w, '
        f'images/{STEM}-full.webp?v={V} 4096w" '
        f'sizes="(max-width: 1100px) 100vw, 1000px">'
        f'<img src="images/{STEM}-2160.jpg?v={V}" '
        f'srcset="images/{STEM}-1080.jpg?v={V} 1080w, '
        f'images/{STEM}-2160.jpg?v={V} 2160w" '
        f'sizes="(max-width: 1100px) 100vw, 1000px" '
        f'alt="{ALT}" width="{iw}" height="{ih}" loading="lazy" decoding="async">'
        f"</picture>"
        f'<span class="course-poster-enlarge"><span aria-hidden="true">⤢</span> '
        f"Open large view <span>Read the labels · zoom to actual size</span></span>"
        f"</button>"
        f"<figcaption>"
        f'<div class="course-poster-links">'
        f'<a href="images/{STEM}-full.webp?v={V}" target="_blank" rel="noopener">'
        f"Open full size ↗</a>"
        f"</div>"
        f"</figcaption>"
        f"</figure>"
    )
    new_chunk, n = re.subn(
        r'<figure class="m1-pic m1-illustrated" id="m1-assessment-evidence".*?</figure>',
        fig,
        chunk,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"figure replace failed ({n})")
    t = t[:start] + new_chunk + t[end:]
    index.write_text(t, encoding="utf-8")
    print("HTML patched", STEM, f"?v={V}", flush=True)


def main():
    if not SRC.exists():
        raise SystemExit(f"missing {SRC}")
    shutil.copy2(SRC, ASSETS / f"{STEM}-upload-master.jpg")
    print("source", SRC.name, Image.open(SRC).size, flush=True)
    print("Loading anime 6B...", flush=True)
    sess = make_session()
    t0 = time.time()
    master = super_resolve(sess, SRC)
    print("SR", master.size, flush=True)
    save_outputs(master, ASSETS / f"{STEM}-anime6b-x4")
    save_outputs(master, OUT / f"{STEM}-anime6b-x4")
    dim = export_site(master)
    patch_html(dim)
    print(f"done in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
