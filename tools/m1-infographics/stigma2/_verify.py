from pathlib import Path
import re

t = Path("index.html").read_text(encoding="utf-8")
print("v=26 hits", len(re.findall(r"m1-stigma-2-forms[^\" ]+\?v=26", t)))
print("sample", re.findall(r"m1-stigma-2-forms[^\" ]+", t)[:8])
m = re.search(r'm1-stigma-2-forms[\s\S]{0,900}?alt="([^"]+)"', t)
print("alt", (m.group(1)[:180] if m else None))
from PIL import Image
for name in [
    "images/m1-stigma-2-forms-1080.jpg",
    "images/m1-stigma-2-forms-2160.jpg",
    "images/m1-stigma-2-forms-full.jpg",
    "images/m1-stigma-2-forms-4k.png",
]:
    im = Image.open(name)
    print(name, im.size)
