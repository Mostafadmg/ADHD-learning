"""Build 5 Module-2 ADHD-brain HTML boards, then capture with Playwright at high DPI."""
from __future__ import annotations

import json
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
HERE = ROOT / "tools" / "m2-infographics"
OUT_IMG = ROOT / "images"
CSS = (HERE / "shared.css").read_text(encoding="utf-8")

BRAIN = r'''
<svg class="mini-brain" viewBox="0 0 420 280" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <defs>
    <linearGradient id="gBrain" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f8d5de"/><stop offset="100%" stop-color="#e7b7c8"/>
    </linearGradient>
  </defs>
  <ellipse cx="210" cy="140" rx="170" ry="110" fill="url(#gBrain)" stroke="#c98ea2" stroke-width="3"/>
  <path d="M60 150 C90 70, 150 45, 210 50 C280 55, 340 85, 360 140 C340 205, 280 235, 210 235 C140 235, 85 205, 60 150Z" fill="none" stroke="#c98ea2" stroke-width="2" opacity=".5"/>
  <!-- prefrontal blue -->
  <path d="M70 120 C95 70, 145 55, 175 70 C165 110, 140 145, 105 155 C85 145, 72 135, 70 120Z" fill="#1f8fd6" opacity=".9"/>
  <!-- default mode orange midline -->
  <path d="M185 70 C210 55, 245 60, 260 85 C250 120, 230 145, 205 155 C185 145, 175 110, 185 70Z" fill="#ef8a2a" opacity=".9"/>
  <!-- striatum green -->
  <ellipse cx="205" cy="145" rx="28" ry="22" fill="#5fad3d"/>
  <!-- cerebellum purple -->
  <path d="M285 175 C320 165, 350 175, 355 195 C345 225, 310 235, 280 220 C275 205, 275 185, 285 175Z" fill="#8b4fbf" opacity=".95"/>
  <g font-family="Nunito,sans-serif" font-size="11" font-weight="800">
    <rect x="18" y="48" width="150" height="34" rx="8" fill="#fff" stroke="#1f8fd6"/>
    <text x="28" y="62" fill="#1f8fd6">Executive control</text>
    <text x="28" y="75" fill="#5b6b7b" font-size="10" font-weight="700">Prefrontal cortex</text>
    <rect x="250" y="28" width="150" height="34" rx="8" fill="#fff" stroke="#ef8a2a"/>
    <text x="260" y="42" fill="#ef8a2a">Default mode</text>
    <text x="260" y="55" fill="#5b6b7b" font-size="10" font-weight="700">Midline regions</text>
    <rect x="150" y="168" width="120" height="34" rx="8" fill="#fff" stroke="#5fad3d"/>
    <text x="160" y="182" fill="#5fad3d">Reward network</text>
    <text x="160" y="195" fill="#5b6b7b" font-size="10" font-weight="700">Striatum</text>
    <rect x="268" y="228" width="130" height="34" rx="8" fill="#fff" stroke="#8b4fbf"/>
    <text x="278" y="242" fill="#8b4fbf">Timing network</text>
    <text x="278" y="255" fill="#5b6b7b" font-size="10" font-weight="700">Cerebellum</text>
  </g>
</svg>
'''

BRAIN_STRIATUM = r'''
<svg class="mini-brain" viewBox="0 0 420 280" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <ellipse cx="210" cy="140" rx="170" ry="110" fill="#f3e1e7" stroke="#c98ea2" stroke-width="3"/>
  <path d="M70 120 C95 70, 145 55, 175 70 C165 110, 140 145, 105 155 C85 145, 72 135, 70 120Z" fill="#9ec9e8" opacity=".7"/>
  <path d="M185 70 C210 55, 245 60, 260 85 C250 120, 230 145, 205 155 C185 145, 175 110, 185 70Z" fill="#f3c89a" opacity=".7"/>
  <ellipse cx="205" cy="145" rx="36" ry="28" fill="#5fad3d" stroke="#3f8a22" stroke-width="3"/>
  <path d="M285 175 C320 165, 350 175, 355 195 C345 225, 310 235, 280 220 C275 205, 275 185, 285 175Z" fill="#c9a6e3" opacity=".75"/>
  <g font-family="Nunito,sans-serif" font-size="13" font-weight="800">
    <rect x="140" y="98" width="130" height="28" rx="8" fill="#fff" stroke="#5fad3d" stroke-width="2"/>
    <text x="158" y="117" fill="#3f8a22">Striatum (reward)</text>
  </g>
</svg>
'''

