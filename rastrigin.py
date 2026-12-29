import numpy as np

LOWER, UPPER = -5.12, 5.12


def f(x):
    return np.sum(x**2 + 10 * (1 - np.cos(2 * np.pi * x)), axis=1)


def apply_bounds(x, v):
    crossed = (x < LOWER) | (x > UPPER)
    return np.clip(x, LOWER, UPPER), np.where(crossed, 0.0, v), crossed


def check_pso_bounds(w, x0, c1=1.4, c2=1.4, iters=10, seed=2):
    rng = np.random.default_rng(seed)
    x = x0.copy()
    v = np.zeros_like(x)
    p = x.copy()
    p_val = f(p)
    g = p[np.argmin(p_val)].copy()

    x_min, x_max = x.min(), x.max()
    crossed_any = False

    for _ in range(iters):
        r1 = rng.random(x.shape)
        r2 = rng.random(x.shape)
        v = w * v + c1 * r1 * (p - x) + c2 * r2 * (g - x)
        x, v, crossed = apply_bounds(x + v, v)

        crossed_any |= crossed.any()
        x_min = min(x_min, x.min())
        x_max = max(x_max, x.max())

        val = f(x)
        better = val < p_val
        p[better] = x[better]
        p_val[better] = val[better]
        g = p[np.argmin(p_val)].copy()

    assert LOWER <= x_min <= x_max <= UPPER
    return x_min, x_max, crossed_any


def test_forced_crossing():
    x = np.array([[5.3, 2.0], [1.0, -5.4]])
    v = np.array([[0.3, 0.2], [-0.2, -0.4]])
    x, v, crossed = apply_bounds(x, v)

    np.testing.assert_array_equal(crossed, [[True, False], [False, True]])
    np.testing.assert_array_equal(x, [[UPPER, 2.0], [1.0, LOWER]])
    np.testing.assert_array_equal(v, [[0.0, 0.2], [-0.2, 0.0]])


def main():
    x0 = np.random.default_rng(1).uniform(LOWER, UPPER, (20, 2))
    crossed_any = False

    for w in (0.4, 0.8):
        x_min, x_max, crossed = check_pso_bounds(w, x0)
        crossed_any |= crossed
        print(f"w = {w}: min = {x_min}, max = {x_max}")

    if not crossed_any:
        test_forced_crossing()


if __name__ == "__main__":
    main()
