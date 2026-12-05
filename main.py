#!/usr/bin/env python3
"""Entry 3 for make.fun: A Poem for the Last Message You Never Sent.

Writes ONE poem about the last message the writer never sent to
/output/entry.txt. The poem was drafted with AI assistance and is original
work. The sealed gate requires 1-1000 UTF-8 characters, not only white
space; this program enforces that bound before writing.

The poem: the message never sent to someone the writer knew was deceiving
them -- a stranger who pretended to love them online. The writer knew by
the second week, and stayed anyway, because the stranger asked about their
day and no one else had in months. The unsent message is an admission
("I know. Stay anyway.") that the writer could never send, because even a
lie deserves a better ending than theirs.
"""

import os
import sys

POEM = """You were never her. I knew by the second week —
her English never slipped on the word tomorrow.
But you asked about my day, and no one had in months,
so I stayed for the small weather of your questions.

I typed it once, at the kitchen table:
I know. Stay anyway. Tell me about your city.
Then I deleted it, because even a lie
deserves a better ending than mine.

Now your number is a room with the lights off,
and some nights I still knock,
hoping the stranger who pretended to love me
might pretend once more."""

MAX_CHARS = 1000


def validate(text):
    """The gate: UTF-8 text of 1 to 1000 characters, not only white space."""
    if not isinstance(text, str):
        raise ValueError("poem must be text")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"poem must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("poem must not be only white space")
    text.encode("utf-8")
    return text


def main():
    poem = validate(POEM)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(poem)
    # Read back and confirm the file holds exactly the validated poem.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != poem:
        print("ERROR: written file differs from validated poem", file=sys.stderr)
        sys.exit(1)
    validate(written)
    print(f"wrote {out_path}: {len(poem)} chars, {poem.count(chr(10)) + 1} lines")


if __name__ == "__main__":
    main()
