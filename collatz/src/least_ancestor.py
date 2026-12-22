#!/usr/bin/env python3
"""The density of a tree against its least ancestor (Corollaries 65, 66 of notes/window-mixing.md).

    least_ancestor.py COUNTS... ANCESTORS Y M_PER_FILE [--rho=K1,K2,...]

COUNTS are outputs of `tree_mass L Y M seed` (each with M_PER_FILE starts), ANCESTORS the
output of `least_ancestor Y`. For the odd a in [2^Y, 2^(Y+1)) it prints

* the sum of the estimated d(P(a)) (the mean number of odd orbit points in the octave) and
  the mean of a d(P(a)) over the a prime to 3;
* by ranges of the least ancestor m(a), and by ranges of log2(a/m(a)), the mean, the median,
  the 99.9% quantile and the largest m(a) d(P(a)) over the a prime to 3, with the mean
  relative sampling error 1/sqrt(count) of a single estimate;
* the share of the sum of d(P(a)) carried by the a with a/m(a) > 2^t;
* the largest d(P(a)), with their least ancestors, and whether these are path records (odd b
  whose orbit has a larger point than the orbit of every smaller odd start);
* with --rho=K1,K2,..., the comparison of x = a d(P(a)) with the octave law's
  y = (3/ln(4/3)) rho_K(a) on the a prime to 3, rho_K = (2/3) 3^K P(Syrac(Z/3^K) = a mod 3^K)
  (src/syrac_density.py): the correlation of x and y, the relative difference
  sqrt(mean (x - y)^2 / mean x^2), and, by ranges of log2(a/m(a)), the mean of rho_K and the
  ratio mean x / mean rho_K (K = 16 takes seconds; K = 17 needs several GB of memory, and K = 18 does not fit in 15 GB).

Run as in the note (L = Y + 41 binary digits for the starts):
    gcc -O2 -o /tmp/tm src/tree_mass.c && gcc -O2 -o /tmp/la src/least_ancestor.c
    for s in 1 2 3 4; do /tmp/tm 60 20 25000000 $((s*7919)) > c$s.bin; done
    /tmp/la 20 > m20.bin
    python3 src/least_ancestor.py c1.bin c2.bin c3.bin c4.bin m20.bin 20 25000000
and for the higher octaves
    /tmp/tm 64 24 25000000 31337 > d1.bin; /tmp/tm 64 24 25000000 4242 > d2.bin
    /tmp/la 24 > m24.bin; python3 src/least_ancestor.py d1.bin d2.bin m24.bin 24 25000000
    /tmp/tm 68 28 25000000 777 > e1.bin; /tmp/tm 68 28 25000000 9001 > e2.bin
    /tmp/la 28 > m28.bin; python3 src/least_ancestor.py e1.bin e2.bin m28.bin 28 25000000
(the octave 2^28 needs about 1 GB of memory per sampler and 0.5 GB per output file).
"""
import sys
import numpy as np


def path_records(limit):
    """The odd b < limit whose orbit (odd points) climbs higher than that of every smaller odd b."""
    best, recs = 0, set()
    for b in range(1, limit, 2):
        n, mx = b, b
        while n >= b and n != 1:
            n = 3 * n + 1
            while not n & 1:
                n >>= 1
            mx = max(mx, n)
        if mx > best:
            best = mx
            recs.add(b)
    return recs


def table(rows, f, cnt, sel_all):
    print("                     units      mean   median   q99.9   largest   rel. error")
    for label, sel in rows:
        sel = sel & sel_all
        if sel.sum():
            g = f[sel]
            err = (1 / np.sqrt(np.maximum(cnt[sel], 1))).mean()
            print("  %-16s %9d   %7.2f  %7.2f  %7.2f  %7.2f     %.3f"
                  % (label, sel.sum(), g.mean(), np.median(g), np.quantile(g, 0.999), g.max(), err))


