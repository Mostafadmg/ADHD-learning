#!/usr/bin/env python3
"""Replace M1 prevalence lesson lead with uploaded board + ADHD 4K recipe.

Only the clear prevalence board is used. Other attached drafts were either
presentation/recording variants (lesson already rebuilt) or stigma boards with
garbled text (rejected).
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

V = 26
STEM = "m1-prevalence-1-common"
SRC = ASSETS / "image-69eac3eb-c16d-4672-a171-fa6d9cd4f159.jpg"
TITLE = "How common is ADHD?"
ALT = (
    "How common is ADHD? Prevalence means the proportion meeting criteria at a "
    "point in time; it is not the same as diagnosis. About 5% of children and "
    "young people and about 2.5–3% of adults. One person’s pathway from primary "
    "school through adult assessment, with interpretation cautions and what to "
    "ask. Educational illustration — clinical assessment is individual."
)
RULE = "Population estimates guide awareness — they do not diagnose the person in front of you."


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


def rebuild_lesson(dim: tuple[int, int]):
    index = ROOT / "index.html"
    t = index.read_text(encoding="utf-8")
    start = t.find('id="m1-prevalence-lesson"')
    if start < 0:
        raise SystemExit("lesson not found")
    sec_start = t.rfind("<section", 0, start)
    sec_end = t.find("</section>", start) + len("</section>")
    old = t[sec_start:sec_end]

    # Keep the "why everyday difficulties matter" block and any life-course figure
    why = re.search(
        r'(<h3>Why everyday difficulties matter</h3>[\s\S]*)\s*$',
        old,
    )
    # Also try capturing from cost-grid / life-course if h3 wording differs
    if not why:
        why = re.search(
            r'(<h3>[^<]*[Mm]atter[^<]*</h3>[\s\S]*)$',
            old,
        )
    why_html = why.group(1).rstrip() if why else ""
    # Drop old stat-grid / leading prose that the board replaces; keep deeper impact content
    if not why_html:
        # fallback: keep from first h3 after stats
        m = re.search(r'(<h3>[\s\S]*)</section>\s*$', old)
        why_html = m.group(1) if m else ""

    iw, ih = dim
    fig = (
        f'<div class="gst gst-1 gst-gal m1-prevalence-gal" data-gst>'
        f'<div class="gst-track" role="tablist" aria-label="How common ADHD is">'
        f'<button type="button" role="tab" class="gst-t" data-i="0" aria-selected="true">'
        f"<b>1</b><span>Prevalence</span></button></div>"
        f'<div class="gst-p" role="tabpanel" data-i="0">'
        f'<div class="gst-band"><div class="gst-head">'
        f'<span class="gst-l">1</span>'
        f"<div><span class=\"gst-k\">Picture 1 of 1</span><h4>{TITLE}</h4></div></div>"
        f'<p class="gst-rule">{RULE}</p></div>'
        f'<div class="gst-body"><figure class="m1-pic m1-illustrated" '
        f'id="m1-prevalence-1" data-title="{TITLE}">'
        f'<button type="button" class="ag-zoom-trigger" '
        f'aria-label="Enlarge illustration: {TITLE}" aria-haspopup="dialog">'
        f"<picture>"
        f'<source type="image/webp" '
        f'srcset="images/{STEM}-1080.webp?v={V} 1080w, '
        f'images/{STEM}-2160.webp?v={V} 2160w, '
        f'images/{STEM}-full.webp?v={V} 4096w" '
        f'sizes="(max-width: 1100px) 100vw, 1000px">'
        f'<img src="images/{STEM}-2160.jpg?v={V}" '
        f'srcset="images/{STEM}-1080.jpg?v={V} 1080w, '
        f'images/{STEM}-2160.jpg?v={V} 2160w" '
        f'sizes="(max-width: 1100px) 100vw, 1000px" '
        f'alt="{ALT}" width="{iw}" height="{ih}" loading="eager" decoding="async">'
        f"</picture>"
        f'<span class="course-poster-enlarge"><span aria-hidden="true">⤢</span> '
        f"Open large view <span>Read the labels · zoom to actual size</span></span>"
        f"</button>"
        f"<figcaption><div class=\"course-poster-links\">"
        f'<a href="images/{STEM}-full.webp?v={V}" target="_blank" rel="noopener">'
        f"Open full size ↗</a></div></figcaption>"
        f"</figure></div></div></div>"
    )

    new = (
        f'<section class="lesson m1-l8" data-title="How common it is and why it matters" '
        f'data-min="9" id="m1-prevalence-lesson" data-illustrated="true">'
        f'<h2 class="ls-h">How common is it, and why it matters</h2>'
        f'<div class="m3k"><span>Key idea</span>'
        f"<p>About <strong>5%</strong> of children and young people and "
        f"<strong>2.5–3%</strong> of adults meet ADHD criteria. Prevalence is a "
        f"population estimate — it guides awareness, not an individual diagnosis.</p></div>"
        f"{fig}{why_html}</section>"
    )
    t = t[:sec_start] + new + t[sec_end:]
    index.write_text(t, encoding="utf-8")
    print("HTML rebuilt", flush=True)

    css = ROOT / "css" / "styles.css"
    c = css.read_text(encoding="utf-8")
    block = (
        "\n#m1 .m1-prevalence-gal .gst-band{padding:1rem 1.2rem 0}\n"
        "#m1 .m1-prevalence-gal .gst-body{padding:.5rem 1.2rem .2rem}\n"
        "#m1 .m1-prevalence-gal .gst-p{padding:0}\n"
        "#m1 .m1-prevalence-gal .gst-track{grid-template-columns:1fr;width:100%;max-width:12rem}\n"
        "#m1 .m1-prevalence-gal .gst-t{min-width:0;width:100%}\n"
    )
    if "m1-prevalence-gal" not in c:
        marker = "#m1 .m1-stigma-gal .gst-t{min-width:0;width:100%}"
        if marker in c:
            c = c.replace(marker, marker + block, 1)
        else:
            c += block
        css.write_text(c, encoding="utf-8")
        print("CSS: added m1-prevalence-gal", flush=True)

    t2 = index.read_text(encoding="utf-8")
    t2, nsub = re.subn(
        r'(css/styles\.css\?v=)[^"\']+',
        rf"\g<1>20261121-prev{V}",
        t2,
        count=1,
    )
    if nsub:
        index.write_text(t2, encoding="utf-8")
        print("styles.css cache bumped", flush=True)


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
    rebuild_lesson(dim)
    print(f"done in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
