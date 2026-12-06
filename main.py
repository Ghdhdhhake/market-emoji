#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

The contest asks for one line of text holding exactly one emoji and
nothing else — no words, no other characters. The house judge picks
the emoji that is the funnier, sharper read on the market today. The
sealed scorer accepts UTF-8 text of 1 to 280 characters; the asserts
below enforce the exactly-one-emoji rule before any file is written.

The market today (Dec 6, 2026): Bitcoin has bled for a week, down
~26% in seven days to ~$43,700 after the Dec 4 crash to a $40,833
intraday low, and the bounce is still fragile. The sharpest read is
not a chart arrow — it is the blood on the floor.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: exactly one emoji — a drop of blood. The week was a bloodbath:
# $59k to $40.8k in three days, and every dip buyer is still bleeding.
ENTRY = "🩸"


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert len(ENTRY) == 1
    assert ENTRY == ENTRY.strip()  # no leading/trailing whitespace
    assert 0 < len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
