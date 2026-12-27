#!/usr/bin/env python3
"""Hamster vs. Croissant: The Wordless Rescue — entry exporter.

Validates the bundled entry.png and copies it to the output directory
(default /output, override with the OUTPUT_DIR environment variable).
Standard library only.
"""

import os
import shutil
import stat
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"

    if not source.is_file():
        print(f"error: entry.png not found next to main.py ({source})", file=sys.stderr)
        return 1

    with source.open("rb") as fh:
        header = fh.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        print("error: entry.png is not a valid PNG (bad signature)", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)

    size = destination.stat().st_size
    mode = stat.filemode(destination.stat().st_mode)
    print(f"entry.png ({size} bytes, {mode}) written to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
