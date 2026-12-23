import math
import unittest
from regression_error_report import error_report


class RegressionTests(unittest.TestCase):
    def test_perfect(self):
        r = error_report([1, 2, 3], [1, 2, 3])
        self.assertEqual(r["mae"], 0)
        self.assertEqual(r["r_squared"], 1)

    def test_known_errors(self):
        r = error_report([10, 20], [12, 16])
        self.assertEqual(r["mean_error"], -1)
        self.assertAlmostEqual(r["rmse"], math.sqrt(10))
        self.assertEqual(r["mae"], 3)
        self.assertAlmostEqual(r["mape_percent"], 20)

    def test_constant_target(self):
        self.assertIsNone(error_report([2, 2], [2, 2])["r_squared"])

    def test_zero_targets(self):
        r = error_report([0, 10], [3, 12])
        self.assertEqual(r["mape_support"], 1)
        self.assertEqual(r["mape_percent"], 20)
        self.assertIsNone(error_report([0], [1])["mape_percent"])

    def test_invalid(self):
        for a, b in [([], []), ([1], [2, 3]), ([float("nan")], [1])]:
            with self.subTest(a=a, b=b), self.assertRaises(ValueError):
                error_report(a, b)


if __name__ == "__main__":
    unittest.main()
