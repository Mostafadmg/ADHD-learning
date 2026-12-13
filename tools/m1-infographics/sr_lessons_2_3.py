#!/usr/bin/env python3
"""Super-resolve Module 1 lessons 2–3 with ADHD 4K recipe.

Lesson 1 (m1-what-*) is already anime-6B. This batch replaces the soft
Lanczos site files for the 18-symptoms and diagnostic-rules galleries.

No redraw / regenerate / restyle — Real-ESRGAN anime 6B only.
"""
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

V = 20  # match lesson 1 cache bump

# stem → true upload master (≤1024; never ESRGAN a soft Lanczos full)
JOBS = [
    # Lesson 2 — The 18 symptoms
    ("m1-sx-ia-1-2", ASSETS / "image-fe2b20a6-c715-403b-88a1-61228437e8bb.jpg"),
    ("m1-sx-ia-3-4", ASSETS / "image-a82dede5-ddf4-4a43-9477-13ab54186c6a.jpg"),
    ("m1-sx-ia-5-6", ASSETS / "image-bbc9d5b1-d7f2-4163-9349-30f96cb8bfdd.jpg"),
    ("m1-sx-ia-7-9", ASSETS / "image-20c64343-b002-44e0-b7c1-3bc14d1a4d69.jpg"),
    ("m1-sx-hi-1-2", ASSETS / "image-60299eb8-c007-437b-9615-e8eccbe1338c.jpg"),
    ("m1-sx-hi-3-4", ASSETS / "image-4d08d6ba-bce9-4ee0-94ad-85e73100dbcd.jpg"),
    ("m1-sx-hi-5-6", ASSETS / "image-a244cecf-8bfc-4b92-b9a1-98659085e1b8.jpg"),
    ("m1-sx-hi-7-9", ASSETS / "image-bb70d316-6a50-414f-8dff-51a72b4976da.jpg"),
    ("m1-sx-presentations", ASSETS / "image-ed946b4b-d557-429f-a22a-1d56b35bcc03.jpg"),
    # Lesson 3 — The diagnostic rules
    ("m1-rules-1-overview", ASSETS / "image-07ed5ff2-1e5e-4994-82d1-2a2b26f764ed.jpg"),
    ("m1-rules-2-detail", ASSETS / "image-1f383490-752b-463f-a8a9-91ff558383c6.jpg"),
    ("m1-rules-3-clinic", ASSETS / "image-5f8b9a4f-3e6f-4a0d-84e5-27f8b551e34b.jpg"),
]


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


def export_site(stem: str, master: Image.Image) -> tuple[int, int]:
    """Export course sizes from the anime-6B master."""
    full = master if master.width == 4096 else downscale(master, 4096)
    full.save(OUT / f"{stem}-full.webp", "WEBP", quality=90, method=6)
    full.save(OUT / f"{stem}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    full.save(OUT / f"{stem}-4k.png", "PNG", optimize=True)
    if master.width != 4096:
        master.save(OUT / f"{stem}-anime6b-native.png", "PNG", optimize=True)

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
        # Prefer updating the visible 2160 jpg attrs when present
        t = re.sub(
            rf'(images/{stem}-2160\.jpg\?v={V}"[^>]*width=")(\d+)(" height=")(\d+)',
            rf"\g<1>{iw}\g<3>{ih}",
            t,
            count=1,
        )
        # Some figures use 2160.webp as the first source with width/height on img
        t = re.sub(
            rf'(images/{stem}-1080\.jpg\?v={V}"[^>]*width=")(\d+)(" height=")(\d+)',
            rf"\g<1>{iw}\g<3>{ih}",
            t,
            count=1,
        )
    index.write_text(t, encoding="utf-8")
    print("HTML cache bumped to v=", V, flush=True)


def main():
    for stem, src in JOBS:
        if not src.exists():
            raise SystemExit(f"missing source for {stem}: {src}")
        # Keep a named upload master copy for the recipe trail
        master_copy = ASSETS / f"{stem}-upload-master.jpg"
        if not master_copy.exists() or master_copy.stat().st_mtime < src.stat().st_mtime:
            shutil.copy2(src, master_copy)
            print("saved", master_copy.name, flush=True)

    print("Loading anime 6B...", flush=True)
    sess = make_session()
    dims: dict[str, tuple[int, int]] = {}
    stems: list[str] = []
    for stem, src in JOBS:
        print(f"\n=== {stem} ===", flush=True)
        with Image.open(src) as im:
            print(f"  source {im.size} {src.name}", flush=True)
            if im.width > 2000:
                print("  WARNING: source >2000 — recipe will box-filter to 2×", flush=True)
        t0 = time.time()
        master = super_resolve(sess, src)
        print(f"  SR master {master.size}", flush=True)
        save_outputs(master, ASSETS / f"{stem}-anime6b-x4")
        save_outputs(master, OUT / f"{stem}-anime6b-x4")
        dims[stem] = export_site(stem, master)
        stems.append(stem)
        print(f"done {stem} in {time.time() - t0:.1f}s", flush=True)

    bump_html(stems, dims)
    print(f"\nAll {len(stems)} boards super-resolved (lessons 2–3).", flush=True)


if __name__ == "__main__":
    main()
