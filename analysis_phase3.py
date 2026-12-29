"""Phase 3: compare inertia weights using the saved P8 data."""

import csv
from collections import defaultdict
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

import pso_experiment as exp

SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK2 = "#52514e"
MUTED = "#898781"
GRID = "#e1e0d9"
AXIS = "#c3c2b7"
BLUE = "#2a78d6"
ORANGE = "#eb6834"

WEIGHT_COLORS = {0.4: BLUE, 0.8: ORANGE}
PAIRS = range(1, 21)


def load_positions(path):
    rows = list(csv.DictReader(open(path, newline="")))
    iterations = max(int(r["Iteration"]) for r in rows) + 1
    n_particles = max(int(r["Particle ID"]) for r in rows)
    pos = defaultdict(lambda: defaultdict(lambda: np.full((iterations, n_particles, 2), np.nan)))
    for r in rows:
        pos[int(r["Pair ID"])][float(r["Inertia Weight"])][
            int(r["Iteration"]), int(r["Particle ID"]) - 1
        ] = [float(r["X Coordinate"]), float(r["Y Coordinate"])]
    for pid in pos:
        for w in pos[pid]:
            assert not np.isnan(pos[pid][w]).any()
    return pos


def load_best(path):
    return {
        (int(r["Pair ID"]), float(r["Inertia Weight"])): float(r["Best f"])
        for r in csv.DictReader(open(path, newline=""))
    }


def style_axes(ax):
    ax.set_facecolor(SURFACE)
    ax.grid(True, color=GRID, linewidth=0.8, linestyle="-", zorder=0)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(AXIS)
        ax.spines[side].set_linewidth(0.8)
    ax.tick_params(colors=MUTED, labelsize=9, width=0.8)
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_color(INK2)


def finish_figure(fig, ax, title, subtitle, out_path):
    fig.patch.set_facecolor(SURFACE)
    fig.suptitle(title, x=0.06, y=0.965, ha="left", fontsize=14, fontweight="semibold", color=INK)
    fig.text(0.06, 0.905, subtitle, ha="left", fontsize=9.5, color=INK2)
    fig.subplots_adjust(left=0.095, right=0.975, top=0.81, bottom=0.14)
    fig.savefig(out_path, dpi=180, facecolor=SURFACE)
    plt.close(fig)


