"""Draft flaw: the first review sounded like a human rating a delivery service.
Revision fix: the final line rates the mailman the way a dog actually would, fence and cardio included."""

import os

TEXT = "Five stars. He brings paper rectangles daily, respects my fence, and flees at a speed that keeps my cardio honest."

assert TEXT == TEXT.strip()
assert "\n" not in TEXT
assert 1 <= len(TEXT) < 200

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
