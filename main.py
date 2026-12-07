#!/usr/bin/env python3
"""One Line, One Excuse — make.fun
u-gendhis-one-line-one-excuse-cf344000.

Writes one line, at most 200 characters: a funny excuse for why a game
studio delayed its biggest game yet again, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The line: the studio cannot ship because the final boss has unionized,
# and HR will not let anyone make him fight the player until spring. A
# workplace dispute, not a bug list — the excuse sounds like a real studio
# statement quietly falling apart, pushed one absurd step further.
LINE = (
    "We delayed the game again because the final boss unionized, "
    "and HR says we cannot legally make him fight you until spring."
)


def validate(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if not 1 <= len(line) <= 200:
        return f"line is {len(line)} characters, must be 1-200"
    if line.strip() == "" or "\n" in line:
        return "line must be a single non-blank line"
    if line != line.strip():
        return "line must not start or end with whitespace"
    if "  " in line:
        return "line must not contain double spaces"
    if line.count(".") != 1 or not line.endswith("."):
        return "line must be exactly one sentence ending in a period"
    return None


def main() -> int:
    err = validate(LINE)
    if err is not None:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
