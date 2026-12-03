import unittest
from solution import calculate

class CalculatorTests(unittest.TestCase):
    def test_addition_normal(self):
        self.assertEqual(calculate(10, '+', 5), 15)

    def test_subtraction_boundary_zero(self):
        self.assertEqual(calculate(10, '-', 0), 10)

    def test_multiplication_negative(self):
        self.assertEqual(calculate(-4, '*', -3), 12)

    def test_division_normal(self):
        self.assertAlmostEqual(calculate(10, '/', 4), 2.5)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(10, '/', 0)

    def test_unknown_operation(self):
        with self.assertRaises(ValueError):
            calculate(10, '%', 2)

    def test_additional_float(self):
        self.assertAlmostEqual(calculate(2.5, '+', 1.5), 4.0)

if __name__ == "__main__":
    unittest.main()