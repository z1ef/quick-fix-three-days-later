#!/usr/bin/env python3
"""Quick Fix, Three Days Later — make.fun entry.

Writes one status line to /output/entry.txt as UTF-8 with no trailing
newline, after checking it against the competition gate (1-280
characters, not only whitespace), then reads the file back and verifies
the bytes match exactly. Standard library only; no network, no stdin.
"""

from pathlib import Path

ENTRY = (
    "My 5-minute typo fix shipped on day 3: 2,847 lines, one new "
    "database, and 41 renamed files later, the typo is gone and "
    "everything else is new \u2728"
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 280


def main() -> None:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry length {len(text)} outside gate 1-280")
    if not text.strip():
        raise SystemExit("entry must not be blank")

    payload = text.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(payload)

    written = OUTPUT_PATH.read_bytes()
    if written != payload:
        raise SystemExit("read-back mismatch: entry.txt bytes differ")
    if written.endswith(b"\n") or written.decode("utf-8") != text:
        raise SystemExit("read-back mismatch: entry.txt is not the exact line")


if __name__ == "__main__":
    main()
