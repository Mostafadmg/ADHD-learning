# Agent instructions — ADHD-Learning

Read `CLAUDE.md` for the course mission, module template and design rules.
Read `IMAGEINSTRUCTION.MD` for teaching-image content standards.
Read `adhd_4k_recipe/GUIDE.md` before any image upscale or “make it 4K” work.

## Image quality (owner-approved 20 Nov 2026 — do not invent another path)

### Auto-flow: owner uploads a board to replace

When the owner attaches / drops a new teaching board and points at a lesson
(or says replace / swap / use this image):

1. Treat the upload as the **true master** (save a `*-upload-master` copy).
2. **Automatically** run the ADHD 4K recipe on it — do **not** wait to be asked,
   and do **not** ship a soft Lanczos-only resize as “done”.
3. Export site sizes (`*-1080`, `*-2160`, `*-full`, `*-4k`), wire the lesson
   `<picture>` / `<img>`, bump `?v=`, report real pixel sizes.
4. Only skip SR if the file is clearly a UI screenshot meant for HTML/CSS
   redesign (not a teaching board), or the owner says “no upscale”.

### When sharpening an already-approved board (same design)

When the owner wants **sharp / gorgeous / 4K / higher quality** boards and the
layout must stay **exactly the same** (no redraw, no regenerate, no restyle):

1. Source of truth = the illustrated or uploaded master that already looks
   correct (often ≤ 1024 px wide). **Never** ESRGAN a soft Lanczos “fake 4K”.
2. Run the ADHD 4K recipe only:

```bash
python adhd_4k_recipe/super_resolve.py path/to/source.jpg -o path/to/out-stem
```

| Setting | Required value |
|---------|----------------|
| Model | `adhd_4k_recipe/models/RealESRGAN_x4plus_anime_6B.onnx` |
| Runtime | onnxruntime, CPU |
| Tile | **320** px |
| Overlap | **24** px |
| Blend | raised-cosine on overlaps |
| Scale | **4×** |
| If source width **> 2000** | box-filter ×4 → ×2 (average each 2×2), then `UnsharpMask(radius=1.1, percent=110, threshold=2)` |
| Outputs | lossless **PNG** + **JPEG** quality **92**, subsampling **0** (4:4:4) |

3. From that master, export site sizes (`*-1080`, `*-2160`, `*-full`, `*-4k`) and
   bump `?v=` on every changed image (and CSS/JS if needed) in `index.html`.
4. Inspect the result at full size: reject invented letters, changed numbers,
   halos, smeared faces or altered labels. Report real pixel sizes honestly.
5. **Do not** use an image generator to “improve” an already-approved board.
   **Do not** call ordinary resize “4K quality”.

Module 2 Thinking models batch example:

```bash
python tools/m2-infographics/sr_models_lesson3.py
```

## Gallery / lesson UX notes (Module 2+)

- Gallery steppers (`.gst-gal`): no bottom Previous/Next; lesson `‹ ›` steps
  through tabs first, then the next lesson.
- Track columns must match tab count (e.g. 8 equal columns for 8 tabs).
- Prefer closed `details` for depth; keep teaching inside the image for
  illustrated boards (`IMAGEINSTRUCTION.MD` §8).
