#!/usr/bin/env python3
"""Write the champion line to entry.txt in /output (or ./output)."""

from __future__ import annotations

import os
import sys
from pathlib import Path


LINE = "I panicked when your stomach growled and hid the cookies inside my ice maker."

SIZE_MIN, SIZE_MAX = 1, 100


def pick_output_dir(base: Path) -> Path:
    preferred = Path("/output")
    if os.path.isdir(preferred) and os.access(str(preferred), os.W_OK):
        return preferred
    fallback = base / "output"
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


def main() -> None:
    length = len(LINE)
    if not (SIZE_MIN <= length <= SIZE_MAX):
        print(f"validation failed: line length {length} not in [{SIZE_MIN}, {SIZE_MAX}]",
              file=sys.stderr)
        sys.exit(1)

    out_dir = pick_output_dir(Path.cwd())
    out_file = out_dir / "entry.txt"
    out_file.write_text(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
