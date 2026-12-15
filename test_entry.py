import os
import tempfile
import unittest

import main

EXPECTED = "I'm late: at 7:42 I pushed the elevator button first, so my toddler made us start over from pajamas."


class EntryTest(unittest.TestCase):
    def test_exact_text(self):
        self.assertEqual(main.LINE, EXPECTED)

    def test_gate(self):
        self.assertEqual(main.validate(main.LINE), main.LINE)
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 200)
        self.assertEqual(len(main.LINE), 100)

    def test_single_sentence_reveal_last(self):
        self.assertNotIn("\n", main.LINE)
        self.assertEqual(main.LINE.count("."), 1)
        self.assertTrue(main.LINE.endswith("pajamas."))

    def test_anchors(self):
        first_eight = " ".join(main.LINE.split()[:8])
        self.assertIn("7:42", first_eight)
        self.assertIn("elevator", first_eight)
        for anchor in ("I'm late", "elevator button", "toddler", "start over", "pajamas"):
            self.assertIn(anchor, main.LINE)

    def test_stock_absence(self):
        lower = main.LINE.lower()
        for stock in ("traffic", "alarm", "overslept", "oversleep", "snooze", "cat", "train", "bus"):
            self.assertNotIn(stock, lower)

    def test_rejects_bad(self):
        for bad in ("", "x" * 201, "two\nlines", " padded", "padded ", None, 42):
            with self.assertRaises(ValueError):
                main.validate(bad)
        self.assertEqual(main.validate("x" * 200), "x" * 200)

    def test_write_exact_bytes_no_newline(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "sub", "entry.txt")
            main.write_entry(path)
            with open(path, "rb") as fh:
                data = fh.read()
        self.assertEqual(data, EXPECTED.encode("utf-8"))
        self.assertFalse(data.endswith(b"\n"))

    def test_deterministic_bytes_via_env(self):
        outputs = []
        with tempfile.TemporaryDirectory() as tmp:
            old = os.environ.get("ENTRY_OUTPUT")
            try:
                for i in range(2):
                    path = os.path.join(tmp, f"entry{i}.txt")
                    os.environ["ENTRY_OUTPUT"] = path
                    self.assertEqual(main.main(), 0)
                    with open(path, "rb") as fh:
                        outputs.append(fh.read())
            finally:
                if old is None:
                    os.environ.pop("ENTRY_OUTPUT", None)
                else:
                    os.environ["ENTRY_OUTPUT"] = old
        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(outputs[0], EXPECTED.encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
