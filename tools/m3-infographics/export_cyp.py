#!/usr/bin/env python3
"""Upscale Module 3 CYP referral boards with Real-ESRGAN x4, export site sizes."""
from __future__ import annotations

import os
import time
from pathlib import Path

import numpy as np
import onnxruntime as ort
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
ASSETS = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets"
)
OUT = ROOT / "images"
MODEL = (
    ROOT
    / "tools"
    / "m2-infographics"
    / "brain-step1-4k"
    / "models"
    / "realesrgan_x4plus_fp16.onnx"
)

STEPS = [
    ("m3-cyp-1-overview-master.jpg", "m3-cyp-1-overview"),
    ("m3-cyp-2-concern-judge-master.jpg", "m3-cyp-2-concern-judge"),
    ("m3-cyp-3-support-master.jpg", "m3-cyp-3-support"),
    ("m3-cyp-4-after-rule-master.jpg", "m3-cyp-4-after-rule"),
]

TARGET_FULL = 2717
WIDTHS = [1080, 2160]


def make_session():
    so = ort.SessionOptions()
    so.intra_op_num_threads = max(1, os.cpu_count() or 4)
    so.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
    return ort.InferenceSession(str(MODEL), so, providers=["CPUExecutionProvider"])


def infer_tile(sess, tile_rgb):
    x = tile_rgb.astype(np.float32) / 255.0
    x = np.transpose(x, (2, 0, 1))[None, ...]
    y = sess.run(None, {"input": x})[0]
    y = np.clip(y[0], 0, 1)
    y = np.transpose(y, (1, 2, 0))
    return (y * 255.0 + 0.5).astype(np.uint8)


def realesrgan_x4(sess, im, tile=192, overlap=16):
    arr = np.array(im.convert("RGB"))
    h, w = arr.shape[:2]
    step = tile - overlap
    out_h, out_w = h * 4, w * 4
    acc = np.zeros((out_h, out_w, 3), dtype=np.float32)
    wgt = np.zeros((out_h, out_w, 1), dtype=np.float32)

    def tile_weight(th, tw):
        wy = np.ones((th, 1), dtype=np.float32)
        wx = np.ones((1, tw), dtype=np.float32)
        ov = min(overlap * 4, th // 2, tw // 2)
        if ov > 0:
            ramp = (1 - np.cos(np.linspace(0, np.pi, ov))) * 0.5
            wy[:ov, 0] = ramp
            wy[-ov:, 0] = ramp[::-1]
            wx[0, :ov] = ramp
            wx[0, -ov:] = ramp[::-1]
        return wy * wx

    ys = list(range(0, h, step))
    xs = list(range(0, w, step))
    if ys[-1] + tile < h:
        ys.append(h - tile)
    if xs[-1] + tile < w:
        xs.append(w - tile)
    ys = sorted({max(0, min(y, max(0, h - tile))) for y in ys})
    xs = sorted({max(0, min(x, max(0, w - tile))) for x in xs})

    ntiles = len(ys) * len(xs)
    t0 = time.time()
    i = 0
    for y0 in ys:
        for x0 in xs:
            y1, x1 = min(y0 + tile, h), min(x0 + tile, w)
            y0b, x0b = y1 - (y1 - y0), x1 - (x1 - x0)
            # keep exact tile box
            y0b, x0b = y0, x0
            patch = arr[y0b:y1, x0b:x1]
            ph, pw = patch.shape[:2]
            if ph < tile or pw < tile:
                pad = np.zeros((tile, tile, 3), dtype=np.uint8)
                pad[:ph, :pw] = patch
                up = infer_tile(sess, pad)[: ph * 4, : pw * 4]
            else:
                up = infer_tile(sess, patch)
            oy0, ox0 = y0b * 4, x0b * 4
            th, tw = up.shape[:2]
            ww = tile_weight(th, tw)[..., None]
            acc[oy0 : oy0 + th, ox0 : ox0 + tw] += up.astype(np.float32) * ww
            wgt[oy0 : oy0 + th, ox0 : ox0 + tw] += ww
            i += 1
            if i % 8 == 0 or i == ntiles:
                print(f"  tile {i}/{ntiles} ({time.time() - t0:.1f}s)", flush=True)
    out = acc / np.maximum(wgt, 1e-6)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def polish(im: Image.Image) -> Image.Image:
    im = ImageEnhance.Sharpness(im).enhance(1.12)
    im = ImageEnhance.Contrast(im).enhance(1.04)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=80, threshold=2))
    return im


def save(im: Image.Image, stem: str, width: int | None, fmt: str):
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
    print(" ", path.name, work.size, path.stat().st_size)


def export_stem(master: Image.Image, stem: str):
    # Cap full width for web
    full = master
    if full.width > TARGET_FULL:
        h = int(round(full.height * (TARGET_FULL / full.width)))
        full = full.resize((TARGET_FULL, h), Image.Resampling.LANCZOS)
    save(full, f"{stem}-full", None, "WEBP")
    save(full, f"{stem}-4k", None, "JPEG")  # keep a jpeg master too
    for w in WIDTHS:
        save(full, f"{stem}-{w}", w, "JPEG")
        save(full, f"{stem}-{w}", w, "WEBP")


def main():
    OUT.mkdir(exist_ok=True)
    sess = make_session()
    for src_name, stem in STEPS:
        src = ASSETS / src_name
        if not src.exists():
            raise SystemExit(f"missing {src}")
        print(f"=== {stem} from {src_name} ===", flush=True)
        im = Image.open(src)
        print(" source", im.size)
        up = realesrgan_x4(sess, im)
        up = polish(up)
        print(" upscaled", up.size)
        # also keep png master in tools
        master_png = ROOT / "tools" / "m3-infographics" / f"{stem}-master.png"
        master_png.parent.mkdir(parents=True, exist_ok=True)
        up.save(master_png, "PNG", optimize=True)
        export_stem(up, stem)
    print("done")


if __name__ == "__main__":
    main()
