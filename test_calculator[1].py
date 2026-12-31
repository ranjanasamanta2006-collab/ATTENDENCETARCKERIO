import unittest

from calculator import can_skip, need_to_attend


class TestCalculator(unittest.TestCase):
    def test_can_skip(self):
        self.assertEqual(can_skip(30, 36, 75), 4)
        self.assertEqual(can_skip(3, 4, 75), 0)

    def test_need_to_attend(self):
        self.assertEqual(need_to_attend(20, 30, 75), 10)
        self.assertEqual(need_to_attend(3, 4, 75), 0)
        self.assertIsNone(need_to_attend(9, 10, 100))


if __name__ == "__main__":
    unittest.main()
