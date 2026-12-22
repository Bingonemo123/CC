#!/usr/bin/env python3
"""octave.py - how often an orbit visits an octave [y, 2y), by residue class modulo 9 (Theorem 54 and
Corollary 55 of notes/window-mixing.md).

Random odd starts of `bits` binary digits are followed to 1.  For the octave [2^lam, 2^(lam+1)) it prints
  - the mean number of odd points of the orbit in the octave, by residue modulo 9, against
    pi_2(r)/delta, where pi_2 is the law of the Syracuse random variable modulo 9;
  - the same for the points at which the orbit arrives by a step of valuation >= 2 and >= 3, against
    (1/delta) P(F_2(b) = r mod 9, b_2 >= v0);
  - the mean number of all points of the orbit of n -> n/2, (3n+1)/2 in the octave, against 2 pi_2(r)/delta;
  - the mean number of odd points in the octave before the orbit first falls below 2^lam.
Theorem 54 states that the first and the third mean are at least the model values, up to o(1) as lam
grows; its proof gives the same for the second, term by term.  That they are not larger is measured
here and not proved (for counts cut off at a fixed number it is equivalent to: almost no orbit is
unbounded, Corollary 59).

usage: octave.py [starts, default 100000] [seed, default 1]"""
import math, random, sys
from fractions import Fraction as Fr
ns = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
dl = 2 - math.log2(3)
# exact joint law of (F_2(b) mod 9, min(b_2, 4)) for b = Geom(2)^2: 2 has order 6 modulo 9
law = {}
for j in range(1, 7):                                # b_1 = j modulo 6, probability 2^-j / (1 - 2^-6)
    pj = Fr(1, 2 ** j) / (1 - Fr(1, 64))
    for c in range(1, 80):
        x = (1 + 3 * pow(pow(2, j, 9), -1, 9)) * pow(pow(2, c, 9), -1, 9) % 9
        law[(x, min(c, 4))] = law.get((x, min(c, 4)), Fr(0)) + pj * Fr(1, 2 ** c)
cls = (1, 2, 4, 5, 7, 8)
pi2 = {r: float(sum(law.get((r, v), 0) for v in range(1, 5))) for r in cls}
for lam, bits in ((20, 80), (30, 100), (45, 130)):
    y = 1 << lam; odd = {}; allp = {r: 0 for r in cls}; first = 0
    for _ in range(ns):
        N = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        below = False
        while N > 1:
            M = 3 * N + 1; v = (M & -M).bit_length() - 1
            for i in range(1, v + 1):
                P = M >> i
                if y <= P < 2 * y: allp[P % 9] += 1
            N = M >> v
            if N < y: below = True
            if y <= N < 2 * y:
                odd[(N % 9, min(v, 4))] = odd.get((N % 9, min(v, 4)), 0) + 1
                if not below: first += 1
    tot = sum(odd.values()) / ns
    print("octave [2^%d, 2^%d), %d starts of %d binary digits" % (lam, lam + 1, ns, bits))
    print("   odd points per start %.4f (1/delta = %.4f); all points %.4f (2/delta = %.4f); odd points before the first fall below 2^%d: %.4f"
          % (tot, 1 / dl, sum(allp.values()) / ns, 2 / dl, lam, first / ns))
    print("   class modulo 9:              " + "  ".join("%6d" % r for r in cls))
    for v0 in (1, 2, 3):
        print("   odd, valuation >= %d:         " % v0 + "  ".join("%.4f" % (sum(odd.get((r, v), 0) for v in range(v0, 5)) / ns) for r in cls))
        print("   (1/delta) P(r, b_2 >= %d):    " % v0 + "  ".join("%.4f" % (float(sum(law.get((r, v), 0) for v in range(v0, 5))) / dl) for r in cls))
    print("   all points:                  " + "  ".join("%.4f" % (allp[r] / ns) for r in cls))
    print("   2 pi_2(r)/delta:             " + "  ".join("%.4f" % (2 * pi2[r] / dl) for r in cls))
