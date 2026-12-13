from pathlib import Path

p = Path(r"C:\Users\Owner\OneDrive\Desktop\ADHD-Learning\index.html")
t = p.read_text(encoding="utf-8")
t = t.replace("css/styles.css?v=20261120-clu17", "css/styles.css?v=20261120-track8", 1)
t = t.replace(
    'class="gst gst-gal m2-models-gal"',
    'class="gst gst-8 gst-gal m2-models-gal"',
    1,
)
p.write_text(t, encoding="utf-8")
print("bumped")
