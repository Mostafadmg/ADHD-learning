"""Rebuild m2-models steps 2–10 as large-type HTML boards (4K capture).

Keeps the same clinic copy. Removes cramped six-cluster detail grids:
Brown overview only names the clusters; each cluster is its own full slide.
"""
from __future__ import annotations

import re
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from playwright.sync_api import sync_playwright

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
HERE = ROOT / "tools" / "m2-infographics"
OUT = ROOT / "images"
V = 9

SHARED_CSS = """
*{box-sizing:border-box}
body{margin:0;background:#e8eef4;font-family:"Source Sans 3",sans-serif;color:#243447}
.board{width:1080px;height:1440px;margin:0 auto;background:#fff;border-radius:18px;overflow:hidden;
  box-shadow:0 10px 40px rgba(22,50,79,.18);display:flex;flex-direction:column}
.hdr{background:linear-gradient(180deg,#16324f,#1c3f63);color:#fff;padding:26px 32px;
  display:flex;justify-content:space-between;gap:16px;align-items:flex-start;flex:none}
.hdr h1{margin:0;font-family:Nunito,sans-serif;font-weight:800;font-size:28px;letter-spacing:.02em}
.hdr h1 span{color:#f2c14e}
.hdr p{margin:10px 0 0;font-size:18px;line-height:1.35;color:#d7e6f5;max-width:720px}
.badge{flex:none;background:#f2c14e;color:#16324f;font-family:Nunito,sans-serif;font-weight:800;
  font-size:16px;border-radius:999px;padding:12px 18px;white-space:nowrap}
.body{padding:22px 28px 18px;background:#f3f6fa;display:grid;gap:14px;flex:1;align-content:start}
.foot{background:#16324f;color:#fff;padding:18px 28px;font-size:19px;font-weight:700;
  text-align:center;flex:none;line-height:1.35}
.foot span{color:#f2c14e}
.title-row{display:grid;grid-template-columns:1fr 160px;gap:14px;align-items:center}
.title-row h2{margin:0;font-family:Nunito,sans-serif;font-size:36px;color:#16324f;line-height:1.15}
.title-row .hero{width:160px;height:160px;border-radius:20px;background:linear-gradient(180deg,#fff,#eef3f8);
  border:2px solid #d7e0ea;display:grid;place-items:center;font-size:72px}
.tag{display:inline-block;background:#f2c14e;color:#16324f;font-family:Nunito,sans-serif;
  font-weight:800;font-size:15px;border-radius:8px;padding:6px 12px;margin-bottom:8px}
.block{background:#fff;border:1.5px solid #d7e0ea;border-radius:14px;overflow:hidden}
.block .bh{background:#f2c14e;color:#16324f;font-family:Nunito,sans-serif;font-weight:800;
  font-size:18px;padding:10px 16px;display:flex;align-items:center;gap:10px}
.block .bb{padding:12px 16px 14px;font-size:20px;line-height:1.4;font-weight:600}
.block .bb .q{color:#0b6664}
.chips{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.chip{background:#fff;border:1.5px solid #d7e0ea;border-radius:14px;padding:16px 18px;
  display:grid;grid-template-columns:48px 1fr;gap:12px;align-items:center;min-height:110px}
.chip .n{width:48px;height:48px;border-radius:50%;background:#16324f;color:#f2c14e;
  font-family:Nunito,sans-serif;font-weight:800;font-size:22px;display:grid;place-items:center}
.chip h3{margin:0 0 4px;font-family:Nunito,sans-serif;font-size:22px;color:#16324f}
.chip p{margin:0;font-size:17px;line-height:1.3;font-weight:600;color:#3a4a5a}
.ask-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ask-card{background:#fff;border:1.5px solid #d7e0ea;border-radius:14px;padding:16px 18px;min-height:150px}
.ask-card .lab{font-family:Nunito,sans-serif;font-weight:800;font-size:15px;color:#16324f;
  background:#e8f4f2;display:inline-block;border-radius:8px;padding:4px 10px;margin-bottom:8px}
.ask-card p{margin:0;font-size:19px;line-height:1.35;font-weight:600}
.lead{background:#fff8e0;border:2px solid #f2c14e;border-radius:14px;padding:16px 18px}
.lead p{margin:0;font-size:24px;line-height:1.35;font-weight:700;color:#16324f}
.lead .k{font-size:15px;font-weight:800;color:#8a6a12;letter-spacing:.04em;text-transform:uppercase;margin-bottom:6px}
"""


