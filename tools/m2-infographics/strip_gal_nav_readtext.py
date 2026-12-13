"""Remove gst-nav from picture galleries and Read-it-as-text details."""
from __future__ import annotations

import re
from pathlib import Path

INDEX = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html")
GAL_MARKERS = ("gst-gal", "m2-brain-gal", "m2-models-gal", "m2-clinic-gal", "m3-cyp-gal")


def close_div(html: str, start: int) -> int:
    """Return index after the matching </div> for a <div that starts at start."""
    depth = 0
    k = start
    while k < len(html):
        o = html.find("<div", k)
        c = html.find("</div>", k)
        if c < 0:
            raise ValueError("unclosed div")
        if o >= 0 and o < c:
            depth += 1
            k = o + 4
            continue
        depth -= 1
        k = c + 6
        if depth == 0:
            return k
    raise ValueError("unclosed div")


def remove_balanced_details(html: str, start: int) -> tuple[str, int]:
    if not html.startswith("<details", start):
        raise ValueError("not details")
    i = start
    depth = 0
    while i < len(html):
        open_m = html.find("<details", i)
        close_m = html.find("</details>", i)
        if close_m < 0:
            raise ValueError("unclosed details")
        if open_m >= 0 and open_m < close_m:
            depth += 1
            i = open_m + 8
            continue
        depth -= 1
        end = close_m + len("</details>")
        if depth == 0:
            return html[:start] + html[end:], start
        i = end
    raise ValueError("unclosed details")


def is_gallery_gst(html: str, nav_start: int) -> bool:
    """True if the nearest data-gst ancestor opening before nav is a picture gallery."""
    i = 0
    last = -1
    while True:
        j = html.find("data-gst", i, nav_start)
        if j < 0:
            break
        # opening tag start
        tag = html.rfind("<div", i, j + 1)
        if tag >= 0:
            head = html[tag : html.find(">", tag)]
            if "data-gst" in head:
                last = tag
        i = j + 8
    if last < 0:
        return False
    head = html[last : html.find(">", last)]
    return any(m in head for m in GAL_MARKERS)


def main():
    t = INDEX.read_text(encoding="utf-8")
    n_nav = 0
    # strip gallery gst-nav from the end backwards so indices stay valid
    positions = []
    i = 0
    while True:
        j = t.find('<div class="gst-nav">', i)
        if j < 0:
            break
        if is_gallery_gst(t, j):
            positions.append(j)
        i = j + 1
    for j in reversed(positions):
        end = close_div(t, j)
        t = t[:j] + t[end:]
        n_nav += 1

    n_read = 0
    i = 0
    while True:
        j = t.find('<details class="mx"', i)
        if j < 0:
            break
        close_sum = t.find("</summary>", j, j + 800)
        head = t[j : close_sum + 10] if close_sum > 0 else ""
        if "Read it as text" in head:
            t, _ = remove_balanced_details(t, j)
            n_read += 1
            i = j
            continue
        i = j + 10

    INDEX.write_text(t, encoding="utf-8")
    print(f"removed gst-nav from galleries: {n_nav}")
    print(f"removed Read it as text details: {n_read}")


if __name__ == "__main__":
    main()
