from pathlib import Path
import re

t = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
# find any Activation/Focus/Effort tabs outside m2-models
for mid in ("m1", "m2", "m3", "ag"):
    pass
# show first few gst tracks with button 3 labels
for m in re.finditer(r'<section class="lesson"[^>]*data-title="([^"]+)"[^>]*>.*?<div class="gst-track"[^>]*>(.*?)</div>', t, re.S):
    title = m.group(1)
    tabs = re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', m.group(2))
    if tabs and any(x[1] in ("Activation", "Focus", "Effort", "Overview", "Detail") for x in tabs):
        print(title, "->", tabs[:8])
