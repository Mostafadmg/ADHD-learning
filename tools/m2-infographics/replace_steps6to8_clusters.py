"""Replace m2-models steps 6–8 with Emotion/Memory/Action; trim to 8; fix m1 tabs."""
from __future__ import annotations

import re
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
ASSETS = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets"
)
OUT = ROOT / "images"
V = 17

STEPS = [
    {
        "src": ASSETS / "image-40b060b5-dc86-44cf-9e92-54031729c33a.jpg",
        "stem": "m2-models-6-focus",
        "n": 6,
        "i": 5,
        "tab": "Emotion",
        "title": "Emotion — managing frustration and feelings",
        "alt": (
            "Infographic step 6 of 8: Brown cluster Emotion — managing frustration "
            "and feelings. What you hear, differentials, ask this, why it matters "
            "for treatment, and a clinic tip. Strong feelings can disrupt self-control "
            "and task persistence."
        ),
        "master": "m2-models-6-emotion-upload-master.jpg",
    },
    {
        "src": ASSETS / "image-724fb08a-6e89-41c3-a950-18fadffb6499.jpg",
        "stem": "m2-models-7-effort",
        "n": 7,
        "i": 6,
        "tab": "Memory",
        "title": "Memory — holding and finding information",
        "alt": (
            "Infographic step 7 of 8: Brown cluster Memory — holding and finding "
            "information. What you hear, differentials, ask this, why it matters "
            "for treatment, and a clinic tip. In ADHD the problem is often the mental "
            "notepad, not general intelligence."
        ),
        "master": "m2-models-7-memory-upload-master.jpg",
    },
    {
        "src": ASSETS / "image-a392c128-5370-4c74-b2e1-54ce76f656b3.jpg",
        "stem": "m2-models-8-emotion",
        "n": 8,
        "i": 7,
        "tab": "Action",
        "title": "Action — noticing and adjusting behaviour",
        "alt": (
            "Infographic step 8 of 8: Brown cluster Action — noticing and adjusting "
            "behaviour. What you hear, differentials, ask this, why it matters for "
            "treatment, and a clinic tip. Action problems are often about "
            "self-monitoring in the moment."
        ),
        "master": "m2-models-8-action-upload-master.jpg",
    },
]

MODELS_TABS = [
    "Pause",
    "Overview",
    "Activation",
    "Focus",
    "Effort",
    "Emotion",
    "Memory",
    "Action",
]

M1_TABS = ["Development", "The brain", "Symptoms", "Everyday", "Across life"]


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


