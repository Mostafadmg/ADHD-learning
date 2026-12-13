"""Export readable m2-models boards to site sizes and patch the lesson gallery to 10 steps."""
from __future__ import annotations

import re
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ASSETS = Path(r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets")
OUT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\images")
INDEX = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html")

# Keep existing pause board; replace dense slides with readable ones
STEPS = [
    # stem used on site, source master
    ("m2-models-1-pause", ASSETS / "m2-models-1-pause-master.jpg", True),  # keep existing exports if master present
    ("m2-models-2-skills", ASSETS / "m2-models-2-skills-readable.jpg", False),
    ("m2-models-3-ask", ASSETS / "m2-models-3-clinic-readable.jpg", False),
    ("m2-models-4-brown", ASSETS / "m2-models-4-brown-overview-readable.jpg", False),
    ("m2-models-5-activation", ASSETS / "m2-models-5-activation-readable.jpg", False),
    ("m2-models-6-focus", ASSETS / "m2-models-6-focus-readable.jpg", False),
    ("m2-models-7-effort", ASSETS / "m2-models-7-effort-readable.jpg", False),
    ("m2-models-8-emotion", ASSETS / "m2-models-8-emotion-readable.jpg", False),
    ("m2-models-9-memory", ASSETS / "m2-models-9-memory-readable.jpg", False),
    ("m2-models-10-action", ASSETS / "m2-models-10-action-readable.jpg", False),
]

META = [
    ("Pause", "Barkley: the power of the pause", "Infographic step 1 of 10: Barkley’s pause model — inhibition first, then working memory, emotion control, inner speech, reconstitution and goal-directed action."),
    ("Skills", "Barkley’s six skills", "Infographic step 2 of 10: Barkley’s six skills with large cards — inhibition, working memory, arousal and affect, inner speech, reconstitution, goal-directed action."),
    ("Ask", "Barkley in clinic", "Infographic step 3 of 10: Barkley clinic questions for working memory, emotion and motivation, inner speech, and reconstitution."),
    ("Brown", "Brown’s six clusters", "Infographic step 4 of 10: Brown’s six executive-function clusters as an orchestra needing a conductor."),
    ("Activation", "Activation", "Infographic step 5 of 10: Brown Activation cluster — starting tasks, what patients say, differentials, what to ask, treatment goals."),
    ("Focus", "Focus", "Infographic step 6 of 10: Brown Focus cluster — sustaining and shifting attention, differentials, clinic question, review checks."),
    ("Effort", "Effort", "Infographic step 7 of 10: Brown Effort cluster — alertness and staying power, sleep and mood differentials, monitoring."),
    ("Emotion", "Emotion", "Infographic step 8 of 10: Brown Emotion cluster — frustration flooding, differentials, baseline mood and wear-off irritability."),
    ("Memory", "Memory", "Infographic step 9 of 10: Brown Memory cluster — working memory vs long-term memory, when to rule out other causes."),
    ("Action", "Action", "Infographic step 10 of 10: Brown Action cluster — noticing drift, informants, differentials including autism and mania."),
]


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
    out = out.filter(ImageFilter.UnsharpMask(radius=1.5, percent=135, threshold=2))
    out = ImageEnhance.Sharpness(out).enhance(1.06)
    return out


def export_one(stem: str, src: Path):
    if not src.exists():
        raise SystemExit(f"missing {src}")
    master = Image.open(src)
    print(f"export {src.name} {master.size} -> {stem}")
    full = upscale(master, 4096)
    full.save(OUT / f"{stem}-full.webp", "WEBP", quality=90, method=6)
    full.save(OUT / f"{stem}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    full.save(OUT / f"{stem}-4k.png", "PNG", optimize=True)
    for w in (2160, 1080):
        im = upscale(master, w)
        im.save(OUT / f"{stem}-{w}.jpg", "JPEG", quality=93, optimize=True, progressive=True)
        im.save(OUT / f"{stem}-{w}.webp", "WEBP", quality=90, method=6)
        print(" ", stem, w, im.size)


def fig(n: int, stem: str, title: str, alt: str) -> str:
    load = "eager" if n == 1 else "lazy"
    return (
        f'<figure class="m2-info">'
        f'<a href="images/{stem}-full.webp?v=5" target="_blank" rel="noopener" aria-label="Open full size: {title}">'
        f'<picture>'
        f'<source srcset="images/{stem}-1080.webp?v=5 1080w, images/{stem}-2160.webp?v=5 2160w" sizes="(max-width: 1100px) 100vw, 1000px" type="image/webp">'
        f'<img src="images/{stem}-2160.jpg?v=5" srcset="images/{stem}-1080.jpg?v=5 1080w, images/{stem}-2160.jpg?v=5 2160w" sizes="(max-width: 1100px) 100vw, 1000px" alt="{alt}" width="1080" height="1440" decoding="async" loading="{load}">'
        f'</picture></a>'
        f'<figcaption>Step {n} of 10 · tap to open full size</figcaption></figure>'
    )


def build_lesson_html() -> str:
    tabs = []
    panels = []
    for i, ((stem, _src, _keep), (short, h4, alt)) in enumerate(zip(STEPS, META)):
        n = i + 1
        tabs.append(
            f'<button type="button" role="tab" class="gst-t" data-i="{i}" aria-selected="{"true" if i==0 else "false"}"><b>{n}</b><span>{short}</span></button>'
        )
        hidden = "" if i == 0 else " hidden"
        panels.append(
            f'<div class="gst-p" role="tabpanel" data-i="{i}"{hidden}>'
            f'<div class="gst-band"><div class="gst-head"><span class="gst-l">{n}</span>'
            f'<div><span class="gst-k">Picture {n} of 10</span><h4>{h4}</h4></div></div></div>'
            f'<div class="gst-body">{fig(n, stem, h4, alt)}</div></div>'
        )
    # Keep the existing Read-it-as-text content by extracting later; here only gallery
    return (
        '<section class="lesson" id="m2-models" data-title="Thinking models: Barkley and Brown" data-min="8">'
        '<h2 class="ls-h">Thinking models: Barkley and Brown</h2>'
        '<div class="gst gst-gal m2-models-gal" data-gst>'
        f'<div class="gst-track" role="tablist" aria-label="Thinking models in ten pictures">{"".join(tabs)}</div>'
        f'{"".join(panels)}'
        '<div class="gst-nav"><button type="button" class="btn secondary gst-go" data-d="-1">← Previous</button>'
        '<span class="gst-pos" aria-live="polite">1 of 10</span>'
        '<button type="button" class="btn gst-go" data-d="1">Next →</button></div></div>'
    )


def patch_index():
    html = INDEX.read_text(encoding="utf-8")
    m = re.search(r'<section class="lesson" id="m2-models".*?</section>', html, re.S)
    if not m:
        raise SystemExit("m2-models lesson missing")
    old = m.group(0)
    # Preserve the outer "Read it as text" details (may contain a nested details).
    det = re.search(
        r'<details class="mx"><summary><span class="mx-t"><b>Read it as text</b>.*</details>\s*(?=</section>)',
        old,
        re.S,
    )
    if not det:
        raise SystemExit("read-as-text details missing")
    details_html = det.group(0).rstrip()
    new_lesson = build_lesson_html() + details_html + "</section>"
    html2 = html[: m.start()] + new_lesson + html[m.end() :]
    if "20261120-models10" not in html2:
        html2 = re.sub(r'css/styles\.css\?v=[^"]+', "css/styles.css?v=20261120-models10", html2, count=1)
    INDEX.write_text(html2, encoding="utf-8")
    print("patched m2-models to 10 readable steps")


def ensure_css():
    css_path = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\css\styles.css")
    css = css_path.read_text(encoding="utf-8")
    marker = "/* m2-models 10-step track */"
    block = (
        f"\n{marker}\n"
        "#m2 .m2-models-gal .gst-track{grid-template-columns:repeat(10,minmax(0,1fr))}\n"
        "@media (max-width:900px){#m2 .m2-models-gal .gst-track{grid-template-columns:repeat(10,minmax(64px,1fr));overflow-x:auto}}\n"
    )
    if marker not in css:
        css_path.write_text(css + block, encoding="utf-8")
        print("css track added")
    else:
        print("css track already present")


def main():
    for stem, src, keep_pause in STEPS:
        if keep_pause:
            # re-export pause from its master if present; else leave current files
            if src.exists():
                export_one(stem, src)
            else:
                pause_alt = OUT / "m2-models-1-pause-2160.jpg"
                if not pause_alt.exists():
                    raise SystemExit("pause assets missing")
                print("keeping existing pause exports")
            continue
        export_one(stem, src)
    ensure_css()
    patch_index()
    print("done")


if __name__ == "__main__":
    main()
