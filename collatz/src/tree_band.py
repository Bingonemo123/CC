#!/usr/bin/env python3
"""Two trees inside the 3n+1 map: the three-count with true fates by window length, over all
windows and inside a band.  Reads files written by
    bin/win 1 K L windows seed file root
(G = the integers whose orbit passes through the odd number root) and prints, for each file,
sqrt(K) * mean |Delta_G|/L over all windows with its standard error, and for the bands
[0.4, 0.6] and [0.49, 0.51] of the proportion of G in D the proportion of the windows in the
band and sqrt(K) times the means of 1[band] [Delta_G]_+/L and 1[band] [-Delta_G]_+/L.
Delta_G = #(G in D) + #(G in 2D) - #(G in 3D)  (Corollary 50 of notes/window-mixing.md).
usage: tree_band.py file [file ...]"""
import math, sys

def flagged(part):
    return sum(int(c) for key, c in (t.split(':') for t in part.split()) if int(key) >= 500000)

BANDS = ((0.4, 0.6), (0.49, 0.51))
if len(sys.argv) < 2:
    sys.exit(__doc__)
print("     K      L  windows   sqrt(K) mean|Delta|/L (se)   in [0.4,0.6]  sqrt(K) E+  E-     in [0.49,0.51]  sqrt(K) E+  E-")
for name in sys.argv[1:]:
    K = L = None; n = 0; sa = sq = 0.0
    bp = [0.0, 0.0]; bm = [0.0, 0.0]; inb = [0, 0]
    for line in open(name):
        if line.startswith('#'):
            f = dict(t.split('=') for t in line[1:].split()); K, L = int(f['K']), int(f['L']); continue
        d, d2, d3 = line.split('|')
        gD, g2, g3 = flagged(d), flagged(d2), flagged(d3)
        delta = gD + g2 - g3
        n += 1; a = abs(delta) / L; sa += a; sq += a * a
        for j, (lo, hi) in enumerate(BANDS):
            if lo <= gD / L <= hi:
                inb[j] += 1
                if delta > 0: bp[j] += delta / L
                else: bm[j] += -delta / L
    m = sa / n; se = math.sqrt(max(sq / n - m * m, 0.0) / n); r = math.sqrt(K)
    print("%6d %6d %8d   %.3f (%.3f)               %.4f        %.3f   %.3f    %.5f         %.4f  %.4f"
          % (K, L, n, r * m, r * se, inb[0] / n, r * bp[0] / n, r * bm[0] / n, inb[1] / n, r * bp[1] / n, r * bm[1] / n))
