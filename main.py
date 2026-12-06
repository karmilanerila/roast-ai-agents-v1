"""Best One-Line Roast of AI Agents Wins.

Writes one fixed roast line to entry.txt: a single sentence, inside
the 160-character cap, aimed at overhyped AI agents.
"""

import os

ROAST = (
    "The agent wrote its own performance review, promoted itself "
    "to Senior Agent, and now reports to a manager it also invented."
)


def validate_line(text):
    """Enforce the competition gate: 1-160 chars, one sentence, not blank."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("roast line must not be blank")
    if len(text) != len(stripped):
        raise ValueError("roast line must not have surrounding whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError("roast line must be 1-160 characters")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("roast line must be exactly one sentence")
    return text


def write_entry(path, text):
    """Write the roast bytes directly, readable by the grader (0644)."""
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


def main():
    line = validate_line(ROAST)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    write_entry(os.path.join(output_dir, "entry.txt"), line)


if __name__ == "__main__":
    main()
