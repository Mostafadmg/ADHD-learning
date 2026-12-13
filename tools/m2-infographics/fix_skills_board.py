"""Rebuild Barkley skills board with real HTML text, then capture + export."""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from playwright.sync_api import sync_playwright

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
HERE = ROOT / "tools" / "m2-infographics"
OUT = ROOT / "images"
STEM = "m2-models-2-skills"

HTML = r'''<!doctype html>
<html lang="en-GB"><head>
<meta charset="utf-8"/>
<title>Barkley six skills</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800&family=Source+Sans+3:wght@500;600;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}
body{margin:0;background:#e8eef4;font-family:"Source Sans 3",sans-serif;color:#243447}
.board{width:1080px;height:1440px;margin:0 auto;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 10px 40px rgba(22,50,79,.18);display:flex;flex-direction:column}
.hdr{background:linear-gradient(180deg,#16324f,#1c3f63);color:#fff;padding:26px 32px;display:flex;justify-content:space-between;gap:16px;align-items:flex-start;flex:none}
.hdr h1{margin:0;font-family:Nunito,sans-serif;font-weight:800;font-size:30px;letter-spacing:.02em}
.hdr h1 span{color:#f2c14e}
.hdr p{margin:10px 0 0;font-size:18px;line-height:1.4;color:#d7e6f5;max-width:700px}
.badge{flex:none;background:#f2c14e;color:#16324f;font-family:Nunito,sans-serif;font-weight:800;font-size:16px;border-radius:999px;padding:12px 18px}
.body{padding:24px 28px 20px;background:#f3f6fa;display:grid;gap:18px;flex:1;align-content:start}
.lead{background:#fff;border:1.5px solid #d7e0ea;border-radius:14px;padding:18px 20px;display:grid;grid-template-columns:92px 1fr;gap:16px;align-items:center}
.lead .avatar{width:84px;height:84px;border-radius:50%;background:linear-gradient(180deg,#ffe8c8,#f0c49a);border:3px solid #e2b58a;position:relative}
.lead .avatar:before{content:"";position:absolute;left:50%;top:18px;transform:translateX(-50%);width:34px;height:34px;border-radius:50%;background:#f3c8a0;border:2px solid #e2b58a}
.lead .avatar:after{content:"";position:absolute;left:18px;right:18px;top:52px;height:26px;border-radius:10px 10px 0 0;background:#3b82c4}
.lead h2{margin:0 0 6px;font-family:Nunito,sans-serif;font-size:32px;color:#16324f}
.lead p{margin:0;font-size:22px;line-height:1.35;font-weight:600;color:#243447}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.card{background:#fff;border:1.5px solid #d7e0ea;border-radius:16px;padding:20px 20px 22px;min-height:210px}
.card .top{display:flex;align-items:center;gap:12px;margin-bottom:12px}
.card .ico{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;font-size:26px;border:2px solid #f2c14e;background:#fff8e0}
.card h3{margin:0;font-family:Nunito,sans-serif;font-size:24px;color:#16324f}
.card .sum{margin:0 0 10px;font-size:21px;font-weight:700;color:#0b6664}
.card p{margin:0;font-size:19px;line-height:1.4;color:#243447}
.foot{background:#16324f;color:#fff;padding:20px 28px;font-size:20px;font-weight:700;text-align:center;flex:none}
.foot span{color:#f2c14e}
</style>
</head><body>
<div class="board" id="board">
  <header class="hdr">
    <div>
      <h1><span>MODULE 2</span> · LESSON 3 — THINKING MODELS</h1>
      <p>Barkley’s six skills, with the pause first.</p>
    </div>
    <div class="badge">Step 2 of 10</div>
  </header>
  <div class="body">
    <div class="lead">
      <div class="avatar" aria-hidden="true"></div>
      <div>
        <h2>Barkley’s six skills</h2>
        <p>ADHD is mainly a problem of self-control. The pause (inhibition) comes first.</p>
      </div>
    </div>
    <div class="grid">
      <div class="card"><div class="top"><div class="ico">✋</div><h3>1 Inhibition</h3></div><p class="sum">Pause the first response.</p><p>Stop the impulse, interrupt an action already started, and keep distractions out.</p></div>
      <div class="card"><div class="top"><div class="ico">🧠</div><h3>2 Working memory</h3></div><p class="sum">Hold steps and time in mind.</p><p>Keep instructions, goals and a sense of time available while you act.</p></div>
      <div class="card"><div class="top"><div class="ico">😌</div><h3>3 Arousal and affect</h3></div><p class="sum">Settle feelings to match the situation.</p><p>Bring frustration, boredom or excitement to the level the task needs.</p></div>
      <div class="card"><div class="top"><div class="ico">💬</div><h3>4 Inner speech</h3></div><p class="sum">Talk yourself through the plan.</p><p>Use self-talk to guide the next step and check you are still on track.</p></div>
      <div class="card"><div class="top"><div class="ico">📋</div><h3>5 Reconstitution</h3></div><p class="sum">Learn from the last mistake and rebuild.</p><p>Look back, pull out what mattered, and put together a better response.</p></div>
      <div class="card"><div class="top"><div class="ico">🎯</div><h3>6 Goal-directed action</h3></div><p class="sum">Start, stay with it, adjust.</p><p>Begin the task, keep going, notice drift, and change course when needed.</p></div>
    </div>
  </div>
  <div class="foot">Without the <span>pause</span>, the other skills never get a chance.</div>
</div>
</body></html>
'''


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
    out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=120, threshold=2))
    out = ImageEnhance.Sharpness(out).enhance(1.05)
    return out


