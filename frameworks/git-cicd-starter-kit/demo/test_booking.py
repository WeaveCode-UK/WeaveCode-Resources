# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
import unittest

from booking import fits


class BookingTests(unittest.TestCase):
    def test_finishes_at_deadline(self):
        self.assertTrue(fits(600, 120, 720))

    def test_finishes_before_deadline(self):
        self.assertTrue(fits(540, 120, 720))

    def test_too_late(self):
        self.assertFalse(fits(690, 120, 720))

    def test_invalid_minutes(self):
        for args in ((600, 0, 720), (-1, 1, 600), (True, 1, 720), (600, 30, 1500)):
            with self.assertRaises(ValueError):
                fits(*args)


if __name__ == "__main__":
    unittest.main()
