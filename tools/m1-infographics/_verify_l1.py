from pathlib import Path
import re

t = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
m = re.search(r'<section class="lesson" data-title="What ADHD is".*?</section>', t, re.S)
sec = m.group(0)
print("tabs", re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', sec))
print("panels", sec.count('class="gst-p"'))
print("m3k gone", "m3k" not in sec)
print("stems", list(dict.fromkeys(re.findall(r"m1-what-\d+-[a-z]+", sec))))
css = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\css\styles.css").read_text(encoding="utf-8")
print("css gal", "m1-what-gal" in css)
