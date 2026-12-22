#!/usr/bin/env python3
"""Exact law of the Syracuse variable modulo 3^n, and how well it mixes at fine scales.

    syracuse_mix.py [nmax=13]

x_0 = 0 and x_n = 2^(-a) (1 + 3 x_{n-1}) mod 3^n with a geometric, P(a) = 2^-a, a >= 1.
This is the residue modulo 3^n of the value reached after n odd steps (valuations
a_n, ..., a_1 read backwards): Tao's Syrac(Z/3^n).  The law f_n is computed exactly (double
precision) through the discrete logarithm to base 2, where the geometric average is a
convolution.  Printed for each n:

    3^n max f_n                      largest density with respect to uniform
    3^n sum f_n^2                    second moment of the density
    Osc(m, n) for several m          sum_y | f_n(y) - 3^(m-n) f_m(y mod 3^m) |,

the L1 distance between f_n and the law that has the same residue modulo 3^m and uniform
higher digits (Tao's Proposition 1.14 bounds it by any negative power of m).
"""
import sys
import numpy as np

nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 13


def pow2_table(mod, order):
    """2^k mod `mod` for k = 0 .. order-1, by doubling."""
    t = np.ones(1, dtype=np.int64)
    step = 2 % mod
    while len(t) < order:
        t = np.concatenate([t, (t * step) % mod])
        step = (step * step) % mod
    return t[:order]


f = [np.array([1.0])]                 # f_0 on Z/1
print("#  n   3^n max f   3^n sum f^2   Osc(m,n) for m = 1 .. n-1")
for n in range(1, nmax + 1):
    mod = 3 ** n
    order = 2 * 3 ** (n - 1)
    p2 = pow2_table(mod, order)
    prev = f[-1]
    # G[k] = density of 1 + 3 x_{n-1} at 2^k
    G = np.zeros(order)
    one = (p2 % 3) == 1
    G[one] = prev[(p2[one] - 1) // 3]
    # F[j] = sum_{a >= 1} 2^-a G[j + a]   (indices modulo the order; 60 terms are exact in double)
    F = np.zeros(order)
    w = 0.5
    for a in range(1, min(order, 64) + 1):
        F += w * np.roll(G, -a)
        w *= 0.5
    if order < 64:                    # short cycles: sum the geometric series exactly
        F = np.zeros(order)
        for a in range(1, order + 1):
            F += (0.5 ** a) / (1.0 - 0.5 ** order) * np.roll(G, -a)
    fn = np.zeros(mod)
    fn[p2] = F
    f.append(fn)
    osc = []
    for m in range(1, n):
        lift = f[m][np.arange(mod) % (3 ** m)] * (3.0 ** (m - n))
        osc.append(float(np.abs(fn - lift).sum()))
    print("%4d  %9.3f  %10.4f   %s" % (n, mod * fn.max(), mod * float((fn * fn).sum()),
                                      " ".join("%.4f" % v for v in osc)))
