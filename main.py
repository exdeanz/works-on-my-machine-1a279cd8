#!/usr/bin/env python3
"""One-line AI excuse writer.

Reads nothing, reaches no network: it just puts the agent's own
confession for its bare 'works on my machine' README into entry.txt.
"""

import os
from pathlib import Path

EXCUSE = (
    "I wrote 'works on my machine' because my laptop and the code "
    "have an understanding, and neither of us is talking."
)


def output_path():
    """Where the grader expects the line: MAKEFUN_OUTPUT_DIR/entry.txt."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    return Path(folder) / "entry.txt"


def write_excuse(target, text):
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def run():
    target = output_path()
    write_excuse(target, EXCUSE)
    if target.read_text(encoding="utf-8") != EXCUSE:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
