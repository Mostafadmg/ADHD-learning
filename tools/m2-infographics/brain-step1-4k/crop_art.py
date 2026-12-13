"""Crop illustration-only regions from the prefrontal master."""
from pathlib import Path
from PIL import Image

SRC = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning"
    r"\assets\m2-brain-step1-prefrontal-master.jpg"
)
OUT = Path(__file__).resolve().parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)

# Tighter art-only boxes on 864x1152 master (x0,y0,x1,y1)
CROPS = {
    # kids + puzzle pieces only (no surrounding copy)
    "kids_puzzle": (55, 230, 400, 385),
    # lateral brain only (labels retyped in HTML)
    "brain_networks": (455, 155, 780, 360),
    # prefrontal close-up only
    "pfc_closeup": (45, 700, 300, 900),
}

im = Image.open(SRC).convert("RGB")
print("source", im.size)
for name, box in CROPS.items():
    crop = im.crop(box)
    dest = OUT / f"{name}_src.png"
    crop.save(dest)
    print(f"wrote {dest.name} {crop.size} box={box}")
print("done")
