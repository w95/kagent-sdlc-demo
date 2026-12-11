"""Tiny word count utility.

Provides count(text) -> dict with keys 'lines', 'words', 'chars'.
Also provides a main() CLI that reads optional file path arguments (reads stdin when none)
and prints the counts.

Behavior:
- No arguments: read stdin and print "lines words chars" (same as before).
- One argument: read that file and print "lines words chars" (same as before).
- Multiple arguments: for each file print "lines words chars filename" on its own line,
  then print a final total line: "lines words chars total".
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


def _read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    # No arguments: read stdin and print counts (single-line)
    if len(argv) == 0:
        data = sys.stdin.read()
        c = count(data)
        print(f"{c['lines']} {c['words']} {c['chars']}")
        return

    # Single argument: keep existing single-line output (no filename)
    if len(argv) == 1:
        path = argv[0]
        data = _read_file(path)
        c = count(data)
        print(f"{c['lines']} {c['words']} {c['chars']}")
        return

    # Multiple arguments: print one line per file with filename, then a total line
    total_lines = 0
    total_words = 0
    total_chars = 0
    for path in argv:
        data = _read_file(path)
        c = count(data)
        total_lines += c['lines']
        total_words += c['words']
        total_chars += c['chars']
        print(f"{c['lines']} {c['words']} {c['chars']} {path}")
    print(f"{total_lines} {total_words} {total_chars} total")


if __name__ == "__main__":
    main()
