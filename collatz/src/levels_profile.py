#!/usr/bin/env python3
"""levels_profile.py - the proportion g_j(Lambda) of a block with exactly j odd steps, sampled directly,
against the main term phi_j(Lambda) Psi(frac(Lambda + j theta)) of Theorem 47 (notes/window-mixing.md).

Runs `bin/levels profile n` (Lambda uniform on [0, 126), N uniform among the odd integers of
[2^Lambda, 2^(Lambda+1))), reads the measured Psi from results/levels_psi.tsv, and prints for the levels
j = 40, 60, ..., 160: the integral of g_j, the mean and the variance of Lambda on the level, the L^1
distance from the main term divided by the integral (bins of width 1/8, and unit bins), and the same with
the normal density centred at j delta + c.  Also the two terms of the constant c(1) of the note.
Writes results/levels_profile.tsv.

usage: levels_profile.py [samples, default 400000000] [c, default 3.6]"""
import math, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
res = os.path.join(here, '..', 'results')
ns = int(sys.argv[1]) if len(sys.argv) > 1 else 400000000
cshift = float(sys.argv[2]) if len(sys.argv) > 2 else 3.6
th = math.log2(3); dl = 2 - th; NB = 128
grid = [float(l.split()[3]) for l in open(os.path.join(res, 'levels_psi.tsv')) if not l.startswith('#')]
def Psi(u):
    x = (u % 1.0) * NB; i = int(x) % NB; f = x - int(x)
    return dl * ((1 - f) * grid[i] + f * grid[(i + 1) % NB])
out = subprocess.run([os.path.join(here, '..', 'bin', 'levels'), 'profile', str(ns)], capture_output=True, text=True, check=True).stdout
print(out.splitlines()[0])
summ = {}; hist = {}
for line in out.splitlines():
    if line.startswith('#'): continue
    a = line.split()
    if a[0] == 'h': hist[int(a[1])] = [float(x) for x in a[2:]]
    else: summ[int(a[0])] = (float(a[1]), int(a[2]), float(a[3]), float(a[4]))
f = open(os.path.join(res, 'levels_profile.tsv'), 'w')
f.write("# root 1, %d samples: level j, integral of g_j, mean of Lambda on the level minus j delta, variance minus 2j, L1 distance from phi_j Psi over the integral (bins 1/8), the same on unit bins, the same with the centre at j delta + %.1f (bins 1/8)\n" % (ns, cshift))
print("  j   int g_j   mean - j delta   variance - 2j   L1/int (bins 1/8)   L1/int (unit bins)   L1/int, centre j delta + %.1f" % cshift)
for j in sorted(hist):
    if j < 40 or j > 160: continue
    I, c, mean, var = summ[j]; h = hist[j]
    def main(Lam, shift=0.0): return math.exp(-(Lam - shift - j * dl) ** 2 / (4 * j)) / math.sqrt(4 * math.pi * j) * Psi(Lam + j * th)
    l8 = l8s = l1 = 0.0
    for u in range(126):
        tot = totm = 0.0
        for b in range(8):
            m = sum(main(u + (b + (s + 0.5) / 16) / 8) for s in range(16)) / 16
            ms = sum(main(u + (b + (s + 0.5) / 16) / 8, cshift) for s in range(16)) / 16
            l8 += abs(h[u * 8 + b] - m) / 8; l8s += abs(h[u * 8 + b] - ms) / 8; tot += h[u * 8 + b] / 8; totm += m / 8
        l1 += abs(tot - totm)
    print("%3d   %.4f   %+.2f   %+.1f   %.3f   %.3f   %.3f" % (j, I, mean - j * dl, var - 2 * j, l8 / I, l1 / I, l8s / I))
    f.write("%d\t%.4f\t%.2f\t%.1f\t%.3f\t%.3f\t%.3f\n" % (j, I, mean - j * dl, var - 2 * j, l8 / I, l1 / I, l8s / I))
f.close()
print("mean of Lambda minus j delta at j = 100, 110, ..., 150:", " ".join("%.2f" % (summ[j][2] - j * dl) for j in range(100, 151, 10)))
# the constant c(1): the level 0 has the integral 1 (N = 1 lies in I_Lambda for -1 < Lambda <= 0, outside the sampled range)
first = 1.0 - dl + sum(summ[j][0] - dl for j in range(1, 161) if j in summ)
print("c(1) = sum_{j <= 160} (int g_j - delta) + (1/delta - delta/2) = %.2f + %.2f = %.2f" % (first, 1 / dl - dl / 2, first + 1 / dl - dl / 2))
