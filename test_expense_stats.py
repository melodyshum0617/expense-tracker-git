import unittest
from expense_stats import (
    average_expense,
    build_report,
    highest_expense,
    total_expense,
)

SAMPLE = [
    {"item": "午餐", "amount": 100},
    {"item": "交通", "amount": 50},
    {"item": "晚餐", "amount": 150},
]


class TestExpenseStats(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total_expense(SAMPLE), 300)

    def test_average(self):
        self.assertAlmostEqual(average_expense(SAMPLE), 100.0)

    def test_highest(self):
        self.assertEqual(highest_expense(SAMPLE)["item"], "晚餐")

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            total_expense([])

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            highest_expense([{"item": "錯誤", "amount": -10}])

    def test_report_contains_summary(self):
        report = build_report(SAMPLE)
        self.assertIn("總花費：300 元", report)
        self.assertIn("平均每筆花費：100.0 元", report)


if __name__ == "__main__":
    unittest.main()
