#!/usr/bin/env python3
"""octave_share.py - visits to an octave [y, 2y) and the tree of the orbit (Theorem 62 of
notes/window-mixing.md).

Random odd starts are followed to 1.  G is the set of the starts whose orbit passes through a
given odd root (5, 7, 17, 85); g is the number of points of the orbit of n -> n/2, (3n+1)/2 in
the octave.  For each root and each cut-off M it prints the mean of 1[N in G] min(g, M), the
product of the proportion of G and the mean of min(g, M), and the difference in units of its
standard error.  By Theorem 62 (d), which uses the pair estimate proved in notes/pair-chain.md,
the two agree in the limit if the unbounded orbits have density 0 (otherwise they differ by at
most M times that density); it also prints the same for the number of odd points.

usage: octave_share.py [starts, default 100000] [seed, default 11]"""
import math, random, sys
ns = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 11)
dl = 2 - math.log2(3)
roots = (5, 7, 17, 85)
cuts = (1, 2, 4, 8, 10 ** 9)
for lam, bits in ((30, 100), (45, 130)):
    y = 1 << lam; y2 = 2 * y
    rows = []                                              # per start: (all points, odd points, set of roots met)
    for _ in range(ns):
        n = rnd.getrandbits(bits) | (1 << (bits - 1)) | 1
        g = go = 0; seen = 0
        while n > 1:
            if y <= n < y2:
                g += 1; go += n & 1
            if n < 128 and n in roots: seen |= 1 << roots.index(n)
            n = (3 * n + 1) >> 1 if n & 1 else n >> 1
        rows.append((g, go, seen))
    print("octave [2^%d, 2^%d), %d starts of %d binary digits: all points %.4f (2/delta = %.4f), odd points %.4f"
          % (lam, lam + 1, ns, bits, sum(r[0] for r in rows) / ns, 2 / dl, sum(r[1] for r in rows) / ns))
    for i, a in enumerate(roots):
        ind = [(r[2] >> i) & 1 for r in rows]; d = sum(ind) / ns
        out = []
        for which, name in ((0, "all"), (1, "odd")):
            for M in cuts:
                v = [min(r[which], M) for r in rows]; mv = sum(v) / ns
                # the statistic  mean(1_G v) - d mean(v)  is the covariance of 1_G and v
                cov = sum((ind[j] - d) * (v[j] - mv) for j in range(ns)) / ns
                sd = math.sqrt(sum(((ind[j] - d) * (v[j] - mv) - cov) ** 2 for j in range(ns)) / ns / ns)
                out.append("%s M=%s: %.4f against %.4f (%+.1f se)" % (name, "inf" if M > 10 ** 6 else M, cov + d * mv, d * mv, cov / sd if sd > 0 else 0.0))
        print("   through %2d: proportion %.4f" % (a, d))
        print("      " + "; ".join(out[:5]))
        print("      " + "; ".join(out[5:]))
