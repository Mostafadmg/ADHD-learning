#!/usr/bin/env python3
"""Replace M1 'Who gets missed' with uploaded boards + ADHD 4K recipe."""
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

V = 24

JOBS = [
    (
        "m1-who-1-girls",
        "Girls and women",
        "Girls and women: look beyond the visible behaviour",
        "image-6f08c2d4-7790-4281-b2c2-df587257e149.jpg",
        "Girls and women: ADHD can be overlooked when difficulties are less "
        "disruptive, hidden by extra effort, or mistaken for anxiety or "
        "perfectionism. Worked example from quiet classroom behaviour through "
        "home support and higher adult demands to a full clinical picture. "
        "Greater awareness, not automatic diagnosis.",
        "Look beyond a calm appearance — ask what keeping up actually requires.",
    ),
    (
        "m1-who-2-early",
        "Early history",
        "Early and family history: reasons to look more closely",
        "image-72c5739e-33bb-4763-9084-725b29d391bd.jpg",
        "Early and family history: preterm birth, looked-after contexts and a "
        "close relative with ADHD are reasons for greater awareness, not proof. "
        "Bring records and accounts into an integrated assessment of current "
        "needs and developmental history without blame.",
        "Birth, care and family history raise alertness — they do not diagnose ADHD.",
    ),
    (
        "m1-who-3-neuro",
        "Neuro & health",
        "Neurodevelopment and health: avoid one-label explanations",
        "image-5db01a1a-ee1f-4bfa-ba05-82f8867d6d56.jpg",
        "Neurodevelopment and health: autism, tics, learning difficulties, "
        "epilepsy and acquired brain injury can coexist with or mimic attention "
        "problems. Separate lifelong patterns from episodic or newly acquired "
        "changes. One diagnosis should not explain every symptom.",
        "Separate lifelong developmental patterns from episodic or new problems.",
    ),
    (
        "m1-who-4-overshadow",
        "Other diagnoses",
        "When another diagnosis draws all the attention",
        "image-d6ea1d19-3713-475f-9501-1e1c3756acea.jpg",
        "Diagnostic overshadowing: an existing label such as ODD, anxiety or "
        "depression can pull attention away from ADHD. Compare lifelong "
        "difficulties across settings with changes that track a mood episode. "
        "Conditions can coexist — another diagnosis does not erase the need to "
        "assess developmental patterns.",
        "Ask whether ADHD could also be part of the picture — conditions can coexist.",
    ),
    (
        "m1-who-5-justice",
        "Care & justice",
        "Recognition in care and justice settings",
        "image-b968297f-3301-4295-9ba9-9f271f0f8530.jpg",
        "Recognition in substance-use and justice settings: explore current "
        "concerns, earlier history, impact across settings and alternative "
        "explanations. Greater awareness means appropriate assessment of "
        "specific concerns, not universal screening or automatic diagnosis.",
        "Awareness means exploring a concern — not blanket screening or automatic diagnosis.",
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
        f'id="m1-who-{i + 1}" data-title="{title}">'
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
    start = t.find('id="m1-recognition-lesson"')
    if start < 0:
        raise SystemExit("lesson not found")
    sec_start = t.rfind("<section", 0, start)
    sec_end = t.find("</section>", start) + len("</section>")
    old = t[sec_start:sec_end]
    deep = re.search(
        r'(<details class="mx"><summary><span class="mx-t"><b>Deep dive:.*?</details>)',
        old,
        re.S,
    )
    deep_html = deep.group(1) if deep else ""

    n = len(JOBS)
    tabs = "".join(
        f'<button type="button" role="tab" class="gst-t" data-i="{i}" '
        f'aria-selected="{"true" if i == 0 else "false"}">'
        f"<b>{i + 1}</b><span>{job[1]}</span></button>"
        for i, job in enumerate(JOBS)
    )
    panels = "".join(panel_html(i, job, dims[job[0]], n) for i, job in enumerate(JOBS))
    contexts = (
        '<details class="mx"><summary><span class="mx-t">'
        "<b>Contexts that call for greater awareness</b>"
        "<small>Not automatic diagnosis — NICE recognition groups</small></span>"
        '<span class="mx-chev" aria-hidden="true"></span></summary><div class="mx-b">'
        '<ul class="risk-grid">'
        "<li><strong>Born preterm</strong></li>"
        "<li><strong>Looked-after children</strong><span>and young people</span></li>"
        "<li><strong>ODD or conduct disorder</strong><span>children and young people</span></li>"
        "<li><strong>Mood disorders</strong><span>such as anxiety or depression, in children and young people</span></li>"
        "<li><strong>Family history</strong><span>a close relative with ADHD</span></li>"
        "<li><strong>Epilepsy</strong></li>"
        "<li><strong>Other neurodevelopmental conditions</strong><span>autism, tics, intellectual disability, specific learning difficulties</span></li>"
        "<li><strong>Adult mental health conditions</strong></li>"
        "<li><strong>Substance misuse</strong><span>current or past</span></li>"
        "<li><strong>Criminal justice contact</strong><span>youth or adult system</span></li>"
        "<li><strong>Acquired brain injury</strong><span>check timing of onset</span></li>"
        "</ul>"
        "<p><strong>Girls and women</strong> are under-recognised: they are less likely to be "
        "referred, more likely to have undiagnosed ADHD, and more likely to be given another "
        "diagnosis instead. Section E (<a href=\"#sp\">Special presentations</a>) covers this in depth.</p>"
        "<p>NICE also says <strong>do not run universal screening</strong> for ADHD in nurseries or schools.</p>"
        "</div></details>"
    )
    new = (
        f'<section class="lesson" data-title="Who gets missed" data-min="7" '
        f'id="m1-recognition-lesson">'
        f'<h2 class="ls-h">Who gets missed</h2>'
        f'<div class="m3k"><span>Key idea</span>'
        f"<p>ADHD can be overlooked when difficulties are less visible, another "
        f"diagnosis dominates, or the developmental history is incomplete. "
        f"These contexts call for <strong>greater awareness</strong>, not an automatic diagnosis.</p></div>"
        f'<div class="gst gst-{n} gst-gal m1-who-gal" data-gst>'
        f'<div class="gst-track" role="tablist" '
        f'aria-label="Who gets missed in {n} pictures">{tabs}</div>'
        f"{panels}</div>{contexts}{deep_html}</section>"
    )
    t = t[:sec_start] + new + t[sec_end:]
    index.write_text(t, encoding="utf-8")
    print("HTML rebuilt", flush=True)

    css = ROOT / "css" / "styles.css"
    c = css.read_text(encoding="utf-8")
    block = (
        "\n#m1 .m1-who-gal .gst-band{padding:1rem 1.2rem 0}\n"
        "#m1 .m1-who-gal .gst-body{padding:.5rem 1.2rem .2rem}\n"
        "#m1 .m1-who-gal .gst-p{padding:0}\n"
        f"#m1 .m1-who-gal .gst-track{{grid-template-columns:repeat({n},minmax(0,1fr));width:100%}}\n"
        "#m1 .m1-who-gal .gst-t{min-width:0;width:100%}\n"
        "@media (max-width:900px){#m1 .m1-who-gal .gst-track{overflow-x:auto}}\n"
        "@media (max-width:700px){#m1 .m1-who-gal .gst-band,#m1 .m1-who-gal .gst-body{padding-left:1rem;padding-right:1rem}}\n"
    )
    if "m1-who-gal" not in c:
        marker = "#m1 .m1-beyond-gal .gst-t{min-width:0;width:100%}"
        if marker in c:
            c = c.replace(marker, marker + block, 1)
        else:
            c += block
        css.write_text(c, encoding="utf-8")
        print("CSS: added m1-who-gal", flush=True)
    else:
        c2, nsub = re.subn(
            r"#m1 \.m1-who-gal \.gst-track\{grid-template-columns:repeat\(\d+,minmax\(0,1fr\)\);width:100%\}",
            f"#m1 .m1-who-gal .gst-track{{grid-template-columns:repeat({n},minmax(0,1fr));width:100%}}",
            c,
            count=1,
        )
        if nsub:
            css.write_text(c2, encoding="utf-8")
        print("CSS: m1-who-gal updated", flush=True)

    t2 = index.read_text(encoding="utf-8")
    t2, nsub = re.subn(
        r'(css/styles\.css\?v=)[^"\']+',
        rf"\g<1>20261121-who{V}",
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
    print(f"\nWho gets missed replaced ({len(JOBS)} boards).", flush=True)


if __name__ == "__main__":
    main()
