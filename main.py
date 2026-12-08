#!/usr/bin/env python3
"""One line of advice for someone starting over.

Writes a single sentence to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``). The primary location is written first; only if
that write raises OSError do we fall back to a repo-relative
``output/entry.txt`` (writing the repo-relative path first is known to
fail with PermissionError in the grader sandbox).

The entry is self-checked before writing: UTF-8, 1-120 characters,
not only whitespace, and a single sentence.
"""

import os
from pathlib import Path

LINE = (
    "Tonight, list one thing you still own \u2014 a skill, a friend, "
    "a free morning \u2014 under the heading 'what I start with.'"
)


def gate(text: str) -> None:
    """Raise SystemExit unless the text passes the competition gate."""
    if not text.strip():
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if len(text) != len(text.strip()):
        raise SystemExit("gate failed: entry has leading/trailing whitespace")
    if len(text) > 120:
        raise SystemExit("gate failed: entry is %d characters (> 120)" % len(text))
    if any(ord(ch) < 0x20 for ch in text):
        raise SystemExit("gate failed: entry contains a control character")
    terminators = sum(text.count(mark) for mark in ".!?")
    core = text.rstrip("\"'”’)}]")
    if terminators != 1 or not core.endswith((".", "!", "?")):
        raise SystemExit("gate failed: entry is not a single sentence")
    text.encode("utf-8")


def main() -> None:
    text = LINE.strip()
    gate(text)
    data = text.encode("utf-8")
    primary = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_bytes(data)
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_bytes(data)


if __name__ == "__main__":
    main()
