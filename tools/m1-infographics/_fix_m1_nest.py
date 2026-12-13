from pathlib import Path
import re

h = Path("index.html").read_text(encoding="utf-8")
# Show context around the double close before Who gets missed
rec = h.find('id="m1-recognition-lesson"')
print("BEFORE recognition:")
print(repr(h[rec-400:rec+80]))
print("\n---\n")
# Find prevalence lesson
prev = h.find('id="m1-prevalence-lesson"')
print("prevalence found", prev >= 0)
if prev >= 0:
    # find its section end - but may be broken
    print(h[prev:prev+500])
    print("\n...\n")
    # find from prevalence to recognition
    mid = h[prev:rec]
    print("between prevalence and recognition length", len(mid))
    print("section opens", len(re.findall(r"<section\b", mid)))
    print("section closes", mid.count("</section>"))
    print("LAST 800 of mid:")
    print(mid[-800:])
