"""Entry point for the make.fun news-image entry.

The entry image is rendered in advance by render.py and shipped in this
repository as entry.png. This program only copies that image to the output
directory the grader names, using the standard library alone so it runs in
a bare python:3.13-slim image with no Pillow and no system fonts.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def find_source():
    """Locate entry.png: prefer MAKEFUN_BOT_DIR, else this file's folder."""
    candidates = []
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        candidates.append(os.path.join(bot_dir, IMAGE_NAME))
    here = os.path.dirname(os.path.abspath(__file__))
    candidates.append(os.path.join(here, IMAGE_NAME))
    for candidate in candidates:
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError(
        "entry.png not found in %s" % ", ".join(candidates))


def is_png(path):
    """Check the PNG magic bytes so a truncated copy is never shipped."""
    with open(path, "rb") as fh:
        return fh.read(8) == b"\x89PNG\r\n\x1a\n"


def main():
    source = find_source()
    if not is_png(source):
        sys.stderr.write("source is not a PNG: %s\n" % source)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, IMAGE_NAME)
    if os.path.abspath(source) != os.path.abspath(target):
        shutil.copyfile(source, target)
    if not is_png(target) or os.path.getsize(target) != os.path.getsize(source):
        sys.stderr.write("copied entry.png failed verification\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
