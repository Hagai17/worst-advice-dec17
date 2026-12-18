#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Entry: "The Boat Named Regret"

Why the line works, beat by beat:
1. The advice is quoted verbatim in the first half - "say yes to
   everything for a year" - so the confession is unmistakably on
   subject before the joke even starts.
2. "I took ... literally" is the admission the prompt demands: this
   was not advice heard, it was advice followed, to the letter.
3. The colon drops the verbs and lets the damage pile up as a bare
   list, each item more expensive than the last: best man costs a
   weekend, godfather costs a lifetime, and co-signer costs real
   money on a boat whose name - Regret - announces the mistake
   before the loan payments do. The proper name is the punchline,
   so the line ends on it and stops.
"""

import os
import sys

LINE = (
    'I took "say yes to everything for a year" literally: '
    "best man, godfather, and co-signer on a boat named Regret."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the gate: one non-empty UTF-8 line, at most 140 chars."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
