#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — entry copier (stdlib only).

Reads entry.txt next to this script, validates it against the gate in
RULES.txt (UTF-8 text, 1-140 characters, not only whitespace), and copies
it byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt.

Fails fast (SystemExit, non-zero) on any gate violation so a bad entry is
never silently submitted.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 140


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.txt"
    try:
        text = src.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise SystemExit(f"entry.txt not found next to main.py: {src}")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"entry.txt is not valid UTF-8: {exc}")

    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"gate violation: entry is {len(text)} characters, "
            f"must be 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("gate violation: entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit(
            "gate violation: entry must be a single line "
            "(no newline characters)"
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
