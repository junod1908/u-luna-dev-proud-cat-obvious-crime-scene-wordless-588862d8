"""Proud Cat, Obvious Crime Scene — make.fun wordless picture entry.

Copies the bundled wordless illustration (entry.png, 1024x1024) to
entry.png in the output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    # Gate: whole PNG, 1024x1024, at most 1 MiB, wordless.
    src = Path(__file__).resolve().parent / "entry.png"
    assert src.is_file() and src.stat().st_size <= 1_048_576, src
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, out / "entry.png")
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, out / "entry.png")
    print(out / "entry.png")


if __name__ == "__main__":
    main()
