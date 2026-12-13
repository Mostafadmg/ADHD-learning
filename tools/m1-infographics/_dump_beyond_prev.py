"""Dump Beyond / Prevalence nesting in Module 1."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
text = (ROOT / "index.html").read_text(encoding="utf-8")

m1 = re.search(r'<section[^>]*\bid="m1"[^>]*>', text)
m2 = re.search(r'<section[^>]*\bid="m2"[^>]*>', text)
if not m1 or not m2:
    raise SystemExit(f"m1={bool(m1)} m2={bool(m2)}")
block = text[m1.start() : m2.start()]

for label, pat in [
    ("beyond", r'<section class="lesson"[^>]*data-title="Beyond the 18 symptoms"[^>]*>'),
    ("prev", r'<section[^>]*id="m1-prevalence-lesson"[^>]*>'),
    ("who", r'<section class="lesson"[^>]*data-title="Who gets missed"[^>]*>'),
]:
    m = re.search(pat, block)
    print(f"{label}: found={bool(m)} pos={m.start() if m else None}")
    if m:
        print("  tag:", m.group(0)[:220])

start = re.search(
    r'<section class="lesson"[^>]*data-title="Beyond the 18 symptoms"', block
).start()
end = re.search(
    r'<section class="lesson"[^>]*data-title="Who gets missed"', block
).start()
chunk = block[start:end]
print("\n--- section tags Beyond..Who ---")
depth = 0
for m in re.finditer(r"</?section\b[^>]*>", chunk):
    tag = m.group(0)
    if tag.startswith("</"):
        depth -= 1
        ctx = chunk[max(0, m.start() - 60) : m.start()].replace("\n", " ")
        print(f"  close depth->{depth}  …{ctx[-50:]}{tag}")
    else:
        print(f"  open  depth={depth}  {tag[:160]}")
        depth += 1
print("final depth", depth)

# Context immediately before prevalence
pi = block.find('id="m1-prevalence-lesson"')
print("\n--- 300 chars before prevalence id ---")
print(repr(block[pi - 300 : pi + 120]))

# Top-level lessons under .lessons
lessons = re.search(r'<div class="lessons" data-lessons="m1">', block)
rest = block[lessons.end() :]
d = 1
titles = []
for t in re.finditer(r"</?(?:div|section)\b[^>]*>", rest):
    tag = t.group(0)
    closing = tag.startswith("</")
    if tag.startswith("</div") or tag.startswith("<div"):
        name = "div"
    else:
        name = "section"
    if (not closing) and name == "section" and 'class="lesson' in tag and d == 1:
        tm = re.search(r'data-title="([^"]*)"', tag)
        idm = re.search(r'id="([^"]*)"', tag)
        titles.append((tm.group(1) if tm else "?", idm.group(1) if idm else ""))
    if closing:
        d -= 1
        if d == 0:
            print("\nlessons div closed")
            break
    else:
        d += 1

print("\n--- top-level lesson titles ---")
for i, (title, lid) in enumerate(titles, 1):
    print(f"  {i}. {title}  [{lid}]")
print("count", len(titles))
