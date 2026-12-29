import csv
import math
import tempfile
import unittest
from pathlib import Path

import numpy as np

import pso_experiment as exp


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


class TestBoundaryRule(unittest.TestCase):
    def test_velocity_zeroed_only_on_crossed_axis(self):
        x = np.array([[5.3, 2.0], [1.0, -5.4]])
        v = np.array([[0.3, 0.2], [-0.2, -0.4]])
        x_out, v_out, crossed = exp.apply_bounds(x, v)

        np.testing.assert_array_equal(crossed, [[True, False], [False, True]])
        np.testing.assert_array_equal(
            x_out, [[exp.UPPER, 2.0], [1.0, exp.LOWER]]
        )
        np.testing.assert_array_equal(v_out, [[0.0, 0.2], [-0.2, 0.0]])

    def test_both_axes_crossing_zeroes_both_components(self):
        x = np.array([[-6.0, 6.0]])
        v = np.array([[0.5, -0.7]])
        x_out, v_out, crossed = exp.apply_bounds(x, v)
        np.testing.assert_array_equal(crossed, [[True, True]])
        np.testing.assert_array_equal(x_out, [[exp.LOWER, exp.UPPER]])
        np.testing.assert_array_equal(v_out, [[0.0, 0.0]])

    def test_no_crossing_leaves_position_and_velocity_untouched(self):
        x = np.array([[1.0, -2.0], [exp.LOWER, exp.UPPER]])
        v = np.array([[0.3, -0.4], [0.5, -0.6]])
        x_out, v_out, crossed = exp.apply_bounds(x, v)
        np.testing.assert_array_equal(crossed, [[False, False], [False, False]])
        np.testing.assert_array_equal(x_out, x)
        np.testing.assert_array_equal(v_out, v)

    def test_run_keeps_positions_in_bounds_and_best_non_increasing(self):
        x0, r1, r2 = exp.make_pair_inputs(seed=1, iterations=100)
        for w in exp.WEIGHTS:
            res = exp.run_pso(w, x0, r1, r2)
            pos = res["positions"]
            self.assertTrue(np.all(pos >= exp.LOWER))
            self.assertTrue(np.all(pos <= exp.UPPER))
            hist = res["best_history"]
            self.assertTrue(np.all(np.diff(hist) <= 0.0))
            self.assertEqual(res["best_f"], float(hist[-1]))
            self.assertEqual(res["best_f"], float(exp.rastrigin(pos).min()))


class TestPairedRuns(unittest.TestCase):
    def test_pair_shares_initial_positions_and_update_randoms(self):
        x0, r1, r2 = exp.make_pair_inputs(seed=3, iterations=10)
        res_a = exp.run_pso(0.4, x0, r1, r2)
        res_b = exp.run_pso(0.8, x0, r1, r2)

        np.testing.assert_array_equal(res_a["positions"][0], x0)
        np.testing.assert_array_equal(res_b["positions"][0], x0)
        np.testing.assert_array_equal(res_a["positions"][0], res_b["positions"][0])

        for res in (res_a, res_b):
            g = x0[int(np.argmin(exp.rastrigin(x0)))].copy()
            v = exp.C2 * r2[0] * (g - x0)
            x1, _, _ = exp.apply_bounds(x0 + v, v)
            np.testing.assert_array_equal(res["positions"][1], x1)

    def test_seeds_differ_between_pairs(self):
        seeds = [exp.pair_seed(i) for i in range(1, 21)]
        self.assertEqual(len(set(seeds)), 20)


class TestSpread(unittest.TestCase):
    def test_spread_known_example(self):
        positions = np.array([[0.0, 0.0], [2.0, 0.0], [4.0, 6.0]])
        expected = (
            math.sqrt(8.0) + math.sqrt(4.0) + math.sqrt(20.0)
        ) / 3.0
        self.assertAlmostEqual(float(exp.spread(positions)), expected, places=12)

    def test_spread_shape_over_iterations(self):
        positions = np.zeros((5, 20, 2))
        self.assertEqual(exp.spread(positions).shape, (5,))

    def test_mean_spread_uses_iterations_1_to_20(self):
        positions = np.zeros((101, 20, 2))
        positions[1:21, 0::2, 0] = 1.0
        positions[1:21, 1::2, 0] = -1.0
        positions[21:] = 100.0
        self.assertAlmostEqual(exp.mean_spread_iter1_to_20(positions), 1.0)


class TestCsvOutput(unittest.TestCase):
    def test_short_pair_csv_counts_and_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            pos_path = Path(tmp) / "positions.csv"
            best_path = Path(tmp) / "best.csv"
            rows = exp.run_experiment(1, 10, pos_path, best_path)
            self.assertEqual(rows, 440)

            data = read_rows(pos_path)
            self.assertEqual(len(data), 440)
            self.assertEqual(
                list(data[0].keys()),
                ["Pair ID", "Inertia Weight", "Iteration", "Particle ID", "X Coordinate", "Y Coordinate"],
            )

            for w in ("0.4", "0.8"):
                for it in ("0", "1"):
                    subset = [r for r in data if r["Inertia Weight"] == w and r["Iteration"] == it]
                    self.assertEqual(len(subset), 20)
                    self.assertEqual(len({r["Particle ID"] for r in subset}), 20)
                    for r in subset:
                        self.assertNotEqual(r["X Coordinate"], "")
                        self.assertNotEqual(r["Y Coordinate"], "")
                        x = float(r["X Coordinate"])
                        y = float(r["Y Coordinate"])
                        self.assertTrue(math.isfinite(x) and math.isfinite(y))
                        self.assertTrue(exp.LOWER <= x <= exp.UPPER)
                        self.assertTrue(exp.LOWER <= y <= exp.UPPER)

            # Iteration 0 is identical for both weights.
            w04 = {
                r["Particle ID"]: (r["X Coordinate"], r["Y Coordinate"])
                for r in data
                if r["Inertia Weight"] == "0.4" and r["Iteration"] == "0"
            }
            w08 = {
                r["Particle ID"]: (r["X Coordinate"], r["Y Coordinate"])
                for r in data
                if r["Inertia Weight"] == "0.8" and r["Iteration"] == "0"
            }
            self.assertEqual(w04, w08)

            best = read_rows(best_path)
            self.assertEqual(len(best), 2)
            self.assertEqual(list(best[0].keys()), exp.BEST_F_COLUMNS)

    def test_main_csv_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            pos_path = Path(tmp) / "positions.csv"
            best_path = Path(tmp) / "best.csv"
            rows = exp.run_experiment(20, 100, pos_path, best_path)
            self.assertEqual(rows, 80800)

            with open(pos_path, newline="") as f:
                reader = csv.DictReader(f)
                count = sum(1 for _ in reader)
            self.assertEqual(count, 80800)

            best = read_rows(best_path)
            self.assertEqual(len(best), 40)


if __name__ == "__main__":
    unittest.main()
