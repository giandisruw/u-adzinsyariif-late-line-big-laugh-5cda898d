#!/usr/bin/env python3
"""Late Line, Big Laugh — entry writer.

Writes one short line: the funniest excuse for being late to work.
Deterministic, stdlib only, no network, no randomness, no API keys.

The entry was picked from a 6-candidate shortlist scored against the
judge brief (on-subject late-to-work excuse first, then wit, surprise,
punch, and a straight-faced tone a boss might actually hear). The
winner reframes the most boring office excuse — "stuck in a meeting" —
as a meeting with the elevator, and lets the elevator win.
"""

import os

ENTRY = "I wasn't late — I was in a meeting with the elevator. It won."

OUTPUT_PATHS = ("/output/entry.txt", "output/entry.txt")


def write_entry(path: str) -> str:
    """Write ENTRY to path and verify the bytes round-trip exactly."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match"
    return written


def main() -> None:
    for path in OUTPUT_PATHS:
        try:
            write_entry(path)
            print(f"wrote {path} ({len(ENTRY)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
