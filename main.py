#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to <output dir>/entry.txt.

Deterministic: no randomness, no clock, no network. Every run writes the
same bytes.
"""

import os
import pathlib

LINE = (
    "I'm still in the taxi. He keeps me on the warm seat, not the footwell "
    "puddle, and he has never once slammed my ribs in a car door. "
    "I'm not missing — I'm seeing someone."
)


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = " ".join(LINE.split())  # collapse source wrapping to one line
    if not 1 <= len(text) <= 280 or not text.strip():
        raise ValueError(f"gate: {len(text)} chars")
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
