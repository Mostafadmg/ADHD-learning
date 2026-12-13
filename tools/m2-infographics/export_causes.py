"""Re-export Lesson 1 causes assets from the 4K master."""
from pathlib import Path
from PIL import Image

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
SRC = ROOT / "images" / "Module 2" / "ADHD_Causes_Original_4K_4096px.png"
OUT = ROOT / "images"

# Keep a copy of the user-supplied preview for reference
UPLOAD = Path(r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets\image-b292a4d1-2b36-408e-aa2e-ebfe48c076c7.jpg")


def save(im: Image.Image, stem: str, width: int | None = None, fmt: str = "JPEG"):
    work = im.convert("RGB")
    if width and work.width != width:
        h = int(round(work.height * (width / work.width)))
        work = work.resize((width, h), Image.Resampling.LANCZOS)
    if fmt == "JPEG":
        path = OUT / f"{stem}.jpg"
        work.save(path, "JPEG", quality=92, optimize=True, progressive=True)
    else:
        path = OUT / f"{stem}.webp"
        work.save(path, "WEBP", quality=90, method=6)
    print(path.name, work.size, path.stat().st_size)


def main():
    master = Image.open(SRC)
    print("master", master.size)
    # full webp ~ keep large but web-friendly (cap ~2717 like previous full)
    full_w = min(2717, master.width)
    save(master, "m2-causes-full", full_w, "WEBP")
    save(master, "m2-causes-2160", 2160, "JPEG")
    save(master, "m2-causes-2160", 2160, "WEBP")
    save(master, "m2-causes-1080", 1080, "JPEG")
    save(master, "m2-causes-1080", 1080, "WEBP")
    if UPLOAD.exists():
        print("upload preview kept at", UPLOAD, Image.open(UPLOAD).size)


if __name__ == "__main__":
    main()
