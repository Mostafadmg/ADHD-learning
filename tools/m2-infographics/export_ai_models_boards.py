"""Export AI-illustrated m2-models boards (steps 3–10) to 4K/2160/1080 and bump cache."""
from __future__ import annotations

import re
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ASSETS = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets"
)
OUT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\images")
INDEX = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html")
V = 11

BOARDS = [
    ("m2-models-2-skills", ASSETS / "image-7fa755c9-ccdd-46a8-8495-84547bc2ebe0.jpg"),
    ("m2-models-3-ask", ASSETS / "m2-models-3-ask-ai.jpg"),
    ("m2-models-4-brown", ASSETS / "m2-models-4-brown-ai.jpg"),
    ("m2-models-5-activation", ASSETS / "m2-models-5-activation-ai.jpg"),
    ("m2-models-6-focus", ASSETS / "m2-models-6-focus-ai.jpg"),
    ("m2-models-7-effort", ASSETS / "m2-models-7-effort-ai.jpg"),
    ("m2-models-8-emotion", ASSETS / "m2-models-8-emotion-ai.jpg"),
    ("m2-models-9-memory", ASSETS / "m2-models-9-memory-ai.jpg"),
    ("m2-models-10-action", ASSETS / "m2-models-10-action-ai.jpg"),
]

META_H4 = {
    "m2-models-2-skills": "Barkley and Brown — skills overview",
    "m2-models-3-ask": "Barkley in clinic — ask these",
    "m2-models-4-brown": "Brown — six skills that work together",
    "m2-models-5-activation": "Brown cluster 1 — Activation",
    "m2-models-6-focus": "Brown cluster 2 — Focus",
    "m2-models-7-effort": "Brown cluster 3 — Effort",
    "m2-models-8-emotion": "Brown cluster 4 — Emotion",
    "m2-models-9-memory": "Brown cluster 5 — Memory",
    "m2-models-10-action": "Brown cluster 6 — Action",
}

META_ALT = {
    "m2-models-2-skills": (
        "Infographic step 2 of 10: Barkley and Brown overview — behavioural inhibition, "
        "clinic questions, and Brown’s six clusters with examples of difficulty."
    ),
}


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


def export_one(stem: str, src: Path):
    if not src.exists():
        raise SystemExit(f"missing {src}")
    master = Image.open(src).convert("RGB")
    print(f"{stem} source {master.size}")
    full = upscale(master, 4096)
    full.save(OUT / f"{stem}-full.webp", "WEBP", quality=90, method=6)
    full.save(OUT / f"{stem}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    full.save(OUT / f"{stem}-4k.png", "PNG", optimize=True)
    for w in (2160, 1080):
        im = upscale(master, w)
        im.save(OUT / f"{stem}-{w}.jpg", "JPEG", quality=93, optimize=True, progressive=True)
        im.save(OUT / f"{stem}-{w}.webp", "WEBP", quality=90, method=6)
    print(" ", stem, "full", full.size)


def main():
    for stem, src in BOARDS:
        export_one(stem, src)

    t = INDEX.read_text(encoding="utf-8")
    for stem, _ in BOARDS:
        t = re.sub(
            rf'({stem}-(?:full|1080|2160)\.(?:webp|jpg))\?v=\d+',
            rf"\1?v={V}",
            t,
        )
        if stem in META_H4:
            h4 = META_H4[stem]
            t = re.sub(
                rf'(aria-label="Open full size: )[^"]*("(?=[^>]*>\s*<picture>\s*<source[^>]*{stem}))',
                rf"\1{h4}\2",
                t,
                count=1,
            )
        if stem in META_ALT:
            t = re.sub(
                rf'(images/{stem}-2160\.jpg\?v={V}"[^>]*alt=")[^"]*(")',
                rf"\1{META_ALT[stem]}\2",
                t,
                count=1,
            )

    # step 2 panel heading
    t = re.sub(
        r'(<span class="gst-k">Picture 2 of 10</span><h4>)[^<]*(</h4>)',
        rf"\1{META_H4['m2-models-2-skills']}\2",
        t,
        count=1,
    )
    # tab label stays Skills (short); optional rename to Overview
    t = re.sub(
        r'(data-i="1"[^>]*>\s*<b>2</b><span>)Skills(</span>)',
        r"\1Overview\2",
        t,
        count=1,
    )

    t = re.sub(
        r'css/styles\.css\?v=[^"]+',
        f"css/styles.css?v=20261120-ai{V}",
        t,
        count=1,
    )
    INDEX.write_text(t, encoding="utf-8")
    print("cache bumped to", V)


if __name__ == "__main__":
    main()
