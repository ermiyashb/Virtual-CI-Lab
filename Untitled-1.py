import numpy as np 
import matplotlib.pyplot as plt   

def f(x):
    return np.sum(x**2, axis=1)

def init(n, dim, seed=1):
    return np.random.default_rng(seed).uniform(-10, 10, (n, dim))

def pso(w, x0, c1=1.4, c2=1.4, iters=50, seed=2):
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
        v = w*v + c1*r1*(p - x) + c2*r2*(g - x)
        x = x + v

        val = f(x)
        better = val < p_val
        p[better] = x[better]
        p_val[better] = val[better]
        g = p[np.argmin(p_val)].copy()
        hist.append(p_val.min())
    return g, hist


x0 = init(20, 2)

for w in (0.4, 0.8):
    g, hist = pso(w, x0)
    print(w, g, hist[-1])
    plt.semilogy(hist, label=f"w={w}")

plt.xlabel("iteration")
plt.ylabel("best f")
plt.legend()
plt.grid()
plt.show()