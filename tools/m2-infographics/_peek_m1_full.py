from pathlib import Path
import re

t = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
m = re.search(r'<section class="lesson" data-title="What ADHD is".*?</section>', t, re.S)
sec = m.group(0)
print("tabs", re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', sec))
print("heads", re.findall(r'<span class="gst-l">(\d+)</span>.*?<h4>([^<]+)</h4>', sec, re.S))
# also brain
m2 = re.search(r'<section class="lesson" data-title="The ADHD brain".*?</section>', t, re.S)
print("brain tabs", re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', m2.group(0)[:2500]))
