from pathlib import Path
import re

t = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
m = re.search(r'<section class="lesson" data-title="What ADHD is".*?</section>', t, re.S)
sec = m.group(0)
print(re.findall(r'<span class="gst-k">([^<]+)</span>', sec))
print(re.findall(r'<span class="gst-l">(\d+)</span>\s*<div>\s*<span class="gst-k">([^<]*)</span>\s*<h4>([^<]+)</h4>', sec))