BRAIN_PATH = r'''
<svg class="mini-brain" viewBox="0 0 420 280" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <ellipse cx="210" cy="140" rx="170" ry="110" fill="#f6dfe7" stroke="#c98ea2" stroke-width="3"/>
  <!-- sources -->
  <circle cx="205" cy="175" r="10" fill="#5fad3d"/>
  <circle cx="230" cy="185" r="8" fill="#5fad3d"/>
  <circle cx="250" cy="195" r="9" fill="#8b4fbf"/>
  <!-- dopamine green arrows -->
  <path d="M205 170 C170 140, 130 110, 100 95" fill="none" stroke="#5fad3d" stroke-width="4" stroke-linecap="round"/>
  <path d="M205 170 C210 120, 230 90, 255 70" fill="none" stroke="#5fad3d" stroke-width="4" stroke-linecap="round"/>
  <path d="M230 180 C250 150, 290 130, 330 120" fill="none" stroke="#5fad3d" stroke-width="3.5" stroke-linecap="round"/>
  <!-- noradrenaline purple -->
  <path d="M250 190 C270 160, 300 140, 340 145" fill="none" stroke="#8b4fbf" stroke-width="4" stroke-linecap="round"/>
  <path d="M250 190 C230 150, 200 115, 175 95" fill="none" stroke="#8b4fbf" stroke-width="3.5" stroke-linecap="round"/>
  <g font-family="Nunito,sans-serif" font-size="11" font-weight="800">
    <rect x="20" y="210" width="170" height="48" rx="8" fill="#fff" stroke="#5fad3d"/>
    <text x="30" y="228" fill="#3f8a22">Dopamine sources</text>
    <text x="30" y="244" fill="#5b6b7b" font-size="10" font-weight="700">VTA · substantia nigra</text>
    <rect x="230" y="210" width="170" height="48" rx="8" fill="#fff" stroke="#8b4fbf"/>
    <text x="240" y="228" fill="#8b4fbf">Noradrenaline source</text>
    <text x="240" y="244" fill="#5b6b7b" font-size="10" font-weight="700">Locus coeruleus</text>
  </g>
</svg>
'''

CHAR_KID = '''<svg class="char-svg kid" viewBox="0 0 80 110" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><ellipse cx="40" cy="98" rx="22" ry="6" fill="#d9e2ea"/><circle cx="40" cy="28" r="16" fill="#f0c49a"/><path d="M24 28 C24 12,56 12,56 28" fill="#4a3428"/><rect x="26" y="44" width="28" height="36" rx="10" fill="#3b82c4"/><rect x="22" y="78" width="12" height="18" rx="5" fill="#1f3b63"/><rect x="46" y="78" width="12" height="18" rx="5" fill="#1f3b63"/><circle cx="34" cy="28" r="2" fill="#333"/><circle cx="46" cy="28" r="2" fill="#333"/><path d="M35 34 Q40 38 45 34" fill="none" stroke="#b07a55" stroke-width="1.5"/></svg>'''
CHAR_KID2 = '''<svg class="char-svg kid" viewBox="0 0 80 110" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><ellipse cx="40" cy="98" rx="22" ry="6" fill="#d9e2ea"/><circle cx="40" cy="28" r="16" fill="#e0a878"/><path d="M22 30 C18 10,62 10,58 30" fill="#2b1b14"/><rect x="26" y="44" width="28" height="36" rx="10" fill="#ef8a2a"/><rect x="22" y="78" width="12" height="18" rx="5" fill="#16324f"/><rect x="46" y="78" width="12" height="18" rx="5" fill="#16324f"/><circle cx="34" cy="28" r="2" fill="#333"/><circle cx="46" cy="28" r="2" fill="#333"/><path d="M35 34 Q40 37 45 34" fill="none" stroke="#a06a48" stroke-width="1.5"/></svg>'''
CHAR_DOC = '''<svg class="char-svg doc" viewBox="0 0 90 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><ellipse cx="45" cy="108" rx="24" ry="6" fill="#d9e2ea"/><circle cx="45" cy="30" r="17" fill="#f0c49a"/><path d="M28 30 C28 12,62 12,62 30" fill="#6b3f2a"/><rect x="28" y="48" width="34" height="42" rx="10" fill="#f5f8fc" stroke="#9db4cb"/><rect x="34" y="56" width="22" height="16" rx="3" fill="#fff" stroke="#c5d4e3"/><circle cx="45" cy="64" r="5" fill="none" stroke="#1f8fd6" stroke-width="2"/><rect x="24" y="88" width="13" height="18" rx="5" fill="#16324f"/><rect x="53" y="88" width="13" height="18" rx="5" fill="#16324f"/><circle cx="39" cy="30" r="2" fill="#333"/><circle cx="51" cy="30" r="2" fill="#333"/><path d="M40 36 Q45 40 50 36" fill="none" stroke="#b07a55" stroke-width="1.5"/></svg>'''
CHAR_TEEN = '''<svg class="char-svg" viewBox="0 0 80 110" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><ellipse cx="40" cy="98" rx="22" ry="6" fill="#d9e2ea"/><circle cx="40" cy="26" r="16" fill="#f3c8a0"/><path d="M24 24 C20 8,60 8,56 24 L56 30 C56 18,24 18,24 30Z" fill="#1c1a17"/><rect x="25" y="44" width="30" height="38" rx="10" fill="#f2c14e"/><rect x="22" y="80" width="12" height="16" rx="5" fill="#16324f"/><rect x="46" y="80" width="12" height="16" rx="5" fill="#16324f"/><circle cx="34" cy="26" r="2" fill="#333"/><circle cx="46" cy="26" r="2" fill="#333"/><path d="M35 32 Q40 36 45 32" fill="none" stroke="#b07a55" stroke-width="1.5"/></svg>'''

