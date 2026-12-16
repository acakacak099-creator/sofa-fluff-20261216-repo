"""Sofa Fluff Denial entry.

Writes the original 1024x1024 editorial-cartoon image shipped in this
repository (entry.jpg, 327,955 bytes) to /output/entry.png. The gate
accepts a whole PNG or JPEG of at most 1 MiB at exactly 1024x1024.
The scene: proud oath-swearing retriever, fluff wig, torn cushion in paw.
"""

import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source):
        raise SystemExit(f"missing shipped image: {source}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()
