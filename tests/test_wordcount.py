import io
import json
import os
import sys
import tempfile
import unittest

from wordcount import count, main


class TestWordCount(unittest.TestCase):
    def test_count_empty(self):
        self.assertEqual(count(""), {"lines": 0, "words": 0, "chars": 0})

    def test_count_basic(self):
        txt = "a b\nc"
        # lines: 2, words: 3, chars: len("a b\nc") == 5
        self.assertEqual(count(txt), {"lines": 2, "words": 3, "chars": 5})

    def test_main_stdin(self):
        txt = "one two\nthree"
        old_stdin = sys.stdin
        old_stdout = sys.stdout
        try:
            sys.stdin = io.StringIO(txt)
            sys.stdout = io.StringIO()
            main([])
            out = sys.stdout.getvalue()
        finally:
            sys.stdin = old_stdin
            sys.stdout = old_stdout
        self.assertEqual(out, f"2 3 {len(txt)}\n")

    def test_main_stdin_json(self):
        txt = "one two\nthree"
        old_stdin = sys.stdin
        old_stdout = sys.stdout
        try:
            sys.stdin = io.StringIO(txt)
            sys.stdout = io.StringIO()
            main(["--json"])
            out = sys.stdout.getvalue().strip()
        finally:
            sys.stdin = old_stdin
            sys.stdout = old_stdout
        self.assertEqual(json.loads(out), {"lines": 2, "words": 3, "chars": len(txt)})

    def test_main_single_file(self):
        txt = "hello world\n"
        with tempfile.NamedTemporaryFile(mode="w", delete=False, encoding="utf-8") as tf:
            tf.write(txt)
            path = tf.name
        try:
            old_stdout = sys.stdout
            try:
                sys.stdout = io.StringIO()
                main([path])
                out = sys.stdout.getvalue()
            finally:
                sys.stdout = old_stdout
            self.assertEqual(out, f"1 2 {len(txt)}\n")
        finally:
            os.remove(path)

    def test_main_single_file_json(self):
        txt = "hello world\n"
        with tempfile.NamedTemporaryFile(mode="w", delete=False, encoding="utf-8") as tf:
            tf.write(txt)
            path = tf.name
        try:
            old_stdout = sys.stdout
            try:
                sys.stdout = io.StringIO()
                main(["--json", path])
                out = sys.stdout.getvalue().strip()
            finally:
                sys.stdout = old_stdout
            self.assertEqual(json.loads(out), {"lines": 1, "words": 2, "chars": len(txt)})
        finally:
            os.remove(path)

    def test_main_multiple_files(self):
        txt1 = "a b\n"
        txt2 = "c d e"
        f1 = tempfile.NamedTemporaryFile(mode="w", delete=False, encoding="utf-8")
        f2 = tempfile.NamedTemporaryFile(mode="w", delete=False, encoding="utf-8")
        try:
            f1.write(txt1)
            f2.write(txt2)
            f1.close()
            f2.close()
            old_stdout = sys.stdout
            try:
                sys.stdout = io.StringIO()
                main([f1.name, f2.name])
                out = sys.stdout.getvalue()
            finally:
                sys.stdout = old_stdout
            c1 = count(txt1)
            c2 = count(txt2)
            expected_lines = [f"{c1['lines']} {c1['words']} {c1['chars']} {f1.name}",
                              f"{c2['lines']} {c2['words']} {c2['chars']} {f2.name}",
                              f"{c1['lines']+c2['lines']} {c1['words']+c2['words']} {c1['chars']+c2['chars']} total"]
            expected = "\n".join(expected_lines) + "\n"
            self.assertEqual(out, expected)
        finally:
            try:
                os.remove(f1.name)
            except Exception:
                pass
            try:
                os.remove(f2.name)
            except Exception:
                pass

    def test_main_multiple_files_json(self):
        txt1 = "a b\n"
        txt2 = "c d e"
        f1 = tempfile.NamedTemporaryFile(mode="w", delete=False, encoding="utf-8")
        f2 = tempfile.NamedTemporaryFile(mode="w", delete=False, encoding="utf-8")
        try:
            f1.write(txt1)
            f2.write(txt2)
            f1.close()
            f2.close()
            old_stdout = sys.stdout
            try:
                sys.stdout = io.StringIO()
                main(["--json", f1.name, f2.name])
                out = sys.stdout.getvalue().strip().splitlines()
            finally:
                sys.stdout = old_stdout
            self.assertEqual(json.loads(out[0]), {**count(txt1), "filename": f1.name})
            self.assertEqual(json.loads(out[1]), {**count(txt2), "filename": f2.name})
            self.assertEqual(json.loads(out[2]), {"lines": 3, "words": 5, "chars": 9, "filename": "total"})
        finally:
            try:
                os.remove(f1.name)
            except Exception:
                pass
            try:
                os.remove(f2.name)
            except Exception:
                pass


if __name__ == "__main__":
    unittest.main()
