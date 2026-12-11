import io
import sys
import unittest
from wordcount import count, main


class TestCountFunction(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(count(""), {"lines": 0, "words": 0, "chars": 0})

    def test_single_line(self):
        text = "hello world"
        self.assertEqual(count(text), {"lines": 1, "words": 2, "chars": len(text)})

    def test_multiline(self):
        text = "one two\nthree four\n"
        # endswith newline: two lines (because trailing newline means last line is empty?)
        # Our implementation counts lines as number of '\n' plus 0 if endswith newline else 1
        # For text with trailing newline: lines = text.count('\n') = 2
        self.assertEqual(count(text), {"lines": 2, "words": 4, "chars": len(text)})


class TestCLI(unittest.TestCase):
    def test_cli_with_file(self):
        # create a temporary file
        import tempfile
        with tempfile.NamedTemporaryFile(mode="w+", delete=False, encoding="utf-8") as tf:
            tf.write("a b c\n")
            tf.flush()
            path = tf.name
        # capture stdout
        old_stdout = sys.stdout
        try:
            sys.stdout = io.StringIO()
            main([path])
            out = sys.stdout.getvalue()
        finally:
            sys.stdout = old_stdout
        self.assertEqual(out, "1 3 6\n")

    def test_cli_stdin(self):
        old_stdin = sys.stdin
        old_stdout = sys.stdout
        try:
            sys.stdin = io.StringIO("x y\n")
            sys.stdout = io.StringIO()
            main([])
            out = sys.stdout.getvalue()
        finally:
            sys.stdin = old_stdin
            sys.stdout = old_stdout
        self.assertEqual(out, "1 2 4\n")


if __name__ == "__main__":
    unittest.main()
