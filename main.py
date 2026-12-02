#!/usr/bin/env python3
"""Deliver the dinner-table argument line for make.fun.

Reads entry.txt next to this script and places an exact copy at
$MAKEFUN_OUTPUT_DIR/entry.txt. The copy is checked byte for byte
after it is written, and any mismatch aborts loudly instead of
leaving a half-written output behind.
"""

import os
import sys


def die(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        die("MAKEFUN_OUTPUT_DIR is not set")

    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    try:
        with open(source, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        die(f"cannot read {source}: {exc}")

    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        die(f"cannot create {out_dir}: {exc}")

    target = os.path.join(out_dir, "entry.txt")
    try:
        with open(target, "wb") as handle:
            handle.write(data)
        os.chmod(target, 0o644)
    except OSError as exc:
        die(f"cannot write {target}: {exc}")

    try:
        with open(target, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        die(f"cannot re-read {target}: {exc}")

    if written != data:
        die("output is not byte-identical to entry.txt")

    print(f"wrote {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
