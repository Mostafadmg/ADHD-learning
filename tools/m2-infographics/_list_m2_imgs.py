import re
from pathlib import Path

html = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
m = re.search(r'id="m2".*?(?=<section class="module"|id="m3")', html, re.S)
block = m.group(0) if m else html
imgs = sorted(set(re.findall(r"images/(m2-[a-z0-9_.-]+\.(?:jpg|webp|png))", block)))
print("Unique m2 image refs in #m2:")
for i in imgs:
    print(" ", i)
