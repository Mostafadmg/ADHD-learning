"""Replace m2-models step 3 (Ask) with the uploaded Brown clusters detail board."""
from __future__ import annotations

import re
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
SRC = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning"
    r"\assets\image-b9c70398-ad7a-46d0-8356-154b2dc064d9.jpg"
)
ASSETS = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets"
)
OUT = ROOT / "images"
STEM = "m2-models-3-ask"
V = 8

TITLE = "Brown’s six clusters in detail"
ALT = (
    "Infographic step 3 of 10: Brown’s six clusters in detail — Activation, Focus, "
    "Effort, Emotion, Memory and Action — with what you hear, differentials, clinic "
    "questions and why each matters for treatment."
)
TAB = "Ask"  # keep tab label; board is the clinic-questions map


def upscale(im: Image.Image, width: int) -> Image.Image:
    w, h = im.size
    if w == width:
        return im.convert("RGB")
    nh = int(round(h * (width / float(w))))
    arr = np.array(im.convert("RGB"))
    cur, cw = arr, w
    while cw * 2 < width:
        nw = cw * 2
        nh2 = int(round(h * (nw / float(w))))
        cur = cv2.resize(cur, (nw, nh2), interpolation=cv2.INTER_LANCZOS4)
        cw = nw
    cur = cv2.resize(cur, (width, nh), interpolation=cv2.INTER_LANCZOS4)
    out = Image.fromarray(cur)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.4, percent=130, threshold=2))
    out = ImageEnhance.Sharpness(out).enhance(1.06)
    return out


def main():
    if not SRC.exists():
        raise SystemExit(f"missing upload {SRC}")
    master_path = ASSETS / "m2-models-3-ask-upload-master.jpg"
    shutil.copy2(SRC, master_path)
    master = Image.open(SRC).convert("RGB")
    print("source", master.size)

    full = upscale(master, 4096)
    full.save(OUT / f"{STEM}-full.webp", "WEBP", quality=90, method=6)
    full.save(OUT / f"{STEM}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    full.save(OUT / f"{STEM}-4k.png", "PNG", optimize=True)
    print("full", full.size)

    sizes = {}
    for w in (2160, 1080):
        im = upscale(master, w)
        im.save(OUT / f"{STEM}-{w}.jpg", "JPEG", quality=93, optimize=True, progressive=True)
        im.save(OUT / f"{STEM}-{w}.webp", "WEBP", quality=90, method=6)
        sizes[w] = im.size
        print(w, im.size)

    # intrinsic size for layout reserve (use 1080 export)
    iw, ih = sizes[1080]

    index = ROOT / "index.html"
    t = index.read_text(encoding="utf-8")

    # bump cache on this stem
    t = re.sub(
        rf'({STEM}-(?:full|1080|2160)\.(?:webp|jpg))\?v=\d+',
        rf"\1?v={V}",
        t,
    )

    # update aria-label / alt / width height for the ask figure
    t = re.sub(
        rf'aria-label="Open full size: [^"]*"(?=[^>]*>\s*<picture>\s*<source[^>]*{STEM})',
        f'aria-label="Open full size: {TITLE}"',
        t,
        count=1,
    )
    t = re.sub(
        rf'(images/{STEM}-2160\.jpg\?v={V}"[^>]*alt=")[^"]*(")',
        rf"\1{ALT}\2",
        t,
        count=1,
    )
    t = re.sub(
        rf'(images/{STEM}-2160\.jpg\?v={V}"[^>]*width=")(\d+)(" height=")(\d+)',
        rf"\g<1>{iw}\g<3>{ih}",
        t,
        count=1,
    )

    # panel heading next to Picture 3 of 10
    t = re.sub(
        r'(<span class="gst-k">Picture 3 of 10</span><h4>)[^<]*(</h4>)',
        rf"\1{TITLE}\2",
        t,
        count=1,
    )

    # css cache bump
    t2 = t
    for old, new in (
        ("styles.css?v=20261120-skillsfix2", f"styles.css?v=20261120-ask{V}"),
        ("styles.css?v=20261120-skillsfix", f"styles.css?v=20261120-ask{V}"),
        ("styles.css?v=20261120-models10b", f"styles.css?v=20261120-ask{V}"),
    ):
        if old in t2:
            t2 = t2.replace(old, new, 1)
            break
    else:
        t2 = re.sub(
            r'css/styles\.css\?v=[^"]+',
            f"css/styles.css?v=20261120-ask{V}",
            t2,
            count=1,
        )

    index.write_text(t2, encoding="utf-8")
    print(f"patched step 3 Ask -> upload board, v={V}")


if __name__ == "__main__":
    main()
