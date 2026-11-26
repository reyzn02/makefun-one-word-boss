"""One Word for the Boss — make.fun entry.

Writes exactly one word describing the boss to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The word is the whole entry: a single word, no
spaces, no caption, no explanation. The gate is checked before writing.
"""

import os
import sys

WORD = "Kleptomaniac"

MAX_CHARS = 30


def validate(word):
    """Check the entry against the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 30
    characters, not only white space. This bounty also requires exactly
    one word, so any white space inside the word fails here too.
    """
    if not word:
        return "word is empty"
    if len(word) > MAX_CHARS:
        return "word is longer than 30 characters"
    if word.strip() == "":
        return "word is only white space"
    if any(ch.isspace() for ch in word):
        return "word contains white space; the entry must be a single word"
    return None


def verify(path, word):
    """Read the written file back and re-check it against the gate.

    Catches a truncated or mangled write before the grader ever sees it.
    """
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    if text != word:
        return "written text does not match the word"
    return validate(text)


def main():
    problem = validate(WORD)
    if problem is not None:
        print("gate check failed: " + problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(WORD)
    problem = verify(path, WORD)
    if problem is not None:
        print("verify failed: " + problem, file=sys.stderr)
        return 1
    print("wrote " + path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
