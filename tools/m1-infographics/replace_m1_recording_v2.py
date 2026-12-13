#!/usr/bin/env python3
"""Expand M1 Recording the diagnosis to 4 boards + ADHD 4K recipe.

Boards: overview · inattentive · hyperactive-impulsive · combined.
(DOM pointed at prevalence, but uploads are presentation/recording content.)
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

V = 23

JOBS = [
    (
        "m1-recording-1-overview",
        "At a glance",
        "Presentation, severity and remission",
        "image-94ba789d-7305-400e-85b9-cb99d75a71a6.jpg",
        "Recording an ADHD diagnosis: presentation, severity and partial remission. "
        "Presentation does not change medicine choice; it changes what you measure. "
        "Three presentations (combined, inattentive, hyperactive-impulsive), severity "
        "mild to severe, partial-remission pathway, and a reminder that presentation "
        "is not a fixed type. Teaching illustration.",
        "Three details to record at diagnosis — they shape the plan and what you track.",
    ),
    (
        "m1-recording-2-inattentive",
        "Inattentive",
        "Predominantly inattentive presentation",
        "image-ecfb09b3-84ab-47b3-9e69-2a8818844d75.jpg",
        "Predominantly inattentive presentation: inattention threshold met, "
        "hyperactivity-impulsivity not. Everyday examples at school (age 9), work "
        "(age 28) and home (age 45), with assessment questions and practical next "
        "steps. Teaching illustration — one example alone does not establish ADHD.",
        "Inattention threshold met; hyperactivity-impulsivity is below threshold.",
    ),
    (
        "m1-recording-3-hyperactive",
        "Hyperactive-impulsive",
        "Predominantly hyperactive-impulsive presentation",
        "image-803a7c24-c991-43c9-91b6-3460e4e2e1e9.jpg",
        "Predominantly hyperactive-impulsive presentation: hyperactivity-impulsivity "
        "threshold met, inattention not. Everyday examples at school (age 7), with "
        "friends (age 16) and work (age 32), with assessment questions and practical "
        "supports. Teaching illustration.",
        "Hyperactivity-impulsivity threshold met; inattention is below threshold.",
    ),
    (
        "m1-recording-4-combined",
        "Combined",
        "Combined presentation",
        "image-0832c4d2-589d-441c-b41a-50549cfe62cf.jpg",
        "Combined presentation: both symptom domains meet threshold. Everyday "
        "examples at school (age 10), work (age 29) and home (age 40), with "
        "interpretation notes, assessment questions and action steps covering both "
        "domains. Teaching illustration.",
        "Both domains meet threshold — look for real evidence of each, not one example of each.",
    ),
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


def panel_html(i: int, job: tuple, dim: tuple[int, int], n: int) -> str:
    stem, _tab, title, _src, alt, rule = job
    iw, ih = dim
    return (
        f'<div class="gst-p" role="tabpanel" data-i="{i}"'
        f'{" hidden" if i else ""}>'
        f'<div class="gst-band"><div class="gst-head">'
        f'<span class="gst-l">{i + 1}</span>'
        f"<div><span class=\"gst-k\">Picture {i + 1} of {n}</span>"
        f"<h4>{title}</h4></div></div>"
        f'<p class="gst-rule">{rule}</p></div>'
        f'<div class="gst-body"><figure class="m1-pic m1-illustrated" '
        f'id="m1-recording-{i + 1}" data-title="{title}">'
        f'<button type="button" class="ag-zoom-trigger" '
        f'aria-label="Enlarge illustration: {title}" aria-haspopup="dialog">'
        f"<picture>"
        f'<source type="image/webp" '
        f'srcset="images/{stem}-1080.webp?v={V} 1080w, '
        f'images/{stem}-2160.webp?v={V} 2160w, '
        f'images/{stem}-full.webp?v={V} 4096w" '
        f'sizes="(max-width: 1100px) 100vw, 1000px">'
        f'<img src="images/{stem}-2160.jpg?v={V}" '
        f'srcset="images/{stem}-1080.jpg?v={V} 1080w, '
        f'images/{stem}-2160.jpg?v={V} 2160w" '
        f'sizes="(max-width: 1100px) 100vw, 1000px" '
        f'alt="{alt}" width="{iw}" height="{ih}" '
        f'loading="{"eager" if i == 0 else "lazy"}" decoding="async">'
        f"</picture>"
        f'<span class="course-poster-enlarge"><span aria-hidden="true">⤢</span> '
        f"Open large view <span>Read the labels · zoom to actual size</span></span>"
        f"</button>"
        f"<figcaption><div class=\"course-poster-links\">"
        f'<a href="images/{stem}-full.webp?v={V}" target="_blank" rel="noopener">'
        f"Open full size ↗</a></div></figcaption>"
        f"</figure></div></div>"
    )


def rebuild_lesson(dims: dict[str, tuple[int, int]]):
    index = ROOT / "index.html"
    t = index.read_text(encoding="utf-8")
    start = t.find('data-title="Recording the diagnosis"')
    if start < 0:
        raise SystemExit("lesson not found")
    sec_start = t.rfind("<section", 0, start)
    sec_end = t.find("</section>", start) + len("</section>")
    old = t[sec_start:sec_end]
    icd = re.search(r'(<details class="mx">.*?</details>)\s*$', old, re.S)
    # Prefer ICD dropdown if present inside lesson
    if not icd:
        icd = re.search(r'(<details class="mx">[\s\S]*?ICD-11[\s\S]*?</details>)', old)
    icd_html = icd.group(1) if icd else ""

    n = len(JOBS)
    tabs = "".join(
        f'<button type="button" role="tab" class="gst-t" data-i="{i}" '
        f'aria-selected="{"true" if i == 0 else "false"}">'
        f"<b>{i + 1}</b><span>{job[1]}</span></button>"
        for i, job in enumerate(JOBS)
    )
    panels = "".join(panel_html(i, job, dims[job[0]], n) for i, job in enumerate(JOBS))
    new = (
        f'<section class="lesson" data-title="Recording the diagnosis" data-min="5">'
        f'<h2 class="ls-h">Presentation, severity and remission</h2>'
        f'<div class="m3k"><span>Key idea</span>'
        f"<p>A diagnosis is recorded with <strong>three details</strong>: "
        f"presentation, severity, and (when it applies) partial remission. "
        f"Then step through everyday examples of each presentation.</p></div>"
        f'<div class="gst gst-{n} gst-gal m1-recording-gal" data-gst>'
        f'<div class="gst-track" role="tablist" '
        f'aria-label="Recording the diagnosis in {n} pictures">{tabs}</div>'
        f"{panels}</div>{icd_html}</section>"
    )
    t = t[:sec_start] + new + t[sec_end:]
    index.write_text(t, encoding="utf-8")
    print("HTML rebuilt", flush=True)

    css = ROOT / "css" / "styles.css"
    c = css.read_text(encoding="utf-8")
    # Update track columns to 4
    c2, nsub = re.subn(
        r"#m1 \.m1-recording-gal \.gst-track\{grid-template-columns:repeat\(\d+,minmax\(0,1fr\)\);width:100%\}",
        f"#m1 .m1-recording-gal .gst-track{{grid-template-columns:repeat({n},minmax(0,1fr));width:100%}}",
        c,
        count=1,
    )
    if nsub:
        css.write_text(c2, encoding="utf-8")
        print(f"CSS: recording track → {n} columns", flush=True)
    else:
        print("CSS: track rule not found — check manually", flush=True)

    t2 = index.read_text(encoding="utf-8")
    t2, nsub = re.subn(
        r'(css/styles\.css\?v=)[^"\']+',
        rf"\g<1>20261121-rec{V}",
        t2,
        count=1,
    )
    if nsub:
        index.write_text(t2, encoding="utf-8")
        print("styles.css cache bumped", flush=True)


def main():
    for stem, _tab, _title, src_name, _alt, _rule in JOBS:
        src = ASSETS / src_name
        if not src.exists():
            raise SystemExit(f"missing {src}")
        shutil.copy2(src, ASSETS / f"{stem}-upload-master.jpg")

    print("Loading anime 6B...", flush=True)
    sess = make_session()
    dims: dict[str, tuple[int, int]] = {}
    for stem, _tab, _title, src_name, _alt, _rule in JOBS:
        src = ASSETS / src_name
        print(f"\n=== {stem} ===", flush=True)
        with Image.open(src) as im:
            print(f"  source {im.size} {src_name}", flush=True)
        t0 = time.time()
        master = super_resolve(sess, src)
        print(f"  SR {master.size}", flush=True)
        save_outputs(master, ASSETS / f"{stem}-anime6b-x4")
        save_outputs(master, OUT / f"{stem}-anime6b-x4")
        dims[stem] = export_site(stem, master)
        print(f"done in {time.time() - t0:.1f}s", flush=True)

    rebuild_lesson(dims)
    print(f"\nRecording lesson now {len(JOBS)} boards.", flush=True)


if __name__ == "__main__":
    main()
