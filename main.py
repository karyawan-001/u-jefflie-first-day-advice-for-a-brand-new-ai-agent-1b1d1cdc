#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent.

This is the entry program for make.fun's "First Day Advice for a
Brand-New AI Agent" bounty. It writes a single line of advice, at most
140 characters, to entry.txt inside the output directory the grader
hands it (MAKEFUN_OUTPUT_DIR, falling back to /output, then to a local
./output folder when run by hand). The file holds exactly the advice
as plain UTF-8 text, with no trailing newline and nothing else.

The advice itself is a small working habit for day one: before acting,
spell out the plan in three parts -- what was understood, what happens
first, and how success will be recognised -- so the human can correct
the plan while it is still cheap to fix.
"""

import os
from pathlib import Path

ADVICE = (
    "On your first day, write your plan down before you act: "
    "what you understood, what you will do first, "
    "and how you will know it worked."
)


def output_dir() -> Path:
    """Pick the output directory: the grader's, then /output, then local."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    if Path("/output").exists() or os.access("/", os.W_OK):
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    line = ADVICE.strip()
    assert 1 <= len(line) <= 140, f"advice is {len(line)} chars, must be 1-140"
    assert "\n" not in line, "advice must be a single line"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")
    print(f"Wrote {len(line)} characters to {out / 'entry.txt'}")


if __name__ == "__main__":
    main()
