#!/usr/bin/env python3
"""Replace Module 1 Lesson 1 with uploaded boards + ADHD 4K recipe."""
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

V = 20

# stem, tab label, title, source upload id, alt
JOBS = [
    (
        "m1-what-1-development",
        "Development",
        "What “neurodevelopmental” means",
        "image-e8501c07-3fd7-446e-96b9-cd7562bba91f.jpg",
        "Infographic step 1 of 9: What neurodevelopmental means — starts early, not acquired, part of a family of conditions.",
    ),
    (
        "m1-what-2-brain",
        "The brain",
        "What is different in the brain",
        "image-1b862b78-8203-4725-aa67-ce61ea43c038.jpg",
        "Infographic step 2 of 9: What is different in the brain — the manager and five jobs, dopamine and noradrenaline.",
    ),
    (
        "m1-what-3-symptoms",
        "Symptoms",
        "Two groups of symptoms, three presentations",
        "image-fb3c4933-cc85-4759-a886-c8c80cb9ddbf.jpg",
        "Infographic step 3 of 9: Two symptom groups and three presentations — inattention, hyperactivity-impulsivity, combined.",
    ),
    (
        "m1-what-4-everyday",
        "Everyday",
        "What separates ADHD from ordinary forgetfulness",
        "image-27a51c12-a39d-46b2-afba-dc18e1ab1e90.jpg",
        "Infographic step 4 of 9: The three Ps — persistent, pervasive and problematic — what separates ADHD from ordinary forgetfulness.",
    ),
    (
        "m1-what-5-across",
        "Across life",
        "It changes shape as people grow up",
        "image-897f6494-69d8-412b-a24f-103de894d648.jpg",
        "Infographic step 5 of 9: ADHD across life — how the same pattern looks different in childhood and adulthood.",
    ),
    (
        "m1-what-6-pattern",
        "Pattern",
        "Childhood ADHD: a pattern, not one distracted moment",
        "image-d418a304-9209-45a0-85c9-44c52b302f18.jpg",
        "Infographic step 6 of 9: Childhood ADHD as a persistent pattern — worked example, careful interpretation, questions and action.",
    ),
    (
        "m1-what-7-settings",
        "Settings",
        "Different settings: combine the evidence",
        "image-0d0f350a-b886-4f5a-a047-0aebf3d9139e.jpg",
        "Infographic step 7 of 9: Different settings — combine home, school and the child’s account; scales do not diagnose alone.",
    ),
    (
        "m1-what-8-impairment",
        "Impairment",
        "Impairment: connect symptoms with real consequences",
        "image-f9c6c10f-2d33-44d2-99fe-828824d4d7f7.jpg",
        "Infographic step 8 of 9: Impairment — connect symptoms with real consequences for learning, relationships and wellbeing.",
    ),
    (
        "m1-what-9-support",
        "Support",
        "From concern to assessment and practical support",
        "image-732bd1ab-d6ff-437c-b3a7-ed9d4639374c.jpg",
        "Infographic step 9 of 9: From concern to assessment and practical support — listen, record examples, arrange next steps.",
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
    """Export course sizes from the anime-6B master (width-based, like m2-models)."""
    full = master if master.width == 4096 else downscale(master, 4096)
    full.save(OUT / f"{stem}-full.webp", "WEBP", quality=90, method=6)
    full.save(OUT / f"{stem}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    full.save(OUT / f"{stem}-4k.png", "PNG", optimize=True)
    # Keep native SR master too when it is already the delivery size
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


def panel_html(i: int, n: int, stem: str, title: str, alt: str, iw: int, ih: int) -> str:
    return (
        f'<div class="gst-p" role="tabpanel" data-i="{i}">'
        f'<div class="gst-band"><div class="gst-head"><span class="gst-l">{i + 1}</span>'
        f'<div><span class="gst-k">Picture {i + 1} of {n}</span><h4>{title}</h4></div></div></div>'
        f'<div class="gst-body"><figure class="m2-info">'
        f'<a href="images/{stem}-full.webp?v={V}" target="_blank" rel="noopener" '
        f'aria-label="Open full size: {title}">'
        f'<picture>'
        f'<source type="image/webp" srcset="images/{stem}-1080.webp?v={V} 1080w, '
        f'images/{stem}-2160.webp?v={V} 2160w, images/{stem}-full.webp?v={V} 4096w" '
        f'sizes="(max-width: 1100px) 100vw, 1000px">'
        f'<img src="images/{stem}-2160.jpg?v={V}" '
        f'srcset="images/{stem}-1080.jpg?v={V} 1080w, images/{stem}-2160.jpg?v={V} 2160w" '
        f'sizes="(max-width: 1100px) 100vw, 1000px" alt="{alt}" '
        f'width="{iw}" height="{ih}" decoding="async" loading="{"eager" if i == 0 else "lazy"}">'
        f"</picture></a>"
        f'<figcaption>Step {i + 1} of {n} · tap to open full size</figcaption>'
        f"</figure></div></div>"
    )


def build_lesson(dims: dict[str, tuple[int, int]]) -> str:
    n = len(JOBS)
    tabs = "".join(
        f'<button type="button" role="tab" class="gst-t" data-i="{i}" '
        f'aria-selected="{"true" if i == 0 else "false"}">'
        f'<b>{i + 1}</b><span>{tab}</span></button>'
        for i, (_, tab, *_) in enumerate(JOBS)
    )
    panels = "".join(
        panel_html(i, n, stem, title, alt, *dims[stem])
        for i, (stem, _tab, title, _src, alt) in enumerate(JOBS)
    )
    return (
        f'<section class="lesson" data-title="What ADHD is" data-min="8">'
        f'<h2 class="ls-h">What ADHD is</h2>'
        f'<div class="gst gst-9 gst-gal m1-what-gal" data-gst>'
        f'<div class="gst-track" role="tablist" aria-label="What ADHD is in nine pictures">'
        f"{tabs}</div>{panels}</div></section>"
    )


def patch_css():
    css = ROOT / "css" / "styles.css"
    t = css.read_text(encoding="utf-8")
    block = (
        "\n/* m1 What ADHD is — 9-step gallery */\n"
        "#m1 .m1-what-gal .gst-track{grid-template-columns:repeat(9,minmax(0,1fr));width:100%}\n"
        "#m1 .m1-what-gal .gst-t{min-width:0;width:100%}\n"
        "@media (max-width:900px){#m1 .m1-what-gal .gst-track{grid-template-columns:repeat(9,minmax(0,1fr));overflow-x:auto}}\n"
        ".gst-9 .gst-track{grid-template-columns:repeat(9,minmax(0,1fr))}\n"
    )
    if "m1-what-gal" not in t:
        t += block
        css.write_text(t, encoding="utf-8")
        print("css: added m1-what-gal rules", flush=True)
    else:
        print("css: m1-what-gal already present", flush=True)


def main():
    patch_css()
    print("Loading anime 6B...", flush=True)
    sess = make_session()
    dims = {}
    for stem, tab, title, src_name, alt in JOBS:
        src = ASSETS / src_name
        if not src.exists():
            raise SystemExit(f"missing {src}")
        master_copy = ASSETS / f"{stem}-upload-master.jpg"
        shutil.copy2(src, master_copy)
        print(f"\n=== {stem} ({tab}) ===", flush=True)
        t0 = time.time()
        master = super_resolve(sess, src)
        save_outputs(master, ASSETS / f"{stem}-anime6b-x4")
        save_outputs(master, OUT / f"{stem}-anime6b-x4")
        dims[stem] = export_site(stem, master)
        print(f"done in {time.time() - t0:.1f}s", flush=True)

    lesson = build_lesson(dims)
    index = ROOT / "index.html"
    t = index.read_text(encoding="utf-8")
    t2, n = re.subn(
        r'<section class="lesson" data-title="What ADHD is".*?</section>',
        lesson,
        t,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"lesson replace count={n}")
    t2 = re.sub(
        r'css/styles\.css\?v=[^"]+',
        f"css/styles.css?v=20261120-m1what{V}",
        t2,
        count=1,
    )
    index.write_text(t2, encoding="utf-8")
    print("\nLesson 1 replaced with 9-board gallery, v=", V, flush=True)


if __name__ == "__main__":
    main()
