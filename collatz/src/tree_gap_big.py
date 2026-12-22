#!/usr/bin/env python3
"""Two trees inside the 3n+1 map at large heights: reads the output of
    bin/win 1 K L windows seed file root
(the last argument marks the members whose orbit passes through the odd number root) and prints,
with true fates, the means over the windows of [Delta]_+/L, [-Delta]_+/L and
|Delta - 2 (Ev - O)|/L, where G is the set of the integers whose orbit passes through root,
Delta = #(G in D) + #(G in 2D) - #(G in 3D), and Ev, O count the members of G among the even
and the odd members of 2D (Corollary 50 of notes/window-mixing.md); then the proportion of
windows divided between G and the rest, the density of G in D, and sqrt(K) * mean |Delta|/L.
usage: tree_gap_big.py file [file ...]"""
import math, sys

def flagged(part):
    return sum(int(c) for key, c in (t.split(':') for t in part.split()) if int(key) >= 500000)

for name in sys.argv[1:]:
    K = L = None; n = 0; sp = sm = se = mix = den = 0.0
    for line in open(name):
        if line.startswith('#'):
            f = dict(t.split('=') for t in line[1:].split()); K, L = int(f['K']), int(f['L']); continue
        d, d2, d3 = line.split('|')
        gD, g2, g3 = flagged(d), flagged(d2), flagged(d3)
        delta = gD + g2 - g3; e = 2 * (gD - (g2 - gD))
        n += 1
        if delta > 0: sp += delta / L
        else: sm += -delta / L
        se += abs(delta - e) / L
        mix += (0 < gD + g2 + g3 < 6 * L)
        den += gD / L
    print("K %6d  L %5d  windows %7d   %.6f  %.6f  %.6f   divided %.4f   density %.4f   sqrt(K) mean|Delta|/L %.4f"
          % (K, L, n, sp / n, sm / n, se / n, mix / n, den / n, math.sqrt(K) * (sp + sm) / n))
