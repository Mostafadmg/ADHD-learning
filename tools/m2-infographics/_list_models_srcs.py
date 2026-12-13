"""List current m2-models gallery image stems and best local sources."""
from pathlib import Path
import re

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
ASSETS = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets"
)
t = (ROOT / "index.html").read_text(encoding="utf-8")
m = re.search(r'<section class="lesson" id="m2-models".*?</section>', t, re.S)
sec = m.group(0)
stems = re.findall(r"images/(m2-models-[^\"?]+)-(?:1080|2160|full)\.", sec)
stems = list(dict.fromkeys(stems))
print("stems from html:", stems)

from PIL import Image

for stem in stems:
    cands = []
    for p in [
        ASSETS / f"{stem}-realesrgan-x4.png",
        ASSETS / f"{stem}-upload-master.jpg",
        ROOT / "images" / f"{stem}-4k.png",
        ROOT / "images" / f"{stem}-full.jpg",
        ROOT / "images" / f"{stem}-2160.jpg",
        ROOT / "images" / f"{stem}-full.webp",
    ]:
        if p.exists():
            im = Image.open(p)
            cands.append((p.name, im.size, p.stat().st_size))
    # also upload masters with alternate names
    for p in ASSETS.glob(f"*{stem.split('-', 2)[-1]}*"):
        if p.suffix.lower() in {".jpg", ".png", ".webp"} and p.stat().st_size > 50_000:
            try:
                im = Image.open(p)
                cands.append((str(p), im.size, p.stat().st_size))
            except Exception:
                pass
    print("---", stem)
    for c in cands[:8]:
        print(" ", c)
