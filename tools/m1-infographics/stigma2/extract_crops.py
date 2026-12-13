"""Crop illustration vignettes from the remake for the typeset poster."""
from __future__ import annotations

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
ASSETS = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets"
)
SRC = ASSETS / "m1-stigma-2-forms-remake-v2.jpg"
OUT = Path(__file__).resolve().parent / "crops"
OUT.mkdir(parents=True, exist_ok=True)


def main() -> None:
    im = Image.open(SRC).convert("RGB")
    w, h = im.size
    print("source", w, h)

    # Approximate regions as fractions of width/height (tuned after first render).
    crops = {
        "hero": (0.62, 0.055, 0.97, 0.20),
        "public": (0.03, 0.33, 0.26, 0.48),
        "structural": (0.27, 0.33, 0.50, 0.48),
        "association": (0.51, 0.33, 0.74, 0.48),
        "self": (0.75, 0.33, 0.98, 0.48),
    }
    for name, (x0, y0, x1, y1) in crops.items():
        box = (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
        crop = im.crop(box)
        path = OUT / f"{name}.jpg"
        crop.save(path, "JPEG", quality=95, optimize=True)
        print(name, crop.size, "->", path.name)


if __name__ == "__main__":
    main()