FOOT = '''
<div class="foot">
  <div class="fbox navy">
    <h3>Networks implicated</h3>
    <p>Prefrontal cortex, striatum, cerebellum and the default-mode network. Group differences only.</p>
  </div>
  <div class="fbox warnbox">
    <h3>⚠ A scan cannot diagnose ADHD</h3>
    <p>These are average differences between large groups. They overlap with people without ADHD. Diagnosis stays clinical.</p>
  </div>
  <div class="fbox take">
    <h3>✓ Key takeaways</h3>
    <ul>{takes}</ul>
  </div>
</div>
'''

NET_ROWS = '''
<div class="row-net tone-blue"><span class="dot">E</span><div><b>Executive control</b><span class="sub">Prefrontal cortex</span></div><p>Plans, holds information, brakes impulses. <span class="adhd">In ADHD: weaker control, more distraction.</span></p></div>
<div class="row-net tone-green"><span class="dot">R</span><div><b>Reward network</b><span class="sub">Striatum</span></div><p>Decides what is worth doing now, using dopamine. <span class="adhd">In ADHD: immediate rewards win; boring tasks feel hard.</span></p></div>
<div class="row-net tone-orange"><span class="dot">D</span><div><b>Default mode</b><span class="sub">Midline regions</span></div><p>Daydreaming / rest mode. <span class="adhd">In ADHD: may not quiet during tasks → mind-wandering.</span></p></div>
<div class="row-net tone-purple"><span class="dot">T</span><div><b>Timing network</b><span class="sub">Cerebellum</span></div><p>Smooth flow of movement and thought. <span class="adhd">In ADHD: time blindness; poor time estimation.</span></p></div>
'''


def wrap(step: int, title_bit: str, body: str, takes: str) -> str:
    return f'''<!doctype html>
<html lang="en-GB"><head>
<meta charset="utf-8"/>
<title>Module 2 · Lesson 2 · Step {step}</title>
<style>{CSS}</style>
</head><body>
<div class="board" id="board">
  <header class="hdr">
    <div>
      <h1><span class="hi">MODULE 2</span> · LESSON 2 — THE ADHD BRAIN</h1>
      <p>The key brain networks, what they do, and how they work differently in ADHD.</p>
    </div>
    <div class="badge"><span class="ck">✓</span> Step {step} of 5</div>
  </header>
  <div class="body">
    {body}
  </div>
  {FOOT.format(takes=takes)}
</div>
</body></html>'''


STEPS = []

