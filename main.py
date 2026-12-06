#!/usr/bin/env python3
"""Hot Take entry for make.fun competition u-pucuys-hot-take-adf310bb.

Writes one unhedged, controversial-but-true sentence about AI coding
agents to /output/entry.txt. Deterministic: no input, no randomness,
no network, no environment reads beyond the output directory override.
"""

import os
import sys

LINE = (
    "Coding agents write the 80% of a codebase that was never the hard "
    "part and stall on the 20% that actually was."
)


def check_gate(line: str) -> None:
    """Fail loudly if the line would fail the competition's sealed gate:
    UTF-8 text of 1 to 199 characters, not only whitespace, one sentence.
    """
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty text with no leading/trailing whitespace")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry is {len(line)} characters, gate needs 1-199")
    if "\n" in line or line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be a single sentence on one line")
    hedges = ("maybe", "perhaps", "probably", "might", "could be", "somewhat")
    lowered = line.lower()
    if any(h in lowered for h in hedges):
        raise ValueError("entry must be unhedged")


def main() -> int:
    check_gate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check: the bytes on disk must be exactly the line, nothing else.
    written = open(path, "rb").read()
    if written != LINE.encode("utf-8"):
        raise RuntimeError("entry.txt does not match the entry line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
