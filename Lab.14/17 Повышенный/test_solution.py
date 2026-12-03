import unittest
from solution import cart_total

class CartTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(cart_total(100, 3), 300)

    def test_zero_price(self):
        self.assertEqual(cart_total(0, 5), 0)

    def test_quantity_one(self):
        self.assertEqual(cart_total(250, 1), 250)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            cart_total(-10, 2)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            cart_total(100, 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            cart_total(100, -3)

    def test_float_quantity(self):
        with self.assertRaises(ValueError):
            cart_total(100, 2.5)

    def test_additional_float_price(self):
        self.assertAlmostEqual(cart_total(19.99, 2), 39.98)

if __name__ == "__main__":
    unittest.main()
