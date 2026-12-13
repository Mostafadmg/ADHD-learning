"""Replace m2-models step 2 with uploaded Barkley + Brown overview board."""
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
    r"\assets\image-2eecc253-9e54-4959-894d-1126bba28cee.jpg"
)
ASSETS = SRC.parent
OUT = ROOT / "images"
STEM = "m2-models-2-skills"
V = 13
TITLE = "Barkley and Brown at a glance"
ALT = (
    "Infographic step 2 of 10: Thinking models Barkley and Brown — the big idea, "
    "Barkley’s pause and five executive functions, Brown’s six clusters, and how "
    "to use the models in clinic. They guide questions; they do not make the diagnosis."
)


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
    return ImageEnhance.Sharpness(out).enhance(1.06)


def main():
    if not SRC.exists():
        raise SystemExit(f"missing {SRC}")
    shutil.copy2(SRC, ASSETS / "m2-models-2-overview-upload-master.jpg")
    shutil.copy2(SRC, OUT / "m2-models-overview-src.jpg")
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

    iw, ih = sizes[1080]
    index = ROOT / "index.html"
    t = index.read_text(encoding="utf-8")
    t = re.sub(
        rf'({STEM}-(?:full|1080|2160)\.(?:webp|jpg))\?v=\d+',
        rf"\1?v={V}",
        t,
    )
    t = re.sub(
        r'(<span class="gst-k">Picture 2 of 10</span><h4>)[^<]*(</h4>)',
        rf"\1{TITLE}\2",
        t,
        count=1,
    )
    t = re.sub(
        rf'(aria-label="Open full size: )[^"]*("(?=[^>]*>\s*<picture>\s*<source[^>]*{STEM}))',
        rf"\1{TITLE}\2",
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
    t = re.sub(
        r'(data-i="1"[^>]*>\s*<b>2</b><span>)[^<]*(</span>)',
        r"\1Overview\2",
        t,
        count=1,
    )
    t = re.sub(
        r'css/styles\.css\?v=[^"]+',
        f"css/styles.css?v=20261120-ov{V}",
        t,
        count=1,
    )
    index.write_text(t, encoding="utf-8")
    print("patched step 2 -> Barkley+Brown overview, v=", V)


if __name__ == "__main__":
    main()
