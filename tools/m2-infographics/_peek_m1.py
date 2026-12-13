from pathlib import Path
import re

t = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html").read_text(encoding="utf-8")
m = re.search(r'data-title="What ADHD is".*?</section>', t, re.S)
sec = m.group(0)
print(re.findall(r'Picture \d+ of \d+</span><h4>[^<]+', sec))
print(re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', sec))
