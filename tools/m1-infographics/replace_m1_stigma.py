#!/usr/bin/env python3
"""Replace M1 'Stigma and self-belief' with uploaded boards + ADHD 4K recipe."""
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

V = 25

JOBS = [
    (
        "m1-stigma-1-cycle",
        "The cycle",
        "Stigma and self-belief: the cycle",
        "image-270fa8d4-9e41-4c37-9f49-9487c6d12bb5.jpg",
        "Stigma and self-belief: the cycle. Stigma is negative belief or unfair "
        "treatment linked to ADHD. A five-step cycle — repeated difficulty, "
        "negative messages, internalised belief, shame or anxiety, then masking "
        "or avoidance — with ways to interrupt it and an Alex (28) vignette. "
        "One possible formulation, not everyone's experience.",
        "Repeated criticism can become self-belief — the cycle can be interrupted with understanding and practical support.",
    ),
    (
        "m1-stigma-2-forms",
        "Forms & effects",
        "Four forms of stigma and what they do",
        "image-3bafc367-1822-4472-8703-c205414bca33.jpg",
        "Stigma and self-belief overview: the cycle, four forms (public, "
        "structural, by association, self-stigma), effects on life such as "
        "masking and avoiding help, and recognise–ask–act in clinical practice. "
        "Stigma is not a diagnostic test.",
        "Public, structural, associative and self-stigma can all shape what people tell you and whether they seek help.",
    ),
    (
        "m1-stigma-3-clinic",
        "In clinic",
        "Stigma in clinical practice: recognise, ask, act",
        "image-72218702-3205-424a-b4de-82432677e471.jpg",
        "Stigma in clinical practice: recognise, ask, act — at assessment, "
        "diagnostic feedback, pharmacy counter and review. Turn the model into "
        "a shared plan with accommodations and measurable goals. Coping with "
        "huge effort versus a supported plan. Stigma is not itself a diagnostic test.",
        "Listen without blame. Assess impairment. Agree practical support. Review together.",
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
        f'id="m1-stigma-{i + 1}" data-title="{title}">'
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
    start = t.find('id="m1-stigma"')
    if start < 0:
        raise SystemExit("lesson not found")
    sec_start = t.rfind("<section", 0, start)
    sec_end = t.find("</section>", start) + len("</section>")
    old = t[sec_start:sec_end]
    deeper = re.search(r'(<div class="deeper">.*?</div>)\s*$', old, re.S)
    deeper_html = deeper.group(1) if deeper else (
        '<div class="deeper"><span>Go deeper:</span>'
        '<a href="#m2-models">Explaining ADHD with thinking models (Module 2)</a>'
        '<a href="#sp">Masking in women and girls (Section E)</a>'
        '<a href="#m9">Counselling at the counter (Module 9)</a></div>'
    )

    n = len(JOBS)
    tabs = "".join(
        f'<button type="button" role="tab" class="gst-t" data-i="{i}" '
        f'aria-selected="{"true" if i == 0 else "false"}">'
        f"<b>{i + 1}</b><span>{job[1]}</span></button>"
        for i, job in enumerate(JOBS)
    )
    panels = "".join(panel_html(i, job, dims[job[0]], n) for i, job in enumerate(JOBS))
    new = (
        f'<section class="lesson" id="m1-stigma" data-title="Stigma and self-belief" data-min="5">'
        f'<h2 class="ls-h">Stigma and self-belief</h2>'
        f'<div class="gst gst-{n} gst-gal m1-stigma-gal" data-gst>'
        f'<div class="gst-track" role="tablist" '
        f'aria-label="Stigma and self-belief in {n} pictures">{tabs}</div>'
        f"{panels}</div>{deeper_html}</section>"
    )
    t = t[:sec_start] + new + t[sec_end:]
    index.write_text(t, encoding="utf-8")
    print("HTML rebuilt", flush=True)

    css = ROOT / "css" / "styles.css"
    c = css.read_text(encoding="utf-8")
    block = (
        "\n#m1 .m1-stigma-gal .gst-band{padding:1rem 1.2rem 0}\n"
        "#m1 .m1-stigma-gal .gst-body{padding:.5rem 1.2rem .2rem}\n"
        "#m1 .m1-stigma-gal .gst-p{padding:0}\n"
        f"#m1 .m1-stigma-gal .gst-track{{grid-template-columns:repeat({n},minmax(0,1fr));width:100%}}\n"
        "#m1 .m1-stigma-gal .gst-t{min-width:0;width:100%}\n"
        "@media (max-width:700px){#m1 .m1-stigma-gal .gst-band,#m1 .m1-stigma-gal .gst-body{padding-left:1rem;padding-right:1rem}}\n"
    )
    if "m1-stigma-gal" not in c:
        marker = "#m1 .m1-who-gal .gst-t{min-width:0;width:100%}"
        if marker in c:
            c = c.replace(marker, marker + block, 1)
        else:
            c += block
        css.write_text(c, encoding="utf-8")
        print("CSS: added m1-stigma-gal", flush=True)
    else:
        print("CSS: m1-stigma-gal already present", flush=True)

    t2 = index.read_text(encoding="utf-8")
    t2, nsub = re.subn(
        r'(css/styles\.css\?v=)[^"\']+',
        rf"\g<1>20261121-stigma{V}",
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
    print(f"\nStigma lesson replaced ({len(JOBS)} boards).", flush=True)


if __name__ == "__main__":
    main()
