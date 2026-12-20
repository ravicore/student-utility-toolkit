
import unittest

from calculators import (
    percentage_calculator,
    attendance_calculator,
    simple_calculator
)


class TestPercentageCalculator(unittest.TestCase):

    def test_percentage_calculation(self):
        self.assertEqual(percentage_calculator(500, 400), 80.0)

    def test_invalid_total_marks(self):
        with self.assertRaises(ValueError):
            percentage_calculator(0, 100)

    def test_obtained_marks_greater_than_total(self):
        with self.assertRaises(ValueError):
            percentage_calculator(100, 120)


class TestAttendanceCalculator(unittest.TestCase):

    def test_attendance_calculation(self):
        self.assertEqual(attendance_calculator(40, 30), 75.0)

    def test_invalid_attendance(self):
        with self.assertRaises(ValueError):
            attendance_calculator(0, 10)


class TestSimpleCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(simple_calculator(10, "+", 5), 15)

    def test_subtraction(self):
        self.assertEqual(simple_calculator(10, "-", 5), 5)

    def test_multiplication(self):
        self.assertEqual(simple_calculator(10, "*", 5), 50)

    def test_division(self):
        self.assertEqual(simple_calculator(10, "/", 2), 5)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            simple_calculator(10, "/", 0)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            simple_calculator(10, "%", 5)


if __name__ == "__main__":
    unittest.main()
