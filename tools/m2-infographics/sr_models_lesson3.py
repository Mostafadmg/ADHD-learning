#!/usr/bin/env python3
"""Super-resolve Module 2 lesson 3 (m2-models tabs 1–8) with ADHD 4K recipe.

No redraw / regenerate / restyle — Real-ESRGAN anime 6B only.
"""
from __future__ import annotations

import re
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

V = 18  # cache bump for site images

# stem → current pixel-true source (the board on the page, not an old leftover)
JOBS = [
    ("m2-models-1-pause", ASSETS / "m2-models-1-pause-master.jpg"),
    ("m2-models-2-skills", ASSETS / "m2-models-2-overview-upload-master.jpg"),
    ("m2-models-3-ask", ASSETS / "m2-models-3-activation-upload-master.jpg"),
    ("m2-models-4-brown", ASSETS / "m2-models-4-focus-upload-master.jpg"),
    ("m2-models-5-activation", ASSETS / "m2-models-5-effort-upload-master.jpg"),
    ("m2-models-6-focus", ASSETS / "m2-models-6-emotion-upload-master.jpg"),
    ("m2-models-7-effort", ASSETS / "m2-models-7-memory-upload-master.jpg"),
    ("m2-models-8-emotion", ASSETS / "m2-models-8-action-upload-master.jpg"),
]


def downscale(im: Image.Image, width: int) -> Image.Image:
    w, h = im.size
    if w == width:
        return im.convert("RGB")
    nh = int(round(h * (width / float(w))))
    arr = np.array(im.convert("RGB"))
    out = cv2.resize(arr, (width, nh), interpolation=cv2.INTER_AREA)
    out = Image.fromarray(out)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=110, threshold=2))
    out = ImageEnhance.Contrast(out).enhance(1.02)
    return ImageEnhance.Sharpness(out).enhance(1.05)


def export_site(stem: str, master: Image.Image) -> tuple[int, int]:
    """Write site sizes from SR master. Returns 1080 (w,h) for HTML attrs."""
    # Prefer keeping native SR width as full if close; also write 4096 if wider needed
    mw = master.width
    full = master if mw >= 3000 else downscale(master, max(mw, 3072))
    # Standard course set
    full4096 = downscale(master, 4096) if mw != 4096 else master
    full4096.save(OUT / f"{stem}-full.webp", "WEBP", quality=90, method=6)
    full4096.save(OUT / f"{stem}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    full4096.save(OUT / f"{stem}-4k.png", "PNG", optimize=True)

    sizes = {}
    for w in (2160, 1080):
        im = downscale(master, w)
        im.save(OUT / f"{stem}-{w}.jpg", "JPEG", quality=93, optimize=True, progressive=True)
        im.save(OUT / f"{stem}-{w}.webp", "WEBP", quality=90, method=6)
        sizes[w] = im.size
        print(f"  site {w}", im.size, flush=True)
    return sizes[1080]


def bump_html(stems: list[str], dims: dict[str, tuple[int, int]]):
    index = ROOT / "index.html"
    t = index.read_text(encoding="utf-8")
    for stem in stems:
        t = re.sub(
            rf'({stem}-(?:full|1080|2160)\.(?:webp|jpg))\?v=\d+',
            rf"\1?v={V}",
            t,
        )
        iw, ih = dims[stem]
        t = re.sub(
            rf'(images/{stem}-2160\.jpg\?v={V}"[^>]*width=")(\d+)(" height=")(\d+)',
            rf"\g<1>{iw}\g<3>{ih}",
            t,
            count=1,
        )
    t = re.sub(
        r'css/styles\.css\?v=[^"]+',
        f"css/styles.css?v=20261120-sr{V}",
        t,
        count=1,
    )
    index.write_text(t, encoding="utf-8")
    print("HTML cache bumped to v=", V, flush=True)


def main():
    for stem, src in JOBS:
        if not src.exists():
            raise SystemExit(f"missing source for {stem}: {src}")

    print("Loading anime 6B...", flush=True)
    sess = make_session()
    dims = {}
    stems = []
    for stem, src in JOBS:
        print(f"\n=== {stem} ===", flush=True)
        t0 = time.time()
        master = super_resolve(sess, src)
        out_stem = ASSETS / f"{stem}-anime6b-x4"
        save_outputs(master, out_stem)
        # also keep a copy under images/ for the recipe trail
        save_outputs(master, OUT / f"{stem}-anime6b-x4")
        dims[stem] = export_site(stem, master)
        stems.append(stem)
        print(f"done {stem} in {time.time() - t0:.1f}s", flush=True)

    bump_html(stems, dims)
    print("\nAll 8 tabs super-resolved.", flush=True)


if __name__ == "__main__":
    main()