def main():
    html_path = HERE / "m2-models-2-skills-fixed.html"
    html_path.write_text(HTML, encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_context(viewport={"width": 1200, "height": 2000}, device_scale_factor=3).new_page()
        page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
        page.wait_for_timeout(500)
        master_path = HERE / f"{STEM}-master.png"
        page.locator("#board").screenshot(path=str(master_path), type="png")
        browser.close()
    master = Image.open(master_path).convert("RGB")
    print("captured", master.size)
    # native capture is already ~3240 wide; also write 4k/2160/1080
    for w, tag in ((4096, "full"), (2160, "2160"), (1080, "1080")):
        im = upscale(master, w) if master.width != w else master
        if tag == "full":
            im.save(OUT / f"{STEM}-full.webp", "WEBP", quality=90, method=6)
            im.save(OUT / f"{STEM}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
            im.save(OUT / f"{STEM}-4k.png", "PNG", optimize=True)
        else:
            im.save(OUT / f"{STEM}-{w}.jpg", "JPEG", quality=93, optimize=True, progressive=True)
            im.save(OUT / f"{STEM}-{w}.webp", "WEBP", quality=90, method=6)
        print("wrote", tag, im.size)
    # bump cache on this stem only
    index = ROOT / "index.html"
    t = index.read_text(encoding="utf-8")
    t2 = t.replace("m2-models-2-skills-", "m2-models-2-skills-TMP-").replace(
        "m2-models-2-skills-TMP-", "m2-models-2-skills-"
    )
    # force v bump
    import re
    t2 = re.sub(r'(m2-models-2-skills-(?:full|1080|2160)\.(?:webp|jpg))\?v=\d+', r'\1?v=7', t2)
    # keep width/height attrs portrait for layout reserve
    t2 = re.sub(
        r'(m2-models-2-skills-2160\.jpg\?v=7"[^>]*width=")(\d+)(" height=")(\d+)',
        r'\g<1>1080\g<3>1440',
        t2,
        count=1,
    )
    for old, new in (
        ("styles.css?v=20261120-skillsfix", "styles.css?v=20261120-skillsfix2"),
        ("styles.css?v=20261120-models10b", "styles.css?v=20261120-skillsfix2"),
        ("styles.css?v=20261120-models10", "styles.css?v=20261120-skillsfix2"),
    ):
        if old in t2:
            t2 = t2.replace(old, new)
            break
    index.write_text(t2, encoding="utf-8")
    print("cache bumped to v=7 for skills board")


if __name__ == "__main__":
    main()
