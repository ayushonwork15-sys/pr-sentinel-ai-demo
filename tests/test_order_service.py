
import unittest

from src.order_service import (
    calculate_order_tax,
    calculate_order_total,
    get_order_status,
)


class TestOrderService(unittest.TestCase):

    def test_normal_order(self):
        self.assertEqual(calculate_order_total(100, 2), 200)

    def test_discount(self):
        self.assertEqual(calculate_order_total(100, 2, 10), 180)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-100, 2)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(100, 0)

    def test_order_status(self):
        self.assertEqual(get_order_status(True), "confirmed")
        self.assertEqual(get_order_status(False), "pending")

    def test_calculate_order_tax(self):
        self.assertEqual(calculate_order_tax(200, 18), 36.0)

    def test_calculate_order_tax_zero_rate(self):
        self.assertEqual(calculate_order_tax(200, 0), 0.0)

    def test_calculate_order_tax_invalid_inputs(self):
        with self.assertRaises(ValueError):
            calculate_order_tax(-50, 10)
        with self.assertRaises(ValueError):
            calculate_order_tax(100, -5)
        with self.assertRaises(ValueError):
            calculate_order_tax(100, 120)


if __name__ == "__main__":
    unittest.main()
