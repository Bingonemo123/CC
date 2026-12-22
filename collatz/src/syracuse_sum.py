#!/usr/bin/env python3
"""Syracuse residues modulo 3^n with the sum of the valuations fixed.

    syracuse_sum.py [nmax=12]

c_n(x, s) = number of (a_1, ..., a_n), a_i >= 1, a_1 + ... + a_n = s, whose Syracuse residue
2^(-a_n)(1 + 3 * 2^(-a_{n-1})(1 + ...)) modulo 3^n equals x.  Summing c_n(x, s) 2^-s over s
gives the law of syracuse_mix.py; fixing s is what a start drawn uniformly from one dyadic
block sees, because the sizes of start and landing point fix the number of halvings.

For each n and for s = 2n (the typical sum) and s = 2n +- n/2, prints the L1 distance between
the conditional law and the law with the same residue modulo 3^m and uniform higher digits,
for m = n-1, n-2, n-4, next to the same distances without conditioning.
"""
import sys
from math import comb
import numpy as np

nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12


def pow2_table(mod, order):
    t = np.ones(1, dtype=np.int64)
    step = 2 % mod
    while len(t) < order:
        t = np.concatenate([t, (t * step) % mod])
        step = (step * step) % mod
    return t[:order]


def osc(mu, n, m):
    q = 3 ** m
    marg = mu.reshape(3 ** (n - m), q).sum(axis=0)
    return float(np.abs(mu.reshape(3 ** (n - m), q) - marg / 3 ** (n - m)).sum())


S = 3 * nmax + 8                             # sums above S are dropped at every level
c = np.zeros((S + 1, 1)); c[0, 0] = 1.0      # level 0: c[s][x], only s = 0, x = 0
print("#  n    s   sequences/3^n   Osc(n-1,n)  Osc(n-2,n)  Osc(n-4,n)    (s = all: geometric weights)")
for n in range(1, nmax + 1):
    mod = 3 ** n; order = 2 * 3 ** (n - 1)
    p2 = pow2_table(mod, order)
    one = (p2 % 3) == 1
    idx = (p2[one] - 1) // 3
    new = np.zeros((S + 1, mod))
    R = np.zeros(order)                       # R_s in log coordinates
    for s in range(1, S + 1):
        G = np.zeros(order)
        G[one] = c[s - 1][idx]
        R = np.roll(G + R, -1)
        new[s][p2] = R
    c = new
    if n < 5:
        continue
    rows = []
    for s in (2 * n - n // 2, 2 * n, 2 * n + n // 2):
        tot = c[s].sum()
        assert abs(tot - comb(s - 1, n - 1)) < 1e-6 * tot
        mu = c[s] / tot
        rows.append((str(s), tot / mod, [osc(mu, n, n - j) for j in (1, 2, 4)]))
    w = 0.5 ** np.arange(S + 1)
    mu = (c * w[:, None]).sum(axis=0); mu /= mu.sum()
    rows.append(("all", float('nan'), [osc(mu, n, n - j) for j in (1, 2, 4)]))
    for name, per, o in rows:
        print("%4d  %4s  %12.2f   %9.4f  %9.4f  %9.4f" % (n, name, per, o[0], o[1], o[2]))
