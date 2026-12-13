from pathlib import Path
import re

t = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
m = re.search(r'<section class="lesson" id="m2-models".*?</section>', t, re.S)
sec = m.group(0)
print("data-i counts", [(i, sec.count(f'data-i="{i}"')) for i in range(10)])
print("gst-p count", sec.count('class="gst-p"'))
# show unique picture titles
print(re.findall(r'Picture \d+ of \d+</span><h4>[^<]+', sec))
# check if Activation title exists
print("act title", "Activation —" in sec)
print("focus title", "Focus —" in sec)
print("effort title", "Effort —" in sec)
print("overview title", "Barkley and Brown at a glance" in sec)
# find button spans near models track
track = re.search(r'm2-models-gal.*?gst-track.*?>(.*?)</div>', sec, re.S)
if track:
    print("track buttons:", re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', track.group(1)))
