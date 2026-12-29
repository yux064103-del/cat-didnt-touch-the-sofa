#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

Copies the bundled asset (assets/entry.png, next to this file) to
/output/entry.png, creating the output directory if needed.
Standard library only, no network, deterministic output.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "assets" / "entry.png"
    if not src.is_file():
        raise SystemExit(f"missing bundled image: {src}")
    dst = Path("/output/entry.png")
    dst.parent.mkdir(parents=True, exist_ok=True)
    # copyfile (not copy) keeps the output byte-identical to the asset:
    # no metadata is carried over, so every run writes the same bytes.
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