def page(title_sub: str, step: str, body: str, foot: str) -> str:
    return f"""<!doctype html>
<html lang="en-GB"><head>
<meta charset="utf-8"/>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800&family=Source+Sans+3:wght@500;600;700&display=swap" rel="stylesheet">
<style>{SHARED_CSS}</style>
</head><body>
<div class="board" id="board">
  <header class="hdr">
    <div>
      <h1><span>MODULE 2</span> · LESSON 3 — THINKING MODELS</h1>
      <p>{title_sub}</p>
    </div>
    <div class="badge">{step}</div>
  </header>
  <div class="body">{body}</div>
  <div class="foot">{foot}</div>
</div>
</body></html>"""


def block(icon: str, label: str, html: str) -> str:
    return f'<div class="block"><div class="bh"><span>{icon}</span>{label}</div><div class="bb">{html}</div></div>'


BOARDS = [
    # step 2 kept by fix_skills_board — rebuild here too for consistency
    {
        "stem": "m2-models-2-skills",
        "step": "Step 2 of 10",
        "tab": "Skills",
        "h4": "Barkley’s six skills",
        "alt": "Infographic step 2 of 10: Barkley’s six skills — inhibition, working memory, arousal and affect, inner speech, reconstitution, goal-directed action.",
        "sub": "Barkley’s six skills, with the pause first.",
        "foot": 'Without the <span>pause</span>, the other skills never get a chance.',
        "body": """
<div class="lead"><div class="k">Key idea</div><p>ADHD is mainly a problem of self-control. The pause (inhibition) comes first.</p></div>
<div class="chips">
  <div class="chip"><div class="n">1</div><div><h3>Inhibition</h3><p>Pause the first response. Stop the impulse, interrupt an action, keep distractions out.</p></div></div>
  <div class="chip"><div class="n">2</div><div><h3>Working memory</h3><p>Hold steps and time in mind while you act.</p></div></div>
  <div class="chip"><div class="n">3</div><div><h3>Arousal and affect</h3><p>Settle feelings to match the situation.</p></div></div>
  <div class="chip"><div class="n">4</div><div><h3>Inner speech</h3><p>Talk yourself through the plan and stay on track.</p></div></div>
  <div class="chip"><div class="n">5</div><div><h3>Reconstitution</h3><p>Learn from the last mistake and rebuild a better response.</p></div></div>
  <div class="chip"><div class="n">6</div><div><h3>Goal-directed action</h3><p>Start, stay with it, notice drift, and adjust.</p></div></div>
</div>""",
    },
    {
        "stem": "m2-models-3-ask",
        "step": "Step 3 of 10",
        "tab": "Ask",
        "h4": "Barkley in clinic — ask these",
        "alt": "Infographic step 3 of 10: Barkley clinic questions for working memory, emotion, inner speech and reconstitution.",
        "sub": "Turn Barkley’s skills into questions you can ask in clinic.",
        "foot": 'Ask for a <span>recent example</span> each time. Models guide questions; they do not diagnose.',
        "body": """
<div class="lead"><div class="k">Ask first</div><p>“When you know what you should do, what happens instead?”</p></div>
<div class="ask-grid">
  <div class="ask-card"><div class="lab">Working memory</div><p>“If someone gives you three or four steps at once, what happens? How do you keep track of time?”</p></div>
  <div class="ask-card"><div class="lab">Emotion and motivation</div><p>“When you are upset, bored or wound up, how easily can you settle and carry on?”</p></div>
  <div class="ask-card"><div class="lab">Inner speech</div><p>“Do you talk yourself through a task? Does it keep you on track?”</p></div>
  <div class="ask-card"><div class="lab">Reconstitution</div><p>“When something goes wrong, how do you work out what to do differently next time?”</p></div>
</div>""",
    },
    {
        "stem": "m2-models-4-brown",
        "step": "Step 4 of 10",
        "tab": "Brown",
        "h4": "Brown — six skills that work together",
        "alt": "Infographic step 4 of 10: Brown’s six executive-function clusters named large — Activation to Action. Detail on the next slides.",
        "sub": "Thomas Brown (2005): the brain’s management system — like an orchestra that needs a conductor.",
        "foot": 'The six clusters are opened <span>one by one</span> on the next slides — large enough to read.',
        "body": """
<div class="title-row">
  <div>
    <div class="tag">Overview only — no tiny detail grid</div>
    <h2>Brown’s six clusters</h2>
    <p style="margin:10px 0 0;font-size:20px;line-height:1.4;font-weight:600">ADHD is a problem with the brain’s management system. One everyday problem often involves several clusters. Ask how it happens.</p>
  </div>
  <div class="hero" aria-hidden="true">🎼</div>
</div>
<div class="chips">
  <div class="chip"><div class="n">1</div><div><h3>Activation</h3><p>Organising, prioritising, starting</p></div></div>
  <div class="chip"><div class="n">2</div><div><h3>Focus</h3><p>Pointing, keeping and moving attention</p></div></div>
  <div class="chip"><div class="n">3</div><div><h3>Effort</h3><p>Alertness, staying power and speed</p></div></div>
  <div class="chip"><div class="n">4</div><div><h3>Emotion</h3><p>Managing frustration and feelings</p></div></div>
  <div class="chip"><div class="n">5</div><div><h3>Memory</h3><p>Holding and finding information</p></div></div>
  <div class="chip"><div class="n">6</div><div><h3>Action</h3><p>Noticing and adjusting</p></div></div>
</div>""",
    },
]

