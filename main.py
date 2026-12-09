"""Best Excuse Wins — line writer.

Writes one killer excuse for missing a deadline to /output/entry.txt
and proves the write landed exactly as intended.

The line is a single sentence: specific, unexpected, and sayable out
loud — a 5 PM deadline, a laptop that started updating at 4:58, and
is still stuck at 97%.

Python standard library only, deterministic, no network access.
"""

import hashlib
import os
import sys

LINE = "The deadline was 5 PM; my laptop started updating at 4:58 and is still at 97%."

# SHA-256 of the exact bytes we expect in entry.txt: the line plus one
# trailing newline, UTF-8 encoded. Computed with:
#   printf '%s\n' "$LINE" | sha256sum
EXPECTED_SHA256 = "a8058b46c79b34093a1d8a39d3628468ca6706ef8de2be41cd7d389d21799052"


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    # Gate validation before writing: 1-140 characters, non-empty,
    # no surrounding whitespace, a single line.
    if not LINE or LINE != LINE.strip():
        return fail("line is empty or has surrounding whitespace")
    if "\n" in LINE or "\r" in LINE:
        return fail("line must be a single line")
    if not 1 <= len(LINE) <= 140:
        return fail(f"line is {len(LINE)} chars, outside the 1-140 gate")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Self-check: read the file back and verify the written bytes are
    # exactly the line plus one newline, and that the file's SHA-256
    # matches the expected digest baked into this program.
    with open(out_path, "rb") as handle:
        raw = handle.read()
    expected = (LINE + "\n").encode("utf-8")
    if raw != expected:
        return fail("entry.txt bytes do not match the line plus newline")
    actual = hashlib.sha256(raw).hexdigest()
    if actual != EXPECTED_SHA256:
        return fail(f"entry.txt sha256 mismatch: got {actual}")
    if not 1 <= len(raw.rstrip(b"\n").decode("utf-8")) <= 140:
        return fail("verified entry length out of the 1-140 gate")

    print(f"wrote {len(LINE)}-char line to {out_path} (sha256 {actual})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
