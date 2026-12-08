#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — the entry program.

One system-prompt line, under 200 characters, targeting a real coding
agent failure mode: hallucinated API calls. Picked from 10 drafted
candidates against the judge brief (on-subject first, then paste-ready
precision, then closing a loop the agent would otherwise skip, then
short and memorable) and revised once.

Deterministic: the same sentence on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "Before calling any library function, open the installed library and "
    "quote the exact signature from its source; never write an API call "
    "from memory."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-200 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())
