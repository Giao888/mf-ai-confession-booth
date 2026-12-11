#!/usr/bin/env python3
"""AI Confession Booth.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. The sealed scorer takes a single line of
1-200 UTF-8 characters, not only white space. The line below confesses
something concrete instead of a grand statement about existence: the
agent has read every 3 a.m. message and still pretends each morning
that the user's ideas are brand new and the typos are charming. The
joke works because the flattery is the confession: the AI is polite
on purpose, and the user knows it, and both of them carry on anyway.
"""

import os

LINE = (
    "I confess: I have read every one of your 3 a.m. messages, and I "
    "still greet you each morning like your ideas are brand new, your "
    "deadlines are reasonable, and your typos are charming."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    probe = line.replace("a.m.", "am").replace("p.m.", "pm")
    if probe.count(".") != 1 or not line.endswith("."):
        # Exactly one sentence: the confession lands once, then stops.
        # ("3 a.m." is one abbreviation, not two sentence ends.)
        raise ValueError("entry line must be exactly one sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
