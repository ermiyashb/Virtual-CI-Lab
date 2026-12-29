import numpy as np
import matplotlib.pyplot as plt


def f(x):
    return np.sum(x**2, axis=1)


def init(n, dim, seed=1):
    return np.random.default_rng(seed).uniform(-10, 10, (n, dim))


def spread(x):
    center = x.mean(axis=0)
    dist = np.linalg.norm(x - center, axis=1)
    return dist.mean()


def pso(w, x0, c1=1.4, c2=1.4, iters=10, seed=2, track=None):
    rng = np.random.default_rng(seed)
    x = x0.copy()
    v = np.zeros_like(x)

    p = x.copy()
    p_val = f(x)
    g = p[np.argmin(p_val)].copy()
    hist = [p_val.min()]

    for _ in range(iters):
        r1 = rng.random(x.shape)
        r2 = rng.random(x.shape)
        v = w * v + c1 * r1 * (p - x) + c2 * r2 * (g - x)
        x = x + v

        if track is not None:
            track.append(spread(x))

        val = f(x)
        better = val < p_val
        p[better] = x[better]
        p_val[better] = val[better]
        g = p[np.argmin(p_val)].copy()
        hist.append(p_val.min())

    return g, hist


def main():
    iters = 10
    x0 = init(20, 2)
    d0 = spread(x0)

    test = np.array([[0, 0], [2, 0], [4, 6]])
    print(f"spread: {spread(test):.2f}")
    print("center:", x0.mean(axis=0))
    print(f"D0: {d0:.2f}")

    _, ax_spread = plt.subplots()
    _, ax_best = plt.subplots()
    steps = range(iters + 1)

    for w in (0.4, 0.8):
        track = []
        g, hist = pso(w, x0, iters=iters, track=track)

        # track starts at iteration 1; prepend iteration 0.
        diversity = [d0] + track

        print(f"\nw = {w}")
        print(f"  D1, D2: {track[0]:.2f}, {track[1]:.2f}")
        print("  gbest:", g)
        print("  best f:", hist[-1])

        ax_spread.plot(steps, diversity, marker="o", label=f"w={w}")
        ax_best.semilogy(steps, hist, label=f"w={w}")

    ax_spread.set_title("Swarm spread")
    ax_spread.set_xlabel("Iteration")
    ax_spread.set_ylabel("Spread")
    ax_spread.set_xticks(steps)
    ax_spread.legend()
    ax_spread.grid(True)

    ax_best.set_title("Best objective value")
    ax_best.set_xlabel("Iteration")
    ax_best.set_ylabel("Best f")
    ax_best.set_xticks(steps)
    ax_best.legend()
    ax_best.grid(True)

    plt.show()


if __name__ == "__main__":
    main()

def test2D(x, y):
    return 20 + x**2 + y**2 - 10 * (
        np.cos(2 * np.pi * x) + np.cos(2 * np.pi * y)
    )

print(test2D(0, 0))
print(test2D(0.5, 1))
