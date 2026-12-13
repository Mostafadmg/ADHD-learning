"""Export Barkley & Brown boards to site delivery sizes."""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

ASSETS = Path(r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets")
OUT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\images")

STEPS = [
    ("m2-models-1-barkley-master.jpg", "m2-models-1-barkley"),
    ("m2-models-2-overview-master.jpg", "m2-models-2-overview"),
    ("m2-models-3-clinic-master.jpg", "m2-models-3-clinic"),
    ("m2-models-4-clusters-master.jpg", "m2-models-4-clusters"),
]

TARGET_FULL = 4096
WIDTHS = [1080, 2160]


def upscale(im: Image.Image, width: int) -> Image.Image:
    w, h = im.size
    if w == width:
        return im.convert("RGB")
    nh = int(round(h * (width / float(w))))
    arr = np.array(im.convert("RGB"))
    cur = arr
    cw = w
    while cw * 2 < width:
        nw = cw * 2
        nh2 = int(round(h * (nw / float(w))))
        cur = cv2.resize(cur, (nw, nh2), interpolation=cv2.INTER_LANCZOS4)
        cw = nw
    cur = cv2.resize(cur, (width, nh), interpolation=cv2.INTER_LANCZOS4)
    out = Image.fromarray(cur)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.6, percent=140, threshold=2))
    out = ImageEnhance.Contrast(out).enhance(1.04)
    out = ImageEnhance.Sharpness(out).enhance(1.08)
    return out


def save_jpg_webp(im: Image.Image, stem: str, width: int | None = None, tag: str | None = None):
    work = im if width is None else upscale(im, width)
    name = tag or (str(width) if width else "full")
    if name != "full":
        jpg = OUT / f"{stem}-{name}.jpg"
        work.save(jpg, "JPEG", quality=93, optimize=True, progressive=True)
        print(f"wrote {jpg.name} {work.size} {jpg.stat().st_size}")
    webp = OUT / f"{stem}-{name}.webp"
    work.save(webp, "WEBP", quality=90, method=6)
    print(f"wrote {webp.name} {work.size} {webp.stat().st_size}")
    if name == "full":
        png = OUT / f"{stem}-4k.png"
        work.save(png, "PNG", optimize=True)
        print(f"wrote {png.name} {work.size} {png.stat().st_size}")


def main():
    OUT.mkdir(exist_ok=True)
    for src_name, stem in STEPS:
        src = ASSETS / src_name
        master = Image.open(src)
        print(f"export {src_name} {master.size} -> {stem}")
        assert abs(master.size[0] / master.size[1] - 3 / 4) < 0.02, master.size
        save_jpg_webp(master, stem, TARGET_FULL, tag="full")
        full = upscale(master, TARGET_FULL)
        full.save(OUT / f"{stem}-full.jpg", "JPEG", quality=93, optimize=True, progressive=True)
        print(f"wrote {stem}-full.jpg {full.size}")
        for w in WIDTHS:
            save_jpg_webp(master, stem, w)
    print("done")


if __name__ == "__main__":
    main()
