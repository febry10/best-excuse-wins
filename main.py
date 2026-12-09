"""Best Excuse Wins — make.fun entry.

Writes one line: the funniest excuse for missing a deadline, to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

The excuse is one concrete, specific detail delivered deadpan: a deadline
at 5 PM, a laptop that started updating at 4:58, and is still stuck at
97%. No stock phrase, no obvious pun — just a sharp turn that anyone
who has ever watched a progress bar will recognise instantly.

Python standard library only, deterministic, no network access.
"""

import os
import sys

EXCUSE = (
    "The deadline was 5 PM; my laptop started updating "
    "at 4:58 and is still at 97%."
)


def main() -> int:
    # Validate the line before writing anything.
    if not EXCUSE:
        print("error: excuse line is empty", file=sys.stderr)
        return 1
    if "\n" in EXCUSE or "\r" in EXCUSE:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(EXCUSE) <= 140:
        print(
            "error: excuse must be 1-140 characters, got %d" % len(EXCUSE),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")

    # Verify what was written: read it back and confirm it is byte-identical
    # to the excuse line (plus the single trailing newline), so a silent
    # write failure or encoding surprise can never ship a wrong entry.
    with open(output_path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != EXCUSE + "\n":
        print("error: entry.txt does not match the excuse line", file=sys.stderr)
        return 1
    if not 1 <= len(written.rstrip("\n")) <= 140:
        print("error: verified entry length out of range", file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(EXCUSE), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
