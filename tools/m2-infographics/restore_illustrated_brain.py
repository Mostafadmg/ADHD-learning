"""Restore the illustrated ADHD-brain boards and export 4K-class delivery sizes."""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

ASSETS = Path(r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets")
OUT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\images")

STEPS = [
    ("m2-brain-step1-prefrontal-master.jpg", "m2-brain-1-prefrontal"),
    ("m2-brain-step2-striatum-master.jpg", "m2-brain-2-striatum"),
    ("m2-brain-step3-pathways-master.jpg", "m2-brain-3-pathways"),
    ("m2-brain-step4-wider-master-v2.jpg", "m2-brain-4-wider"),
    ("m2-brain-step5-clinical-master.jpg", "m2-brain-5-clinical"),
]

# Match causes delivery: 4K-class master width + site sizes
TARGET_FULL = 4096
WIDTHS = [1080, 2160]


def upscale(im: Image.Image, width: int) -> Image.Image:
    w, h = im.size
    if w == width:
        return im.convert("RGB")
    nh = int(round(h * (width / float(w))))
    arr = np.array(im.convert("RGB"))
    # Multi-step upscale when the jump is large (reduces softness vs one huge jump)
    cur = arr
    cw = w
    while cw * 2 < width:
        nw = cw * 2
        nh2 = int(round(h * (nw / float(w))))
        cur = cv2.resize(cur, (nw, nh2), interpolation=cv2.INTER_LANCZOS4)
        cw = nw
    cur = cv2.resize(cur, (width, nh), interpolation=cv2.INTER_LANCZOS4)
    out = Image.fromarray(cur)
    # Keep text edges crisp without inventing detail
    out = out.filter(ImageFilter.UnsharpMask(radius=1.6, percent=140, threshold=2))
    out = ImageEnhance.Contrast(out).enhance(1.04)
    out = ImageEnhance.Sharpness(out).enhance(1.08)
    return out


def save_jpg_webp(im: Image.Image, stem: str, width: int | None = None, tag: str | None = None):
    work = im if width is None else upscale(im, width)
    name = tag or (str(width) if width else "full")
    jpg = OUT / f"{stem}-{name}.jpg" if name != "full" else None
    webp = OUT / f"{stem}-{name}.webp"
    if name != "full":
        work.save(jpg, "JPEG", quality=93, optimize=True, progressive=True)
        print(f"wrote {jpg.name} {work.size} {jpg.stat().st_size}")
    work.save(webp, "WEBP", quality=90, method=6)
    print(f"wrote {webp.name} {work.size} {webp.stat().st_size}")
    # also keep a PNG master for the full size
    if name == "full":
        png = OUT / f"{stem}-4k.png"
        work.save(png, "PNG", optimize=True)
        print(f"wrote {png.name} {work.size} {png.stat().st_size}")


def main():
    for src_name, stem in STEPS:
        src = ASSETS / src_name
        if not src.exists():
            raise SystemExit(f"missing {src}")
        master = Image.open(src)
        print(f"restore {src_name} {master.size} -> {stem}")
        # 4K-class full
        save_jpg_webp(master, stem, TARGET_FULL, tag="full")
        # also write a jpg full for people who open jpg links? site uses webp full
        full = upscale(master, TARGET_FULL)
        (OUT / f"{stem}-full.jpg").write_bytes(b"")  # placeholder cleared below
        full.save(OUT / f"{stem}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
        print(f"wrote {stem}-full.jpg {full.size}")
        for w in WIDTHS:
            save_jpg_webp(master, stem, w)
    print("done — illustrated boards restored")


if __name__ == "__main__":
    main()
