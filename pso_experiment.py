"""P8 PSO experiment: inertia weight 0.4 vs 0.8 on 2-D Rastrigin.

One CSV row is written per (pair, weight, iteration, particle).  Iteration 0 is
the initial population before any movement; iterations 1..T are positions
recorded after the boundary rule has been applied.
"""

import argparse
import csv
from pathlib import Path

import numpy as np

LOWER = -5.12
UPPER = 5.12
DIM = 2
N_PARTICLES = 20
N_ITERATIONS = 100
N_PAIRS = 20
WEIGHTS = (0.4, 0.8)
C1 = 1.4
C2 = 1.4

POSITION_COLUMNS = [
    "Pair ID",
    "Inertia Weight",
    "Iteration",
    "Particle ID",
    "X Coordinate",
    "Y Coordinate",
]
BEST_F_COLUMNS = [
    "Pair ID",
    "Inertia Weight",
    "Seed",
    "Best f",
    "Best X",
    "Best Y",
    "Best Iteration",
]


def rastrigin(x):
    x = np.asarray(x, dtype=float)
    return np.sum(x**2 + 10.0 * (1.0 - np.cos(2.0 * np.pi * x)), axis=-1)


def apply_bounds(x, v):
    """Clamp positions and zero velocity only on axes that crossed a bound."""
    crossed = (x < LOWER) | (x > UPPER)
    x = np.clip(x, LOWER, UPPER)
    v = np.where(crossed, 0.0, v)
    return x, v, crossed


def pair_seed(pair_id):
    """Seed for pair run `pair_id` (1-based)."""
    return int(pair_id)


def make_pair_inputs(seed, n_particles=N_PARTICLES, iterations=N_ITERATIONS, dim=DIM):
    """Shared initial positions and update randoms for both weights in a pair."""
    rng = np.random.default_rng(seed)
    x0 = rng.uniform(LOWER, UPPER, (n_particles, dim))
    r1 = rng.random((iterations, n_particles, dim))
    r2 = rng.random((iterations, n_particles, dim))
    return x0, r1, r2


def run_pso(w, x0, r1, r2, c1=C1, c2=C2):
    iterations = r1.shape[0]
    n_particles, dim = x0.shape
    x = x0.copy()
    v = np.zeros_like(x)
    p = x.copy()
    p_val = rastrigin(x)

    best_idx = int(np.argmin(p_val))
    g = p[best_idx].copy()
    g_val = float(p_val[best_idx])
    g_iter = 0

    positions = np.empty((iterations + 1, n_particles, dim))
    positions[0] = x
    best_history = [g_val]

    for t in range(iterations):
        v = w * v + c1 * r1[t] * (p - x) + c2 * r2[t] * (g - x)
        x, v, _ = apply_bounds(x + v, v)
        positions[t + 1] = x

        val = rastrigin(x)
        better = val < p_val
        p[better] = x[better]
        p_val[better] = val[better]

        best_idx = int(np.argmin(p_val))
        if p_val[best_idx] < g_val:
            g = p[best_idx].copy()
            g_val = float(p_val[best_idx])
            g_iter = t + 1
        best_history.append(g_val)

    return {
        "positions": positions,
        "best_history": np.asarray(best_history),
        "best_f": g_val,
        "best_position": g,
        "best_iteration": g_iter,
    }


def spread(positions):
    """Mean distance of particles to the population centroid."""
    center = positions.mean(axis=-2, keepdims=True)
    distances = np.linalg.norm(positions - center, axis=-1)
    return distances.mean(axis=-1)


def mean_spread_iter1_to_20(positions, start=1, end=20):
    return float(spread(positions)[start : end + 1].mean())


def run_experiment(n_pairs, iterations, positions_path, best_f_path):
    positions_path = Path(positions_path)
    best_f_path = Path(best_f_path)
    positions_path.parent.mkdir(parents=True, exist_ok=True)
    best_f_path.parent.mkdir(parents=True, exist_ok=True)

    position_rows = 0
    with positions_path.open("w", newline="") as pf, best_f_path.open("w", newline="") as bf:
        p_writer = csv.writer(pf)
        b_writer = csv.writer(bf)
        p_writer.writerow(POSITION_COLUMNS)
        b_writer.writerow(BEST_F_COLUMNS)

        for pair_id in range(1, n_pairs + 1):
            seed = pair_seed(pair_id)
            x0, r1, r2 = make_pair_inputs(seed, iterations=iterations)
            for w in WEIGHTS:
                result = run_pso(w, x0, r1, r2)
                pos = result["positions"]
                for t in range(iterations + 1):
                    for pid in range(N_PARTICLES):
                        x_coord, y_coord = pos[t, pid]
                        p_writer.writerow(
                            [
                                pair_id,
                                w,
                                t,
                                pid + 1,
                                repr(float(x_coord)),
                                repr(float(y_coord)),
                            ]
                        )
                        position_rows += 1
                b_writer.writerow(
                    [
                        pair_id,
                        w,
                        seed,
                        repr(float(result["best_f"])),
                        repr(float(result["best_position"][0])),
                        repr(float(result["best_position"][1])),
                        int(result["best_iteration"]),
                    ]
                )

    return position_rows


def main():
    parser = argparse.ArgumentParser(description="Run the P8 PSO experiment.")
    parser.add_argument("--pairs", type=int, default=N_PAIRS)
    parser.add_argument("--iterations", type=int, default=N_ITERATIONS)
    parser.add_argument("--positions", default="data/pso_positions.csv")
    parser.add_argument("--best-f", default="data/pso_best_f.csv")
    args = parser.parse_args()

    rows = run_experiment(args.pairs, args.iterations, args.positions, args.best_f)
    print(
        f"wrote {rows} position rows to {args.positions} and "
        f"{args.pairs * len(WEIGHTS)} best-f rows to {args.best_f}"
    )


if __name__ == "__main__":
    main()
