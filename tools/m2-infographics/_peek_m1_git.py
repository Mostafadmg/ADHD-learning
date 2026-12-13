import re
import subprocess
from pathlib import Path

raw = subprocess.check_output(
    ["git", "show", "HEAD:index.html"],
    cwd=r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning",
)
t = raw.decode("utf-8", errors="replace")
m = re.search(r'data-title="What ADHD is".*?</section>', t, re.S)
if not m:
    print("not found in HEAD")
else:
    print("HEAD tabs", re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', m.group(0)))
    print("HEAD pics", re.findall(r'Picture \d+ of \d+</span><h4>[^<]+', m.group(0)))

# also brain lesson
m2 = re.search(r'data-title="The ADHD brain".*?</section>', t, re.S)
if m2:
    print("HEAD brain", re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', m2.group(0)[:3000]))

m3 = re.search(r'id="m2-models".*?</section>', t, re.S)
if m3:
    print("HEAD models", re.findall(r'<b>(\d+)</b><span>([^<]+)</span>', m3.group(0)[:3500]))
