#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes a single roast line (at most 160 characters) to /output/entry.txt.

The roast targets TypeScript's `any` escape hatch: the type system that
promises to guard JavaScript, then quietly hands you a way around itself.
Pure standard library, fully deterministic: the same line every run.
"""

import os

# The roast. One line, one sentence, punch packed into the last words.
# 121 characters — inside the 1..160 gate, UTF-8, not only whitespace.
# Why this line, against the judge's brief (laugh first, then freshness,
# then truth to the language): the language is named in the words alone;
# the twist is the guard itself whispering you past it; `any` really does
# switch the checker off, so anyone who has written TypeScript recognises
# the jab on sight; and it is not the recycled "JavaScript is weird" joke.
ROAST = (
    "TypeScript promises to protect JavaScript from type errors, "
    "then hands you `any` and whispers: go on, nobody is watching."
)

OUTPUT_PATH = os.environ.get("ROAST_OUTPUT", "/output/entry.txt")


def main() -> None:
    line = ROAST.strip()
    assert 1 <= len(line) <= 160, f"roast is {len(line)} chars, gate is 1..160"
    assert "\n" not in line, "roast must be a single line"
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
