from pathlib import Path
import re

t = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
m = re.search(r'<section class="lesson" id="m2-models".*?</section>', t, re.S)
sec = m.group(0)
print("tabs", re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', sec))
print("pics", re.findall(r'Picture \d+ of \d+</span><h4>[^<]+', sec))
print("panels", sec.count('class="gst-p"'))
print("has9", "Picture 9" in sec or 'data-i="8"' in sec)
print("has10", "Picture 10" in sec or 'data-i="9"' in sec)

m1 = re.search(r'<section class="lesson" data-title="What ADHD is".*?</section>', t, re.S)
print("m1 tabs", re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', m1.group(0)))