STEPS.append(("m2-brain-1-prefrontal", wrap(1, "Prefrontal", f'''
<section class="card">
  <div class="card-h"><span class="n">1</span><h2>The big idea <small>Networks, not one broken spot</small></h2></div>
  <div class="grid-2">
    <div>
      <p class="lead"><b>ADHD involves differences in how four brain networks connect and switch between tasks</b>, not one damaged area.</p>
      <div class="chars">{CHAR_KID}{CHAR_KID2}{CHAR_TEEN}</div>
      <p class="kicker" style="text-align:center;margin-top:8px">Four teams that must hand over smoothly</p>
    </div>
    {BRAIN}
  </div>
</section>
<section class="card">
  <div class="card-h"><span class="n">2</span><h2>The four key networks in ADHD</h2></div>
  {NET_ROWS}
</section>
<section class="card">
  <div class="card-h"><span class="n">3</span><h2>Step 1 · A closer look — the prefrontal cortex</h2></div>
  <div class="grid-2">
    <div>
      <svg viewBox="0 0 320 220" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:300px;display:block;margin:0 auto" aria-hidden="true">
        <ellipse cx="160" cy="110" rx="120" ry="80" fill="#f3e1e7" stroke="#c98ea2" stroke-width="3"/>
        <path d="M55 95 C80 45, 130 35, 160 50 C150 95, 120 130, 85 140 C65 125, 55 110, 55 95Z" fill="#1f8fd6"/>
        <rect x="20" y="40" width="120" height="28" rx="8" fill="#fff" stroke="#1f8fd6"/><text x="30" y="59" font-family="Nunito" font-size="12" font-weight="800" fill="#1f8fd6">Prefrontal cortex</text>
      </svg>
    </div>
    <div>
      <div class="icon-row">
        <div class="item"><span class="ic">◎</span><div><b>Attention</b><span>Holds focus on what matters now</span></div></div>
        <div class="item"><span class="ic">☰</span><div><b>Working memory</b><span>Keeps a few steps in mind while you use them</span></div></div>
        <div class="item"><span class="ic">✓</span><div><b>Planning</b><span>Orders actions toward a goal</span></div></div>
        <div class="item"><span class="ic">✋</span><div><b>Inhibition</b><span>Puts the brakes on impulses</span></div></div>
      </div>
      <div class="grid-2" style="margin-top:10px">
        <div class="box blue"><h4>Noradrenaline (α2A)</h4><p>Strengthens task-relevant signals.</p></div>
        <div class="box orange"><h4>Dopamine (D1)</h4><p>Reduces mental “noise”.</p></div>
      </div>
      <div class="box green" style="margin-top:8px"><h4>Why this matters clinically</h4><p>Stimulants, atomoxetine and guanfacine all act on these signalling systems in the prefrontal cortex.</p></div>
    </div>
  </div>
</section>
''', "<li>Four networks differ on average in ADHD.</li><li>The prefrontal cortex is a key treatment target.</li><li>Balanced noradrenaline and dopamine matter for control.</li>")))

STEPS.append(("m2-brain-2-striatum", wrap(2, "Striatum", f'''
<section class="card">
  <div class="card-h"><span class="n">1</span><h2>The big idea <small>What feels worth doing now</small></h2></div>
  <div class="grid-2">
    <div>
      <p class="lead">The <b>striatum</b> links reward, motivation and action. It helps the brain decide what is worth doing <b>now</b>.</p>
      <div class="chars">{CHAR_KID}{CHAR_DOC}{CHAR_TEEN}</div>
    </div>
    {BRAIN}
  </div>
</section>
<section class="card">
  <div class="card-h"><span class="n">2</span><h2>The four key networks in ADHD</h2></div>
  {NET_ROWS}
</section>
<section class="card">
  <div class="card-h"><span class="n">3</span><h2>Step 2 · A closer look — the striatum</h2></div>
  <div class="grid-2">
    {BRAIN_STRIATUM}
    <div class="icon-row">
      <div class="item"><span class="ic">🔍</span><div><b>What it does</b><span>Links reward and motivation with starting and sustaining action.</span></div></div>
      <div class="item"><span class="ic">⚗</span><div><b>Why dopamine matters</b><span>Dopamine here helps the brain learn from rewards.</span></div></div>
      <div class="item"><span class="ic">🧠</span><div><b>ADHD impact</b><span>Low-reward tasks (forms, revision, chores) are harder to start.</span></div></div>
      <div class="item"><span class="ic">📱</span><div><b>Everyday example</b><span>Scrolling a phone feels easier than starting a dull essay.</span></div></div>
      <div class="item"><span class="ic">📋</span><div><b>Clinical point</b><span>This helps explain procrastination without calling it laziness.</span></div></div>
    </div>
  </div>
</section>
''', "<li>The striatum decides what feels worth doing now.</li><li>Dopamine guides reward learning.</li><li>ADHD makes low-reward tasks harder to start.</li>")))

