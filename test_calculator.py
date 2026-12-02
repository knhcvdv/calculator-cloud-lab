from decimal import Decimal
import subprocess
import sys
import unittest

from calculator import add, subtract


class CalculatorTests(unittest.TestCase):
    def test_add_decimals(self):
        self.assertEqual(add(Decimal("0.1"), Decimal("0.2")), Decimal("0.3"))

    def test_add_negative_and_positive(self):
        self.assertEqual(add(Decimal("-5"), Decimal("8")), Decimal("3"))

    def test_subtract_to_negative(self):
        self.assertEqual(subtract(Decimal("2"), Decimal("7")), Decimal("-5"))

    def test_subtract_negative(self):
        self.assertEqual(subtract(Decimal("4"), Decimal("-3")), Decimal("7"))

    def test_command_line_subtraction(self):
        result = subprocess.run(
            [sys.executable, "-m", "calculator", "subtract", "5.5", "2"],
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(result.stdout.strip(), "3.5")

    def test_command_line_rejects_non_finite_input(self):
        result = subprocess.run(
            [sys.executable, "-m", "calculator", "add", "NaN", "2"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("expected a finite number", result.stderr)


if __name__ == "__main__":
    unittest.main()
