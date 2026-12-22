#!/usr/bin/env python3
"""Point masses of the Syracuse random variables (Proposition 51 of notes/window-mixing.md): prints
3^n P(Syrac(Z/3^n) = a mod 3^n) for n up to a given size and several a, in floating point, and compares them for
a = 5, 7 and n <= 4 with the sum of 3^n 2^-v over the members of level n of the tree of a.
usage: syracuse_atoms.py [largest n, default 10]"""
# P_n(x) = P(Syrac(Z/3^n) = x):  P_n(x) = sum over a >= 1 with 2^a x = 1 mod 3 of 2^-a P_{n-1}((2^a x - 1)/3 mod 3^(n-1)).
import numpy as np, math, sys
def atoms(nmax):
    P = np.array([1.0]); out = []
    for n in range(1, nmax + 1):
        m = 3 ** n; mp = 3 ** (n - 1); per = 2 * mp          # order of 2 mod 3^n
        x = np.arange(m, dtype=np.int64)
        Pn = np.zeros(m)
        pw = 1
        for a in range(1, per + 1):
            pw = (pw * 2) % m
            y = (pw * x - 1) % m
            ok = (y % 3 == 0)
            w = 2.0 ** -a / (1 - 2.0 ** -per) if a < 1000 else 0.0   # a, a + per, a + 2 per, ...
            Pn[ok] += w * P[(y[ok] // 3) % mp]
        P = Pn; out.append(P.copy())
    return out
A = atoms(int(sys.argv[1]) if len(sys.argv) > 1 else 10)   # n = 11 takes about six minutes
for n, P in enumerate(A, 1):
    print(n, "sum %.6f" % P.sum(), " ".join("A_n(%d) = %.5f" % (a, 3 ** n * P[a % 3 ** n]) for a in (1, 5, 7, 11, 13, 17, 85)))
# tree side for a = 5 and 7: sum over N with Syr^n(N) = a of 3^n 2^-|a|, truncated at N < 2^60
def tree(a, n, cap=2 ** 70):
    lev = [(a, 0)]
    for _ in range(n):
        nxt = []
        for M, t in lev:
            if M % 3 == 0: continue
            k = 1 if M % 3 == 2 else 2
            while True:
                N = (2 ** k * M - 1) // 3
                if N > cap: break
                if N != a: nxt.append((N, t + k))
                k += 2
        lev = nxt
    return sum(3.0 ** n * 2.0 ** -t for N, t in lev), sum(1.0 / N for N, t in lev)
for a in (5, 7):
    for n in (1, 2, 3, 4):
        s, w = tree(a, n)
        print("a = %d, n = %d: tree sum of 3^n 2^-|a| = %.5f (atoms: %.5f);  a * W_n = %.5f" % (a, n, s, 3 ** n * A[n - 1][a % 3 ** n], a * w))
