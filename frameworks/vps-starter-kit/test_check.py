# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Run with python3 -B -m unittest -v test_check in the kit directory."""
import json
import unittest
from pathlib import Path

import check


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name("sample.json").read_text())

    def test_inputs(self):
        for lang in ("en", "pt-BR"):
            rows = check.review(self.data, lang)
            self.assertEqual([key for key, _, ok in rows if ok is not True],
                             ["alert", "recovery", "backup_age_min"])

    def test_boundaries(self):
        self.data.update(alert=True, recovery=True, backup_age_min=60, recovery_min=60)
        self.assertTrue(all(ok is True for _, _, ok in check.review(self.data)))
        self.data.update(max_outage_min=None)
        self.assertIsNone(check.review(self.data)[-1][2])

    def test_bad_values(self):
        for field, value in [("access", 1), ("proxy", "yes"), ("recovery_min", -1),
                             ("max_loss_min", True), ("backup_age_min", float("nan")),
                             ("unknown", False)]:
            with self.assertRaises(ValueError):
                check.review({**self.data, field: value})
        with self.assertRaises(ValueError):
            check.review({})
        with self.assertRaises(ValueError):
            check.unique_keys([("proxy", False), ("proxy", True)])


if __name__ == "__main__":
    unittest.main()
