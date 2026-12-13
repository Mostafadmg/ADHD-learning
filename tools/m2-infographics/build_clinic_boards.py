"""Build sharp HTML boards for Module 2 clinic tabs 2 and 4, capture at 3x DPI."""
from __future__ import annotations

from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
HERE = ROOT / "tools" / "m2-infographics"
OUT_IMG = ROOT / "images"
CSS = (HERE / "shared.css").read_text(encoding="utf-8")

EXTRA = """
.clinic-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.clinic-tile{border:1.5px solid var(--line);border-radius:12px;padding:12px 12px 14px;background:#fff;min-height:0}
.clinic-tile .ic{width:36px;height:36px;border-radius:10px;display:grid;place-items:center;margin-bottom:8px}
.clinic-tile h3{margin:0 0 4px;font-family:Nunito,sans-serif;font-size:16px;font-weight:800}
.clinic-tile p{margin:0;font-size:13px;line-height:1.35;color:var(--muted)}
.clinic-tile.t-act{border-top:4px solid #5fad3d}.clinic-tile.t-act .ic{background:#eef8e8;color:#3f8a22}
.clinic-tile.t-foc{border-top:4px solid #1f8fd6}.clinic-tile.t-foc .ic{background:#e8f5fc;color:#1f8fd6}
.clinic-tile.t-eff{border-top:4px solid #0b6664}.clinic-tile.t-eff .ic{background:#e6f4f3;color:#0b6664}
.clinic-tile.t-emo{border-top:4px solid #c0392b}.clinic-tile.t-emo .ic{background:#fdeceb;color:#c0392b}
.clinic-tile.t-mem{border-top:4px solid #8b4fbf}.clinic-tile.t-mem .ic{background:#f4ecfb;color:#8b4fbf}
.clinic-tile.t-actn{border-top:4px solid #16324f}.clinic-tile.t-actn .ic{background:#eef2f6;color:#16324f}
.ctx-row{display:grid;grid-template-columns:28px 90px 1fr;gap:8px;align-items:start;padding:8px 0;border-bottom:1px solid #eef2f6;font-size:13.5px}
.ctx-row:last-child{border-bottom:0}
.ctx-row b{font-family:Nunito,sans-serif;font-size:13.5px}
.ctx-ico{width:28px;height:28px;border-radius:8px;display:grid;place-items:center;background:#e8f5fc;color:#1f8fd6;font-size:14px}
.mid2{display:grid;grid-template-columns:1.4fr .9fr;gap:12px}
.warn-stack{display:grid;gap:10px}
.warn-card{border-radius:12px;padding:12px;border:1.5px solid var(--line);background:#fff}
.warn-card.red{border-left:5px solid #c0392b;background:#fff8f7}
.warn-card.blue{border-left:5px solid #1f8fd6;background:#f7fbfe}
.warn-card h4{margin:0 0 4px;font-family:Nunito,sans-serif;font-size:14px}
.warn-card p{margin:0;font-size:13px;line-height:1.35;color:var(--muted)}
.actions3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.act{background:rgba(255,255,255,.1);border:1.5px solid rgba(255,255,255,.28);border-radius:12px;padding:12px;color:#fff}
.act .n{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:8px;background:var(--gold);color:var(--navy);font-family:Nunito,sans-serif;font-weight:800;font-size:13px;margin-bottom:6px}
.act h4{margin:0 0 4px;font-family:Nunito,sans-serif;font-size:15px;color:#fff}
.act p{margin:0;font-size:12.5px;line-height:1.35;color:#d7e6f5}
.navy-band{background:linear-gradient(180deg,var(--navy),var(--navy-2));border-radius:14px;padding:14px 16px;color:#fff}
.navy-band > h3{margin:0 0 10px;font-family:Nunito,sans-serif;font-size:16px}
.navy-band > h3 small{display:block;font-size:12.5px;font-weight:600;color:#d7e6f5;margin-top:2px}
.map-list{display:grid;gap:6px}
.map-row{display:grid;grid-template-columns:1fr auto 110px;gap:8px;align-items:center;background:#f7f9fc;border:1px solid var(--line);border-radius:10px;padding:8px 10px;font-size:13.5px}
.map-row .why{font-weight:700}
.map-row .arr{color:var(--muted);font-weight:800}
.map-row .cluster{font-family:Nunito,sans-serif;font-weight:800;color:var(--navy);background:#fff;border:1px solid var(--line);border-radius:999px;padding:4px 10px;text-align:center;font-size:12.5px}
.pill-y{display:inline-block;background:var(--gold);color:var(--navy);font-family:Nunito,sans-serif;font-weight:800;padding:4px 10px;border-radius:999px;font-size:13px}
.three-col{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.three-col .box{background:#fff;border:1.5px solid var(--line);border-radius:12px;padding:12px}
.three-col h4{margin:0 0 6px;font-family:Nunito,sans-serif;font-size:14.5px}
.three-col p{margin:0;font-size:13px;line-height:1.35;color:var(--muted)}
.res-rows{display:grid;gap:6px}
.res-row{display:grid;grid-template-columns:130px 1fr;gap:8px;align-items:start;font-size:13px}
.res-row span{font-family:Nunito,sans-serif;font-weight:800;font-size:12px;border-radius:999px;padding:4px 8px;text-align:center;background:#e8f5fc;color:#1f8fd6}
.ctx2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.note-i{display:flex;gap:8px;align-items:flex-start;background:#eef6fb;border:1px solid #cfe0ef;border-radius:10px;padding:10px 12px;font-size:13px;line-height:1.35;margin-top:8px}
.note-i b{color:#1f8fd6}
.sub-box{background:#f4ecfb;border:1.5px solid #dcc6ef;border-radius:12px;padding:10px 12px;font-size:13px;line-height:1.35;margin-top:8px}
.go-deep{background:#fff8e8;border:1.5px solid #f0d78a;border-radius:12px;padding:12px}
.go-deep h4{margin:0 0 8px;font-family:Nunito,sans-serif;font-size:14px;color:var(--navy)}
.go-deep li{margin:0 0 4px;font-size:13px;color:var(--muted)}
.lead-y{background:#fff4cc;border:1.5px solid #f0d78a;border-radius:12px;padding:10px 12px;font-size:15px;font-weight:800;font-family:Nunito,sans-serif;color:var(--navy);margin:0 0 8px}
"""