CLUSTERS = [
    {
        "stem": "m2-models-5-activation",
        "step": "Step 5 of 10",
        "tab": "Activation",
        "n": 1,
        "name": "Activation",
        "tagline": "Organising, prioritising, starting",
        "hero": "📋",
        "what": "Sorting out what a task needs, deciding what matters most, and getting going. People often put things off for days, then rush when the deadline hits.",
        "hear": "“I spend all morning deciding where to start.”<br>“I only get going when it’s nearly too late.”",
        "else": "Low mood: no drive for anything.<br>Anxiety or perfectionism: fear of getting it wrong.",
        "ask": "“Tell me about the last important task you put off. What happened between deciding to do it and starting?”",
        "why": "Good treatment goal examples: starts work by 10 am, pays bills on time.<br>Medicine can help starting; outside structure helps too.",
    },
    {
        "stem": "m2-models-6-focus",
        "step": "Step 6 of 10",
        "tab": "Focus",
        "n": 2,
        "name": "Focus",
        "tagline": "Pointing, keeping and moving attention",
        "hero": "🎯",
        "what": "Pointing attention at a task, keeping it there, and moving it on when needed. The mind drifts when reading or listening, so people go back over things again and again.",
        "hear": "“I read the same page five times.”<br>“In meetings I tune out and miss the one thing I needed.”",
        "else": "Anxiety pulls attention to worry. Poor sleep causes drifting. Check hearing or vision in children.",
        "ask": "“What pulls your attention away, and how do you find your way back?”",
        "why": "Reading, meetings and driving are good real-life checks at review. Ask the same question each time.",
    },
    {
        "stem": "m2-models-7-effort",
        "step": "Step 7 of 10",
        "tab": "Effort",
        "n": 3,
        "name": "Effort",
        "tagline": "Alertness, staying power and speed",
        "hero": "🔋",
        "what": "Staying alert, keeping effort going over time, and working at a steady speed. Dull tasks can bring drowsiness, running out of steam, or slow uneven work.",
        "hear": "“If it’s boring I start falling asleep, even after a good night.”<br>“I can do a sprint, but never a marathon.”",
        "else": "Sleep disorders such as sleep apnoea. Depression with slowed thinking. Thyroid problems, anaemia, sedating medicines.",
        "ask": "“What happens to your alertness during a long, dull task?”",
        "why": "Check sleep before blaming ADHD, and again at every review. Medicine can also disturb sleep, so record a baseline.",
    },
    {
        "stem": "m2-models-8-emotion",
        "step": "Step 8 of 10",
        "tab": "Emotion",
        "n": 4,
        "name": "Emotion",
        "tagline": "Managing frustration and feelings",
        "hero": "💓",
        "what": "Keeping feelings in proportion while working towards a goal. In ADHD, frustration or hurt can flood in fast and take over thinking. DSM-5-TR lists this as an associated feature, not a criterion.",
        "hear": "“One small comment and the whole day is ruined.”<br>“I get so frustrated that I just walk away from it.”",
        "else": "Mood disorders lasting days or weeks.<br>Personality difficulties triggered by rejection or fear of being left.",
        "ask": "“When something goes wrong in the middle of a task, what happens to your feelings, and how long do they last?”",
        "why": "Record irritability and mood at baseline. They often improve with treatment, but irritability can appear as a dose wears off.",
    },
    {
        "stem": "m2-models-9-memory",
        "step": "Step 9 of 10",
        "tab": "Memory",
        "n": 5,
        "name": "Memory",
        "tagline": "Holding and finding information",
        "hero": "🧠",
        "what": "Holding a few things in mind while you use them (working memory), and finding what you have learned when you need it. Long-term memory is often fine. The problem is the mental notepad.",
        "hear": "“I walk into a room and forget why I’m there.”<br>“I know the answer, but I can’t get it out in time.”",
        "else": "Anxiety or depression using up working memory. Cannabis or alcohol. Brain injury or other neurological causes if the problem is new.",
        "ask": "“Has your memory always been like this, or did it change at some point?”",
        "why": "New memory problems in an adult are not ADHD until other causes are ruled out. Lifelong working-memory problems respond to medicine and practical aids such as lists and phone reminders.",
    },
    {
        "stem": "m2-models-10-action",
        "step": "Step 10 of 10",
        "tab": "Action",
        "n": 6,
        "name": "Action",
        "tagline": "Noticing and adjusting",
        "hero": "⚙️",
        "what": "Watching what you are doing, noticing when you drift or say too much, and adjusting. Covers pacing, reading the room, and putting the brakes on.",
        "hear": "“I don’t notice I’ve gone off track until hours later.”<br>“People say I talk over them. I don’t realise I’m doing it.”",
        "else": "Autism: difficulty reading social signals at all.<br>Hypomania or mania lasting days with less need for sleep.<br>Problems only when intoxicated.",
        "ask": "“How do you know when you have drifted off a task, or said too much?”",
        "why": "People often cannot see their own drift, so informants matter. Ask a partner or colleague what has changed at review.",
    },
]


