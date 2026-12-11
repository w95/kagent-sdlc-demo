"""Simple word-count utility."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class WordCount:
    lines: int
    words: int
    bytes: int


def count_text(text: str) -> WordCount:
    encoded = text.encode("utf-8")
    lines = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
    words = len(text.split())
    return WordCount(lines=lines, words=words, bytes=len(encoded))


def count_path(path: Path) -> WordCount:
    return count_text(path.read_text(encoding="utf-8"))


def format_count(path: Path, count: WordCount) -> str:
    return f"{count.lines:>7} {count.words:>7} {count.bytes:>7} {path}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Count lines, words, and bytes in files.")
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args()

    for path in args.paths:
        print(format_count(path, count_path(path)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
