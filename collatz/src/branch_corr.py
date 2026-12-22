#!/usr/bin/env python3
"""Dependence between the two feeds of a branch point (notes/first-passage.md, last section).

    branch_corr.py K kY

All starts in [2^K, 2^(K+1)) are followed to their first passage below Y = 2^kY; A(w) is the
number of starts whose path contains w.  For z = 2 mod 3 the value z is entered from 2z and
from z' = (2z-1)/3.  With u = z A(2z)/X and v = z A(z')/X, prints for each octave above Y the
means of u and v, the ratio E[uv]/(E[u]E[v]) (1 would be no dependence), and the same three
means separately for z = 2, 5, 8 mod 9.  Pure Python: K = 20 takes about two minutes.
"""
import sys
from collections import defaultdict

K = int(sys.argv[1]); kY = int(sys.argv[2])
X = 1 << K; Y = 1 << kY
A = defaultdict(int)
for n in range(X, 2 * X):
    x = n
    while x >= Y:
        A[x] += 1
        x = (3 * x + 1) // 2 if x & 1 else x // 2
print("# K=%d kY=%d" % (K, kY))
print("# octave  E[u]  E[v]  E[uv]/(E[u]E[v])   [E[u] E[v] E[uv]] for z mod 9 = 2, 5, 8")
for a in range(1, K - kY - 2):
    lo = Y << a; hi = 2 * lo
    st = [[0, 0.0, 0.0, 0.0] for _ in range(3)]
    for z in range(lo + (2 - lo) % 3, hi, 3):
        u = z * A.get(2 * z, 0) / X
        v = z * A.get((2 * z - 1) // 3, 0) / X
        s = st[((z % 9) - 2) // 3]
        s[0] += 1; s[1] += u; s[2] += v; s[3] += u * v
    n = sum(s[0] for s in st)
    eu = sum(s[1] for s in st) / n; ev = sum(s[2] for s in st) / n; euv = sum(s[3] for s in st) / n
    print("%2d  %6.3f %6.3f  %6.3f   " % (a, eu, ev, euv / (eu * ev))
          + " ".join("[%5.2f %5.2f %6.2f]" % (s[1] / s[0], s[2] / s[0], s[3] / s[0]) for s in st))
