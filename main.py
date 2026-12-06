#!/usr/bin/env python3
"""Estimate reading time for a text file or standard input."""

import argparse
import math
import re
import sys
from pathlib import Path


def count_words(text: str) -> int:
    return len(re.findall(r"\b[\w]+(?:['’][\w]+)*\b", text, flags=re.UNICODE))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="text/Markdown file, or '-' to read standard input")
    parser.add_argument("--wpm", type=int, default=200, help="reading speed in words per minute (default: 200)")
    args = parser.parse_args()
    if args.wpm <= 0:
        parser.error("--wpm must be a positive integer")
    try:
        text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8")
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    words = count_words(text)
    minutes = math.ceil(words / args.wpm) if words else 0
    print(f"{words} word(s) · about {minutes} minute(s) at {args.wpm} wpm")
    return 0


if __name__ == "__main__":
    sys.exit(main())
