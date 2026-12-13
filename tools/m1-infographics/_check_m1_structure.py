from pathlib import Path
import re

h = Path("index.html").read_text(encoding="utf-8")
# Find m1 module bounds
m1 = re.search(r'<section class="module"[^>]*id="m1"[^>]*>([\s\S]*?)<section class="module"[^>]*id="m2"', h)
if not m1:
    # try alternate
    m1s = h.find('id="m1"')
    m2s = h.find('id="m2"')
    print("fallback indices", m1s, m2s)
    block = h[m1s:m2s]
else:
    block = m1.group(0)
    print("matched m1..m2")

lessons = list(re.finditer(r'<section class="lesson"[^>]*>', block))
print("lesson opens in m1 block:", len(lessons))
for m in lessons:
    snippet = block[m.start():m.start()+120].replace("\n", " ")
    print(" ", snippet)

# Count section open/close imbalance roughly between m1 and m2
m1_start = h.find('<section class="module"') 
# better: exact
i = h.find('id="m1"')
j = h.find('id="m2"')
chunk = h[i:j]
opens = len(re.findall(r"<section\b", chunk))
closes = chunk.count("</section>")
print(f"sections open={opens} close={closes} delta={opens-closes}")

# Is recognition outside m1?
rec = h.find('id="m1-recognition-lesson"')
print("recognition index", rec)
print("inside m1?", i < rec < j)

# Check lessons div
ld = re.search(r'<div class="lessons" data-lessons="m1">([\s\S]*?)</div>\s*<section class="module"|</div>\s*(?=<section class="module")', h)
# Find how many lessons under .lessons
lessons_div_start = h.find('data-lessons="m1"')
print("lessons div at", lessons_div_start)

# List all data-title for lessons near m1
titles = re.findall(r'<section class="lesson"[^>]*data-title="([^"]+)"', h[i:j+200] if j>i else h)
print("titles between m1 and m2:", titles)

# Check if main contains recognition as direct-ish child issue - look at nesting around recognition
print("\n--- around recognition ---")
print(h[rec-200:rec+300].replace("\n"," ")[:500])
