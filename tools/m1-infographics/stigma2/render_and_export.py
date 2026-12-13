"""Render typeset stigma-2 poster and export site sizes + wire index.html."""
from __future__ import annotations

import re
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = ROOT / "images"
ASSETS = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets"
)
INDEX = ROOT / "index.html"
STEM = "m1-stigma-2-forms"
V = 26

W, H = 864, 1152
# Target ~4096 tall (same idea as m2 prefrontal render)
SCALE = 4096 / H

VIGNETTE_MAP = {
    "hero.jpg": "m1-stigma2-vignette-hero.jpg",
    "public.jpg": "m1-stigma2-vignette-public.jpg",
    "structural.jpg": "m1-stigma2-vignette-structural.jpg",
    "association.jpg": "m1-stigma2-vignette-association.jpg",
    "self.jpg": "m1-stigma2-vignette-self.jpg",
}


def copy_vignettes() -> None:
    dest = HERE / "vignettes"
    dest.mkdir(parents=True, exist_ok=True)
    for local, remote in VIGNETTE_MAP.items():
        src = ASSETS / remote
        if not src.exists():
            raise SystemExit(f"missing vignette {src}")
        shutil.copy2(src, dest / local)
        print("vignette", local, Image.open(dest / local).size)


def render() -> Image.Image:
    master = HERE / "m1-stigma-2-forms-typeset-master.png"
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(
            viewport={"width": W, "height": H},
            device_scale_factor=SCALE,
        )
        page = context.new_page()
        page.goto((HERE / "poster.html").resolve().as_uri(), wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")
        page.wait_for_timeout(800)
        page.screenshot(path=str(master), type="png", full_page=False, animations="disabled")
        browser.close()
    im = Image.open(master).convert("RGB")
    print("master", im.size, master)
    return im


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


def export(master: Image.Image) -> tuple[int, int]:
    # Keep typeset master as native + upload backup
    upload = ASSETS / f"{STEM}-upload-master.jpg"
    master.save(upload, "JPEG", quality=95, optimize=True, progressive=True)
    master.save(OUT / f"{STEM}-anime6b-native.png", "PNG", optimize=True)

    full = master if master.width >= 4096 else downscale(master, 4096)
    if master.width > 4096:
        full = downscale(master, 4096)
    elif master.width < 4096:
        # already high from playwright; also keep a 4096-wide if taller-based
        if master.width != 4096:
            full = downscale(master, min(4096, master.width)) if master.width > 4096 else master

    # Prefer exact export from master
    full = master.convert("RGB")
    full.save(OUT / f"{STEM}-full.webp", "WEBP", quality=90, method=6)
    full.save(OUT / f"{STEM}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    full.save(OUT / f"{STEM}-4k.png", "PNG", optimize=True)

    sizes = {}
    for w in (2160, 1080):
        im = downscale(full, w)
        im.save(OUT / f"{STEM}-{w}.jpg", "JPEG", quality=93, optimize=True, progressive=True)
        im.save(OUT / f"{STEM}-{w}.webp", "WEBP", quality=90, method=6)
        sizes[w] = im.size
        print(f"  site {w}", im.size)
    return sizes[1080]


def bump_html(dim: tuple[int, int]) -> None:
    t = INDEX.read_text(encoding="utf-8")
    # bump any m1-stigma-2-forms ?v=NN
    t2, n = re.subn(
        rf"(images/{STEM}-[^\"'?]+)\?v=\d+",
        rf"\1?v={V}",
        t,
    )
    # update width/height on the stigma-2 img if present
    iw, ih = dim
    t2, n2 = re.subn(
        rf'(alt="Stigma and self-belief overview:[^"]*" width=")\d+(" height=")\d+"',
        rf'\g<1>{iw}\g<2>{ih}"',
        t2,
        count=1,
    )
    # Better alt for focused board
    new_alt = (
        "Four forms of stigma and what they do: public, structural, by association "
        "and self-stigma; channels (direct, indirect, anticipated); effects such as "
        "masking, withholding diagnosis and avoiding help; assessment questions; "
        "and listen–separate–support actions. Stigma is not a diagnostic test."
    )
    t2, n3 = re.subn(
        r'alt="Stigma and self-belief overview:[^"]*"',
        f'alt="{new_alt}"',
        t2,
        count=1,
    )
    INDEX.write_text(t2, encoding="utf-8")
    print(f"index: v bump {n}, dims {n2}, alt {n3}")


def main() -> None:
    copy_vignettes()
    master = render()
    dim = export(master)
    bump_html(dim)
    print("done", STEM, "v=", V, "1080=", dim)


if __name__ == "__main__":
    main()
