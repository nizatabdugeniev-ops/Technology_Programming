import unittest
from solution import is_even

class EvenTests(unittest.TestCase):
    def test_positive_even(self):
        self.assertTrue(is_even(4))

    def test_positive_odd(self):
        self.assertFalse(is_even(5))

    def test_zero(self):
        self.assertTrue(is_even(0))

    def test_negative_even(self):
        self.assertTrue(is_even(-2))

    def test_negative_odd(self):
        self.assertFalse(is_even(-3))

    def test_invalid_float(self):
        with self.assertRaises(ValueError):
            is_even(2.5)

    def test_invalid_string(self):
        with self.assertRaises(ValueError):
            is_even("4")

if __name__ == "__main__":
    unittest.main()