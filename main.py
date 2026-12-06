"""Vibe Check entry: one line naming the vibe this codebase gives off.

Stdlib only. Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), exactly 72 bytes, no trailing newline. Deterministic:
two runs produce byte-identical output.
"""

import os
import sys

LINE = "Our oldest bug got promoted: it's a feature now, with its own fix files."

GATE_MIN = 1
GATE_MAX = 199


def build_line():
    return LINE


def validate_line(line):
    # Mirror the sealed scorer's gate: UTF-8 text, 1-199 chars, one line,
    # not whitespace-only. Fail loudly here instead of scoring 0 there.
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("line is not valid UTF-8")
    if not (GATE_MIN <= len(line) <= GATE_MAX):
        raise SystemExit(
            "line must be %d-%d characters, got %d"
            % (GATE_MIN, GATE_MAX, len(line))
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not line.strip():
        raise SystemExit("line must not be only whitespace")
    return line


def resolve_output_dir():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return out


def main():
    line = validate_line(build_line())
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print("wrote %d chars to %s" % (len(line), path))


if __name__ == "__main__":
    main()
