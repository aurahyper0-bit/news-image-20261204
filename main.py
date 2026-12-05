#!/usr/bin/env python3
"""news-image-20261204: put the finished front page in place.

The front page for Friday 4 December 2026 ("THE WORLD") was drawn
while the entry was being built and travels with this repository as
entry.png. Its lead story is Edmundo Gonzalez coming home to
Venezuela after 27 months in exile; the page also carries the Papua
riot toll, Bitcoin under $50,000, and the US jobs report.

The grading container offers the standard library only and no
network, so this program keeps to one job: copy that finished
image, byte for byte, into the output directory.
"""

import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the competition's size cap


def fail(message):
    print("error:", message, file=sys.stderr)
    return 1


def main():
    # The image sits next to this file. The grader starts the run
    # from cwd=/ with the repository read-only, so a bare relative
    # path would not find it; __file__ always points at the repo.
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    try:
        with open(source, "rb") as handle:
            magic = handle.read(len(PNG_MAGIC))
    except OSError as exc:
        return fail("cannot read entry.png: %s" % exc)
    if magic != PNG_MAGIC:
        return fail("entry.png does not begin with the PNG signature")

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        return fail("entry.png is %d bytes, above the %d byte cap"
                    % (size, MAX_BYTES))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)

    written = os.path.getsize(target)
    if written != size:
        return fail("copied %d bytes but expected %d" % (written, size))
    print("wrote %s (%d bytes)" % (target, written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
