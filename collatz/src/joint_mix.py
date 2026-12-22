#!/usr/bin/env python3
"""joint_mix.py - the Syracuse offset modulo 3^n jointly with the sum of the valuations.

    joint_mix.py [nmax=11]

For a_1, ..., a_n independent with P(a = k) = 2^-k the offset is
    F_n(a) = sum_{m=1}^{n} 3^(n-m) 2^-(a_m + ... + a_n)   modulo 3^n.
The joint law of (F_n mod 3^n, a_1 + ... + a_n) is computed exactly (up to a truncation of
each a at 48, total mass lost below 1e-12) from  F_{n+1} = (3 F_n + 1) / 2^a.

Printed for each n: the oscillation of the law of F_n between the scales 3^m and 3^n,
    Osc_{m,n} = sum_Y | c_Y - 3^(m-n) sum_{Y' = Y mod 3^m} c_Y' |,
for the unconditioned law, and for the law conditioned on the sum being t, for the values
t = 2n - 2, 2n, 2n + 2 (divided by the probability of that sum).  Theorem 20 of
notes/window-mixing.md says that the conditioned oscillation is small when m is large; this
is its content at sizes that can be computed.
"""
import sys
import numpy as np

def osc(c, m, n):
    # c: array over Z/3^n ; average over cosets of 3^m
    q = 3 ** m
    idx = np.arange(3 ** n) % q
    avg = np.bincount(idx, weights=c, minlength=q) / 3 ** (n - m)
    return np.abs(c - avg[idx]).sum()

def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    AMAX = 48
    T = 4 * nmax + 40
    cur = np.zeros((1, T)); cur[0, 0] = 1.0        # n = 0: residue 0 mod 1, sum 0
    print("  n   m   unconditioned    sum=2n-2   sum=2n    sum=2n+2")
    for n in range(1, nmax + 1):
        q = 3 ** n
        new = np.zeros((q, T))
        Y = np.arange(3 ** (n - 1), dtype=np.int64)
        base = (3 * Y + 1) % q
        inv2 = pow(2, -1, q)
        mult = 1
        for a in range(1, AMAX + 1):
            mult = mult * inv2 % q
            idx = base * mult % q                  # injective in Y for fixed a
            if a < T:
                new[idx, a:] += cur[:, :T - a] * 2.0 ** (-a)
        cur = new
        tot = cur.sum(axis=1)
        if n >= 3:
            for m in sorted(set([n - 1, n - 2, max(1, n - 4), max(1, n // 2)]), reverse=True):
                row = ["%3d %3d   %.4f       " % (n, m, osc(tot, m, n))]
                for t in (2 * n - 2, 2 * n, 2 * n + 2):
                    col = cur[:, t]; p = col.sum()
                    row.append("  %.4f  " % (osc(col, m, n) / p))
                print("".join(row))
        sys.stdout.flush()

if __name__ == "__main__":
    main()
