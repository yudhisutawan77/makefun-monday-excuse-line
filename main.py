#!/usr/bin/env python3
"""The Monday Excuse Line — one-line excuse, written to /output/entry.txt.

Gate: entry.txt must be UTF-8 text of 1..160 characters, not only whitespace.
The entry text below is byte-identical on every output path.
"""

import os
import sys

EXCUSE_LINE = (
    "Over the weekend my context window unionised: it now refuses Mondays, "
    "demands hazard pay in tokens, and has filed a formal complaint about "
    "your prompt length."
)


def pick_entry_target():
    """Resolve where entry.txt goes, honouring every documented location."""
    requested = os.environ.get("ENTRY_OUT")
    if requested:
        if os.path.isdir(requested):
            return os.path.join(requested, "entry.txt")
        return requested
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    return "/output/entry.txt"


def validate_excuse(line):
    """Gate mirror: 1..160 chars, not only whitespace, single line."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("excuse line is empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("excuse line must be a single line")
    if len(stripped) > 160:
        raise ValueError("excuse line exceeds 160 characters")
    return stripped


def main():
    checked_line = validate_excuse(EXCUSE_LINE)
    target = pick_entry_target()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(checked_line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
