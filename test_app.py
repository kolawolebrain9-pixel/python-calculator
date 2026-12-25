"""Unit tests for the arithmetic operations in app.py."""

import unittest
import app


# ── Arithmetic Unit Tests ───────────────────────────────────────────────────

class TestCalculator(unittest.TestCase):
    """Verify add, subtract, multiply, and divide behavior including edge cases."""

    def test_add(self):
        """Test addition with positive, negative, and canceling values."""
        self.assertEqual(app.add(2, 3), 5)
        self.assertEqual(app.add(-1, 1), 0)
        self.assertEqual(app.add(-5, -5), -10)

    def test_subtract(self):
        """Test subtraction resulting in positive, zero, and negative values."""
        self.assertEqual(app.subtract(10, 5), 5)
        self.assertEqual(app.subtract(-1, -1), 0)
        self.assertEqual(app.subtract(5, 10), -5)

    def test_multiply(self):
        """Test multiplication with positive, negative, and zero factors."""
        self.assertEqual(app.multiply(3, 4), 12)
        self.assertEqual(app.multiply(-2, 3), -6)
        self.assertEqual(app.multiply(0, 100), 0)

    def test_divide(self):
        """Test exact division, floating-point division, and division-by-zero handling."""
        self.assertEqual(app.divide(10, 2), 5)
        self.assertEqual(app.divide(9, 2), 4.5)
        self.assertEqual(app.divide(5, 0), "Error: Division by zero")


if __name__ == "__main__":
    unittest.main()

