"""Verify P8 CSV outputs against the experiment definition."""

import argparse
import csv
import math

import numpy as np

import pso_experiment as exp


def load_positions(path):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != exp.POSITION_COLUMNS:
            raise AssertionError(f"unexpected columns: {reader.fieldnames}")
        return list(reader)


def load_best(path):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != exp.BEST_F_COLUMNS:
            raise AssertionError(f"unexpected columns: {reader.fieldnames}")
        return list(reader)


def verify_positions(path, pairs, iterations):
    rows = load_positions(path)
    expected = pairs * len(exp.WEIGHTS) * (iterations + 1) * exp.N_PARTICLES
    assert len(rows) == expected, f"{len(rows)} rows != expected {expected}"

    keys = set()
    for r in rows:
        key = (
            int(r["Pair ID"]),
            float(r["Inertia Weight"]),
            int(r["Iteration"]),
            int(r["Particle ID"]),
        )
        assert key not in keys, f"duplicate row key {key}"
        keys.add(key)
        assert r["X Coordinate"] != "" and r["Y Coordinate"] != ""
        x = float(r["X Coordinate"])
        y = float(r["Y Coordinate"])
        assert math.isfinite(x) and math.isfinite(y)
        assert exp.LOWER <= x <= exp.UPPER and exp.LOWER <= y <= exp.UPPER

    expected_keys = {
        (pid, w, t, particle)
        for pid in range(1, pairs + 1)
        for w in exp.WEIGHTS
        for t in range(iterations + 1)
        for particle in range(1, exp.N_PARTICLES + 1)
    }
    assert keys == expected_keys, "row key set does not match the design"

    for pid in range(1, pairs + 1):
        x0, _, _ = exp.make_pair_inputs(exp.pair_seed(pid), iterations=iterations)
        initial = {}
        for w in exp.WEIGHTS:
            sub = sorted(
                (
                    r
                    for r in rows
                    if int(r["Pair ID"]) == pid
                    and float(r["Inertia Weight"]) == w
                    and int(r["Iteration"]) == 0
                ),
                key=lambda r: int(r["Particle ID"]),
            )
            arr = np.array(
                [[float(r["X Coordinate"]), float(r["Y Coordinate"])] for r in sub]
            )
            assert arr.shape == (exp.N_PARTICLES, 2)
            np.testing.assert_allclose(arr, x0, rtol=0, atol=1e-15)
            initial[w] = arr
        np.testing.assert_array_equal(
            initial[exp.WEIGHTS[0]], initial[exp.WEIGHTS[1]]
        )
    return rows


def verify_best(best_path, positions_path, pairs):
    best_rows = load_best(best_path)
    assert len(best_rows) == pairs * len(exp.WEIGHTS), (
        f"{len(best_rows)} best-f rows != expected {pairs * len(exp.WEIGHTS)}"
    )
    pos_rows = load_positions(positions_path)

    for br in best_rows:
        pid = int(br["Pair ID"])
        w = float(br["Inertia Weight"])
        assert int(br["Seed"]) == exp.pair_seed(pid)
        sub = [
            r
            for r in pos_rows
            if int(r["Pair ID"]) == pid and float(r["Inertia Weight"]) == w
        ]
        arr = np.array(
            [[float(r["X Coordinate"]), float(r["Y Coordinate"])] for r in sub]
        )
        vals = exp.rastrigin(arr)
        min_val = float(vals.min())
        best_f = float(br["Best f"])
        assert math.isclose(best_f, min_val, rel_tol=1e-12, abs_tol=1e-12), (
            f"best f mismatch for pair {pid}, w={w}: {best_f} vs {min_val}"
        )

        bx = float(br["Best X"])
        by = float(br["Best Y"])
        assert math.isclose(
            float(exp.rastrigin(np.array([bx, by]))),
            best_f,
            rel_tol=1e-12,
            abs_tol=1e-12,
        )
        assert np.any(
            np.all(np.isclose(arr, [bx, by], rtol=0, atol=1e-12), axis=1)
        ), f"best position not found in positions for pair {pid}, w={w}"
    return best_rows


def verify_reproduction(positions_path, pairs, iterations):
    rows = load_positions(positions_path)
    for pid in range(1, pairs + 1):
        x0, r1, r2 = exp.make_pair_inputs(exp.pair_seed(pid), iterations=iterations)
        for w in exp.WEIGHTS:
            res = exp.run_pso(w, x0, r1, r2)
            sub = [
                r
                for r in rows
                if int(r["Pair ID"]) == pid and float(r["Inertia Weight"]) == w
            ]
            arr = np.empty_like(res["positions"])
            for r in sub:
                arr[int(r["Iteration"]), int(r["Particle ID"]) - 1] = [
                    float(r["X Coordinate"]),
                    float(r["Y Coordinate"]),
                ]
            np.testing.assert_array_equal(arr, res["positions"])


def verify_dataset(positions_path, best_path, pairs, iterations):
    verify_positions(positions_path, pairs, iterations)
    verify_best(best_path, positions_path, pairs)
    verify_reproduction(positions_path, pairs, iterations)
    print(
        f"OK: {positions_path} ({pairs * len(exp.WEIGHTS) * (iterations + 1) * exp.N_PARTICLES} rows), "
        f"{best_path} ({pairs * len(exp.WEIGHTS)} rows)"
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pairs", type=int, required=True)
    parser.add_argument("--iterations", type=int, required=True)
    parser.add_argument("--positions", required=True)
    parser.add_argument("--best-f", required=True)
    args = parser.parse_args()
    verify_dataset(args.positions, args.best_f, args.pairs, args.iterations)


if __name__ == "__main__":
    main()
