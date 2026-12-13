#!/usr/bin/env python3
"""Replace M1 'Beyond the 18 symptoms' with uploaded boards + ADHD 4K recipe."""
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

V = 22

# stem, tab, title, source, alt, rule
JOBS = [
    (
        "m1-beyond-1-attention",
        "Attention",
        "Attention regulation, not an absence of attention",
        "image-211ddd01-bb48-4450-a036-2e348ef293c9.jpg",
        "ADHD: attention regulation, not an absence of attention. Side-by-side "
        "comparison of starting an uninteresting task, staying with distractions, "
        "and switching from a rewarding activity, with focus-over-time curves. "
        "ADHD changes the reliability of mental control; it does not determine "
        "intelligence or effort. Educational illustration, not a diagnostic test.",
        "ADHD changes how reliably attention and motivation are regulated — not whether someone can pay attention at all.",
    ),
    (
        "m1-beyond-2-emotion",
        "Emotion",
        "Adult emotional overwhelm: explore the pattern",
        "image-a1941c19-26a6-4708-bf29-3e0746f6d869.jpg",
        "Adult emotional overwhelm: emotional dysregulation often accompanies ADHD "
        "but is not one of the 18 criteria. Worked example of event, interpretation, "
        "sharp response and recovery; interpret carefully using duration, triggers, "
        "change from usual self and associated symptoms; assessment questions and "
        "practical next steps.",
        "Intense feelings are common with ADHD but not specific to it — map the pattern before you act.",
    ),
    (
        "m1-beyond-3-organisation",
        "Organisation",
        "Adult organisation: from intention to follow-through",
        "image-eee9d37f-01ea-456c-a02e-26cd745c4043.jpg",
        "Adult organisation: choosing priorities, sequencing actions and keeping "
        "track. Worked example of a report from clear brief to competing tasks, "
        "missed deadline and a visible next-action plan. Interpret against symptom "
        "count, duration, childhood onset, settings and impairment; assessment "
        "questions and a four-step action plan.",
        "Knowing what to do is not the same as getting it done — look for a repeated pattern with real consequences.",
    ),
    (
        "m1-beyond-4-distractibility",
        "Distractibility",
        "Adult distractibility: follow the switch and return",
        "image-9b68df48-6a00-462d-9a58-503947a3ff17.jpg",
        "Adult distractibility: attention switches to competing inputs and return "
        "is often harder. Worked example of starting a report, notification capture, "
        "losing the next action, and re-orientating. Ask about frequency, "
        "persistence and impact; sleep, anxiety, mood and environment can influence "
        "attention. Assessment questions and practical supports including a "
        "next-action cue.",
        "Everyone gets distracted — what matters clinically is the repeated switch and the cost of returning.",
    ),
    (
        "m1-beyond-5-restlessness",
        "Restlessness",
        "Adult restlessness: visible movement and inner experience",
        "image-6de2a69d-37ea-4b0e-bb1a-cf4c7fc5ad8c.jpg",
        "Adult restlessness: hyperactivity is often less overt and can be a "
        "subjective need to move. Worked meeting example covering sitting still, "
        "visible fidgeting, inner urge, and clinician checks of duration, settings "
        "and functional effect. Distinguish a lifelong ADHD-consistent pattern from "
        "recent or situation-specific causes; assessment questions and supports.",
        "Ask what sitting still feels like — restlessness is both seen and felt.",
    ),
    (
        "m1-beyond-6-childhood",
        "Childhood",
        "Adult assessment: reconstruct the childhood pattern",
        "image-80f1dfdb-7ae5-46f7-8934-7436fe6a4280.jpg",
        "Adult assessment: reconstruct the childhood pattern. Several symptoms must "
        "have been present before age 12. Gather examples in the person's words, "
        "informant accounts and records, compare settings on a developmental "
        "timeline, and distinguish a lifelong pattern from new adult-onset "
        "problems. Assessment questions and careful next steps when history is incomplete.",
        "ADHD is neurodevelopmental — several symptoms must have been present before age 12, even if no one named it then.",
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
        f'id="m1-beyond-{i + 1}" data-title="{title}">'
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
    start = t.find('data-title="Beyond the 18 symptoms"')
    if start < 0:
        raise SystemExit("lesson not found")
    sec_start = t.rfind("<section", 0, start)
    sec_end = t.find("</section>", start) + len("</section>")
    n = len(JOBS)
    tabs = "".join(
        f'<button type="button" role="tab" class="gst-t" data-i="{i}" '
        f'aria-selected="{"true" if i == 0 else "false"}">'
        f"<b>{i + 1}</b><span>{job[1]}</span></button>"
        for i, job in enumerate(JOBS)
    )
    panels = "".join(panel_html(i, job, dims[job[0]], n) for i, job in enumerate(JOBS))
    new = (
        f'<section class="lesson" data-title="Beyond the 18 symptoms" data-min="12">'
        f'<h2 class="ls-h">Beyond the 18 symptoms</h2>'
        f'<div class="m3k"><span>Key idea</span>'
        f"<p>These features are <strong>not diagnostic criteria</strong>, but they "
        f"are often what adults come in with. Step through the pictures: what it "
        f"looks like, how to interpret it carefully, and what to do next.</p></div>"
        f'<div class="gst gst-{n} gst-gal m1-beyond-gal" data-gst>'
        f'<div class="gst-track" role="tablist" '
        f'aria-label="Beyond the 18 symptoms in {n} pictures">{tabs}</div>'
        f"{panels}</div></section>"
    )
    t = t[:sec_start] + new + t[sec_end:]
    index.write_text(t, encoding="utf-8")
    print("HTML rebuilt", flush=True)

    css = ROOT / "css" / "styles.css"
    c = css.read_text(encoding="utf-8")
    block = (
        "\n#m1 .m1-beyond-gal .gst-band{padding:1rem 1.2rem 0}\n"
        "#m1 .m1-beyond-gal .gst-body{padding:.5rem 1.2rem .2rem}\n"
        "#m1 .m1-beyond-gal .gst-p{padding:0}\n"
        f"#m1 .m1-beyond-gal .gst-track{{grid-template-columns:repeat({n},minmax(0,1fr));width:100%}}\n"
        "#m1 .m1-beyond-gal .gst-t{min-width:0;width:100%}\n"
        "@media (max-width:900px){#m1 .m1-beyond-gal .gst-track{overflow-x:auto}}\n"
        "@media (max-width:700px){#m1 .m1-beyond-gal .gst-band,#m1 .m1-beyond-gal .gst-body{padding-left:1rem;padding-right:1rem}}\n"
    )
    if "m1-beyond-gal" not in c:
        marker = "#m1 .m1-recording-gal .gst-t{min-width:0;width:100%}"
        if marker in c:
            c = c.replace(marker, marker + block, 1)
        else:
            c += block
        css.write_text(c, encoding="utf-8")
        print("CSS: added m1-beyond-gal", flush=True)
    else:
        print("CSS: m1-beyond-gal already present", flush=True)

    t2 = index.read_text(encoding="utf-8")
    t2, nsub = re.subn(
        r'(css/styles\.css\?v=)[^"\']+',
        rf"\g<1>20261121-beyond{V}",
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
    print(f"\nBeyond lesson replaced ({len(JOBS)} boards).", flush=True)


if __name__ == "__main__":
    main()
