#!/usr/bin/env python3
"""The tables of the section "The levels of a tree" of notes/window-mixing.md.

Runs bin/levels (make first) and prints
  1. the reciprocal masses W_j of the levels: exact below 2^30, sampled from 2^30 to 2^126;
  2. the law of xi = frac(log2 N + r(N) log2 3) on high levels, and the profile Psi_*;
  3. the proportion of a dyadic block with exactly R odd steps against phi_R Psi_*;
  4. the same sums for the roots 5 and 7;  5. the left side of Lemma 45.
It also writes results/levels_W.tsv, results/levels_psi.tsv and results/levels_blocks.tsv
(the data of the two figures of the report).  About twelve minutes on four cores with the
default 4 * 10^8 samples.  usage: levels_report.py [samples]"""
import math, subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
exe = os.path.join(here, '..', 'bin', 'levels')
th = math.log2(3); dl = 2 - th; NB = 128
ns = int(sys.argv[1]) if len(sys.argv) > 1 else 400000000
def run(*a):
    out = subprocess.run([exe] + [str(x) for x in a], capture_output=True, text=True, check=True).stdout
    return [ln.split() for ln in out.splitlines() if not ln.startswith('#')]
low = {int(a[0]): [float(x) for x in a[1:]] for a in run('sum', 30, 400)}
head = subprocess.run([exe, 'sample', '30', '126', str(ns)], capture_output=True, text=True, check=True).stdout
print(head.splitlines()[0])
up = {int(a[0]): [float(x) for x in a[1:]] for a in (ln.split() for ln in head.splitlines() if not ln.startswith('#'))}
W = {}; se = {}
for j in range(0, 181):
    lo = low[j][0] if j in low else 0.0
    hi, c = (up[j][0], up[j][1]) if j in up else (0.0, 0)
    W[j] = lo + hi; se[j] = hi / math.sqrt(c) if c else 0.0
lim = math.log(4 / 3) / 2
res = os.path.join(here, '..', 'results')
with open(os.path.join(res, 'levels_W.tsv'), 'w') as f:
    f.write("# root 1: level j, part of W_j below 2^30 (exact), part from 2^30 to 2^126 (%d samples), W_j, standard error\n" % ns)
    for j in range(0, 161): f.write("%d\t%.7f\t%.7f\t%.7f\t%.7f\n" % (j, low[j][0] if j in low else 0.0, W[j] - (low[j][0] if j in low else 0.0), W[j], se[j]))
print("1. W_j (below 2^30 exactly, above by sampling); ln(4/3)/2 = %.6f" % lim)
for j in list(range(0, 13)) + list(range(16, 41, 4)) + list(range(50, 161, 10)):
    print("   j = %3d   below 2^30: %.6f   above: %.6f   W_j = %.6f   (standard error %.6f)" % (j, low[j][0], W[j] - low[j][0], W[j], se[j]))
for a, b in ((10, 39), (40, 69), (70, 99), (100, 129), (130, 150)):
    v = [W[j] for j in range(a, b + 1)]
    print("   levels %3d to %3d: mean %.5f, least %.5f, largest %.5f" % (a, b, sum(v) / len(v), min(v), max(v)))
# 2. the law of xi on the levels 110 to 140
mu = [0.0] * NB
for j in range(110, 141):
    for b in range(NB): mu[b] += (up[j][2 + b] / NB + low[j][4 + b]) / 31
print("2. mu on 32 bins of xi (mass per bin, levels 110 to 140); total %.5f, ln(4/3) = %.5f" % (sum(mu), math.log(4 / 3)))
print("   " + " ".join("%.4f" % sum(mu[4 * b:4 * b + 4]) for b in range(32)))
nz = [b for b in range(NB) if mu[b] > 1e-7]
print("   bins of width 1/128 that carry mass: " + ", ".join("%d" % b for b in nz))
def Psi(u): return sum(m * 2 ** (((b + 0.5) / NB - u) % 1.0) for b, m in enumerate(mu))
print("   Psi_*(u)/delta for u = 0, 0.05, ...: " + " ".join("%.3f" % (Psi(k / 20) / dl) for k in range(20)))
print("   its mean: %.4f" % (sum(Psi((k + 0.5) / 400) for k in range(400)) / 400 / dl))
with open(os.path.join(res, 'levels_psi.tsv'), 'w') as f:
    f.write("# root 1, levels 110 to 140: cell of xi (width 1/128), mass of mu in the cell; then u, Psi(u)/delta at the left end of the cell\n")
    for b in range(NB): f.write("%d\t%.7f\t%.5f\t%.5f\n" % (b, mu[b], b / NB, Psi(b / NB) / dl))
fb = open(os.path.join(res, 'levels_blocks.tsv'), 'w')
fb.write("# root 1: L, R, proportion of the odd integers of [2^L, 2^(L+1)) with exactly R odd steps, phi_R(L), frac(L + R theta), proportion/(delta phi_R), Psi/delta there\n")
# 3. blocks
for L in (26, 30, 32):
    g = {int(a[0]): float(a[1]) for a in run('block', L)}
    c = int(L / dl)
    print("3. block [2^%d, 2^%d): R, proportion with r = R, phi_R(L) Psi_*(frac(L + R theta)), ratio; proportion/(delta phi_R), Psi_*/delta" % (L, L + 1))
    for R in range(c - 8, c + 9):
        ph = math.exp(-(L - R * dl) ** 2 / (4 * R)) / math.sqrt(4 * math.pi * R); u = (L + R * th) % 1.0
        print("   %3d   %.6f   %.6f   %.3f     %.3f   %.3f" % (R, g.get(R, 0.0), ph * Psi(u), g.get(R, 0.0) / (ph * Psi(u)), g.get(R, 0.0) / ph / dl, Psi(u) / dl))
        fb.write("%d\t%d\t%.7f\t%.7f\t%.5f\t%.4f\t%.4f\n" % (L, R, g.get(R, 0.0), ph, u, g.get(R, 0.0) / ph / dl, Psi(u) / dl))
fb.close()
# 4. the trees of 5 and 7
print("4. the roots 5 and 7")
for a, d in ((5, "0.93772 to 0.93778"), (7, "0.1911 to 0.1914")):
    lo_ = {int(x[0]): float(x[1]) for x in run('sum', 30, 400, a)}
    out = subprocess.run([exe, 'sample', '30', '126', str(ns // 2), str(a)], capture_output=True, text=True, check=True).stdout
    up_ = {int(x[0]): float(x[1]) for x in (ln.split() for ln in out.splitlines() if not ln.startswith('#'))}
    Wa = {j: lo_.get(j, 0.0) + up_.get(j, 0.0) for j in range(0, 161)}
    print("   target %d: W_j for j = 0..6: %s" % (a, " ".join("%.5f" % Wa[j] for j in range(7))))
    for x, y in ((70, 99), (100, 129), (130, 150)):
        v = [Wa[j] for j in range(x, y + 1)]
        print("   target %d, levels %3d to %3d: mean %.5f, divided by ln(4/3)/2: %.5f   (weighted average of Theorem 32: %s)" % (a, x, y, sum(v) / len(v), sum(v) / len(v) / lim, d))
print("5. sum_j | g_j(L) - sum_a 2^-a g_(j-1)(L + theta - a) |")
for L in (8, 12, 16, 20, 24, 28):
    a = run('step', L)[0]
    print("   L = %2d   %.2e   times 2^(L/2): %.2f" % (L, float(a[1]), float(a[1]) * 2 ** (L / 2)))
