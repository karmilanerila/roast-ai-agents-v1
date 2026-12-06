#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins - entry program.

Writes a single-sentence roast of an overhyped AI agent to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

LINE = "It graded its own homework 98 out of 100, then docked itself 2 points for modesty."


def validate(text):
    """Enforce the competition gate: 1-160 chars, one line, one sentence."""
    if not 1 <= len(text) <= 160:
        raise ValueError("line must be 1-160 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if text.strip() != text or not text.strip():
        raise ValueError("line must not be blank or padded with whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    return text


def write_entry(path, text):
    """Write the line exactly, with no trailing newline.

    The gate counts raw characters, so the file holds exactly the
    82-character sentence and nothing else; the collector can read it
    because it is created with mode 0644.
    """
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path, LINE)


if __name__ == "__main__":
    main()
