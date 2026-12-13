#!/usr/bin/env python3
"""Replace M1 'Recording the diagnosis' with uploaded boards + ADHD 4K recipe.

Uses the clean icon overview + the '1 of 3: Presentation' board as a 2-tab
gallery. Two other overview drafts were near-duplicates and are not shipped.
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

V = 21

# stem, tab, title, source, alt, rule line under tab
JOBS = [
    (
        "m1-recording-1-overview",
        "At a glance",
        "Presentation, severity and remission",
        "image-a93253df-e7de-4e38-b722-a09bb6e2d0a8.jpg",
        "Recording an ADHD diagnosis: three details — presentation (past 6 months, "
        "A1/A2 thresholds), severity (mild, moderate, severe), and in partial "
        "remission when full criteria were met before but fewer are met now with "
        "ongoing impairment. Presentation does not change the medicine; it changes "
        "what you measure. Presentation is not a fixed type.",
        "Three details to record at diagnosis. Each shapes the treatment plan and the outcomes you track.",
    ),
    (
        "m1-recording-2-presentation",
        "Presentation",
        "Recording an ADHD diagnosis — presentation",
        "image-32d815cb-1db9-4a2c-a2d5-cb3b2c400399.jpg",
        "Recording an ADHD diagnosis, 1 of 3: presentation. Two domains (A1 "
        "inattention and A2 hyperactivity-impulsivity), age thresholds (6 of 9 "
        "up to 16; 5 of 9 from 17), and worked examples of predominantly "
        "inattentive, predominantly hyperactive-impulsive, and combined "
        "presentations. Presentation describes the current six-month pattern, "
        "not a fixed type; symptom counts alone do not diagnose ADHD.",
        "Presentation is based on which domain(s) meet the threshold in the past 6 months.",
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
    stem, tab, title, _src, alt, rule = job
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
    # include from <section ... through </section>
    sec_start = t.rfind("<section", 0, start)
    sec_end = t.find("</section>", start) + len("</section>")
    n = len(JOBS)
    tabs = "".join(
        f'<button type="button" role="tab" class="gst-t" data-i="{i}" '
        f'aria-selected="{"true" if i == 0 else "false"}">'
        f"<b>{i + 1}</b><span>{job[1]}</span></button>"
        for i, job in enumerate(JOBS)
    )
    panels = "".join(
        panel_html(i, job, dims[job[0]], n) for i, job in enumerate(JOBS)
    )
    # Keep everyday examples + ICD-11 depth; boards carry the main teaching
    # Extract existing examples + ICD block from old lesson
    old = t[sec_start:sec_end]
    ex = re.search(
        r'(<div class="m1-example-intro" id="presentation-examples">.*?</p>\s*'
        r'<p class="pz-note">.*?</p>)',
        old,
        re.S,
    )
    icd = re.search(r'(<details class="mx">.*?</details>)', old, re.S)
    examples = ""
    if ex:
        examples = (
            f'<details class="mx"><summary><span class="mx-t">'
            f"<b>Everyday examples of each presentation</b>"
            f"<small>Fictional scenarios — optional practice</small></span>"
            f'<span class="mx-chev" aria-hidden="true"></span></summary>'
            f'<div class="mx-b">{ex.group(1)}</div></details>'
        )
    icd_html = icd.group(1) if icd else ""

    new = (
        f'<section class="lesson" data-title="Recording the diagnosis" data-min="5">'
        f'<h2 class="ls-h">Presentation, severity and remission</h2>'
        f'<div class="m3k"><span>Key idea</span>'
        f"<p>A diagnosis is recorded with <strong>three details</strong>: "
        f"presentation, severity, and (when it applies) partial remission. "
        f"They shape the plan and what you measure — not which medicine comes first.</p></div>"
        f'<div class="gst gst-{n} gst-gal m1-recording-gal" data-gst>'
        f'<div class="gst-track" role="tablist" '
        f'aria-label="Recording the diagnosis in {n} pictures">{tabs}</div>'
        f"{panels}</div>"
        f"{examples}{icd_html}</section>"
    )
    t = t[:sec_start] + new + t[sec_end:]
    index.write_text(t, encoding="utf-8")
    print("HTML rebuilt", flush=True)

    css = ROOT / "css" / "styles.css"
    c = css.read_text(encoding="utf-8")
    block = (
        "\n#m1 .m1-recording-gal .gst-band{padding:1rem 1.2rem 0}\n"
        "#m1 .m1-recording-gal .gst-body{padding:.5rem 1.2rem .2rem}\n"
        "#m1 .m1-recording-gal .gst-body .m2-info{margin:0}\n"
        "#m1 .m1-recording-gal .gst-p{padding:0}\n"
        f"#m1 .m1-recording-gal .gst-track{{grid-template-columns:repeat({n},minmax(0,1fr));width:100%}}\n"
        "#m1 .m1-recording-gal .gst-t{min-width:0;width:100%}\n"
        "@media (max-width:700px){#m1 .m1-recording-gal .gst-band,#m1 .m1-recording-gal .gst-body{padding-left:1rem;padding-right:1rem}}\n"
    )
    if "m1-recording-gal" not in c:
        # insert after m1-rules-gal block if present
        marker = "#m1 .m1-rules-gal .gst-t{min-width:0;width:100%}"
        if marker in c:
            c = c.replace(marker, marker + block, 1)
        else:
            c += block
        css.write_text(c, encoding="utf-8")
        print("CSS: added m1-recording-gal", flush=True)
    else:
        print("CSS: m1-recording-gal already present", flush=True)

    # bump styles.css ?v= in index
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
    print("\nRecording lesson replaced (2 boards).", flush=True)


if __name__ == "__main__":
    main()
