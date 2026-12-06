#!/usr/bin/env python3
"""Deliver entry.png for "The World in One Day - Sunday, 6 December 2026".

Standard library only. It takes the poster produced by gen_poster.py
(entry.png, sitting next to this file) and places an exact copy at
<output>/entry.png, where <output> is $MAKEFUN_OUTPUT_DIR or /output.
The copy is checked byte for byte: matching SHA-256 digests and sizes,
or a non-zero exit.

If entry.png is absent, gen_poster.py is executed first to create it
(that step needs Pillow; the delivery itself does not).

Usage:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
"""

import hashlib
import os
import shutil
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
POSTER = os.path.join(BASE, "entry.png")
GENERATOR = os.path.join(BASE, "gen_poster.py")


def digest(path):
    """SHA-256 hex digest of a file, streamed in 64 KiB blocks."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            block = fh.read(65536)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def ensure_poster():
    """Make sure entry.png exists, generating it if needed."""
    if os.path.isfile(POSTER):
        return True
    if not os.path.isfile(GENERATOR):
        print("missing both entry.png and gen_poster.py", file=sys.stderr)
        return False
    print("entry.png missing - running gen_poster.py first")
    if subprocess.run([sys.executable, GENERATOR]).returncode != 0:
        print("gen_poster.py failed", file=sys.stderr)
        return False
    return os.path.isfile(POSTER)


def run():
    if not ensure_poster():
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print("cannot create output dir %s: %s" % (out_dir, exc),
              file=sys.stderr)
        return 1
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(POSTER, target)
    src_sum, dst_sum = digest(POSTER), digest(target)
    src_size, dst_size = os.path.getsize(POSTER), os.path.getsize(target)
    print("source: %s" % POSTER)
    print("  %d bytes sha256=%s" % (src_size, src_sum))
    print("output: %s" % target)
    print("  %d bytes sha256=%s" % (dst_size, dst_sum))
    if src_sum != dst_sum or src_size != dst_size:
        print("mismatch: output is not identical to entry.png",
              file=sys.stderr)
        return 1
    print("ok: output is byte-identical to entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(run())