STEPS.append(("m2-brain-3-pathways", wrap(3, "Pathways", f'''
<section class="card">
  <div class="card-h"><span class="n">1</span><h2>The big idea <small>Where the chemicals start</small></h2></div>
  <div class="grid-2">
    <div>
      <p class="lead"><b>Dopamine and noradrenaline do not start everywhere in the brain.</b> They begin in a few small brainstem and midbrain hubs, then project widely.</p>
      <div class="chars">{CHAR_KID}{CHAR_DOC}{CHAR_KID2}</div>
    </div>
    {BRAIN_PATH}
  </div>
</section>
<section class="card">
  <div class="card-h"><span class="n">2</span><h2>The four key networks in ADHD</h2></div>
  {NET_ROWS}
  <p class="note"><b>Note:</b> Dopamine and noradrenaline project across all four networks — that is why one medicine can touch attention, motivation, sleep and pulse.</p>
</section>
<section class="card">
  <div class="card-h"><span class="n">3</span><h2>Step 3 · Where the pathways start</h2></div>
  <div class="grid-3">
    <div class="box">
      <h4>Source hubs</h4>
      <p><b style="color:#3f8a22">VTA / substantia nigra</b> — major dopamine sources for reward, motivation, learning and motor circuits.</p>
      <p style="margin-top:8px"><b style="color:#8b4fbf">Locus coeruleus</b> — main noradrenaline source for alertness, attention and working memory.</p>
    </div>
    <div class="box green"><h4>Dopamine</h4><p>Starts in VTA / substantia nigra. Influences reward, motivation and learning across networks.</p></div>
    <div class="box purple"><h4>Noradrenaline</h4><p>Starts in the locus coeruleus. Influences alertness, attention and working memory.</p></div>
  </div>
  <div class="grid-2" style="margin-top:10px">
    <div class="box blue"><h4>Why wide projections matter</h4><p>One chemical system can change several functions at once — focus, drive, sleepiness and heart rate.</p></div>
    <div class="box orange"><h4>Clinical meaning</h4><p>ADHD medicines change these signalling systems to improve attention, so side effects in body systems are expected and monitored.</p></div>
  </div>
</section>
''', "<li>Pathways start in specific hubs (VTA, substantia nigra, locus coeruleus).</li><li>They project widely across the brain.</li><li>That spread explains both benefits and side effects.</li>")))

STEPS.append(("m2-brain-4-wider", wrap(4, "Wider", f'''
<section class="card">
  <div class="card-h"><span class="n">1</span><h2>The big idea <small>Not only the front of the brain</small></h2></div>
  <div class="grid-2">
    <div>
      <p class="lead"><b>ADHD is not only about the front of the brain.</b> Imaging studies also report group differences in the <b>cerebellum</b> and the <b>default-mode network</b>.</p>
      <div class="chars">{CHAR_KID}{CHAR_KID2}{CHAR_TEEN}</div>
    </div>
    {BRAIN}
  </div>
</section>
<section class="card">
  <div class="card-h"><span class="n">2</span><h2>The four key networks in ADHD</h2></div>
  {NET_ROWS}
</section>
<section class="card">
  <div class="card-h"><span class="n">3</span><h2>Step 4 · Cerebellum and wider networks</h2></div>
  <div class="grid-2">
    <div class="box orange">
      <h4>Default-mode network</h4>
      <p>More active in rest and mind-wandering. In ADHD it often fails to quiet efficiently when a task begins, so inner thoughts can intrude.</p>
      <p style="margin-top:8px"><b>Everyday:</b> drifting off mid-meeting, or losing track of time while “in your head”.</p>
    </div>
    <div class="box purple">
      <h4>Cerebellum (timing network)</h4>
      <p>Helps timing, sequencing and the smooth flow of movement and thought. Group differences here fit with <b>time blindness</b> and uneven performance.</p>
      <p style="margin-top:8px"><b>Clinical:</b> mind-wandering and timing problems often travel together.</p>
    </div>
  </div>
  <p class="note" style="margin-top:10px"><b>Message:</b> think “wider network communication differences”, not “one broken spot”.</p>
</section>
''', "<li>Default-mode findings help explain mind-wandering.</li><li>Cerebellum findings fit timing and sequencing problems.</li><li>ADHD is a network story, not a single lesion.</li>")))

