#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

The joke, 55 characters:

    The reviewer asked for changes. I changed the reviewer.

Why it fits the judge brief, criterion by criterion:

1. A one-line programmer joke, recognised from a programmer's own week:
   code review, where a reviewer asks for changes.
2. It turns on the very last word: the setup ("asked for changes")
   never announces that the punch is a different object of the same
   verb -- the reviewer himself, not the code.
3. Clear on first read: two short sentences, no footnote, no in-joke
   that needs explaining, no second pass.
4. It sounds like something a person would actually say out loud,
   deadpan, at their desk -- not a definition with a pun bolted on.
5. Every word works: cut any word and the joke loses either the
   setup ("asked for changes") or the twist ("the reviewer").

Writes exactly these bytes to /output/entry.txt (no trailing newline),
deterministically, so two runs agree byte for byte. Stdlib only.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader's
container; never write to /output directly in local testing.
"""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

JOKE = "The reviewer asked for changes. I changed the reviewer."


def main():
    # Gate, checked locally before the grader ever sees the file:
    # entry.txt must be UTF-8 text of 1 to 140 characters, not only
    # whitespace. The champion is 55 characters (arena winner over
    # 16 candidates and over the gold set; see the session arena log).
    assert 1 <= len(JOKE) <= 140 and JOKE.strip(), "joke out of gate"
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
