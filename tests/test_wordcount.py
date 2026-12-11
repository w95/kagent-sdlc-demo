import unittest
from pathlib import Path

from wordcount import WordCount, count_path, count_text, format_count


class WordCountTests(unittest.TestCase):
    def test_count_text_empty(self):
        self.assertEqual(count_text(""), WordCount(lines=0, words=0, bytes=0))

    def test_count_text_basic(self):
        self.assertEqual(count_text("hello world\nsecond line"), WordCount(lines=2, words=4, bytes=23))

    def test_format_count(self):
        self.assertEqual(
            format_count(Path("example.txt"), WordCount(lines=1, words=2, bytes=11)),
            "      1       2      11 example.txt",
        )

    def test_count_path(self):
        path = Path("tests/tmp-wordcount.txt")
        path.write_text("one two\n", encoding="utf-8")
        try:
            self.assertEqual(count_path(path), WordCount(lines=1, words=2, bytes=8))
        finally:
            path.unlink()


if __name__ == "__main__":
    unittest.main()
