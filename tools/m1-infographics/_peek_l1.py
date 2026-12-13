from pathlib import Path
import re

t = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
m = re.search(r'<section class="lesson" data-title="What ADHD is".*?</section>', t, re.S)
sec = m.group(0)
print("len", len(sec))
print("tabs", re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', sec))
print("imgs", re.findall(r'images/[^\"?]+\.(?:jpg|webp|png)', sec)[:20])
print("has gst-gal", "gst-gal" in sec)
print("has m3k", "m3k" in sec)
# first 500 chars of inner after h2
h2 = sec.find("</h2>")
print(sec[h2:h2+400])
