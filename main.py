#!/usr/bin/env python3
"""Write the night-shift operator mission patch to the output directory.

The patch artwork ships beside this program as asset.png (1024x1024 PNG);
copying it byte for byte keeps every run identical.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "asset.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
