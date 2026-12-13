#!/usr/bin/env python3
"""Tile-based Real-ESRGAN x4 upscaler for brain-step1 illustration crops."""
from __future__ import annotations

import os
import time
from pathlib import Path

import numpy as np
import onnxruntime as ort
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
ASSET = HERE / "assets"
MODEL = HERE / "models" / "realesrgan_x4plus_fp16.onnx"

NAMES = ["kids_puzzle", "brain_networks", "pfc_closeup"]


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


def upscale_image(sess, im, tile=128, overlap=16):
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

    if h <= tile and w <= tile:
        pad = 8
        pad_y = 0 if h % 2 == 0 else 1
        pad_x = 0 if w % 2 == 0 else 1
        padded = np.pad(arr, ((pad, pad + pad_y), (pad, pad + pad_x), (0, 0)), mode="edge")
        out = infer_tile(sess, padded)
        out = out[pad * 4 : (pad + h) * 4, pad * 4 : (pad + w) * 4]
        return Image.fromarray(out)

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
            if i == 1 or i % 4 == 0 or i == ntiles:
                print(f"  tile {i}/{ntiles}  {time.time()-t0:.1f}s", flush=True)
    acc /= np.maximum(wgt, 1e-6)
    return Image.fromarray(np.clip(acc + 0.5, 0, 255).astype(np.uint8))


def lanczos_fallback(im, scale=4):
    out = im.convert("RGB").resize((im.width * scale, im.height * scale), Image.Resampling.LANCZOS)
    return out.filter(ImageFilter.UnsharpMask(radius=1.6, percent=120, threshold=2))


def main():
    print("Loading ONNX...", flush=True)
    try:
        sess = make_session()
        use_ai = True
        print("Session ready", flush=True)
    except Exception as e:
        print("ONNX failed:", e, flush=True)
        sess = None
        use_ai = False

    for name in NAMES:
        src = ASSET / f"{name}_src.png"
        crop = Image.open(src)
        print(f"Upscaling {name} {crop.size} ...", flush=True)
        t1 = time.time()
        if use_ai:
            try:
                out = upscale_image(sess, crop, tile=192, overlap=16)
                method = "realesrgan-x4plus-fp16"
            except Exception as e:
                print(f"  AI failed: {e}; Lanczos", flush=True)
                out = lanczos_fallback(crop)
                method = "lanczos+unsharp"
        else:
            out = lanczos_fallback(crop)
            method = "lanczos+unsharp"
        dest = ASSET / f"{name}_x4.png"
        out.save(dest)
        print(f"  saved {dest.name} {out.size} in {time.time()-t1:.1f}s ({method})", flush=True)
    print("ALL DONE", flush=True)


if __name__ == "__main__":
    main()