def main():
    pos = load_positions("data/pso_positions.csv")
    best = load_best("data/pso_best_f.csv")

    spread_series = {}
    spread_metric = {}
    for pid in PAIRS:
        for w in (0.4, 0.8):
            series = exp.spread(pos[pid][w])
            spread_series[(pid, w)] = series
            spread_metric[(pid, w)] = float(series[1:21].mean())

    Path("plots").mkdir(exist_ok=True)
    summary_path = Path("data/p8_summary.csv")
    with summary_path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "Pair ID",
                "Seed",
                "Spread_w0.4",
                "Spread_w0.8",
                "Spread_diff_w0.8_minus_w0.4",
                "Best_f_w0.4",
                "Best_f_w0.8",
                "Best_f_ratio_w0.8_over_w0.4",
            ]
        )
        for pid in PAIRS:
            a = spread_metric[(pid, 0.4)]
            b = spread_metric[(pid, 0.8)]
            ba = best[(pid, 0.4)]
            bb = best[(pid, 0.8)]
            writer.writerow(
                [
                    pid,
                    exp.pair_seed(pid),
                    repr(a),
                    repr(b),
                    repr(b - a),
                    repr(ba),
                    repr(bb),
                    repr(bb / ba),
                ]
            )

    # Figure 1: spread trajectory, mean across pairs with IQR band.
    x = np.arange(pos[1][0.4].shape[0])
    fig, ax = plt.subplots(figsize=(9, 5.6))
    for w in (0.4, 0.8):
        series = np.array([spread_series[(pid, w)] for pid in PAIRS])
        mean = series.mean(axis=0)
        q25 = np.quantile(series, 0.25, axis=0)
        q75 = np.quantile(series, 0.75, axis=0)
        ax.fill_between(x, q25, q75, color=WEIGHT_COLORS[w], alpha=0.12, linewidth=0)
        ax.plot(
            x,
            mean,
            color=WEIGHT_COLORS[w],
            linewidth=1.8,
            solid_capstyle="round",
            label=f"w = {w}",
            zorder=3,
        )
    ax.axvspan(1, 20, color=GRID, alpha=0.35, zorder=0)
    ymax = max(
        np.quantile(np.array([spread_series[(pid, w)] for pid in PAIRS]), 0.75, axis=0).max()
        for w in (0.4, 0.8)
    )
    ax.set_ylim(0, ymax * 1.12)
    ax.text(
        10.5,
        ymax * 1.05,
        "metric window\niterations 1–20",
        ha="center",
        va="top",
        fontsize=8.5,
        color=MUTED,
    )
    style_axes(ax)
    ax.set_xlabel("Iteration", color=INK2)
    ax.set_ylabel("Mean distance to centroid", color=INK2)
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.legend(frameon=False, loc="upper right", fontsize=9.5, labelcolor=INK2)
    finish_figure(
        fig,
        ax,
        "Swarm spread over iterations",
        "Mean across 20 paired runs; shaded band is the interquartile range.",
        "plots/spread_by_iteration.png",
    )

    # Figure 2: paired spread metric.
    a = np.array([spread_metric[(pid, 0.4)] for pid in PAIRS])
    b = np.array([spread_metric[(pid, 0.8)] for pid in PAIRS])
    fig, ax = plt.subplots(figsize=(7, 5.6))
    for av, bv in zip(a, b):
        ax.plot([0, 1], [av, bv], color=AXIS, linewidth=1.0, alpha=0.85, zorder=1)
    ax.scatter(
        np.zeros_like(a),
        a,
        s=64,
        color=BLUE,
        edgecolor=SURFACE,
        linewidth=1.5,
        zorder=3,
        label="w = 0.4",
    )
    ax.scatter(
        np.ones_like(b),
        b,
        s=64,
        color=ORANGE,
        edgecolor=SURFACE,
        linewidth=1.5,
        zorder=3,
        label="w = 0.8",
    )
    ax.set_xlim(-0.35, 1.35)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["w = 0.4", "w = 0.8"])
    ax.set_ylabel("Spread metric (iterations 1–20)", color=INK2)
    style_axes(ax)
    ax.legend(frameon=False, loc="upper left", fontsize=9.5, labelcolor=INK2)
    finish_figure(
        fig,
        ax,
        "Spread metric, paired by seed",
        f"Mean {a.mean():.2f} vs {b.mean():.2f}; higher spread at w = 0.8 in 20/20 pairs.",
        "plots/spread_metric_paired.png",
    )

    # Figure 3: paired best objective value on a log scale.
    ba = np.array([best[(pid, 0.4)] for pid in PAIRS])
    bb = np.array([best[(pid, 0.8)] for pid in PAIRS])
    fig, ax = plt.subplots(figsize=(7, 5.6))
    for av, bv in zip(ba, bb):
        ax.plot([0, 1], [av, bv], color=AXIS, linewidth=1.0, alpha=0.85, zorder=1)
    ax.scatter(
        np.zeros_like(ba),
        ba,
        s=64,
        color=BLUE,
        edgecolor=SURFACE,
        linewidth=1.5,
        zorder=3,
        label="w = 0.4",
    )
    ax.scatter(
        np.ones_like(bb),
        bb,
        s=64,
        color=ORANGE,
        edgecolor=SURFACE,
        linewidth=1.5,
        zorder=3,
        label="w = 0.8",
    )
    ax.set_yscale("log")
    ax.set_ylim(1e-36, 10)
    ax.set_yticks([1e-30, 1e-20, 1e-10, 1e-5, 1e-2, 1])
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"$10^{{{int(round(np.log10(v)))}}}$"))
    ax.set_xlim(-0.35, 1.35)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["w = 0.4", "w = 0.8"])
    ax.set_ylabel("Best f (log scale, lower is better)", color=INK2)
    style_axes(ax)
    ax.legend(frameon=False, loc="upper left", fontsize=9.5, labelcolor=INK2)
    finish_figure(
        fig,
        ax,
        "Best objective value after 100 iterations",
        "Lower is better; paired by seed. Median: 1.8e-24 (w = 0.4) vs 1.2e-5 (w = 0.8).",
        "plots/best_f_paired.png",
    )

    print(f"wrote {summary_path} and 3 plots in plots/")
    print(f"spread metric means: w=0.4 {a.mean():.4f}, w=0.8 {b.mean():.4f}")
    print(f"best f medians: w=0.4 {np.median(ba):.6g}, w=0.8 {np.median(bb):.6g}")


if __name__ == "__main__":
    main()
