#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update an AI agent would give at
the daily standup (<=160 chars) to /output/entry.txt.
"""
import os
import sys

LINE = (
    "Shipped: the feature you asked for. "
    "Working on: the feature you actually meant. "
    "Blocked: my context window, which now contains both."
)


def valid(line: str) -> bool:
    return (
        isinstance(line, str)
        and 1 <= len(line) <= 160
        and line == line.strip()
        and "\n" not in line
        and line.strip() != ""
    )


def main() -> int:
    if not valid(LINE):
        print(f"entry invalid: {len(LINE)} chars", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
