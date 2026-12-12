# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Run offline with python3 -B test_matrix.py."""
import json
from pathlib import Path
import unittest

from check_matrix import validate, unique_keys


def example(locale="en"):
    path = Path(__file__).resolve().parent / locale / "matrix.json"
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


class MatrixTests(unittest.TestCase):
    def test_examples(self):
        for lang in ("en", "pt-BR"):
            self.assertEqual(validate(example(lang)), [["A"], ["B", "C"], ["D"]])

    def test_capacity(self):
        data = example()
        data["parallelism"] = 1
        self.assertEqual(validate(data), [["A"], ["B"], ["C"], ["D"]])

    def test_cycle(self):
        data = example()
        data["chunks"][0]["after"] = ["D"]
        with self.assertRaisesRegex(ValueError, "cycle"):
            validate(data)

    def test_bad_rows(self):
        for key, invalid in (("id", "B"), ("after", ["X"]), ("after", ["A"]),
                             ("after", ["B", "B"]), ("accept", " "), ("limit", False),
                             ("writes", ["../src"]), ("reads", ["/absolute"]),
                             ("reads", ["*.js"]), ("reads", ["x", "X"])):
            with self.subTest(field=key, value=invalid):
                data = example()
                data["chunks"][0][key] = invalid
                with self.assertRaises(ValueError):
                    validate(data)

    def test_conflict_even_when_sequential(self):
        data = example()
        data["parallelism"] = 1
        data["chunks"][1]["writes"] = ["SRC"]
        with self.assertRaisesRegex(ValueError, "scope conflict"):
            validate(data)

    def test_writer_and_reader(self):
        data = example()
        data["chunks"][2]["reads"].append("src/fee.py")
        with self.assertRaisesRegex(ValueError, "scope conflict"):
            validate(data)
        data["chunks"][2]["after"] = ["B"]
        self.assertEqual(validate(data), [["A"], ["B"], ["C"], ["D"]])

    def test_duplicate_json_keys(self):
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            json.loads('{"id":"A","id":"B"}', object_pairs_hook=unique_keys)


if __name__ == "__main__":
    unittest.main()
