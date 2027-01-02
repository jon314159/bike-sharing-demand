import io
import unittest
from contextlib import redirect_stdout

import numpy as np
import pandas as pd

import bike_sharing_random_forest as bike


class HourlyReportTests(unittest.TestCase):
    def test_peak_hours_use_means_and_separate_workday_periods(self):
        data = pd.DataFrame({
            "workingday": [1, 1, 1, 1, 1, 0, 0],
            "hr": [7, 7, 9, 16, 17, 12, 14],
            "cnt": [20, 100, 75, 95, 85, 25, 55],
        })
        out = io.StringIO()
        with redirect_stdout(out):
            bike.print_peak_hours(data)
        self.assertIn("Workday morning peak at 09:00 averaged 75 rentals", out.getvalue())
        self.assertIn("Workday afternoon and evening peak at 16:00 averaged 95 rentals", out.getvalue())
        self.assertIn("Weekend and holiday peak at 14:00 averaged 55 rentals", out.getvalue())

    def test_five_pm_counts_exclude_false_alarms_and_other_hours(self):
        hours = pd.Series([17, 17, 16, 17], index=range(10, 14))
        actual = pd.Series([1, 0, 1, 1], index=hours.index)
        predicted = np.array([1, 1, 1, 0])
        self.assertEqual(bike.busy_hour_hits(hours, actual, predicted, 17), (1, 2))


if __name__ == "__main__":
    unittest.main()
