#!/usr/bin/env python3
"""Proposition 49 of notes/window-mixing.md on real windows.

For D = [x, x + L), L = 2^l, compares  C_R(D) + C_R(2D) - C_S(3D)  with
2 (Ev_R - O_R) - 3 (O_{S+1} - O_R),  where Ev_T and O_T count the members of 2D with at most
T odd steps among its even and its odd members.  Prints, for heights of 20 to 160 binary
digits and l = 6 ... 12, the largest and the mean of |difference| / L over six random windows,
the budgets R from 40 below to 40 above the median count in steps of 4, and S - R = 0, 2, 8, 30;
and the largest of |C_S(3D) - 3 O_{S+1}| / L over the budgets within 60 of the median.
usage: three_counts.py [seed]"""
import bisect, random, sys

def r(n):
    c = 0
    while n != 1:
        if n & 1: n = 3 * n + 1; c += 1
        else: n >>= 1
    return c

def window(x, L):
    rD = sorted(r(n) for n in range(x, x + L))
    r2 = [r(n) for n in range(2 * x, 2 * x + 2 * L)]
    r3 = sorted(r(n) for n in range(3 * x, 3 * x + 3 * L))
    ev, od = sorted(r2[0::2]), sorted(r2[1::2])
    assert ev == rD                                   # r(2n) = r(n)
    return ev, od, r3

def differences(ev, od, r3, L):
    le = bisect.bisect_right
    med = ev[L // 2]
    out = []
    for R in range(med - 40, med + 41, 4):
        for dS in (0, 2, 8, 30):
            S = R + dS
            lhs = 2 * le(ev, R) + le(od, R) - le(r3, S)
            rhs = 2 * (le(ev, R) - le(od, R)) - 3 * (le(od, S + 1) - le(od, R))
            out.append(abs(lhs - rhs) / L)
    star = max(abs(le(r3, S) - 3 * le(od, S + 1)) / L for S in range(med - 60, med + 61))
    return out, star

if __name__ == '__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    print("digits   l   largest    mean   largest of |C_S(3D) - 3 O_(S+1)|/L   2^(-l/2)")
    for bits in (20, 40, 80, 160):
        for l in (6, 8, 10, 12):
            L = 1 << l; worst = 0.0; tot = 0.0; cnt = 0; wstar = 0.0
            for _ in range(6):
                x = random.getrandbits(bits) | (1 << (bits - 1))
                d, star = differences(*window(x, L), L)
                worst = max(worst, max(d)); tot += sum(d); cnt += len(d); wstar = max(wstar, star)
            print("%6d %3d   %.4f   %.4f   %.4f   %.4f" % (bits, l, worst, tot / cnt, wstar, 2 ** (-l / 2)))
