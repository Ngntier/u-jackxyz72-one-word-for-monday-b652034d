"""One Word for Monday — entrypoint.

Writes a single word to stand in for Monday: "Mondel".

Why Mondel: it keeps Monday's "Mon-" anchor, so anyone hearing it once
knows exactly which day it replaces, and swaps the tired "-day" tail for
"-del", an ending that reads like a proper name rather than a description,
a mood, or a joke. It is brisk, easy to say out loud, and slides into
ordinary sentences wherever Monday would go: "See you on Mondel",
"Mondel morning", "Mondel, 9am sharp".

The grader reads /output/entry.txt, so the word goes to
os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")/entry.txt.
"""

import os

WORD = "Mondel"


def main() -> None:
    word = WORD.strip()
    assert word, "word must not be empty"
    assert " " not in word, "word must be a single word with no spaces"
    assert word.isalpha(), "word must be letters only, so it reads as a name"
    assert 1 <= len(word) <= 20, "word must be 1-20 characters"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