STEPS.append(("m2-brain-5-clinical", wrap(5, "Clinical", f'''
<section class="card">
  <div class="card-h"><span class="n">1</span><h2>The big idea <small>Same signals, mind and body</small></h2></div>
  <div class="grid-2">
    <div>
      <p class="lead">The catecholamine systems involved in attention also influence <b>appetite, sleep, heart rate and blood pressure</b>. That is why ADHD medicines can help cognition and also cause side effects.</p>
      <div class="chars">{CHAR_DOC}{CHAR_KID}{CHAR_TEEN}</div>
      <div class="funnel">
        <span class="chip"><i>🍔</i> Appetite</span>
        <span class="chip"><i>😴</i> Sleep</span>
        <span class="chip"><i>❤</i> Heart rate</span>
        <span class="chip"><i>🩺</i> Blood pressure</span>
      </div>
    </div>
    {BRAIN}
  </div>
</section>
<section class="card">
  <div class="card-h"><span class="n">2</span><h2>The four key networks in ADHD</h2></div>
  {NET_ROWS}
  <p class="note">The same chemical systems that touch these networks also influence the body functions above.</p>
</section>
<section class="card">
  <div class="card-h"><span class="n">3</span><h2>Step 5 · Clinical relevance</h2></div>
  <div class="grid-5">
    <div class="box green"><h4>Why medicines help</h4><p>Stimulants change dopamine and noradrenaline signalling in attention and reward circuits.</p></div>
    <div class="box orange"><h4>Why side effects are predictable</h4><p>Those same signals also affect appetite, sleep, pulse and blood pressure.</p></div>
    <div class="box blue"><h4>What we monitor</h4><p>HR · BP · weight/appetite · sleep · side effects · overall benefit.</p></div>
    <div class="box"><h4>Common example</h4><p>Focus improves, but appetite at lunch drops or sleep is delayed.</p></div>
    <div class="box purple"><h4>Clinical message</h4><p>Understanding the biology explains both benefits and adverse effects to patients.</p></div>
  </div>
</section>
''', "<li>Medicines act on dopamine / noradrenaline pathways.</li><li>Body effects (appetite, sleep, HR, BP) are expected.</li><li>Monitoring protects benefit while catching harm early.</li>")))


def write_html():
    paths = []
    for stem, html in STEPS:
        p = HERE / f"{stem}.html"
        p.write_text(html, encoding="utf-8")
        paths.append((stem, p))
        print("wrote", p.name)
    return paths


def capture(paths):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        # deviceScaleFactor 3 → 3240px from 1080 CSS width (then downscale to 2160/1080)
        context = browser.new_context(
            viewport={"width": 1200, "height": 2400},
            device_scale_factor=3,
        )
        page = context.new_page()
        for stem, html_path in paths:
            page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
            page.wait_for_timeout(400)
            board = page.locator("#board")
            board.wait_for()
            png_path = HERE / f"{stem}-master.png"
            board.screenshot(path=str(png_path), type="png")
            print("captured", png_path.name, Image.open(png_path).size)
            export_sizes(png_path, stem)
        browser.close()


def export_sizes(master_path: Path, stem: str):
    im = Image.open(master_path).convert("RGB")
    # full webp at native capture size
    full = OUT_IMG / f"{stem}-full.webp"
    im.save(full, "WEBP", quality=90, method=6)
    print(" ", full.name, im.size)
    for w, qj, qw in ((2160, 92, 88), (1080, 92, 88)):
        h = int(round(im.height * (w / im.width)))
        resized = im.resize((w, h), Image.Resampling.LANCZOS)
        jp = OUT_IMG / f"{stem}-{w}.jpg"
        wp = OUT_IMG / f"{stem}-{w}.webp"
        resized.save(jp, "JPEG", quality=qj, optimize=True, progressive=True)
        resized.save(wp, "WEBP", quality=qw, method=6)
        print(" ", jp.name, resized.size, jp.stat().st_size)


def main():
    paths = write_html()
    capture(paths)
    meta = {"steps": [s for s, _ in paths], "css_width": 1080, "scale": 3}
    (HERE / "build-meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print("done")


if __name__ == "__main__":
    main()
