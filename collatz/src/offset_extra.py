# offset_extra.py - Osc_{m,n+e} of the law of X_n modulo 3^(n+e) (Theorem 36 of notes/window-mixing.md).
# Floating point, valuations cut at 64.  Prints Osc_{n,n+e} and Osc_{n/2,n+e} for e = 1, 2, 3.
import numpy as np, sys
def law(n, e):
    N = e; p = np.zeros(3 ** e); p[0] = 1.0            # X_0 = 0 modulo 3^e
    for k in range(1, n + 1):
        N = k + e; mod = 3 ** N
        new = np.zeros(mod)
        x = np.arange(3 ** (N - 1), dtype=np.int64)
        base = (1 + 3 * x) % mod
        inv2 = pow(2, -1, mod); f = 1
        for a in range(1, 65):
            f = (f * inv2) % mod
            np.add.at(new, (base * f) % mod, p * 2.0 ** -a)
        p = new / new.sum()
    return p
def osc(p, m, N):
    q = p.reshape(3 ** (N - m), 3 ** m)                # index = hi * 3^m + lo
    return np.abs(q - q.mean(axis=0, keepdims=True)).sum()
for e in (1, 2, 3):
    row = []
    for n in range(2, 13 - e):
        p = law(n, e); N = n + e
        row.append("%d: %.4f/%.4f" % (n, osc(p, n, N), osc(p, max(1, n // 2), N)))
    print("e=%d  n: Osc_{n,n+e} / Osc_{n/2,n+e}   " % e + "  ".join(row))