def page(title: str, subtitle: str, badge: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="en-GB"><head>
<meta charset="utf-8"/>
<title>{title}</title>
<style>{CSS}\n{EXTRA}</style>
</head><body>
<div class="board" id="board">
  <header class="hdr">
    <div>
      <h1>{title}</h1>
      <p>{subtitle}</p>
    </div>
    <div class="badge"><span class="ck">✓</span> {badge}</div>
  </header>
  <div class="body">{body}</div>
</div>
</body></html>"""


CLUSTERS = page(
    'Thinking models in <span class="hi">clinic</span>',
    "A practical way to organise ADHD symptoms, understand presentation, and guide individualised care.",
    "Picture 2 of 4",
    """
<section class="card">
  <div class="card-h"><span class="n">1</span><h2>Six interacting clusters <small>Thinking models, not separate diagnoses</small></h2></div>
  <p class="lead" style="margin:0 0 12px">These clusters help make sense of a person’s pattern of strengths and challenges in everyday life.</p>
  <div class="clinic-grid">
    <div class="clinic-tile t-act"><div class="ic">🔋</div><h3>Activation</h3><p>Getting started, getting going and feeling internally ready for a task.</p></div>
    <div class="clinic-tile t-foc"><div class="ic">🎯</div><h3>Focus</h3><p>Directing and sustaining attention on what matters, and managing distraction.</p></div>
    <div class="clinic-tile t-eff"><div class="ic">🏋️</div><h3>Effort</h3><p>The mental energy and persistence needed to keep going when a task is boring or difficult.</p></div>
    <div class="clinic-tile t-emo"><div class="ic">❤️</div><h3>Emotion</h3><p>Noticing, managing and recovering from strong feelings that can feel more intense in ADHD.</p></div>
    <div class="clinic-tile t-mem"><div class="ic">🧠</div><h3>Memory</h3><p>Holding information in mind and using it (working memory), such as remembering instructions.</p></div>
    <div class="clinic-tile t-actn"><div class="ic">⚙️</div><h3>Action</h3><p>Turning intentions into consistent behaviour: planning, organising, sequencing and follow-through.</p></div>
  </div>
</section>
<section class="card">
  <div class="mid2">
    <div>
      <div class="card-h" style="margin-bottom:6px"><span class="n">2</span><h2>Context examples</h2></div>
      <div class="ctx-row"><span class="ctx-ico">🎓</span><b>Study</b><span>Hard to start (activation), mind wanders (focus), high effort to keep going.</span></div>
      <div class="ctx-row"><span class="ctx-ico">💻</span><b>Work</b><span>Focus is good when interesting; routine tasks need more activation and effort.</span></div>
      <div class="ctx-row"><span class="ctx-ico">👥</span><b>Relationships</b><span>Emotions feel more intense; quicker frustration or rejection response.</span></div>
      <div class="ctx-row"><span class="ctx-ico">🏠</span><b>Everyday life</b><span>Forgetting steps (memory) and finding it hard to follow through (action).</span></div>
    </div>
    <div class="warn-stack">
      <div class="warn-card red"><h4>⚠ Substance-use caution</h4><p>People with ADHD have a higher risk of problematic substance use. Ask early, before you prescribe.</p></div>
      <div class="warn-card blue"><h4>🔬 Research limitations</h4><p>These models are simplifications. Cluster boundaries overlap, and ADHD is more complex than any one map.</p></div>
    </div>
  </div>
</section>
<section class="navy-band">
  <h3>Three clinic actions <small>How to use these models in assessment, treatment and follow-up</small></h3>
  <div class="actions3">
    <div class="act"><span class="n">1</span><h4>Map the pattern</h4><p>Explore strengths and challenges together to build a shared understanding of the profile.</p></div>
    <div class="act"><span class="n">2</span><h4>Tailor the plan</h4><p>Use the profile to guide environment, structure, strategies and medicine choices.</p></div>
    <div class="act"><span class="n">3</span><h4>Review and adjust</h4><p>Check what is working and adjust over time as life and response change.</p></div>
  </div>
</section>
""",
)

CLINIC = page(
    '<span class="hi">MODULE 2</span> · THINKING MODELS IN CLINIC',
    "Using simple models to ask better questions, explain ADHD and choose outcomes.",
    "Picture 4 of 4",
    """
<section class="card">
  <div class="card-h"><span class="n">1</span><h2>The big idea <small>In plain words</small></h2></div>
  <p class="lead-y">The models earn their place when you turn them into questions.</p>
  <p class="lead" style="margin:0">Three ideas do most of the work: the same complaint can have different causes, the situation changes performance, and no test replaces the history.</p>
</section>
<section class="card">
  <div class="card-h"><span class="n">2</span><h2>Same complaint, different causes</h2></div>
  <p style="margin:0 0 8px">Ask <b>how</b> it happens. Example: <span class="pill-y">“I miss deadlines”</span></p>
  <div class="map-list">
    <div class="map-row"><span class="why">Never started</span><span class="arr">→</span><span class="cluster">Activation</span></div>
    <div class="map-row"><span class="why">Started, then drifted</span><span class="arr">→</span><span class="cluster">Focus</span></div>
    <div class="map-row"><span class="why">Ran out of steam</span><span class="arr">→</span><span class="cluster">Effort</span></div>
    <div class="map-row"><span class="why">Gave up in frustration</span><span class="arr">→</span><span class="cluster">Emotion</span></div>
    <div class="map-row"><span class="why">Forgot it was due</span><span class="arr">→</span><span class="cluster">Memory</span></div>
    <div class="map-row"><span class="why">Did not notice the time going</span><span class="arr">→</span><span class="cluster">Action</span></div>
  </div>
  <div class="note-i"><b>i</b><span>Or none of these: low mood, anxiety, sleep loss, or overload. Only lifelong, cross-setting patterns count towards ADHD.</span></div>
</section>
<section class="card">
  <div class="card-h"><span class="n">3</span><h2>Context changes performance</h2></div>
  <p class="lead" style="margin:0 0 10px">Focus depends on <b>interest, novelty, urgency, reward and outside structure</b>.</p>
  <div class="ctx2">
    <div class="clinic-tile t-foc"><div class="ic">🎮</div><h3>Good focus on what they love</h3><p>Does not rule ADHD out. Ask about dull, unrewarded tasks they must start themselves.</p></div>
    <div class="clinic-tile t-actn"><div class="ic">🏢</div><h3>Poor focus in one place only</h3><p>Points to that place, not to ADHD. Look for the same pattern across settings and across life.</p></div>
  </div>
  <div class="sub-box"><b>“My mind only switches off after a drink or a joint.”</b> Treat this as a reason to ask more, not as proof of ADHD. Heavy use can mimic ADHD. More in Module 8.</div>
</section>
<section class="card">
  <div class="card-h"><span class="n">4</span><h2>What research adds, and its limits</h2></div>
  <div class="res-rows">
    <div class="res-row"><span>Brain structure</span><div>Small average differences (for example prefrontal cortex). Group finding only.</div></div>
    <div class="res-row"><span>Brain function</span><div>Differences in how networks connect and switch.</div></div>
    <div class="res-row"><span>Brain chemicals</span><div>Dopamine and noradrenaline signalling differ on average.</div></div>
    <div class="res-row"><span>Development</span><div>Brain maturation delayed by about 3 years on average.</div></div>
    <div class="res-row"><span>Genes</span><div>High heritability (~74%); many genes of tiny effect.</div></div>
    <div class="res-row"><span>Across groups</span><div>Averages overlap with people without ADHD — not an individual test.</div></div>
  </div>
</section>
<section class="card">
  <div class="card-h"><span class="n">5</span><h2>In clinic</h2></div>
  <div class="three-col">
    <div class="box"><h4>Ask better questions</h4><p>Turn each complaint into “how” questions. Listen for the cluster underneath across settings and life.</p></div>
    <div class="box"><h4>Explain ADHD</h4><p>“Your brain’s manager finds it hard to start, steer and stop. It is not laziness or a lack of intelligence.”</p></div>
    <div class="box"><h4>Choose outcomes</h4><p>Pick the two or three clusters causing the most harm and turn them into specific goals for titration and review.</p></div>
  </div>
  <div class="go-deep" style="margin-top:10px"><h4>Go deeper</h4>
    <ul style="margin:0;padding-left:18px">
      <li>How labels shape self-belief (Module 1)</li>
      <li>Questions that draw out evidence (Section B)</li>
      <li>Treatment goals and titration (Module 5)</li>
    </ul>
  </div>
</section>
""",
)

BOARDS = [
    ("m2-clinic-2-clusters", CLUSTERS),
    ("m2-clinic-4-clinic", CLINIC),
]


def export_sizes(master_path: Path, stem: str):
    im = Image.open(master_path).convert("RGB")
    # full at native capture size
    im.save(OUT_IMG / f"{stem}-full.webp", "WEBP", quality=92, method=6)
    im.save(OUT_IMG / f"{stem}-full.jpg", "JPEG", quality=94, optimize=True, progressive=True)
    print(f"  full {im.size}")
    for w, qj, qw in ((2160, 95, 92), (1080, 95, 92)):
        h = int(round(im.height * (w / float(im.width))))
        # Prefer downscale from native 3x capture (no upscale) for crisp edges
        resized = im.resize((w, h), Image.Resampling.LANCZOS)
        resized.save(OUT_IMG / f"{stem}-{w}.jpg", "JPEG", quality=qj, optimize=True, progressive=True, subsampling=0)
        resized.save(OUT_IMG / f"{stem}-{w}.webp", "WEBP", quality=qw, method=6)
        print(f"  {w} {resized.size}")


def main():
    paths = []
    for stem, html in BOARDS:
        p = HERE / f"{stem}.html"
        p.write_text(html, encoding="utf-8")
        paths.append((stem, p))
        print("wrote", p.name)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(
            viewport={"width": 1200, "height": 3200},
            device_scale_factor=3,
        )
        page_ = context.new_page()
        for stem, html_path in paths:
            page_.goto(html_path.resolve().as_uri(), wait_until="networkidle")
            page_.wait_for_timeout(500)
            board = page_.locator("#board")
            board.wait_for()
            png_path = HERE / f"{stem}-master.png"
            board.screenshot(path=str(png_path), type="png")
            print("captured", png_path.name, Image.open(png_path).size)
            export_sizes(png_path, stem)
        browser.close()
    print("done — clinic tabs 2 and 4 rebuilt sharp")


if __name__ == "__main__":
    main()
