"""One-line excuse for dropping the production database (make.fun entry)."""

import os

EXCUSE = "I shipped it straight to prod — staging never had enough users to break it for me first."

if not 1 <= len(EXCUSE) <= 280 or not EXCUSE.strip():
    raise SystemExit("excuse must be 1-280 non-blank characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(EXCUSE)

# Read back what was written so a truncated or mangled write fails loudly.
with open("/output/entry.txt", encoding="utf-8") as handle:
    assert handle.read() == EXCUSE
