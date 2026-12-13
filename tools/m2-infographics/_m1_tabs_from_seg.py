import re
from pathlib import Path

t = Path(
    r"C:\Users\Owner\.cursor\projects\c-Users-Owner-OneDrive-Desktop-ADHD-Learning"
    r"\agent-transcripts\8c5bd7ef-6eeb-4bab-950a-82631ee16152\compaction\segment_001.md"
).read_text(encoding="utf-8")
idx = t.find("What ADHD is, in five steps")
print("idx", idx)
chunk = t[idx : idx + 1200]
print(chunk[:800])
print("tabs", re.findall(r"<b>(\d+)</b><span>([^<]+)</span>", chunk))
