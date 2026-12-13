"""Remove the stray </section> before Who gets missed that broke M1 nesting."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / "index.html"


def main() -> None:
    text = INDEX.read_text(encoding="utf-8")
    pat = re.compile(
        r"</section>\s*</section>\s*"
        r'(<section class="lesson" data-title="Who gets missed")'
    )
    new, n = pat.subn(r"</section>\n\1", text, count=1)
    if n != 1:
        raise SystemExit(f"expected 1 fix, got {n}")
    INDEX.write_text(new, encoding="utf-8")
    print("fixed: removed extra </section> before Who gets missed")


if __name__ == "__main__":
    main()