def cluster_board(c: dict) -> dict:
    body = f"""
<div class="title-row">
  <div>
    <div class="tag">Brown cluster {c['n']} of 6</div>
    <h2>{c['name']}</h2>
    <p style="margin:8px 0 0;font-size:22px;font-weight:700;color:#0b6664">{c['tagline']}</p>
  </div>
  <div class="hero" aria-hidden="true">{c['hero']}</div>
</div>
{block('📖', 'What it is', c['what'])}
{block('💬', 'What you hear', c['hear'])}
{block('🔍', 'Could it be something else?', c['else'])}
{block('❓', 'Ask this', f"<span class='q'>{c['ask']}</span>")}
{block('🎯', 'Why it matters for treatment', c['why'])}
"""
    return {
        "stem": c["stem"],
        "step": c["step"],
        "tab": c["tab"],
        "h4": f"Brown cluster {c['n']} — {c['name']}",
        "alt": (
            f"Infographic step {c['step'].split()[1]} of 10: Brown {c['name']} cluster — "
            "what it is, what you hear, differentials, clinic question and treatment point."
        ),
        "sub": f"{c['name']}: {c['tagline']}.",
        "foot": 'Same complaint, different cluster — ask <span>how</span> it happens, across settings and life.',
        "body": body,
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
    out = out.filter(ImageFilter.UnsharpMask(radius=1.3, percent=125, threshold=2))
    return ImageEnhance.Sharpness(out).enhance(1.05)


def capture_board(html: str, stem: str, browser) -> Image.Image:
    html_path = HERE / f"{stem}-board.html"
    html_path.write_text(html, encoding="utf-8")
    page = browser.new_context(viewport={"width": 1200, "height": 1600}, device_scale_factor=3).new_page()
    page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
    page.wait_for_timeout(400)
    master_path = HERE / f"{stem}-master.png"
    page.locator("#board").screenshot(path=str(master_path), type="png")
    page.context.close()
    return Image.open(master_path).convert("RGB")


def export_stem(stem: str, master: Image.Image):
    full = upscale(master, 4096)
    full.save(OUT / f"{stem}-full.webp", "WEBP", quality=90, method=6)
    full.save(OUT / f"{stem}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
    full.save(OUT / f"{stem}-4k.png", "PNG", optimize=True)
    for w in (2160, 1080):
        im = upscale(master, w)
        im.save(OUT / f"{stem}-{w}.jpg", "JPEG", quality=93, optimize=True, progressive=True)
        im.save(OUT / f"{stem}-{w}.webp", "WEBP", quality=90, method=6)
    print("exported", stem, master.size, "->", full.size)


def fig(n: int, stem: str, title: str, alt: str) -> str:
    load = "eager" if n == 1 else "lazy"
    return (
        f'<figure class="m2-info">'
        f'<a href="images/{stem}-full.webp?v={V}" target="_blank" rel="noopener" aria-label="Open full size: {title}">'
        f'<picture>'
        f'<source srcset="images/{stem}-1080.webp?v={V} 1080w, images/{stem}-2160.webp?v={V} 2160w" sizes="(max-width: 1100px) 100vw, 1000px" type="image/webp">'
        f'<img src="images/{stem}-2160.jpg?v={V}" srcset="images/{stem}-1080.jpg?v={V} 1080w, images/{stem}-2160.jpg?v={V} 2160w" sizes="(max-width: 1100px) 100vw, 1000px" alt="{alt}" width="1080" height="1440" decoding="async" loading="{load}">'
        f'</picture></a>'
        f'<figcaption>Step {n} of 10 · tap to open full size</figcaption></figure>'
    )


def patch_gallery(meta: list[dict]):
    """Replace m2-models gallery track+panels; keep Pause (step 1) asset as-is in meta[0] if stem pause."""
    index = ROOT / "index.html"
    html = index.read_text(encoding="utf-8")
    m = re.search(r'<section class="lesson" id="m2-models".*?</section>', html, re.S)
    if not m:
        raise SystemExit("m2-models missing")
    old = m.group(0)

    # Keep pause figure from existing if present
    pause_fig = None
    pm = re.search(r'<figure class="m2-info">.*?m2-models-1-pause.*?</figure>', old, re.S)
    if pm:
        pause_fig = pm.group(0)
        # bump pause cache lightly
        pause_fig = re.sub(r'(m2-models-1-pause-(?:full|1080|2160)\.(?:webp|jpg))\?v=\d+', rf'\1?v={V}', pause_fig)

    tabs = []
    panels = []
    for i, b in enumerate(meta):
        n = i + 1
        tabs.append(
            f'<button type="button" role="tab" class="gst-t" data-i="{i}" aria-selected="{"true" if i==0 else "false"}">'
            f'<b>{n}</b><span>{b["tab"]}</span></button>'
        )
        hidden = "" if i == 0 else " hidden"
        if i == 0 and pause_fig:
            fig_html = pause_fig
            # fix caption step number if needed
            fig_html = re.sub(r'Step \d+ of 10', 'Step 1 of 10', fig_html, count=1)
        else:
            fig_html = fig(n, b["stem"], b["h4"], b["alt"])
        panels.append(
            f'<div class="gst-p" role="tabpanel" data-i="{i}"{hidden}>'
            f'<div class="gst-band"><div class="gst-head"><span class="gst-l">{n}</span>'
            f'<div><span class="gst-k">Picture {n} of 10</span><h4>{b["h4"]}</h4></div></div></div>'
            f'<div class="gst-body">{fig_html}</div></div>'
        )

    gallery = (
        '<div class="gst gst-gal m2-models-gal" data-gst>'
        f'<div class="gst-track" role="tablist" aria-label="Thinking models in ten pictures">{"".join(tabs)}</div>'
        f'{"".join(panels)}'
        '<div class="gst-nav"><button type="button" class="btn secondary gst-go" data-d="-1">← Previous</button>'
        '<span class="gst-pos" aria-live="polite">1 of 10</span>'
        '<button type="button" class="btn gst-go" data-d="1">Next →</button></div></div>'
    )

    # Preserve anything after gallery inside the lesson (should be empty now; no read-as-text)
    after = re.search(r'</div>\s*(?:<details[\s\S]*?</details>\s*)?</section>\s*$', old)
    # rebuild lesson
    new_lesson = (
        '<section class="lesson" id="m2-models" data-title="Thinking models: Barkley and Brown" data-min="8">'
        '<h2 class="ls-h">Thinking models: Barkley and Brown</h2>'
        f'{gallery}'
        '</section>'
    )
    html2 = html[: m.start()] + new_lesson + html[m.end() :]
    html2 = re.sub(
        r'css/styles\.css\?v=[^"]+',
        f"css/styles.css?v=20261120-models{V}",
        html2,
        count=1,
    )
    index.write_text(html2, encoding="utf-8")
    print("patched gallery v=", V)


def main():
    boards = list(BOARDS) + [cluster_board(c) for c in CLUSTERS]
    # meta for gallery: pause + boards
    pause_meta = {
        "stem": "m2-models-1-pause",
        "tab": "Pause",
        "h4": "Barkley: the power of the pause",
        "alt": "Infographic step 1 of 10: Barkley’s pause model.",
    }
    meta = [pause_meta] + [
        {"stem": b["stem"], "tab": b["tab"], "h4": b["h4"], "alt": b["alt"]} for b in boards
    ]

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for b in boards:
            html = page(b["sub"], b["step"], b["body"], b["foot"])
            master = capture_board(html, b["stem"], browser)
            export_stem(b["stem"], master)
        browser.close()

    patch_gallery(meta)
    print("done")


if __name__ == "__main__":
    main()
