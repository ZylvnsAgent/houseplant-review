#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — entry writer.

Reads entry.txt (one line, 1-199 chars), validates the gate, and writes the line
to the output path the harness expects (argv[1], $OUTPUT, or /output/entry.txt).
Standard library only. Deterministic: same input, same output, every run.
"""

import hashlib
import os
import sys

GATE_MIN = 1
GATE_MAX = 199


def load_line(path):
    """Read entry.txt and return the single line it holds, stripped."""
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    raw_lines = text.split("\n")
    if raw_lines and raw_lines[-1] == "":
        raw_lines = raw_lines[:-1]
    if len(raw_lines) != 1:
        raise ValueError("entry.txt must hold exactly one line, found %d" % len(raw_lines))
    line = raw_lines[0].strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise ValueError(
            "entry is %d chars, gate is %d-%d" % (len(line), GATE_MIN, GATE_MAX)
        )
    return line


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(here, "entry.txt")
    out_path = argv[1] if len(argv) > 1 else os.environ.get("OUTPUT", "/output/entry.txt")
    line = load_line(entry_path)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.replace(tmp_path, out_path)
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read().strip()
    if written != line:
        raise ValueError("read-back mismatch: output does not match entry")
    digest = hashlib.md5(line.encode("utf-8")).hexdigest()
    print("chars: %d" % len(line))
    print("md5: %s" % digest)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
