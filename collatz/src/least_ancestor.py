#!/usr/bin/env python3
"""The density of a tree against its least ancestor (Corollary 65 of notes/window-mixing.md).

    least_ancestor.py COUNTS... ANCESTORS Y M_PER_FILE

COUNTS are outputs of `tree_mass L Y M seed` (each with M_PER_FILE starts), ANCESTORS the
output of `least_ancestor Y`. Prints, for the odd a in [2^Y, 2^(Y+1)) prime to 3, the sum of
the estimated d(P(a)) (the mean number of odd orbit points in the octave), the mean of
a d(P(a)), the largest a d(P(a)), and, by ranges of the least ancestor m(a), the mean and
the largest m(a) d(P(a)); then the largest d(P(a)) with their least ancestors.

Run as in the note:
    gcc -O2 -o /tmp/tm src/tree_mass.c && gcc -O2 -o /tmp/la src/least_ancestor.c
    for s in 1 2 3 4; do /tmp/tm 60 20 25000000 $((s*7919)) > c$s.bin; done
    /tmp/la 20 > m20.bin
    python3 src/least_ancestor.py c1.bin c2.bin c3.bin c4.bin m20.bin 20 25000000
"""
import sys
import numpy as np

*cfiles, mfile, Y, Mper = sys.argv[1:]
Y, Mper = int(Y), float(Mper)
y = 1 << Y
cnt = sum(np.fromfile(f, dtype=np.uint32).astype(np.float64) for f in cfiles)
M = Mper * len(cfiles)
m = np.fromfile(mfile, dtype=np.uint32).astype(np.int64)
a = y + 2 * np.arange(y // 2, dtype=np.int64) + 1
unit = a % 3 != 0
mu = cnt / M
print("starts: %d; sum of d(P(a)) over the odd a of the octave: %.4f (1/delta = 2.4094)"
      % (M, mu.sum()))
print("units: mean a d(P(a)) %.3f (3/ln(4/3) = 10.428), largest %.1f"
      % ((a * mu)[unit].mean(), (a * mu)[unit].max()))
print("units with m(a) = a: %d of %d; share of sum d(P(a)) on the a with m(a) < a/2: %.3f"
      % ((unit & (m == a)).sum(), unit.sum(), mu[m < a // 2].sum() / mu.sum()))
print("\n  m(a) in            units   mean m(a) d(P(a))   largest m(a) d(P(a))")
lo = 1
while lo < 2 * y:
    sel = unit & (m >= lo) & (m < 4 * lo)
    if sel.sum():
        f = mu[sel] * m[sel]
        print("  [2^%2d, 2^%2d)  %9d   %10.2f          %10.2f"
              % (lo.bit_length() - 1, lo.bit_length() + 1, sel.sum(), f.mean(), f.max()))
    lo *= 4
print("\nlargest d(P(a)):")
for i in np.argsort(-mu)[:8]:
    print("  a = %8d  d = %.5f  a d = %7.1f  m(a) = %6d  m(a) d = %5.2f"
          % (a[i], mu[i], a[i] * mu[i], m[i], m[i] * mu[i]))
