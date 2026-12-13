from pathlib import Path
import re

t = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
m = re.search(r'<section class="lesson" id="m2-models".*?</section>', t, re.S)
sec = m.group(0)
print("section len", len(sec))
tabs = re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', sec)
print("tabs", tabs)
# find each gst-p start and approximate end
for mm in re.finditer(r'<div class="gst-p" role="tabpanel" data-i="(\d+)">', sec):
    print("panel", mm.group(1), "at", mm.start())
# show tail after last panel start
last = list(re.finditer(r'<div class="gst-p" role="tabpanel" data-i="(\d+)">', sec))[-1]
tail = sec[last.start(): last.start()+400]
print("--- last panel head ---")
print(tail[:400])
print("--- section end ---")
print(sec[-500:])