args = [x for x in sys.argv[1:] if not x.startswith("--rho=")]
rho_ks = [int(k) for x in sys.argv[1:] if x.startswith("--rho=") for k in x[6:].split(",")]
*cfiles, mfile, Y, Mper = args
Y, Mper = int(Y), float(Mper)
y = 1 << Y
cnt = sum(np.fromfile(f, dtype=np.uint32).astype(np.float64) for f in cfiles)
M = Mper * len(cfiles)
m = np.fromfile(mfile, dtype=np.uint32).astype(np.int64)
a = y + 2 * np.arange(y // 2, dtype=np.int64) + 1
unit = a % 3 != 0
mu = cnt / M
f = m * mu
r = np.log2(a / m)
tot = mu.sum()
print("starts: %d; sum of d(P(a)) over the odd a of the octave: %.4f (1/delta = 2.4094)" % (M, tot))
print("units: mean a d(P(a)) %.3f (3/ln(4/3) = 10.428), largest %.1f"
      % ((a * mu)[unit].mean(), (a * mu)[unit].max()))
print("units with m(a) = a: %d of %d" % ((unit & (m == a)).sum(), unit.sum()))

print("\nm(a) d(P(a)) over the units, by the least ancestor m(a):")
rows, lo = [], 1
while lo < 2 * y:
    rows.append(("m in [2^%d, 2^%d)" % (lo.bit_length() - 1, lo.bit_length() + 1), (m >= lo) & (m < 4 * lo)))
    lo *= 4
table(rows, f, cnt, unit)

print("\nm(a) d(P(a)) over the units, by log2(a/m(a)):")
edges = [0, 1, 2, 3, 4, 6, 8, 10, 12, 14]
rows = [("0 (m(a) = a)", m == a), ("(0, 1)", (m < a) & (r < 1))]
rows += [("[%d, %d)" % (lo, hi), (r >= lo) & (r < hi)) for lo, hi in zip(edges[1:-1], edges[2:])]
table(rows, f, cnt, unit)

print("\nshare of the sum of d(P(a)) on the a with a/m(a) > 2^t:")
print("  " + "  ".join("t=%d: %.4f" % (t, mu[(m < a) & (r > t)].sum() / tot) for t in [0, 1, 2, 3, 4, 6, 8, 10]))

top = np.argpartition(-mu, 12)[:12]
top = top[np.argsort(-mu[top])]
recs = path_records(int(m[top].max()) + 2)
print("\nlargest d(P(a)) (least b with an orbit point >= 2^%d: %d):" % (Y, m.min()))
for i in top:
    print("  a = %10d  d = %.6f  a d = %8.1f  m(a) = %7d  m(a) d = %5.2f  path record: %s"
          % (a[i], mu[i], a[i] * mu[i], m[i], m[i] * mu[i], "yes" if m[i] in recs else "no"))
print("largest d(P(a)) times 2^(Y/2): %.3f; times the least m(a): %.2f"
      % (mu[top[0]] * 2 ** (Y / 2), mu[top[0]] * m.min()))

if rho_ks:
    sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
    from syrac_density import next_level
    law, k = np.array([1.0]), 0
    x = (a * mu)[unit]
    rr = r[unit]
    classes = [("0 (m(a) = a)", (m == a)[unit]), ("(0, 1)", ((m < a) & (r < 1))[unit])]
    classes += [("[%d, %d)" % (lo, hi), (rr >= lo) & (rr < hi)) for lo, hi in [(1, 2), (2, 4), (4, 8)]]
    print("\ncomparison with the octave law (3/ln(4/3)) rho_K(a), on the units:")
    for K in sorted(rho_ks):
        while k < K:
            k += 1
            law = next_level(law, k)
        rho = (2 / 3) * 3 ** K * law[a[unit] % 3 ** K]
        y_ = 3 / np.log(4 / 3) * rho
        print("  K = %2d: correlation %.3f, relative difference %.3f; by log2(a/m(a)): %s"
              % (K, np.corrcoef(x, y_)[0, 1], np.sqrt(((x - y_) ** 2).mean() / (x ** 2).mean()),
                 ", ".join("%s mean rho %.3f, ratio %.2f" % (lab, rho[s_].mean(), x[s_].mean() / rho[s_].mean())
                           for lab, s_ in classes if s_.sum())))
