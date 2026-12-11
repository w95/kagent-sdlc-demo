"""Tiny word count utility.

Provides count(text) -> dict with keys 'lines', 'words', 'chars'.
Also provides a main() CLI that reads an optional file path argument (reads stdin when none)
and prints the three integers (lines words chars) separated by spaces and a newline.
"""

import sys


def count(text):
    """Return counts for the given text.

    Returns a dict: {'lines': int, 'words': int, 'chars': int}
    Lines are counted by splitting on "\n". An empty string has 0 lines.
    Words are split on any whitespace sequence.
    Chars are the number of characters in the string.
    """
    if text == "":
        return {"lines": 0, "words": 0, "chars": 0}
    lines = text.count("\n") + (0 if text.endswith("\n") and text != "" else 1)
    # words: split on any whitespace
    words = len(text.split())
    chars = len(text)
    return {"lines": lines, "words": words, "chars": chars}


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) >= 1:
        path = argv[0]
        with open(path, "r", encoding="utf-8") as f:
            data = f.read()
    else:
        data = sys.stdin.read()
    c = count(data)
    # print lines words chars
    print(f"{c['lines']} {c['words']} {c['chars']}")


if __name__ == "__main__":
    main()
