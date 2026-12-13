import re
from pathlib import Path

html = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
m = re.search(r'id="m2-models".*?(?=<section class="lesson")', html, re.S)
block = m.group(0) if m else ""
tabs = re.findall(r"<button type=\"button\" role=\"tab\"[^>]*>.*?<span>(.*?)</span>", block)
print("TABS:", tabs)
stems = re.findall(r"images/(m2-models-[a-z0-9-]+)-(?:1080|2160|full)", block)
uniq = []
for s in stems:
    if s not in uniq:
        uniq.append(s)
print("STEMS:", uniq)
vers = re.findall(r"images/(m2-models-[a-z0-9-]+)-2160\.jpg\?v=(\d+)", block)
print("VERS:", vers)
