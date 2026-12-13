#!/usr/bin/env python3
"""Apply the approved Module-2 HQ pipeline to every remaining board.

Method (exact same as prefrontal Step 1 that the owner approved):
1. Take the best pixel-identical source (illustrated master or original photo)
2. Real-ESRGAN x4plus FP16 ONNX, tiled (192 / overlap 16)
3. Export delivery sizes: 1080, 2160, full(~4096) as JPG+WEBP (+ PNG 4k)

Does NOT redraw or change layout. Skip boards already done.
"""
from __future__ import annotations

import os
import time
from pathlib import Path

import cv2
import numpy as np
import onnxruntime as ort
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning")
ASSETS = Path(r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning\assets")
OUT = ROOT / "images"
MODEL = ROOT / "tools" / "m2-infographics" / "brain-step1-4k" / "models" / "realesrgan_x4plus_fp16.onnx"

# (source_path, stem, already_done)
JOBS = [
    # Causes — already a true 4K original; export only (no ESRGAN)
    (ROOT / "images" / "Module 2" / "ADHD_Causes_Original_4K_4096px.png", "m2-causes", "export_only"),
    # Brain 2–5 (1 already done)
    (ASSETS / "m2-brain-step2-striatum-master.jpg", "m2-brain-2-striatum", "esrgan"),
    (ASSETS / "m2-brain-step3-pathways-master.jpg", "m2-brain-3-pathways", "esrgan"),
    (ASSETS / "m2-brain-step4-wider-master-v2.jpg", "m2-brain-4-wider", "esrgan"),
    (ASSETS / "m2-brain-step5-clinical-master.jpg", "m2-brain-5-clinical", "esrgan"),
    # Older 6-tab model stems (kept for archives). Live 10-tab gallery
    # (skills/ask/brown/activation/focus/effort/emotion/memory/action)
    # is handled by upscale_models_live.py from *-readable.jpg masters.
    (ASSETS / "m2-models-1-pause-master.jpg", "m2-models-1-pause", "esrgan"),
    (ASSETS / "m2-models-2-overview-master.jpg", "m2-models-2-overview", "esrgan"),
    (ASSETS / "m2-models-3-skills-master.jpg", "m2-models-3-skills", "esrgan"),
    (ASSETS / "m2-models-4-clinic-master.jpg", "m2-models-4-clinic", "esrgan"),
    (ASSETS / "m2-models-5-brown-master.jpg", "m2-models-5-brown", "esrgan"),
    (ASSETS / "m2-models-6-grid-master.jpg", "m2-models-6-grid", "esrgan"),
    # Clinic 1 + 3 (2 + 4 already done from originals)
    (ASSETS / "image-439f4c21-0787-4496-a23d-0d2e92b01b5c.jpg", "m2-clinic-1-models", "esrgan"),
    (ASSETS / "image-fdad6fde-1618-41c3-81b0-8fdd7a60e067.jpg", "m2-clinic-3-causes", "esrgan"),
]

TARGET_FULL = 4096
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
            y1 = min(y0 + tile, h)
            x1 = min(x0 + tile, w)
            chunk = arr[y0:y1, x0:x1]
            ch, cw = chunk.shape[:2]
            py, px = ch % 2, cw % 2
            if py or px:
                chunk = np.pad(chunk, ((0, py), (0, px), (0, 0)), mode="edge")
            out = infer_tile(sess, chunk)[: ch * 4, : cw * 4]
            oy0, ox0 = y0 * 4, x0 * 4
            wt = tile_weight(ch * 4, cw * 4)[:, :, None]
            acc[oy0 : oy0 + ch * 4, ox0 : ox0 + cw * 4] += out.astype(np.float32) * wt
            wgt[oy0 : oy0 + ch * 4, ox0 : ox0 + cw * 4] += wt
            i += 1
            if i == 1 or i % 8 == 0 or i == ntiles:
                print(f"    tile {i}/{ntiles}  {time.time()-t0:.1f}s", flush=True)
    acc /= np.maximum(wgt, 1e-6)
    return Image.fromarray(np.clip(acc + 0.5, 0, 255).astype(np.uint8))


def resize_to_width(im: Image.Image, width: int) -> Image.Image:
    w, h = im.size
    if w == width:
        return im.convert("RGB")
    nh = int(round(h * (width / float(w))))
    arr = np.array(im.convert("RGB"))
    if w > width:
        cur = cv2.resize(arr, (width, nh), interpolation=cv2.INTER_AREA)
    else:
        cur = cv2.resize(arr, (width, nh), interpolation=cv2.INTER_LANCZOS4)
    out = Image.fromarray(cur)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=110, threshold=2))
    out = ImageEnhance.Contrast(out).enhance(1.02)
    out = ImageEnhance.Sharpness(out).enhance(1.05)
    return out


def save_set(master: Image.Image, stem: str):
    # Portrait boards: width 4096 (same delivery as approved prefrontal Step 1)
    full = resize_to_width(master, TARGET_FULL)

    full.save(OUT / f"{stem}-full.jpg", "JPEG", quality=94, optimize=True, progressive=True)
    full.save(OUT / f"{stem}-full.webp", "WEBP", quality=92, method=6)
    # PNG master only when not enormous; causes already has PNG source
    if stem != "m2-causes":
        full.save(OUT / f"{stem}-4k.png", "PNG", optimize=True)
    print(f"  wrote {stem}-full {full.size}", flush=True)

    for w in WIDTHS:
        work = resize_to_width(master, w)
        work.save(OUT / f"{stem}-{w}.jpg", "JPEG", quality=94, optimize=True, progressive=True)
        work.save(OUT / f"{stem}-{w}.webp", "WEBP", quality=92, method=6)
        print(f"  wrote {stem}-{w} {work.size} jpg={(OUT / f'{stem}-{w}.jpg').stat().st_size}", flush=True)


def main():
    if not MODEL.exists():
        raise SystemExit(f"missing model {MODEL}")
    print("Loading Real-ESRGAN ONNX...", flush=True)
    sess = make_session()
    print("Session ready\n", flush=True)

    for src, stem, mode in JOBS:
        if not src.exists():
            raise SystemExit(f"missing source {src}")
        original = Image.open(src)
        print(f"=== {stem}  mode={mode}  src={src.name} {original.size}", flush=True)
        t0 = time.time()
        if mode == "export_only":
            master = original.convert("RGB")
        else:
            master = realesrgan_x4(sess, original, tile=192, overlap=16)
            master_path = ASSETS / f"{stem}-realesrgan-x4.png"
            master.save(master_path)
            print(f"  master {master.size} in {time.time()-t0:.1f}s -> {master_path.name}", flush=True)
        save_set(master, stem)
        print(f"  done in {time.time()-t0:.1f}s\n", flush=True)

    print("ALL MODULE 2 BOARDS DONE", flush=True)


if __name__ == "__main__":
    main()
