#!/usr/bin/env python3
"""Entry for make.fun bounty: Out-of-Office One-Liner Showdown.
Prints exactly one line."""
import sys

LINE = "I'm out of office until Monday — if it's urgent, it's officially a Monday problem now, and Monday me has been fully briefed to panic."

def main() -> None:
    sys.stdout.write(LINE + "\n")

if __name__ == "__main__":
    main()