def export_step(step: dict) -> tuple[int, int]:
    src = step["src"]
    if not SRC_ok(src):
        raise SystemExit(f"missing {src}")
    shutil.copy2(src, ASSETS / step["master"])
    master = Image.open(src).convert("RGB")
    stem = step["stem"]
    print(step["tab"], "source", master.size)

    full = upscale(master, 4096)
    full.save(OUT / f"{stem}-full.webp", "WEBP", quality=90, method=6)
    full.save(OUT / f"{stem}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    full.save(OUT / f"{stem}-4k.png", "PNG", optimize=True)

    sizes = {}
    for w in (2160, 1080):
        im = upscale(master, w)
        im.save(OUT / f"{stem}-{w}.jpg", "JPEG", quality=93, optimize=True, progressive=True)
        im.save(OUT / f"{stem}-{w}.webp", "WEBP", quality=90, method=6)
        sizes[w] = im.size
        print(" ", w, im.size)
    return sizes[1080]


def SRC_ok(p: Path) -> bool:
    return p.exists()


def close_div(html: str, start: int) -> int:
    """start points at '<div'; return index just after matching closing </div>."""
    assert html.startswith("<div", start)
    depth = 0
    pos = start
    while pos < len(html):
        if html.startswith("<div", pos):
            depth += 1
            pos = html.find(">", pos) + 1
            continue
        if html.startswith("</div>", pos):
            depth -= 1
            pos += 6
            if depth == 0:
                return pos
            continue
        pos += 1
    raise RuntimeError("unclosed div")


def patch_models_section(sec: str, dims: list[tuple[dict, tuple[int, int]]]) -> str:
    # Rebuild track with 8 tabs
    track_new = (
        '<div class="gst-track" role="tablist" aria-label="Thinking models in eight pictures">'
        + "".join(
            f'<button type="button" role="tab" class="gst-t" data-i="{i}" '
            f'aria-selected="{"true" if i == 0 else "false"}">'
            f'<b>{i + 1}</b><span>{label}</span></button>'
            for i, label in enumerate(MODELS_TABS)
        )
        + "</div>"
    )
    sec = re.sub(
        r'<div class="gst-track" role="tablist" aria-label="Thinking models in [^"]+">.*?</div>',
        track_new,
        sec,
        count=1,
        flags=re.S,
    )

    # Find gallery root after track — collect panels 0..9, keep 0..7
    # Locate first gst-p
    first = sec.find('<div class="gst-p"')
    if first < 0:
        raise SystemExit("no gst-p in models")
    # Walk panels
    panels = []
    pos = first
    while pos < len(sec) and sec.startswith('<div class="gst-p"', pos):
        end = close_div(sec, pos)
        panels.append(sec[pos:end])
        pos = end
        while pos < len(sec) and sec[pos] in " \n\r\t":
            pos += 1
    if len(panels) < 8:
        raise SystemExit(f"expected >=8 panels, got {len(panels)}")

    keep = panels[:8]
    # Patch image metadata inside keep for steps 6-8
    for step, (iw, ih) in dims:
        stem = step["stem"]
        n = step["n"]
        i = step["i"]
        title = step["title"]
        alt = step["alt"]
        p = keep[i]
        p = re.sub(
            rf'({stem}-(?:full|1080|2160)\.(?:webp|jpg))\?v=\d+',
            rf"\1?v={V}",
            p,
        )
        p = re.sub(
            rf'(<span class="gst-k">Picture {n} of )\d+(</span><h4>)[^<]*(</h4>)',
            rf"\g<1>8\2{title}\3",
            p,
            count=1,
        )
        p = re.sub(
            rf'(aria-label="Open full size: )[^"]*(")',
            rf"\1{title}\2",
            p,
            count=1,
        )
        p = re.sub(
            rf'(images/{stem}-2160\.jpg\?v={V}"[^>]*alt=")[^"]*(")',
            rf"\1{alt}\2",
            p,
            count=1,
        )
        p = re.sub(
            rf'(images/{stem}-2160\.jpg\?v={V}"[^>]*width=")(\d+)(" height=")(\d+)',
            rf"\g<1>{iw}\g<3>{ih}",
            p,
            count=1,
        )
        p = re.sub(r"(Step \d+ of )\d+", rf"\g<1>8", p)
        p = re.sub(r"(step \d+ of )\d+", rf"\g<1>8", p)
        # gst-l number stays n
        keep[i] = p

    # Fix of-10 → of-8 on panels 1–5
    for i in range(5):
        keep[i] = re.sub(r"(Picture \d+ of )\d+", r"\g<1>8", keep[i])
        keep[i] = re.sub(r"(Step \d+ of )\d+", r"\g<1>8", keep[i])
        keep[i] = re.sub(r"(step \d+ of )\d+", r"\g<1>8", keep[i])

    # Also bump cache on steps 2–5 stems already replaced if present — leave as-is

    rebuilt = "".join(keep)
    # Replace from first panel through end of last original panel (before trailing close divs)
    # Find end of last original panel block
    last_end = first
    pos = first
    for _ in panels:
        last_end = close_div(sec, pos)
        pos = last_end
        while pos < len(sec) and sec[pos] in " \n\r\t":
            pos += 1

    sec = sec[:first] + rebuilt + sec[last_end:]
    return sec


def fix_m1_tabs(t: str) -> str:
    m = re.search(
        r'(<section class="lesson" data-title="What ADHD is".*?</section>)',
        t,
        re.S,
    )
    if not m:
        return t
    sec = m.group(1)
    track = (
        '<div class="gst-track" role="tablist" aria-label="What ADHD is, in five steps">'
        + "".join(
            f'<button type="button" role="tab" class="gst-t" data-i="{i}" '
            f'aria-selected="{"true" if i == 0 else "false"}">'
            f'<b>{i + 1}</b><span>{label}</span></button>'
            for i, label in enumerate(M1_TABS)
        )
        + "</div>"
    )
    sec2 = re.sub(
        r'<div class="gst-track" role="tablist" aria-label="What ADHD is, in five steps">.*?</div>',
        track,
        sec,
        count=1,
        flags=re.S,
    )
    return t[: m.start()] + sec2 + t[m.end() :]


def main():
    dims = []
    for step in STEPS:
        dims.append((step, export_step(step)))

    index = ROOT / "index.html"
    t = index.read_text(encoding="utf-8")
    t = fix_m1_tabs(t)

    m = re.search(r'(<section class="lesson" id="m2-models".*?</section>)', t, re.S)
    if not m:
        raise SystemExit("m2-models missing")
    sec = patch_models_section(m.group(1), dims)
    t = t[: m.start()] + sec + t[m.end() :]

    t = re.sub(
        r'css/styles\.css\?v=[^"]+',
        f"css/styles.css?v=20261120-clu{V}",
        t,
        count=1,
    )
    index.write_text(t, encoding="utf-8")
    print("done: steps 6–8 + trim to 8 + m1 tabs restored, v=", V)


if __name__ == "__main__":
    main()
