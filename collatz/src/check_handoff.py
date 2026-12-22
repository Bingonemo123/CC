#!/usr/bin/env python3
"""Brute-force checks of the finite claims in the handoff (Sections 1, 2, 5)."""
import sys
from functools import lru_cache

INF = 10**9

def r(n, cap=100000):
    """odd steps before first visit to 1 (ordinary Collatz, heights unrestricted)."""
    c = 0
    while n != 1:
        if n & 1:
            n = 3 * n + 1; c += 1
        else:
            n >>= 1
        if c > cap: return INF
    return c

def f(R, n):
    return 1 if (R >= 0 and r(n) <= R) else 0

def C(R, a, b):
    return sum(f(R, n) for n in range(a, b))

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok &= bool(cond)

# Section 1 table: D=[8,10), 2D=[16,20), 3D=[24,30)
rows = {1: (1, 1, 0, 2), 2: (1, 1, 2, 0), 3: (1, 2, 2, 1)}
for R, (hD, h2, h3, sf) in rows.items():
    got = (C(R, 8, 10), C(R, 16, 20), C(R, 24, 30))
    check(f"S1 table budget {R}: {got}", got == (hD, h2, h3) and max(got[0] + got[1] - got[2], 0) == sf)

# Section 2: cutoff 10 cumulative counts for budgets 0..6
K10 = [sum(f(R, n) for n in range(1, 11)) for R in range(7)]
check(f"S2 K(10,R), R=0..6 = {K10}", K10 == [4, 6, 8, 8, 8, 9, 10])

# first descent d(n), s(n)
def descent(n):
    if n % 2 == 0: return 0, n // 2
    m, c = n, 0
    while True:
        m = 3 * m + 1; c += 1
        while m % 2 == 0: m //= 2
        if m < n: return c, m
X, R = 100, 5
late = sum(1 for n in range(2, X + 1) if descent(n)[0] > R)
timely_missed = sum(1 for n in range(2, X + 1)
                    if descent(n)[0] <= R and f(R - descent(n)[0], descent(n)[1]) == 0)
U = X - sum(f(R, n) for n in range(1, X + 1))
check(f"S2 X=100,R=5: U={U}, late={late}, timely-missed={timely_missed}", (U, late, timely_missed) == (47, 6, 41))
check("S2 descent(7) = (4,5)", descent(7) == (4, 5))

# Section 5 identities
bad = 0
for R in range(0, 12):
    for n in range(1, 3000):
        if f(R, 2 * n) != f(R, n): bad += 1
        if f(R, 2 * n + 1) != f(R - 1, 3 * n + 2): bad += 1
check("S5 f_R(2n)=f_R(n), f_R(2n+1)=f_{R-1}(3n+2)", bad == 0)

# signed shortfall identity and the e_{R,S} table
bad = 0
for R in range(1, 10):
    for S in range(R, R + 4):
        for x in range(2, 400, 7):
            for L in (1, 2, 5, 16):
                lhs = C(R, x, x + L) + C(R, 2 * x, 2 * x + 2 * L) - C(S, 3 * x, 3 * x + 3 * L)
                rhs = 0
                for n in range(x, x + L):
                    a, c = f(R, n), f(R, 2 * n + 1)
                    b0, b1, b2 = f(S, 3 * n), f(S, 3 * n + 1), f(S, 3 * n + 2)
                    rhs += (a - b0) + (a - b1) - (b2 - c)
                    if b2 < c: bad += 1
                    # the table
                    e = lambda t: f(R, t) * (1 - f(S, 6 * t + 1))
                    if n % 2 == 1:
                        if n > 1 and a * (1 - b1) != 0 and S >= R: bad += 1
                    else:
                        if a * (1 - b1) != e(n // 2): bad += 1
                    u = n
                    while u % 2 == 0: u //= 2
                    if a * (1 - b0) != e(2 * u): bad += 1
                if lhs != rhs: bad += 1
check("S5 signed identity, monotone third term, loss table", bad == 0)

bad = 0
for R in range(0, 10):
    for a in range(1, 2000):
        if f(R, a) * (1 - f(R, 6 * a + 1)) != f(R, 8 * a) * (1 - f(R + 1, 8 * a + 1)): bad += 1
check("S5 e_{R,R}(a) = f_R(8a)(1-f_{R+1}(8a+1))", bad == 0)

# Section 8 ("other results"): greedy smallest continuing odd predecessor from 5
def greedy(x, steps):
    seq, exps = [x], []
    for _ in range(steps):
        a = 1
        while True:
            if (pow(2, a) * x - 1) % 3 == 0:
                c = (pow(2, a) * x - 1) // 3
                if c % 3 != 0: break
            a += 1
        x = c; seq.append(x); exps.append(a)
    return seq, exps
seq, exps = greedy(5, 5)
check(f"S7 greedy branch from 5: {seq} exponents {exps}", seq == [5, 13, 17, 11, 7, 37] and exps == [3, 2, 1, 1, 4])

# Section 3: every interval [A, 4A/3) with A >= 64 f contains a predecessor of f (f prime to 3)
def preds_upto(f, bound):
    """all starts <= bound whose orbit visits f (backward search, heights capped at 64*bound)."""
    cap = 64 * bound
    seen = {f}; stack = [f]
    while stack:
        y = stack.pop()
        for z in ([2 * y] + ([(y - 1) // 3] if (y % 6 == 4 and y > 4) else [])):
            if z <= cap and z not in seen and z >= 1:
                seen.add(z); stack.append(z)
    return sorted(z for z in seen if z <= bound)
worst = 0.0; bad = 0
for ftest in (1, 5, 7, 11, 13, 17, 25, 49, 101, 223):
    bound = 64 * ftest * 2000
    P = preds_upto(ftest, bound)
    P = [z for z in P if z >= 64 * ftest]
    # need: for every A >= 64 f, some predecessor in [A, 4A/3)  <=>  consecutive predecessors p<q satisfy q < 4(p+1)/3
    for a, b in zip(P, P[1:]):
        if 3 * b >= 4 * (a + 1): bad += 1
        worst = max(worst, b / (a + 1))
check(f"S3 predecessor in every [A,4A/3), A>=64f (10 targets, finite range): worst ratio {worst:.4f}", bad == 0)
# ---------------------------------------------------------------------------
# New identities used in notes/findings.md (not in the handoff)
# ---------------------------------------------------------------------------

# N1. Neighbour differences Delta(n) = r(n+1) - r(n) transport exactly between scales.
bad = 0
for k in range(1, 20000):
    if r(4*k + 2) - r(4*k + 1) != r(3*k + 2) - r(3*k + 1): bad += 1
    if r(4*k + 3) - r(4*k + 2) != r(6*k + 5) - r(6*k + 4): bad += 1
    if r(8*k + 5) != r(8*k + 4): bad += 1
    if r(8*k + 1) - r(8*k) != 1 + r(6*k + 1) - r(k): bad += 1
check("N1 Delta(4k+1)=Delta(3k+1), Delta(4k+2)=Delta(6k+4), Delta(8k+4)=0, Delta(8k)=1+r(6k+1)-r(k)", bad == 0)

# N2. Pair chain.  For shortcut trajectories u (fewer odd steps) and v with
# J = odd-count difference and g = v - 3^J u, the pair (J, g) evolves by rules that
# do not involve u except through its parity, and J moves exactly when g is odd.
def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2

def chain_step(J, g, u_odd):
    """One tick. J >= 0; returns (J', g', swapped)."""
    if g % 2 == 0:
        return (J, g // 2, False) if not u_odd else (J, (3 * g + 1 - 3 ** J) // 2, False)
    if not u_odd:                       # u even, v odd: v gains an odd step
        return (J + 1, (3 * g + 1) // 2, False)
    if J >= 1:                          # u odd, v even: u catches up
        return (J - 1, (g - 3 ** (J - 1)) // 2, False)
    return (1, (1 - 3 * g) // 2, True)  # J = 0: roles swap

import random
random.seed(12345)
bad = 0
moves_when_even = 0
merges = 0
for trial in range(3000):
    n = random.randrange(1, 1 << 60)
    h = random.choice([1, 1, 1, 3, 5, 7, 2, 6, 12, 255])
    u, v, J, g = n, n + h, 0, h
    for t in range(60):
        u_odd = u % 2 == 1
        J2, g2, sw = chain_step(J, g, u_odd)
        if (J2 != J or sw) and g % 2 == 0: moves_when_even += 1
        if g % 2 == 1 and J2 == J and not sw: bad += 1
        u2, v2 = T(u), T(v)
        if sw: u2, v2 = v2, u2
        if v2 - 3 ** J2 * u2 != g2: bad += 1
        # merge exactly on a step 1 -> 0 taken from g = 1
        if (u2 == v2) != (J2 == 0 and g2 == 0): bad += 1
        if u2 == v2:
            if not (J == 1 and g == 1 and u_odd): bad += 1
            merges += 1
            break
        u, v, J, g = u2, v2, J2, g2
check(f"N2 pair-chain rules, J moves iff g odd, merge iff step 1->0 from g=1 ({merges} merges seen)", bad == 0 and moves_when_even == 0 and merges > 100)

# N3. Exact finite statement behind the lower bound: over a full residue system mod 2^T,
# the fraction of n whose trajectory has not met that of n+1 synchronously within T ticks
# is at least the no-return probability of a simple random walk, binom(2m,m)/4^m, m = T//2.
from math import comb
bad = 0
rows = []
for Tt in (8, 12, 16, 18):
    unmet = 0
    for n in range(1 << Tt, 2 << Tt):
        u, v, ou, ov, met = n, n + 1, 0, 0, False
        for t in range(Tt):
            ou += u & 1; ov += v & 1
            u, v = T(u), T(v)
            if u == v and ou == ov:
                met = True
                break
        unmet += not met
    m = Tt // 2
    frac, floor = unmet / (1 << Tt), comb(2 * m, m) / 4 ** m
    rows.append(f"T={Tt}: {frac:.4f}>={floor:.4f}")
    if frac < floor: bad += 1
check("N3 unmet fraction >= random-walk floor  [" + "; ".join(rows) + "]", bad == 0)

# N4. Budget-free form of the signed demand: with eventual fates f,
# C(D)+C(2D)-C(3D) = sum_{n in D} [2f(n) - f(3n) - f(3n+1)], and at finite budgets
# C_R(D)+C_R(2D)-C_S(3D) = sum_n [2f_R(n) + f_{R-1}(3n+2) - f_S(3n) - f_S(3n+1) - f_S(3n+2)].
bad = 0
for x in (5, 8, 27, 100, 703):
    for L in (1, 2, 7, 16):
        for R in (0, 1, 3, 8, 20, 60):
            for S in (R, R + 2, R + 9):
                lhs = C(R, x, x + L) + C(R, 2 * x, 2 * x + 2 * L) - C(S, 3 * x, 3 * x + 3 * L)
                rhs = sum(2 * f(R, n) + f(R - 1, 3 * n + 2) - f(S, 3 * n) - f(S, 3 * n + 1) - f(S, 3 * n + 2)
                          for n in range(x, x + L))
                if lhs != rhs: bad += 1
check("N4 per-start form of the signed demand", bad == 0)



# ---------------------------------------------------------------------------
# First-passage lemmas of notes/first-passage.md (N5 - N8), exhaustive on small blocks.
from math import comb
from fractions import Fraction

def passage(n, Y):
    """(t, o, y): ticks, odd steps and value at the first passage of n >= Y below Y."""
    t = o = 0
    while n >= Y:
        if n & 1:
            n = (3 * n + 1) // 2; o += 1
        else:
            n //= 2
        t += 1
    return t, o, n

# N5. Tree-size lemma: 0 <= y - 3^o n / 2^t <= (o/2)(y/Y), hence the starts in [X, 2X) with a
#     given (y, o) number at most 2 (o X / (Y - o/2) + 1), with at most two tick counts t.
K = 14; X = 1 << K
bad = 0; worst = Fraction(0)
for kY in (5, 7, 9, 11):
    Y = 1 << kY
    cnt = {}; ts = {}
    for n in range(X, 2 * X):
        t, o, y = passage(n, Y)
        if not (Y // 2 <= y < Y): bad += 1
        lhs = 3 ** o * n                     # compare with y 2^t and (y - o/2) 2^t
        # 0 <= y 2^t - 3^o n  and  (y 2^t - 3^o n) 2Y <= o y 2^t
        if not (lhs <= y << t and ((y << t) - lhs) * 2 * Y <= o * (y << t)): bad += 1
        cnt[(y, o)] = cnt.get((y, o), 0) + 1
        ts.setdefault((y, o), set()).add(t)
    for (y, o), c in cnt.items():
        if len(ts[(y, o)]) > 2: bad += 1
        if 2 * Y > o:
            bound = 2 * (Fraction(o * X * 2, 2 * Y - o) + 1)
            if c > bound: bad += 1
            worst = max(worst, Fraction(c) / bound)
check("N5 tree-size lemma (interval, two tick counts, class bound)", bad == 0)
print("   largest class count / bound = %.3f" % float(worst))

# N6. Descent tail: in the block [2^l, 2^(l+1)) the starts with no value below 2^k within l
#     ticks number at most #{parity words of length l with more than (k-2)/log2(3) ones}.
import math
bad = 0
for l, k in ((12, 11), (14, 12), (16, 15), (16, 13)):
    fails = 0
    for y in range(1 << l, 2 << l):
        x = y; hit = False
        for _ in range(l):
            x = (3 * x + 1) // 2 if x & 1 else x // 2
            if x < (1 << k): hit = True; break
        fails += not hit
    thr = (k - 2) / math.log2(3)
    allowed = sum(comb(l, j) for j in range(l + 1) if j > thr)
    if fails > allowed: bad += 1
    print("   l=%d k=%d: %d starts fail, binomial bound %d" % (l, k, fails, allowed))
check("N6 descent tail is bounded by the binomial tail", bad == 0)

# N7. Pointwise landing bound: N(y) <= sum over o <= O of 2 (o X/(Y - o/2) + 1), with O the
#     largest odd count seen; and the product form for a set U of residues mod 2^s:
#     N_U(y) <= |U| * sum over o <= O of 2 (o X/((Y - o/2) 2^s) + 2).
bad = 0
K = 14; X = 1 << K; kY = 7; Y = 1 << kY; s = 5
U = {b for b in range(1 << s) if bin(b).count("1") >= 3}
N = {}; NU = {}; O = 0
for n in range(X, 2 * X):
    t, o, y = passage(n, Y); O = max(O, o)
    N[y] = N.get(y, 0) + 1
    if n % (1 << s) in U: NU[y] = NU.get(y, 0) + 1
for y in range(Y // 2, Y):
    b = sum(2 * (Fraction(2 * o * X, 2 * Y - o) + 1) for o in range(O + 1))
    if N.get(y, 0) > b: bad += 1
    bU = sum(2 * (Fraction(2 * o * X, (2 * Y - o) << s) + 2) * len(U) for o in range(O + 1))
    if NU.get(y, 0) > bU: bad += 1
check("N7 pointwise landing bound and its product form", bad == 0)
print("   K=%d kY=%d: max N(y) = %d, mean = %d, largest odd count O = %d" % (K, kY, max(N.values()), 2 * X // Y, O))

# N8. The count inequality behind the descent theorem, one stage:
#     #{n in [X,2X): first passage below Y lies in E} <= |E| * max_y (bound of N7),
#     for E = the starts of the lower block that fail N6.
bad = 0
K = 16; X = 1 << K; kY = 13; Y = 1 << kY; l = kY - 1; k = 11
E = set()
for y in range(1 << l, 2 << l):
    x = y; hit = False
    for _ in range(l):
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        if x < (1 << k): hit = True; break
    if not hit: E.add(y)
land = 0; O = 0
for n in range(X, 2 * X):
    t, o, y = passage(n, Y); O = max(O, o)
    land += y in E
bound = len(E) * sum(2 * (Fraction(2 * o * X, 2 * Y - o) + 1) for o in range(O + 1))
if land > bound: bad += 1
print("   K=%d: |E|/block = %.4f, landing fraction = %.4f (ratio %.3f; proved bound allows ratio %.0f)"
      % (K, len(E) / (1 << l), land / X, (land / X) / (len(E) / (1 << l)), float(bound) / X / (len(E) / (1 << l))))
check("N8 landing in a thin set is bounded by its size times the pointwise bound", bad == 0)

# N9. Merge identity: sum_y N(y)^2 = X + 2R + 2 sum_{z = 2 mod 3} A(2z) A((2z-1)/3).
bad = 0
for K, kY in ((12, 6), (14, 7), (16, 10)):
    X = 1 << K; Y = 1 << kY
    N = {}; A = {}; R = 0
    for n in range(X, 2 * X):
        x = n; first = True
        while x >= Y:
            A[x] = A.get(x, 0) + 1
            if not first and X <= x < 2 * X: R += 1
            first = False
            x = (3 * x + 1) // 2 if x & 1 else x // 2
        N[x] = N.get(x, 0) + 1
    M = sum(A[2 * z] * A[(2 * z - 1) // 3] for z in A
            if z % 3 == 2 and 2 * z in A and (2 * z - 1) // 3 in A)
    S2 = sum(v * v for v in N.values())
    if S2 != X + 2 * R + 2 * M: bad += 1
    print("   K=%d kY=%d: normalized second moment %.3f, of which merges %.3f"
          % (K, kY, S2 * Y / (2 * X * X), 2 * M * Y / (2 * X * X)))
check("N9 merge identity for the second moment of the landing law", bad == 0)

# N10. Stage bookkeeping (Lemma 7 and Theorem 8 of notes/first-passage.md).  Levels
#      l_0 > l_1 > ... > l_m, Y_j = 2^(l_j + 1).  A start is good up to stage j if for every
#      i < j its landing point y_i in B(l_i) passes below Y_{i+1} within l_i ticks (not in F_i)
#      and no prefix of its first l_i parities has |ones - length/2| > w_i (not in Bad_i).
#      For good starts: (A) the odd steps o_i of stage i lie strictly between
#      (d_i - 1 - 2 w_i)/g and (d_i + 2 + 2 w_i)/g, g = 2 - log2 3, d_i = l_i - l_{i+1};
#      (B) 0 <= y_j - 3^o n / 2^t <= kappa_j y_j / Y_j with
#      kappa_j = (1/2) sum_{i<j} omax_i 2^(l_j - l_{i+1});  (C) at most
#      2 (2 kappa_j X / (Y_j - kappa_j) + 1) good starts share (y_j, o), and at most
#      Delta_j + 1 values of o occur;  (D) the starts that fail the scheme are at most
#      |F_0 u Bad_0| + sum_j |F_j u Bad_j| (Delta_j + 1) 2 (2 kappa_j X/(Y_j - kappa_j) + 1);
#      (E) |Bad_j| <= 4 #{words of length l_j with more than l_j/2 + w_j ones}.
G2 = Fraction(2) - Fraction(math.log2(3)).limit_denominator(10**12)   # only used in floors, checked exactly below
def more_ones(l, thr):          # number of words of length l with more than thr ones (thr a Fraction)
    return sum(comb(l, a) for a in range(l + 1) if a > thr)
def stage_sets(l, lnext, w):
    """F and Bad inside B(l): exact, by enumeration."""
    F = set(); Bad = set(); Ynext = 2 << lnext
    for y in range(1 << l, 2 << l):
        x = y; ones = 0; passed = False; dev = False
        for s in range(1, l + 1):
            if x & 1: ones += 1; x = (3 * x + 1) // 2
            else: x //= 2
            if abs(2 * ones - s) > 2 * w: dev = True
            if x < Ynext: passed = True
        if not passed: F.add(y)
        if dev: Bad.add(y)
    return F, Bad
bad = 0
for levels, ws in (((16, 14, 12, 10), (Fraction(5, 2), Fraction(2), Fraction(2))),
                   ((18, 15, 13, 11, 9), (Fraction(3), Fraction(5, 2), Fraction(2), Fraction(2))),
                   ((17, 16, 15, 14), (Fraction(4), Fraction(4), Fraction(3)))):
    m = len(levels) - 1; K = levels[0]; X = 1 << K
    d = [levels[i] - levels[i + 1] for i in range(m)]
    sets = [stage_sets(levels[i], levels[i + 1], ws[i]) for i in range(m)]
    # exact rational interval ends: o g strictly between d-1-2w and d+2+2w  <=>  compare 3^o with powers of 2
    def in_window(o, i):        # (d_i - 1 - 2w_i) < o (2 - log2 3) < (d_i + 2 + 2w_i)
        lo = d[i] - 1 - 2 * ws[i]; hi = d[i] + 2 + 2 * ws[i]
        # o(2 - log2 3) > lo  <=>  2^(2o - lo) > 3^o ;  compare squares to keep integers (lo, hi are half-integers)
        a = 2 * (2 * o - lo); b = 2 * (2 * o - hi)
        left = (2 ** int(a) > 9 ** o) if a >= 0 else False
        right = (2 ** int(b) < 9 ** o) if b >= 0 else True
        return left and right
    omax = []
    for i in range(m):
        o = 0
        while True:             # largest o with o g < d + 2 + 2w
            b = 2 * (2 * (o + 1) - (d[i] + 2 + 2 * ws[i]))
            if not ((2 ** int(b) < 9 ** (o + 1)) if b >= 0 else True): break
            o += 1
        omax.append(min(levels[i], o))
    g = 2 - math.log2(3)
    Delta = [sum((3 + 4 * float(ws[i])) / g for i in range(j)) for j in range(m + 1)]
    kappa = [sum(Fraction(omax[i]) * Fraction(2) ** (levels[j] - levels[i + 1]) for i in range(j)) / 2
             for j in range(m + 1)]
    fails = 0; counts = [dict() for _ in range(m + 1)]; ovals = [set() for _ in range(m + 1)]
    exc = [0] * m
    for n in range(X, 2 * X):
        y = n; t = 0; o = 0
        for j in range(m + 1):
            if j >= 1:          # good up to stage j, landed on y in B(l_j)
                Yj = 2 << levels[j]
                if not (levels[j] <= y.bit_length() - 1 == levels[j]): bad += 1
                corr = y * 2 ** t - 3 ** o * n
                if corr < 0 or corr * Yj > kappa[j] * y * 2 ** t: bad += 1
                counts[j][(y, o)] = counts[j].get((y, o), 0) + 1; ovals[j].add(o)
            if j == m: break
            F, Bad = sets[j]
            if y in F or y in Bad:
                fails += 1; exc[j] += 1; break
            x = y; oi = 0; ti = 0
            while x >= (2 << levels[j + 1]):
                if x & 1: oi += 1; x = (3 * x + 1) // 2
                else: x //= 2
                ti += 1
            if ti > levels[j] or not in_window(oi, j) or oi > omax[j]: bad += 1
            y = x; t += ti; o += oi
    rhs = Fraction(len(sets[0][0] | sets[0][1]))
    for j in range(1, m):
        Yj = 2 << levels[j]
        per = 2 * (2 * kappa[j] * X / (Yj - kappa[j]) + 1)
        if max(counts[j].values()) > per: bad += 1
        if len(ovals[j]) > Delta[j] + 1: bad += 1
        E = len(sets[j][0] | sets[j][1])
        if exc[j] > E * (int(Delta[j]) + 1) * per: bad += 1
        rhs += E * (int(Delta[j]) + 1) * per
    if fails > rhs: bad += 1
    for i in range(m):
        if len(sets[i][1]) > 4 * more_ones(levels[i], Fraction(levels[i], 2) + ws[i]): bad += 1
        if len(sets[i][0]) > more_ones(levels[i], Fraction(levels[i + 1] - 1) / Fraction(math.log2(3)).limit_denominator(10**9)): bad += 1
    j = m - 1
    print("   levels %s: scheme failures %d of %d; at the last stage %d values of o (bound %.1f), largest class %d (bound %.1f), kappa %.2f"
          % (levels, fails, X, len(ovals[j]), Delta[j] + 1, max(counts[j].values()),
             float(2 * (2 * kappa[j] * X / ((2 << levels[j]) - kappa[j]) + 1)), float(kappa[j])))
check("N10 stage bookkeeping: odd-step window, staged correction, class counts, refined count", bad == 0)

# N11. Short windows (Lemma 11 and Theorem 12 of notes/first-passage.md).  Starts in
#      [X, X + 2^h), X >= 2^h arbitrary, U = X/2^h.  Levels h = b_0 > ... > b_m,
#      Y_j = U 2^(b_j + 1).  A word of length b_j (the first b_j parities of a landing point) is
#      slow if 3^(a_s) 2^(d_j + 1) > 2^s for all 1 <= s <= b_j, bad if |a_s - s/2| > w_j for some
#      s <= b_j; V_j is the set of slow or bad words.  A start is good up to stage j if the word
#      of y_i is outside V_i for all i < j.  Checked for good starts: passage below Y_{i+1}
#      within b_i ticks; the window for o_i; the staged correction with
#      kappa_j = (1/2) sum_{i<j} omax_i 2^(b_j - b_{i+1}); at most
#      kappa_j 2^(h - b_j)/(1 - rho_j) + 1 starts per (y, o, t), rho_j = kappa_j/Y_j; at most
#      Delta_j + 1 values of o and 3 (Delta_j + 1) pairs (o, t); the landing points of one pair
#      lie in an interval shorter than (2^(b_j + 1) + kappa_j)/(1 - rho_j); the number of
#      failing starts is at most the right side of Theorem 12; |V_j| is at most the two
#      binomial counts.
import random as _random
_random.seed(20261222)
LOG23 = Fraction(math.log2(3)).limit_denominator(10**12)
bad = 0
bad13 = 0; lam_seen = []
for X, levels, ws in ((1 << 16, (16, 15, 14, 13, 12, 11), (Fraction(4), Fraction(4), Fraction(4), Fraction(7, 2), Fraction(7, 2))),
                      (_random.getrandbits(40) | (1 << 39), (16, 14, 13, 12, 11, 10), (Fraction(4), Fraction(4), Fraction(7, 2), Fraction(7, 2), Fraction(3))),
                      (_random.getrandbits(300) | (1 << 299), (15, 14, 13, 12), (Fraction(4), Fraction(4), Fraction(3))),
                      ((1 << 16) + 12345, (16, 12, 9, 7), (Fraction(3), Fraction(3), Fraction(2))),
                      (3 * (1 << 20) + 1, (14, 11, 9), (Fraction(1, 2), Fraction(1, 2))),
                      (_random.getrandbits(40) | (1 << 39), (16, 14, 12, 10, 9, 8, 7, 6),
                       (Fraction(4), Fraction(4), Fraction(4), Fraction(3), Fraction(3), Fraction(3), Fraction(3))),
                      ((1 << 16) + 12345, (16, 8, 6, 4), (Fraction(4), Fraction(2), Fraction(2)))):
    h = levels[0]; H = 1 << h; m = len(levels) - 1; U = Fraction(X, H)
    Y = [U * (2 << b) for b in levels]
    d = [levels[i] - levels[i + 1] for i in range(m)]
    def in_window(o, i):
        lo = d[i] - 1 - 2 * ws[i]; hi = d[i] + 2 + 2 * ws[i]
        a = 2 * (2 * o - lo); b = 2 * (2 * o - hi)
        left = (2 ** int(a) > 9 ** o) if a >= 0 else False
        right = (2 ** int(b) < 9 ** o) if b >= 0 else True
        return left and right
    omax = []
    for i in range(m):
        o = 0
        while True:
            b = 2 * (2 * (o + 1) - (d[i] + 2 + 2 * ws[i]))
            if not ((2 ** int(b) < 9 ** (o + 1)) if b >= 0 else True): break
            o += 1
        omax.append(min(levels[i], o))
    g = 2 - math.log2(3)
    Delta = [sum((3 + 4 * float(ws[i])) / g for i in range(j)) for j in range(m + 1)]
    kappa = [sum(Fraction(omax[i]) * Fraction(2) ** (levels[j] - levels[i + 1]) for i in range(j)) / 2
             for j in range(m + 1)]
    rho = [kappa[j] / Y[j] for j in range(m + 1)]
    if any(r > Fraction(1, 2) for r in rho[1:]): bad += 1
    # the word sets, by residue modulo 2^(b_j)
    V = []
    for i in range(m):
        b = levels[i]; vs = set()
        for r in range(1 << b):
            x = r + (1 << b); ones = 0; slow = True; dev = False     # any representative has the same first b parities
            for s in range(1, b + 1):
                if x & 1: ones += 1; x = (3 * x + 1) // 2
                else: x //= 2
                if 3 ** ones * 2 ** (d[i] + 1) <= 2 ** s: slow = False
                if abs(2 * ones - s) > 2 * ws[i]: dev = True
            if slow or dev: vs.add(r)
        V.append(vs)
        if len(vs) > more_ones(b, Fraction(levels[i + 1] - 1) / LOG23) + 4 * more_ones(b, Fraction(b, 2) + ws[i]): bad += 1
    fails = 0; exc = [0] * m
    counts = [dict() for _ in range(m + 1)]; span = [dict() for _ in range(m + 1)]; ovals = [set() for _ in range(m + 1)]
    sub = [dict() for _ in range(m + 1)]; badpair = [set() for _ in range(m + 1)]
    for n in range(X, X + H):
        y = n; t = 0; o = 0
        for j in range(m + 1):
            if not (Y[j] / 2 <= y < Y[j]): bad += 1
            if j >= 1:
                corr = Fraction(y * 2 ** t - 3 ** o * n, 2 ** t)
                if corr < 0 or corr > kappa[j] * y / Y[j]: bad += 1
                counts[j][(y, o, t)] = counts[j].get((y, o, t), 0) + 1; ovals[j].add(o)
                lohi = span[j].get((o, t))
                span[j][(o, t)] = (y, y) if lohi is None else (min(lohi[0], y), max(lohi[1], y))
                # N13: the sub-window of length 2^(h - b_j) that holds n, and where it sends the class
                i_sub = (n - X) >> (h - levels[j])
                sub[j][(i_sub, o, t)] = sub[j].get((i_sub, o, t), 0) + 1
                A = Fraction(3 ** o, 2 ** t); xJ = X + (i_sub << (h - levels[j]))
                if not (A * xJ <= y < A * xJ + 2 + kappa[j]): bad13 += 1
                if not (2 * A * 2 ** (h - levels[j]) > 1 - rho[j]): bad13 += 1
            if j == m: break
            if (y & ((1 << levels[j]) - 1)) in V[j]:
                fails += 1; exc[j] += 1
                if j >= 1: badpair[j].add((i_sub, o, t))
                break
            x = y; oi = 0; ti = 0
            while x >= Y[j + 1]:
                if x & 1: oi += 1; x = (3 * x + 1) // 2
                else: x //= 2
                ti += 1
            if ti > levels[j] or not in_window(oi, j) or oi > omax[j]: bad += 1
            y = x; t += ti; o += oi
    rhs = Fraction(len(V[0]))
    if exc[0] != len(V[0]): bad += 1
    for j in range(1, m + 1):
        per = kappa[j] * Fraction(2) ** (h - levels[j]) / (1 - rho[j]) + 1
        Jlen = (Fraction(2 << levels[j]) + kappa[j]) / (1 - rho[j])
        pairs = 3 * (int(Delta[j]) + 1)
        if counts[j] and max(counts[j].values()) > per: bad += 1
        if len(ovals[j]) > Delta[j] + 1 or len(span[j]) > pairs: bad += 1
        if span[j] and max(hi - lo for lo, hi in span[j].values()) >= Jlen: bad += 1
        if len({y for (y, o, t) in counts[j]}) > pairs * (Jlen + 1): bad += 1
        if j < m:
            term = pairs * len(V[j]) * (Jlen / (1 << levels[j]) + 1) * per
            if exc[j] > term: bad += 1
            rhs += term
            # N13 (Proposition 16): the same count through sub-windows
            Msub = 1 << (h - levels[j])
            lam = Fraction(max(sub[j].values() or [0]), Msub)
            npairs = pairs * len(V[j]) * (Jlen / (1 << levels[j]) + 1) * (2 * (kappa[j] + 2) / (1 - rho[j]) + 1)
            if len(badpair[j]) > npairs: bad13 += 1
            if exc[j] > npairs * lam * Msub: bad13 += 1
            if exc[j] > sum(sub[j][k] for k in badpair[j]): bad13 += 1
            # part (b): the same through the probability that two members of a sub-window share a pair
            sq = {}
            for (i_s, o_s, t_s), v in sub[j].items(): sq[i_s] = sq.get(i_s, 0) + v * v
            pi_j = Fraction(max(sq.values() or [0]), Msub * Msub)
            beta = len(V[j]) * (Jlen / (1 << levels[j]) + 1) * (2 * (kappa[j] + 2) / (1 - rho[j]) + 1)
            if Fraction(exc[j]) ** 2 > Fraction(H) ** 2 * pairs * pi_j * beta / (1 << levels[j]): bad13 += 1
            if sub[j]: lam_seen.append((h, levels[j], float(lam), float(pi_j)))
    if fails > rhs: bad += 1
    j = m
    print("   X ~ 2^%.1f, levels %s: failures %d of %d; at the last level %d landing points in %d classes (o, t), longest class %d (bound %.1f), largest multiplicity %d (bound %.1f)"
          % (math.log2(X), levels, fails, H, len({y for (y, o, t) in counts[j]}), len(span[j]),
             max([hi - lo for lo, hi in span[j].values()] or [0]), float((Fraction(2 << levels[j]) + kappa[j]) / (1 - rho[j])),
             max(list(counts[j].values()) or [0]), float(kappa[j] * Fraction(2) ** (h - levels[j]) / (1 - rho[j]) + 1)))
check("N11 short windows: stage bookkeeping, class intervals, landing points, count of failures", bad == 0)

# N13. The count through sub-windows (Proposition 16 of notes/first-passage.md), on the
#      configurations of N11.  For a stage j the window is cut into the 2^(b_j) sub-windows of
#      length 2^(h - b_j).  Checked: the good starts of one sub-window and one pair (o, t) land
#      in [A x_J, A x_J + 2 + kappa_j), A = 3^o/2^t, x_J the left end; A 2^(h - b_j) >
#      (1 - rho_j)/2; the number of (sub-window, pair) that hold a failing start, and the number
#      of failing starts, are at most the bounds of the proposition with lambda_j the largest
#      share of a sub-window that one pair holds (part (a)), and with pi_j the largest
#      probability that two members of a sub-window have the same pair (part (b)).
print("   (h, b_j, lambda_j, pi_j): " + ", ".join("(%d, %d, %.3f, %.3f)" % v for v in lam_seen))
check("N13 count through sub-windows: landing set of a sub-window, bad pairs, failures", bad13 == 0 and len(lam_seen) > 0)

# N12. Exact form of a leg (Proposition 15 of notes/first-passage.md).  I = [a, a + 2^j 3^E L).
#      (i) every pair (parity word of length j, residue xi modulo 3^E) occurs for exactly L
#      integers of I;  (ii) for such a pair the values T^j(x) are the L terms of a progression
#      of difference 3^(o+E), o the number of ones of the word;  (iii) their common residue
#      modulo 3^(o+E) is 2^(-j) (c_w + 3^o xi), where T^j(x) = (3^o x + c_w)/2^j.
bad = 0
_random.seed(7)
for trial in range(40):
    j = _random.randint(1, 9); E = _random.randint(0, 3); L = _random.randint(1, 4)
    a = _random.randint(0, 10 ** _random.randint(1, 12))
    groups = {}
    for x in range(a, a + (1 << j) * 3 ** E * L):
        y = x; w = []
        for s_ in range(j):
            w.append(y & 1)
            y = (3 * y + 1) // 2 if y & 1 else y // 2
        groups.setdefault((tuple(w), x % 3 ** E), []).append(y)
    if len(groups) != (1 << j) * 3 ** E: bad += 1
    for (w, xi), vals in groups.items():
        o = sum(w)
        # c_w from the word: T^j(x) = (3^o x + c_w) / 2^j
        c = 0; seen = 0
        for s_ in range(j):
            if w[s_]:
                seen += 1
                c += 3 ** (o - seen) * 2 ** s_
        mod = 3 ** (o + E)
        if len(vals) != L: bad += 1
        if any(vals[i + 1] - vals[i] != mod for i in range(len(vals) - 1)): bad += 1
        if (vals[0] * 2 ** j - (c + 3 ** o * xi)) % mod != 0: bad += 1
check("N12 a leg maps interval-uniform x residue law mod 3^E exactly to the same form mod 3^(E+o)", bad == 0)


# ---------------------------------------------------------------------------------------------
# Checks for notes/window-mixing.md (Lemma 18 to Theorem 22).
import cmath as _cmath
from itertools import product as _product

def _res(fr, mod):                       # residue of a Fraction with odd-power-of-two denominator
    return fr.numerator * pow(fr.denominator, -1, mod) % mod

def _F(a):                               # F_n(a) = sum_m 3^(n-m) 2^-(a_m + ... + a_n)
    n = len(a); tot = Fraction(0); suf = 0
    for m in range(n, 0, -1):
        suf += a[m - 1]
        tot += Fraction(3 ** (n - m), 2 ** suf)
    return tot

def _X(a):                               # X_n(a) = sum_i 3^(i-1) 2^-(a_1 + ... + a_i) = F_n(reversed a)
    return _F(tuple(reversed(a)))

def _compositions(total, parts):
    if parts == 0:
        if total == 0: yield ()
        return
    for first in range(1, total - parts + 2):
        for rest in _compositions(total - first, parts - 1):
            yield (first,) + rest

def _pn(n, t):                           # P(|Geom(2)^n| = t)
    if n == 0: return Fraction(1 if t == 0 else 0)
    return Fraction(comb(t - 1, n - 1), 2 ** t) if t >= n else Fraction(0)

# N14. Section 7.1 of Tao's paper with the pair sums fixed (the step that Lemma 19 uses): for
#      every value of (b_1, ..., b_J) and of a_n when n is odd, the mean of chi(X_n) over the
#      tuples with these pair sums is the product of the f(3^(2j-2) 2^-b_[1,j], b_j) times one
#      factor of modulus 1;  |f(x, 3)| = |cos(pi theta)|;  and X_n = 2^-a_1 (1 + 3 X') with the
#      character identity used when p is odd.
bad14 = 0; n14 = 0
for n in (4, 5, 6, 7):
    q = 3 ** n; J = n // 2
    for xi in (1, 2, 5, 3 ** (n - 1) + 1):
        def chi(x_res, q=q, xi=xi): return _cmath.exp(-2j * _cmath.pi * xi * (x_res % q) / q)
        def fpair(x_res, b): return sum(chi(x_res * (2 ** a2 + 3)) for a2 in range(1, b)) / (b - 1)
        for bs in _product(range(2, 6), repeat=J):
            for an in ((1, 2, 3) if n % 2 else (None,)):
                acc = 0; cnt = 0
                for a2s in _product(*[range(1, b) for b in bs]):
                    a = []
                    for b, a2 in zip(bs, a2s): a += [b - a2, a2]
                    if an: a.append(an)
                    acc += chi(_res(_X(a), q)); cnt += 1
                lhs = acc / cnt
                rhs = 1; pre = 0
                for j, b in enumerate(bs, start=1):
                    pre += b
                    rhs *= fpair(3 ** (2 * j - 2) * pow(2, -pre, q), b)
                if an: rhs *= chi(3 ** (n - 1) * pow(2, -(pre + an), q))
                n14 += 1
                if abs(lhs - rhs) > 1e-9: bad14 += 1
        for j in range(1, J + 1):
            for l in range(0, 12):
                x = 3 ** (2 * j - 2) * pow(2, -l, q)
                th = (xi * 3 ** (2 * j - 2) * pow(2, -l + 1, q) % q) / q
                if abs(abs(fpair(x, 3)) - abs(_cmath.cos(_cmath.pi * th))) > 1e-9: bad14 += 1
        if n >= 5:
            q1 = 3 ** (n - 1)
            for a in _product(range(1, 4), repeat=n):
                if (_X(a) - Fraction(1, 2 ** a[0]) * (1 + 3 * _X(a[1:]))) != 0: bad14 += 1
                xi1 = xi * pow(2, -a[0], q1) % q1
                lhs = chi(_res(_X(a), q))
                rhs = chi(pow(2, -a[0], q)) * _cmath.exp(-2j * _cmath.pi * xi1 * _res(_X(a[1:]), q1) / q1)
                if xi1 % 3 == 0 or abs(lhs - rhs) > 1e-9: bad14 += 1
print("   %d values of the pair sums compared" % n14)
check("N14 product formula for fixed pair sums, |f(x,3)|, reduction for an odd boundary", bad14 == 0 and n14 > 1000)

# N15. Identities (1), (2), the splitting of X_n at a prefix, injectivity of the offset map on the
#      tuples with N(a) < 3^n, and the inequality of Lemma 18 with its constants: for the tuple
#      with the smallest admissible partial sums, N(a) < 3^n.
bad15 = 0
_random.seed(15)
for trial in range(300):
    n = _random.randint(1, 6); M = _random.randint(0, 4)
    a = tuple(_random.randint(1, 4) for _ in range(n)); a2 = tuple(_random.randint(1, 4) for _ in range(M))
    if _F(a2 + a) != Fraction(3 ** n, 2 ** sum(a)) * _F(a2) + _F(a): bad15 += 1                 # (1)
    c = a2 + a; N = len(c)
    for Mp in range(0, N + 1):
        if _res(_F(c), 3 ** Mp) != _res(_F(c[N - Mp:]), 3 ** Mp): bad15 += 1                      # (2)
    for k1 in range(1, n):                                                                        # split
        l = sum(a[:k1])
        if _X(a) != _X(a[:k1]) + Fraction(3 ** k1, 2 ** l) * _X(a[k1:]): bad15 += 1
n15 = 0
for n in (5, 6, 7):
    for k1 in (2, 3, 4, 5):
        for l in range(k1, 13):
            seen = {}
            for a in _compositions(l, k1):
                Na = sum(3 ** (j - 1) * 2 ** (l - sum(a[:j])) for j in range(1, k1 + 1))
                if Na != _X(a) * 2 ** l: bad15 += 1
                if Na < 3 ** n:
                    n15 += 1
                    if Na % 3 ** n in seen: bad15 += 1
                    seen[Na % 3 ** n] = a
worst = 0.0
for Cc in (2, 3, 5):
    for n in list(range(2, 400)) + [1000, 3000]:
        Lam = math.log2(n)
        l = math.floor(n * math.log2(3) - 3 * Cc * Cc * Lam)
        if l < 1: continue
        pref = 0; j = 0
        while True:
            j += 1
            sj = max(j, math.ceil(2 * j - Cc * (math.sqrt(j * Lam) + Lam)))
            if sj >= l: break                                  # the tuple ends here: a_[1,k+1] = l
            # tuple of length j + 1 with smallest admissible sums s_1..s_j and total l
            pref += 3 ** (j - 1) * 2 ** (l - sj)
            Nmax = pref + 3 ** j
            # the last partial sum l must itself be admissible
            if l >= 2 * (j + 1) - Cc * (math.sqrt((j + 1) * Lam) + Lam):
                ratio = Nmax / 3 ** n
                worst = max(worst, ratio)
                if Nmax >= 3 ** n: bad15 += 1
print("   %d tuples with N(a) < 3^n; largest N(a)/3^n under the hypotheses of Lemma 18: %.3g" % (n15, worst))
check("N15 identities (1), (2), splitting at a prefix, separation of offsets (Lemma 18)", bad15 == 0 and n15 > 100)

# N16. Lemma 21 in exact arithmetic.  y has the law mu(I, nu) (nu a tilted Syracuse law of level
#      M); checked: (i) the starts with given valuations a and residue r form a progression of
#      difference 2^(t+1) 3^M with K_t - 1 .. K_t + 1 terms; (ii) their images are exactly the odd
#      z = R(a, r) modulo 3^(n+M) in Aff_a(I); (vii) the residue law modulo 3^M' is the tilted law
#      with tilt p_(n-M')(t - s)/p_n(t); and the inequality of the lemma,
#          sum_{t in S, z} |true - model| + |P(t not in S) - q| <= 16/K + Theta sum_{t in S} Osc_{M', n+M}(gamma_t).
#      For K = 4 the term 16/K makes the inequality empty; the last three cases have K >= 128,
#      where the two sides differ by less than 0.2.  (Three changes to the model were tried, each
#      makes them fail: the coarse law without its tilt, the image interval scaled by 1.02, and
#      the law of the sum shifted by one.)
def _tilted(Mlev, g, smax):              # law of F_M(a'') mod 3^M under the weight g(|a''|)
    law = {}
    for tot in range(Mlev, smax + 1):
        w = g(tot)
        if w == 0: continue
        for a2 in _compositions(tot, Mlev):
            r_ = _res(_F(a2), 3 ** Mlev)
            law[r_] = law.get(r_, 0) + w * Fraction(1, 2 ** tot)
    return law

def _stage_case(u, K, n, beta, M, Mp, S, g, smax):
    bad = 0
    nu = _tilted(M, g, smax) if M > 0 else {0: Fraction(1)}
    if sum(nu.values()) != 1: bad += 1
    Theta = max(g(s_) for s_ in range(M, smax + 1)) if M > 0 else Fraction(1)
    l = K * 2 ** (beta + 1) * 3 ** M
    lo = math.ceil(u); hi = math.ceil(u + l)             # integers of [u, u + l)
    groups = {}; true = {}; Znorm = Fraction(0)
    for y in range(lo, hi):
        if y % 2 == 0: continue
        w = nu.get(y % 3 ** M, Fraction(0)); Znorm += w
        a = []; v = y
        for _ in range(n):
            v = 3 * v + 1; e = (v & -v).bit_length() - 1; v >>= e; a.append(e)
        a = tuple(a)
        groups.setdefault((a, y % 3 ** M), []).append((y, v))
        if w: true[(sum(a), v)] = true.get((sum(a), v), 0) + w
    for key in true: true[key] /= Znorm
    for (a, r_), lst in groups.items():
        t = sum(a)
        if t > beta: continue
        Kt = Fraction(l, 2 ** (t + 1) * 3 ** M)
        ys = [y for y, _ in lst]; zs = [z for _, z in lst]
        if not (Kt - 1 <= len(ys) <= Kt + 1): bad += 1
        if any(ys[i + 1] - ys[i] != 2 ** (t + 1) * 3 ** M for i in range(len(ys) - 1)): bad += 1
        Fa = _F(a); mod = 3 ** (n + M)
        R = (_res(Fa, mod) + 3 ** n * pow(2, -t, mod) * r_) % mod
        A0 = Fraction(3 ** n, 2 ** t) * u + Fa; A1 = Fraction(3 ** n, 2 ** t) * (u + l) + Fa
        want = [z for z in range(math.ceil(A0), math.ceil(A1)) if z % 2 == 1 and z % mod == R]
        if want != zs: bad += 1
        B0 = Fraction(3 ** n, 2 ** t) * u; B1 = Fraction(3 ** n, 2 ** t) * (u + l)
        Lset = [z for z in range(math.ceil(B0), math.ceil(B1)) if z % 2 == 1 and z % mod == R]
        if len(set(Lset) ^ set(zs)) > 2 or not (Kt - 1 <= len(Lset) <= Kt + 1): bad += 1
    # gamma_t and the model
    lhs = Fraction(0); osc_sum = Fraction(0)
    for t in S:
        mod = 3 ** (n + M); gam = {}
        for tot in (range(M, smax + 1) if M > 0 else [0]):
            w2 = (g(tot) / Theta) if M > 0 else Fraction(1)
            if w2 == 0: continue
            for a2 in (_compositions(tot, M) if M > 0 else [()]):
                for a in _compositions(t, n):
                    R = _res(_F(a2 + a), mod)
                    gam[R] = gam.get(R, 0) + w2 * Fraction(1, 2 ** (tot + t))
        coarse = {}
        for R, w in gam.items(): coarse[R % 3 ** Mp] = coarse.get(R % 3 ** Mp, 0) + w
        osc = Fraction(0)
        for R in range(mod):
            osc += abs(gam.get(R, Fraction(0)) - coarse.get(R % 3 ** Mp, Fraction(0)) / 3 ** (n + M - Mp))
        osc_sum += osc
        pt = _pn(n, t)
        nu_new = {r_: Theta * w / pt for r_, w in coarse.items()}        # rho_t mod 3^M'
        tilt = _tilted(Mp, lambda s_, t=t: _pn(n - Mp, t - s_) / pt, t)   # step (vii)
        if {k_: v_ for k_, v_ in nu_new.items() if v_} != {k_: v_ for k_, v_ in tilt.items() if v_}: bad += 1
        B0 = Fraction(3 ** n, 2 ** t) * u; B1 = Fraction(3 ** n, 2 ** t) * (u + l)
        zs = [z for z in range(math.ceil(B0), math.ceil(B1)) if z % 2 == 1]
        Zp = sum(nu_new.get(z % 3 ** Mp, 0) for z in zs)
        model = {z: pt * nu_new.get(z % 3 ** Mp, 0) / Zp for z in zs}
        keys = set(model) | {z for (tt, z) in true if tt == t}
        lhs += sum(abs(true.get((t, z), 0) - model.get(z, 0)) for z in keys)
    q_ = 1 - sum(_pn(n, t) for t in S)
    lhs += abs(sum(w for (tt, z), w in true.items() if tt not in S) - q_)   # the values outside S are one state
    rhs = Fraction(16) / K + Theta * osc_sum
    if lhs > rhs: bad += 1
    return bad, float(lhs), float(rhs), float(Theta * osc_sum)

bad16 = 0; rows16 = []
g_one = lambda s_: Fraction(1)
g_prev = lambda s_: _pn(1, 6 - s_) / _pn(3, 6)             # the tilt left by a stage with n = 3, M' = 2, t = 6
for (u, K, n, beta, M, Mp, S, g, smax) in [
        (Fraction(0), 4, 3, 9, 0, 2, range(3, 10), g_one, 0),
        (Fraction(98765), 4, 3, 9, 0, 1, range(3, 10), g_one, 0),
        (Fraction(123457, 3), 5, 4, 10, 0, 2, range(5, 11), g_one, 0),
        (Fraction(10 ** 9 + 7), 8, 4, 9, 0, 3, range(4, 10), g_one, 0),
        (Fraction(5000), 4, 3, 7, 2, 2, range(3, 8), g_prev, 5),
        (Fraction(777777, 5), 6, 3, 8, 2, 1, range(4, 9), g_prev, 5),
        (Fraction(31), 4, 4, 8, 1, 2, range(4, 9), lambda s_: _pn(2, 6 - s_) / _pn(3, 6), 4),
        (Fraction(271828), 256, 3, 9, 0, 2, range(3, 10), g_one, 0),
        (Fraction(10 ** 12 + 39, 7), 200, 4, 10, 0, 3, range(4, 11), g_one, 0),
        (Fraction(314159), 128, 3, 7, 2, 2, range(3, 8), g_prev, 5)]:
    b_, lhs_, rhs_, osc_ = _stage_case(u, K, n, beta, M, Mp, S, g, smax)
    bad16 += b_; rows16.append((n, M, Mp, K, lhs_, rhs_, osc_))
print("   (n, M, M', K, distance, bound, oscillation term): " + ", ".join("(%d, %d, %d, %d, %.3f, %.3f, %.3f)" % v for v in rows16))
check("N16 one stage (Lemma 21): progressions, image identity, tilt formula, the inequality", bad16 == 0)

# N17. Proposition 30 (a stage forgets all but its last M' steps), the part that is new there:
#      the model law Q = sum_{t in S} p_n(t) mu(I'_t, nu'_t) of Lemma 21 against the law of
#      Syr^M'(y'') for y'' uniform on the odd integers of 3^m 2^-|c| I, c = Geom(2)^m, m = n - M',
#      restricted to |c| + t'' in S.  The proof gives a distance of at most 18/K.  (With
#      K = 512 the distance found is 1e-5 against the bound 0.035.  Three changes were tried,
#      each breaks the bound: the interval of y'' scaled by 1.02, nu'_t without its tilt, and
#      one step fewer undone.)
def _syr_steps(y, k):
    t = 0
    for _ in range(k):
        y = 3 * y + 1; e = (y & -y).bit_length() - 1; y >>= e; t += e
    return y, t

def _odd_in(lo, hi):                     # the odd integers of the real interval [lo, hi)
    a = math.ceil(lo); b = math.ceil(hi)
    if a % 2 == 0: a += 1
    return range(a, b, 2)

def _undo_case(u, K, n, beta, Mp, S):
    m = n - Mp; l = K * 2 ** (beta + 1); S = set(S)
    Q = {}
    for t in S:
        pt = _pn(n, t)
        nu = _tilted(Mp, lambda s_, t=t: _pn(n - Mp, t - s_) / pt, t)
        sc = Fraction(3 ** n, 2 ** t)
        zs = _odd_in(sc * u, sc * (u + l))
        Z = sum(nu.get(z % 3 ** Mp, 0) for z in zs)
        for z in zs:
            w = nu.get(z % 3 ** Mp, 0)
            if w: Q[z] = Q.get(z, 0) + pt * w / Z
    P2 = {}
    for sc_ in range(m, beta - Mp + 1):
        pc = _pn(m, sc_)
        if pc == 0: continue
        f = Fraction(3 ** m, 2 ** sc_)
        ys = _odd_in(f * u, f * (u + l)); cnt = len(ys)
        for y in ys:
            z, t2 = _syr_steps(y, Mp)
            if sc_ + t2 in S: P2[z] = P2.get(z, 0) + pc / cnt
    return sum(abs(P2.get(z, 0) - Q.get(z, 0)) for z in set(P2) | set(Q))

bad17 = 0; rows17 = []
for (u, K, n, beta, Mp, S) in [
        (Fraction(271828), 512, 3, 8, 2, range(3, 9)),
        (Fraction(123457, 3), 64, 4, 10, 2, range(5, 11)),
        (Fraction(10 ** 12 + 39, 7), 32, 4, 10, 3, range(4, 11)),
        (Fraction(0), 256, 3, 8, 1, range(3, 9))]:
    d_ = _undo_case(u, K, n, beta, Mp, S)
    if d_ > Fraction(18, K): bad17 += 1
    rows17.append((n, Mp, K, float(d_), 18.0 / K))
print("   (n, M', K, distance, bound 18/K): " + ", ".join("(%d, %d, %d, %.6f, %.4f)" % v for v in rows17))
check("N17 undoing the last M' steps of a stage (Proposition 30): model of Lemma 21 = untilted start after m steps", bad17 == 0)

# N18. Lemma 37: a stage from an arbitrary law nu of the residue modulo 3^M.  Checked in
#      exact arithmetic: the law rho_t of the residue R(a, r) modulo 3^(n+M) is a mixture of
#      translates of gamma^0_t / p_n(t); its oscillation is at most that of gamma^0_t / p_n(t);
#      its push-forward to 3^M' is the tilted law nu'_t; and the inequality of the lemma.
#      (At these sizes the oscillation term is of order 1, so the inequality is not tested
#      sharply; the three identities are.  Four changes were tried and each is detected:
#      nu'_t without its tilt, the translate taken as 3^n r, the image interval scaled by
#      1.02 at K = 64, and the oscillation term left out.)
def _free_case(u, K, n, beta, M, Mp, S, nu):
    bad = 0; mod = 3 ** (n + M); l = K * 2 ** (beta + 1) * 3 ** M
    true = {}; Zn = Fraction(0)
    for y in _odd_in(u, u + l):
        w = nu.get(y % 3 ** M, Fraction(0))
        if not w: continue
        z, t = _syr_steps(y, n); Zn += w
        true[(t, z)] = true.get((t, z), 0) + w
    for key in true: true[key] /= Zn
    lhs = Fraction(0); osc_sum = Fraction(0)
    def osc_of(c):
        coarse = {}
        for R, w in c.items(): coarse[R % 3 ** Mp] = coarse.get(R % 3 ** Mp, 0) + w
        return sum(abs(c.get(R, Fraction(0)) - coarse.get(R % 3 ** Mp, Fraction(0)) / 3 ** (n + M - Mp)) for R in range(mod)), coarse
    for t in S:
        pt = _pn(n, t); gam0 = {}; rho = {}
        for a in _compositions(t, n):
            R0 = _res(_F(a), mod)
            gam0[R0] = gam0.get(R0, 0) + Fraction(1, 2 ** t)
            for r_, w in nu.items():
                if w:
                    R = (R0 + 3 ** n * pow(2, -t, mod) * r_) % mod
                    rho[R] = rho.get(R, 0) + w * Fraction(1, 2 ** t) / pt
        mix = {}
        for r_, w in nu.items():
            if w:
                sh = 3 ** n * pow(2, -t, mod) * r_
                for R0, g0 in gam0.items(): mix[(R0 + sh) % mod] = mix.get((R0 + sh) % mod, 0) + w * g0 / pt
        if mix != rho: bad += 1
        o0, _ = osc_of(gam0); orho, coarse = osc_of(rho)
        if orho > o0 / pt: bad += 1
        osc_sum += o0
        tilt = _tilted(Mp, lambda s_, t=t: _pn(n - Mp, t - s_) / pt, t)
        if {k_: v_ for k_, v_ in coarse.items() if v_} != {k_: v_ for k_, v_ in tilt.items() if v_}: bad += 1
        sc = Fraction(3 ** n, 2 ** t)
        zs = _odd_in(sc * u, sc * (u + l))
        Zp = sum(tilt.get(z % 3 ** Mp, 0) for z in zs)
        model = {z: pt * tilt.get(z % 3 ** Mp, 0) / Zp for z in zs}
        keys = set(model) | {z for (tt, z) in true if tt == t}
        lhs += sum(abs(true.get((t, z), 0) - model.get(z, 0)) for z in keys)
    q_ = 1 - sum(_pn(n, t) for t in S)
    lhs += abs(sum(w for (tt, z), w in true.items() if tt not in S) - q_)
    rhs = Fraction(16) / K + osc_sum
    if lhs > rhs: bad += 1
    return bad, float(lhs), float(rhs), float(osc_sum)

bad18 = 0; rows18 = []
_rng18 = _random.Random(18)
for (u, K, n, beta, M, Mp, S, kind) in [
        (Fraction(7 ** 9, 5), 16, 3, 8, 1, 2, range(3, 9), "point"),
        (Fraction(10 ** 9 + 7), 12, 3, 7, 2, 3, range(4, 8), "point"),
        (Fraction(0), 24, 2, 6, 2, 1, range(2, 7), "random"),
        (Fraction(31337, 3), 8, 4, 9, 1, 2, range(5, 10), "random"),
        (Fraction(123456789), 10, 3, 8, 2, 2, range(3, 9), "multiple of 3")]:
    if kind == "point": nu18 = {_rng18.randrange(3 ** M): Fraction(1)}
    elif kind == "multiple of 3": nu18 = {3 * _rng18.randrange(3 ** (M - 1)): Fraction(1)}
    else:
        ws = [_rng18.randrange(0, 5) for _ in range(3 ** M)]; ws[0] += 1
        nu18 = {r_: Fraction(w, sum(ws)) for r_, w in enumerate(ws)}
    b_, lhs_, rhs_, osc_ = _free_case(u, K, n, beta, M, Mp, S, nu18)
    bad18 += b_; rows18.append((n, M, Mp, K, kind, lhs_, rhs_))
print("   (n, M, M', K, law, distance, bound): " + ", ".join("(%d, %d, %d, %d, %s, %.3f, %.3f)" % v for v in rows18))
check("N18 a stage from an arbitrary law of the residue (Lemma 37): mixture of translates, oscillation, push-forward, inequality", bad18 == 0)

# N19. The finite ingredients of Lemma 40 (the density of an invariant set varies slowly with
# the scale).  (i) The law p_n of a sum of n geometric variables is unimodal with
# sum_k |p_n(k+1) - p_n(k)| = binom(2n-2, n-1)/4^(n-1) <= (pi (n-1))^(-1/2), and
# sum_k |p_(n+1)(k) - p_n(k)| is at most twice that.  (ii) For every set of odd integers,
# f(L) = (members below 2^L)/(odd integers below 2^L) has |f(L+s) - f(L)| <= 1 - 2^-s + 6/2^L.
# (iii) The covering: if q <= Q, gcd(p, q) = 1 and |q theta - p| < 1/Q, theta = log2 3, then
# every real t is within 1/(2q) + 1/Q of some i theta - k with 0 <= i < q.  (iv) ||j theta|| >=
# (2.1 j)^-13.3 for j <= 2 * 10^6 (exactly up to 3000, in double precision above).
# Mutations that this detects: the bound 1/(2q) alone in (iii) (238 cases fail), the term
# 6/2^L left out of (ii) (3 cases), the factor 2 replaced by 1 in (i) (39 cases), and
# (pi (n - 1/2))^(-1/2) as the bound in (i) (39 cases).  A constant smaller than 6 in (ii) is
# not detected; that constant is not sharp.
import math as _math
from decimal import Decimal as _Dec, getcontext as _getctx
from fractions import Fraction as _Fr
bad19 = 0
for n19 in range(2, 41):
    top = 6 * n19 + 60
    pn = [_pn(n19, k) for k in range(0, top + 2)]
    pn1 = [_pn(n19 + 1, k) for k in range(0, top + 2)]
    tv = sum(abs(pn[k + 1] - pn[k]) for k in range(0, top + 1))
    peak = _Fr(_math.comb(2 * n19 - 2, n19 - 1), 4 ** (n19 - 1))
    if tv != peak - pn[top + 1]: bad19 += 1
    if any(pn[k + 1] < pn[k] for k in range(0, 2 * n19 - 1)) or any(pn[k + 1] > pn[k] for k in range(2 * n19 - 1, top + 1)): bad19 += 1
    if float(peak) > (_math.pi * (n19 - 1)) ** -0.5: bad19 += 1
    if sum(abs(pn1[k] - pn[k]) for k in range(0, top + 2)) > 2 * peak: bad19 += 1
_rng19 = _random.Random(19)
for trial in range(400):
    top = 1 << _rng19.randrange(3, 13)
    kind = trial % 4
    if kind == 0: mem = [_rng19.random() < 0.5 for _ in range(top)]
    elif kind == 1: mem = [(i >> 3) % 2 == 0 for i in range(top)]
    elif kind == 2: mem = [i < top // 3 for i in range(top)]
    else: mem = [i >= top // 3 for i in range(top)]
    pre = [0]
    for i in range(top): pre.append(pre[-1] + (1 if mem[i] else 0))      # i-th odd integer is 2i + 1
    def f19(x):                                                          # x a Fraction >= 2
        cnt = min(top, (x.__ceil__()) // 2)                              # odd integers in [0, x)
        return _Fr(pre[cnt], cnt)
    x = _Fr(_rng19.randrange(2 * 64, 2 * top * 64 // 4 + 2 * 64 + 1), 64)
    x2 = x * _Fr(_rng19.randrange(64, 64 * 4), 64)
    if x2 > 2 * top: x2 = _Fr(2 * top)
    if x2 < x: x2 = x
    if abs(f19(x2) - f19(x)) > (1 - x / x2) + 6 / x: bad19 += 1
_getctx().prec = 60
_theta = _Fr(str(_Dec(3).ln() / _Dec(2).ln()))
cover19 = []
for Q in list(range(2, 200)) + [250, 306, 400, 665, 1000, 1500, 2000, 3000]:
    found = 0
    for q in range(1, Q + 1):
        pp = round(q * _theta)
        if _math.gcd(pp, q) != 1 or abs(q * _theta - pp) >= _Fr(1, Q): continue
        found += 1
        pts = sorted((i * _theta) % 1 for i in range(q))
        gaps = [pts[i + 1] - pts[i] for i in range(q - 1)] + [pts[0] + 1 - pts[-1]]
        radius = max(gaps) / 2
        if radius > _Fr(1, 2 * q) + _Fr(1, Q): bad19 += 1
        cover19.append((Q, q, float(radius), float(_Fr(1, 2 * q) + _Fr(1, Q))))
    if not found: bad19 += 1
for j in range(1, 3001):
    d = abs(j * _theta - round(j * _theta))
    if float(d) < 2.1 ** -13.3 * j ** -13.3: bad19 += 1
_th19 = _math.log2(3); low19 = 1.0                                   # (iv) D(13.3) with c_0 = 2.1^-13.3 for j <= 2 * 10^6,
for j in range(3001, 2 * 10 ** 6 + 1):                               # in double precision: the error of j * theta is below 10^-9
    x = j * _th19; d = abs(x - round(x))                             # and the bound is below 10^-46 in this range
    if d < low19: low19 = d
if low19 < 1e-8: bad19 += 1
print("   covering (Q, q, radius, bound): " + ", ".join("(%d, %d, %.5f, %.5f)" % v for v in cover19 if v[0] in (10, 100, 665, 3000)))
check("N19 ingredients of Lemma 40: variation of the law of a geometric sum, variation of a density with the scale, covering by multiples of log2 3", bad19 == 0)

# N20. The finite ingredients of Lemma 42 and Theorems 43, 44 (sharper forms of the rate).
# (i) Exactly: p_n decreases from 2n - 1 on, so sum_{k > 4n} |p_n(k+1) - p_n(k)| = p_n(4n+1) up
# to the cut, and this is below 2^(-n/2).  (ii) The index bookkeeping of the two difference
# formulas, on exact solutions e^{sL} of the relation (s a root of e^{s theta} = 2 e^s - 1
# near 2 pi i j):  e^s - 1 = sum_k (p_n(k+1) - p_n(k)) e^{s(n theta - k)}  and
# e^{s theta} - 1 = sum_k (p_n(k) - p_{n+1}(k)) e^{s((n+1) theta - k)}.  (iii) These solutions
# satisfy the inequality of Lemma 42: |e^s - 1| e^{Re s L/2} <= (pi (n-1))^{-1/2}, n = floor(L/8),
# for every j <= 3000 with ||j theta|| <= 0.05 and L = 16 ... 10^7; the largest ratio is printed.
# (iv) eta_{k+1} = (1/2 + eta_k)/(nu + 1) has eta_k = (1 - (nu+1)^-k)/(2 nu), the exponent identity
# of step (ii) of Theorem 43 holds, and eta_3 > 0.0375 for nu = 13.3.  (v) Exactly, for step
# functions: F_m(L + s) - F_m(L) = int_0^s (F_{m-1}(L + u + 1) - F_{m-1}(L + u)) du, m = 1, 2.
# Mutations that this detects: p_n(k) - p_n(k-1) in the first formula of (ii) (16 cases fail),
# n theta for (n+1) theta in the second (16 cases), the bound of (iii) multiplied by 0.2 (67
# frequencies fail), a shift by 7/8 in the place of 1 in (v) (56 of 60 cases).  Not detected:
# the distance from the limit taken at L in the place of L/2 in (iii); these solutions decay
# too slowly to tell the two apart.  (iii) is a test on the extremal examples, not a proof.
import cmath as _cm
bad20 = 0
for n20 in range(2, 41):
    top = 12 * n20 + 60
    pn = [_pn(n20, k) for k in range(0, top + 2)]
    if any(pn[k + 1] > pn[k] for k in range(2 * n20 - 1, top + 1)): bad20 += 1
    tail = sum(abs(pn[k + 1] - pn[k]) for k in range(4 * n20 + 1, top + 1))
    if tail != pn[4 * n20 + 1] - pn[top + 1]: bad20 += 1
    if pn[4 * n20 + 1] > _Fr(1, 2) ** (n20 // 2 + 1) * 2: bad20 += 1
_th20 = _math.log2(3); _dl20 = 2 - _th20
def _root20(j):
    x = j * _th20; eta = x - round(x)
    e = 1j * 2 * _math.pi * eta / _dl20; rot = _cm.exp(1j * 2 * _math.pi * eta)
    for _ in range(80):
        Fv = rot * _cm.exp(e * _th20) - 2 * _cm.exp(e) + 1
        dF = _th20 * rot * _cm.exp(e * _th20) - 2 * _cm.exp(e)
        e -= Fv / dF
    return 1j * 2 * _math.pi * j + e, e, rot
id20 = 0
for j in (12, 41, 53, 306):
    sj, e, rot = _root20(j)
    if abs(rot * _cm.exp(e * _th20) - 2 * _cm.exp(e) + 1) > 1e-13 or not (-0.69 < sj.real < 0): bad20 += 1
    for n20 in (4, 8, 16, 32):
        top = 40 * n20 + 400
        pn = [float(_pn(n20, k)) for k in range(0, top + 2)]
        pn1 = [float(_pn(n20 + 1, k)) for k in range(0, top + 2)]
        ph = lambda t, k: _cm.exp(e * (t * _th20 - k)) * _cm.exp(1j * 2 * _math.pi * ((j * t * _th20) % 1.0))   # e^{s(t theta - k)}, s = 2 pi i j + e
        a1 = sum((pn[k + 1] - pn[k]) * ph(n20, k) for k in range(0, top + 1))
        a2 = sum((pn[k] - pn1[k]) * ph(n20 + 1, k) for k in range(0, top + 1))
        id20 += 2
        if abs(a1 - (_cm.exp(e) - 1)) > 1e-9: bad20 += 1
        if abs(a2 - (rot * _cm.exp(e * _th20) - 1)) > 1e-9: bad20 += 1
worst20 = 0.0; nfreq20 = 0
for j in range(1, 3001):
    x = j * _th20
    if abs(x - round(x)) > 0.05: continue
    sj, e, rot = _root20(j)
    if not (-0.69 < sj.real < 0): bad20 += 1; continue
    nfreq20 += 1
    L = 16.0
    while L <= 1e7:
        n20 = int(L // 8)
        lhs = abs(_cm.exp(e) - 1) * _math.exp(sj.real * L / 2)
        rhs = (_math.pi * (n20 - 1)) ** -0.5
        worst20 = max(worst20, lhs / rhs)
        if lhs > rhs: bad20 += 1; break
        L *= 1.05
nu20 = _Fr(133, 10); eta = _Fr(0); etas20 = []
for k in range(1, 6):
    nxt = (_Fr(1, 2) + eta) / (nu20 + 1)
    if nu20 * nxt - _Fr(1, 2) - eta != -nxt: bad20 += 1
    if nxt != (1 - (nu20 + 1) ** -k) / (2 * nu20): bad20 += 1
    eta = nxt; etas20.append(float(eta))
if not (etas20[0] == float(_Fr(10, 286)) and etas20[2] > 0.0375 and etas20[4] < float(1 / (2 * nu20))): bad20 += 1
_random.seed(20)
for _ in range(60):
    hh = _Fr(1, 8); cells = [_Fr(_random.randint(0, 16), 16) for _ in range(8 * 14)]
    F0 = lambda i: cells[i]                                          # f on [i/8, (i+1)/8)
    F1 = [hh * sum(cells[i + r] for r in range(8)) for i in range(8 * 12)]            # F_1 at i/8, piecewise linear
    F2 = [hh * sum((F1[i + r] + F1[i + r + 1]) / 2 for r in range(8)) for i in range(8 * 10)]
    i0 = _random.randint(0, 8 * 8); ns = _random.randint(1, 8)
    r1 = hh * sum(cells[i0 + 8 + r] - cells[i0 + r] for r in range(ns))
    r2 = hh * sum((F1[i0 + 8 + r] - F1[i0 + r] + F1[i0 + 8 + r + 1] - F1[i0 + r + 1]) / 2 for r in range(ns))
    if F1[i0 + ns] - F1[i0] != r1 or F2[i0 + ns] - F2[i0] != r2: bad20 += 1
print("   %d index identities on exact solutions; %d frequencies j <= 3000 with ||j theta|| <= 0.05, largest ratio in the inequality of Lemma 42: %.3f; eta_1 ... eta_5 for nu = 13.3: %s"
      % (id20, nfreq20, worst20, ", ".join("%.5f" % v for v in etas20)))
check("N20 ingredients of Lemma 42 and Theorems 43, 44: tails of the variation, difference formulas on exact solutions, the exponent recursion, differences of averages over a binary digit", bad20 == 0)

# N21. The finite ingredients of Lemma 45 and Theorems 46, 47 (the levels of a tree).
# (i) The levels: for a = 1, 5, 7 and the odd N < 2^15, the sets built from the root by taking
# predecessors (N != a with Syr(N) in the level before) are the sets { r_a(N) = j }, j <= 4.
# The sums W_1(1) = sum_{k >= 2} 3/(4^k - 1) and W_2(1), W_1(5), W_2(5), W_1(7) from the
# predecessor tree agree with the values of the note, which src/levels.c finds by iterating
# forward.  (ii) n(Lambda), the number of odd integers of [2^Lambda, 2^(Lambda+1)): for every odd
# N < 400 (and thirty larger ones) and Lambda in (log2 N - 1, log2 N], |n - 2^(Lambda-1)| < 1, 2^(Lambda-2) <= n <= 3N/2,
# and the integral of 1/n over that range is within 32/N^2 of 2/(N ln 2) (computed exactly,
# piece by piece).  (iii) The block of the family I_(u - j theta + m) that contains N is the one
# with Lambda = log2 N - frac(xi(N) - u), and there 2^(1-Lambda) = (2/N) 2^frac(xi(N) - u).
# (iv) v(sigma) = sum_k 2^-k e^(-sigma (k - theta)) = e^(sigma theta)/(2 e^sigma - 1), v(ln 2) = 1,
# v < 1 on (0, ln 2), (1 - v(sigma))/sigma -> delta; int_0^1 2^t e^(2 pi i k t) dt = 1/(ln 2 + 2 pi i k);
# (ln 2 / 2) delta = ln(4/3)/2.  (v) The local limit theorem in the form used: the largest
# value over s of |sqrt(k) p_k(s) - (4 pi)^(-1/2) exp(-(s - 2k)^2/(4k))| for k = 50, 200, 800 (it
# falls like k^(-1/2)).  (vi) The constant 1/delta on the exact model g_0 = 1[0, 1), g_j = V g_(j-1):
# there g_j(Lambda) = p_j(floor(Lambda + j theta)), the sum over j tends to 1/delta, and the
# L^1 distance of g_j from phi_j (here Psi = 1) falls with j.  (vii) For a 1-periodic indicator F
# and the normal density with mean k delta and variance 2k, int phi F(. + c) <= 2 int_0^1 F, and
# the part outside |Lambda - k delta| <= T sqrt(k) is at most (8/T^2) int_0^1 F when T sqrt(k) >= 2.
# (viii) The left side of Lemma 45 computed here from the definitions, for a = 1 at Lambda = 8,
# 12, 16 against the values of the note (which src/levels.c computes), its fall by more than 3
# from 8 to 12 and from 12 to 16, and its size for a = 5, 7 at 16.  Three changed versions of
# the relation are told apart at Lambda = 16: the level not lowered (g_j against V g_j; 13.5
# times the true value), the shift 1.5 in the place of log2 3 (4.1 times), the weights
# 2 * 3^-k (2.5 times).  The last two are close because the terms of V vary slowly with k.
_memo21 = {}
def _r21(N, a):                                               # steps to the first visit of a; None if 1 comes first
    path = []
    while N != a and (a, N) not in _memo21:
        if N == 1: break
        path.append(N)
        N = 3 * N + 1
        while N % 2 == 0: N //= 2
    val = 0 if N == a else _memo21.get((a, N))                # None when the orbit reached 1 before a
    for M in reversed(path):
        val = None if val is None else val + 1
        if M < (1 << 22): _memo21[(a, M)] = val
    return val
bad21 = 0
_X21 = 1 << 15
for a21 in (1, 5, 7):
    fw = {}
    for N in range(1, _X21, 2):
        rr = _r21(N, a21)
        if rr is not None and rr <= 4: fw.setdefault(rr, set()).add(N)
    lev = {a21}
    for j in range(0, 5):
        if set(x for x in lev if x < _X21) != fw.get(j, set()): bad21 += 1
        nxt = set()
        for M in lev:
            if M % 3 == 0: continue
            k = 1
            while True:
                num = (M << k) - 1
                if num >= 3 * _X21 * 4 ** (4 - j): break       # predecessors far above 2^15 cannot come back below it in the levels left
                if num % 3 == 0:
                    N = num // 3
                    if N % 2 == 1 and N != a21: nxt.add(N)
                k += 1
        lev = nxt
def _W21(a, depth, top=200):
    lev = {a: 1}
    for _ in range(depth):
        nxt = {}
        for M in lev:
            if M % 3 == 0: continue
            for k in range(1, top):
                num = (M << k) - 1
                if num >> top: break
                if num % 3 == 0 and (num // 3) != a: nxt[num // 3] = 1
        lev = nxt
    return sum(1.0 / N for N in lev)
w11 = sum(3.0 / (4 ** k - 1) for k in range(2, 120))
for got, want in ((w11, 0.263293), (_W21(1, 1, 120), 0.263293), (_W21(1, 2, 70), 0.453326),
                  (_W21(5, 1, 120), 0.43538), (_W21(5, 2, 70), 0.11794), (_W21(7, 1, 120), 0.14708)):
    if abs(got - want) > 6e-6: bad21 += 1
worst21 = 0.0
_random.seed(211)
for N in list(range(1, 400, 2)) + [2 * _random.randint(200, 2500) + 1 for _ in range(30)]:
    # x = 2^Lambda runs over (N/2, N]; n changes when x passes an odd m (lost) or 2x passes an odd m' (gained)
    cuts = sorted(set([_Fr(N, 2), _Fr(N)] + [_Fr(m) for m in range(1, N + 1, 2) if 2 * m > N]
                      + [_Fr(m, 2) for m in range(N + 2 - (N % 2 == 0), 2 * N + 1, 2)]))
    cuts = [c for c in cuts if _Fr(N, 2) <= c <= N]
    integral = 0.0
    for lo, hi in zip(cuts, cuts[1:]):
        mid = (lo + hi) / 2                                  # the interval [mid, 2 mid)
        nn = _math.ceil((2 * mid - 1) / 2) - _math.ceil((mid - 1) / 2)     # odd m with mid <= m < 2 mid
        if N < 60 and nn != sum(1 for m in range(1, 2 * N + 2, 2) if mid <= m < 2 * mid): bad21 += 1
        half = float(mid) / 2                                 # 2^(Lambda-1)
        if not (abs(nn - half) < 1 and nn >= half / 2 and nn <= _Fr(3 * N, 2) and nn >= 1): bad21 += 1
        integral += (_math.log2(hi) - _math.log2(lo)) / nn
    err = abs(integral - 2 / (N * _math.log(2)))
    worst21 = max(worst21, err * N * N)
    if err > 32.0 / (N * N): bad21 += 1
_th21 = _math.log2(3); _dl21 = 2 - _th21
_random.seed(21)
for _ in range(2000):
    N = 2 * _random.randint(1, 10 ** 9) + 1; j = _random.randint(0, 400); u = _random.random() * 6 - 3
    xi = (_math.log2(N) + j * _th21) % 1.0
    fr = (xi - u) % 1.0
    if fr < 1e-9 or fr > 1 - 1e-9: continue
    Lam = _math.log2(N) - fr
    m = Lam - (u - j * _th21)
    if abs(m - round(m)) > 1e-7 or not (2 ** Lam <= N < 2 ** (Lam + 1)): bad21 += 1
    if abs(2 ** (1 - Lam) - (2 / N) * 2 ** fr) > 1e-9 * 2 ** (1 - Lam): bad21 += 1
for sg in (0.01, 0.1, 0.3, 0.5, 0.69):
    series = sum(2.0 ** -k * _math.exp(-sg * (k - _th21)) for k in range(1, 200))
    v = _math.exp(sg * _th21) / (2 * _math.exp(sg) - 1)
    if abs(series - v) > 1e-12 or not (0 < v < 1): bad21 += 1
if abs(_math.exp(_math.log(2) * _th21) / (2 * 2 - 1) - 1) > 1e-12: bad21 += 1
sg = 1e-5
if abs((1 - _math.exp(sg * _th21) / (2 * _math.exp(sg) - 1)) / sg - _dl21) > 1e-4: bad21 += 1
if abs(_math.log(2) / 2 * _dl21 - _math.log(4 / 3) / 2) > 1e-15: bad21 += 1
for kf in range(-4, 5):
    nq = 4000; acc = 0
    for i in range(nq + 1):                                   # Simpson
        t = i / nq; wgt = 1 if i in (0, nq) else (4 if i % 2 else 2)
        acc += wgt * 2 ** t * _cm.exp(2j * _math.pi * kf * t)
    acc *= 1 / (3 * nq)
    if abs(acc - 1 / (_math.log(2) + 2j * _math.pi * kf)) > 1e-9: bad21 += 1
def _lp21(k, s):                                              # log of p_k(s)
    if s < k: return -1e300
    return _math.lgamma(s) - _math.lgamma(k) - _math.lgamma(s - k + 1) - s * _math.log(2)
llt21 = []
for k in (50, 200, 800):
    sup = 0.0
    for s in range(k, 6 * k):
        sup = max(sup, abs(_math.sqrt(k) * _math.exp(_lp21(k, s)) - (4 * _math.pi) ** -0.5 * _math.exp(-(s - 2 * k) ** 2 / (4 * k))))
    llt21.append(sup)
if not (llt21[0] > llt21[1] > llt21[2] and llt21[2] < 0.01 and llt21[0] * _math.sqrt(50) < 2 * llt21[2] * _math.sqrt(800)): bad21 += 1
ren21 = []
for Lam in (30.0, 60.3, 120.7):
    tot = sum(_math.exp(_lp21(j, _math.floor(Lam + j * _th21))) for j in range(1, int(8 * Lam) + 50))
    ren21.append(tot)
    if abs(tot - 1 / _dl21) > 0.02: bad21 += 1
l1_21 = []
for j in (50, 200, 800):
    acc = 0.0; step = 0.05
    Lam = j * _dl21 - 12 * _math.sqrt(2 * j)
    while Lam < j * _dl21 + 12 * _math.sqrt(2 * j):
        g = _math.exp(_lp21(j, _math.floor(Lam + j * _th21)))
        ph = (4 * _math.pi * j) ** -0.5 * _math.exp(-(Lam - j * _dl21) ** 2 / (4 * j))
        acc += abs(g - ph) * step; Lam += step
    l1_21.append(acc)
if not (l1_21[0] > l1_21[1] > l1_21[2] and l1_21[2] < 0.03): bad21 += 1
def _Phi21(x): return 0.5 * (1 + _math.erf(x / _math.sqrt(2)))
per21 = 0.0; tail21 = 0.0
for k in (1, 2, 5, 30, 400):
    sd = _math.sqrt(2 * k); mean = k * _dl21
    for w in (0.01, 0.2, 0.7):
        for c in (0.0, 0.13, 0.5, 0.77):
            tot = 0.0; out = {2.0: 0.0, 4.0: 0.0}
            for m in range(int(mean - 12 * sd) - 2, int(mean + 12 * sd) + 3):
                lo, hi = m - c, m - c + w                     # F(Lambda + c) = 1 on [m - c, m - c + w)
                tot += _Phi21((hi - mean) / sd) - _Phi21((lo - mean) / sd)
                for T in out:
                    if T * _math.sqrt(k) < 2: continue
                    for a_, b_ in ((max(lo, mean + T * _math.sqrt(k)), hi), (lo, min(hi, mean - T * _math.sqrt(k)))):
                        if b_ > a_: out[T] += _Phi21((b_ - mean) / sd) - _Phi21((a_ - mean) / sd)
            per21 = max(per21, tot / w)
            if tot > 2 * w: bad21 += 1
            for T in out:
                tail21 = max(tail21, out[T] / (8 / T ** 2 * w))
                if out[T] > 8 / T ** 2 * w: bad21 += 1
def _lhs21(Lam, a, mut=0):
    def law(lo, hi):
        d = {}; cnt = 0
        m = int(_math.ceil(lo)); m += (m % 2 == 0)
        while m < hi:
            cnt += 1; rr = _r21(m, a)
            if rr is not None: d[rr] = d.get(rr, 0) + 1
            m += 2
        return {j: c / cnt for j, c in d.items()} if cnt else {}
    g = law(_Fr(2 ** Lam), _Fr(2 ** (Lam + 1)))                # Lam is an integer here; the ends are exact
    mix = {}
    for k in range(1, 60):
        lo = _Fr(3 * 2 ** Lam, 2 ** k) if mut != 2 else 2.0 ** (Lam + 1.5 - k)
        if 2 * lo <= 1: break
        wk = 2.0 ** -k if mut != 3 else 2 * 3.0 ** -k
        for j, pr in law(lo, 2 * lo).items():
            jj = j + (1 if mut != 1 else 0)
            mix[jj] = mix.get(jj, 0.0) + wk * pr
    return sum(abs(g.get(j, 0.0) - mix.get(j, 0.0)) for j in set(g) | set(mix))
step21 = {(8, 1): _lhs21(8, 1), (12, 1): _lhs21(12, 1), (16, 1): _lhs21(16, 1), (16, 5): _lhs21(16, 5), (16, 7): _lhs21(16, 7)}
if abs(step21[(8, 1)] - 0.261) > 6e-4 or abs(step21[(12, 1)] - 0.0669) > 6e-5 or abs(step21[(16, 1)] - 0.0197) > 6e-5: bad21 += 1
if not (step21[(16, 5)] < 0.03 and step21[(16, 7)] < 0.03 and step21[(12, 1)] < step21[(8, 1)] / 3 and step21[(16, 1)] < step21[(12, 1)] / 3): bad21 += 1
mut21 = [_lhs21(16, 1, mm) for mm in (1, 2, 3)]
if not (mut21[0] > 10 * step21[(16, 1)] and mut21[1] > 3 * step21[(16, 1)] and mut21[2] > 2 * step21[(16, 1)]): bad21 += 1
print("   integral of 1/n against 2/(N ln 2): largest error times N^2 = %.3f (bound 32); local limit sup for k = 50, 200, 800: %s; sum over j on the exact model at Lambda = 30, 60.3, 120.7: %s (1/delta = %.4f); L^1 distance from the normal density, j = 50, 200, 800: %s"
      % (worst21, ", ".join("%.4f" % v for v in llt21), ", ".join("%.4f" % v for v in ren21), 1 / _dl21, ", ".join("%.4f" % v for v in l1_21)))
print("   periodic bound: largest int phi F / int F = %.3f (bound 2), largest tail ratio %.3f (bound 1); left side of Lemma 45: a = 1: %.4f (Lambda = 8), %.5f (12), %.5f (16); a = 5: %.5f, a = 7: %.5f (16); at 16 with the level not lowered, the shift 1.5 for log2 3, the weights 2 * 3^-k: %s"
      % (per21, tail21, step21[(8, 1)], step21[(12, 1)], step21[(16, 1)], step21[(16, 5)], step21[(16, 7)], ", ".join("%.3f" % v for v in mut21)))
check("N21 ingredients of Lemma 45 and Theorems 46, 47: the levels by predecessors, the integral of a level against its reciprocal sum, the block of a member, the transform of one step, the local limit theorem, the constant 1/delta, the periodic bounds, the one-step relation on real blocks", bad21 == 0)


# ---------------------------------------------------------------------------------------------
# N22. The finite ingredients of Lemma 48, Proposition 49 and Corollary 50 (the three counts of
# the handoff inside the window 2D).
import bisect as _bis22, math as _m22, random as _rd22
from fractions import Fraction as _F22
def _r22(n):                                                  # odd steps to 1, for every positive integer
    c = 0
    while n != 1:
        if n & 1: n = 3 * n + 1; c += 1
        else: n >>= 1
    return c
def _odd_in22(lo, hi):                                        # the odd integers m with lo <= m < hi (exact ends)
    m = -((-lo.numerator) // lo.denominator) if isinstance(lo, _F22) else lo
    if m % 2 == 0: m += 1
    out = []
    while m < hi: out.append(m); m += 2
    return out
bad22 = 0
_rng22 = _rd22.Random(22)
# (a) the exact part of Proposition 49 on small windows of any length
for _ in range(300):
    x = _rng22.randrange(1, 4000); L = _rng22.randrange(1, 200)
    rD = [_r22(n) for n in range(x, x + L)]
    rO = [_r22(2 * n + 1) for n in range(x, x + L)]
    r2 = [_r22(n) for n in range(2 * x, 2 * x + 2 * L)]
    r3 = [_r22(n) for n in range(3 * x, 3 * x + 3 * L)]
    R = _rng22.choice(sorted(set(rD)) + [10 ** 9]); S = R + _rng22.choice([-1, 0, 2, 3, 10])
    le = lambda arr, T: sum(1 for v in arr if v <= T)
    if le(r2, R) != le(rD, R) + le(rO, R): bad22 += 1          # C_T(2D) = Ev_T + O_T
    tot = 0; nk_pos = 0; approx = _F22(0)
    for k in range(1, 80):
        odd = _odd_in22(_F22(3 * x, 2 ** (k - 1)), _F22(3 * x + 3 * L, 2 ** (k - 1)))
        if abs(len(odd) - _F22(3 * L, 2 ** k)) > 1: bad22 += 1
        if odd:
            nk_pos += 1
            if not 2 ** (k - 1) < 3 * x + 3 * L: bad22 += 1
            hit = sum(1 for m in odd if _r22(m) <= S)
            tot += hit; approx += _F22(3 * L, 2 ** k) * _F22(hit, len(odd))
    if tot != le(r3, S): bad22 += 1                           # C_S(3D) = sum_k n_k * (share of J_k)
    if nk_pos > _m22.log2(x + L) + 3: bad22 += 1
    if abs(tot - approx) > nk_pos: bad22 += 1
    lhs = le(rD, R) + le(r2, R) - le(r3, S)
    if lhs != 2 * le(rD, R) + le(rO, R) - le(r3, S): bad22 += 1
    if 2 * le(rD, R) + le(rO, R) - 3 * le(rO, S + 1) != 2 * (le(rD, R) - le(rO, R)) - 3 * (le(rO, S + 1) - le(rO, R)): bad22 += 1
# (a') the rounding term of Proposition 49 without the position: | C_S(3D) - 3L sum_k 2^{-k} (share
# of J_k) | < k_0 + 1 <= log2 L + 4 with k_0 = ceil(log2(3L)), also for x far above 2^{3L}
_rng22b = _rd22.Random(2213); _worst22 = 0.0
for _ in range(160):
    L = _rng22b.choice([1, 2, 3, 5, 8, 13, 40, 64, 100, 200])
    x = _rng22b.randrange(1, 60) if _ % 2 else _rng22b.randrange(1, 2 ** _rng22b.randrange(8, 61))
    k0 = _m22.ceil(_m22.log2(3 * L))
    if not (3 * L <= 2 ** k0 and k0 + 1 <= _m22.log2(L) + 4): bad22 += 1
    S = _rng22b.choice([0, 1, 3, 10, 40, 150, 10 ** 9])
    tot = 0; approx = _F22(0); tail = 0; low = _F22(0); high = _F22(0); mass = _F22(0)
    for k in range(1, 3 * L.bit_length() + x.bit_length() + 8):
        odd = _odd_in22(_F22(3 * x, 2 ** (k - 1)), _F22(3 * x + 3 * L, 2 ** (k - 1)))
        w = _F22(3 * L, 2 ** k)
        if abs(len(odd) - w) >= 1: bad22 += 1                 # |n_k - 3L/2^k| < 1
        share = _F22(sum(1 for m in odd if _r22(m) <= S), len(odd)) if odd else _F22(0)
        tot += len(odd) * share; approx += w * share
        if k <= k0: low += abs((len(odd) - w) * share)
        else: tail += len(odd); mass += w; high += (len(odd) - w) * share
    if tot != sum(1 for n in range(3 * x, 3 * x + 3 * L) if _r22(n) <= S): bad22 += 1
    if tail > 1 or mass > 1 or abs(high) > 1 or not low < k0: bad22 += 1
    if tail != sum(1 for n in range(3 * x, 3 * x + 3 * L) if n % 2 ** k0 == 0): bad22 += 1
    if not abs(tot - approx) < k0 + 1: bad22 += 1
    _worst22 = max(_worst22, float(abs(tot - approx)) / (_m22.log2(L) + 4))
if not 0.2 < _worst22 < 1: bad22 += 1
# (b) the counts in the proof of Lemma 48
for _ in range(400):
    Lam = _rng22.uniform(2, 14); u = _F22(_rng22.randrange(0, 10 ** 6), _rng22.randrange(1, 50)); ln = _F22(2 ** Lam)
    if len(_odd_in22(u, u + ln)) < 2 ** (Lam - 1) - 1 or len(_odd_in22(u, u + ln)) < 2 ** (Lam - 2): bad22 += 1
    c = _rng22.randrange(1, int(Lam))
    if len(_odd_in22(3 * u / 2 ** c, 3 * (u + ln) / 2 ** c)) < 2 ** (Lam - c): bad22 += 1
    a = _rng22.randrange(1, 50, 2); beta = _rng22.randrange(1, 9)
    if len(_odd_in22(_F22(0), _F22(2 ** beta * a) + _F22(1, 10 ** 9))) > 2 ** (beta - 1) * a + 1: bad22 += 1
# (c) the middle step on real windows: | C_S(3D) - 3 O_{S+1} | / L, and what a wrong form gives
def _win22(x, L):
    ev = sorted(_r22(n) for n in range(x, x + L))
    od = sorted(_r22(2 * n + 1) for n in range(x, x + L))
    r3 = sorted(_r22(n) for n in range(3 * x, 3 * x + 3 * L))
    return ev, od, r3
le22 = _bis22.bisect_right
worst22 = {}; sg22 = [0.0] * 5; cnt22 = 0
for L in (256, 300):
    worst22[L] = 0.0
    for _ in range(12):
        x = _rng22.getrandbits(_rng22.randrange(24, 35)) | (1 << 23)
        ev, od, r3 = _win22(x, L); med = ev[L // 2]
        for S in range(med - 30, med + 31):
            worst22[L] = max(worst22[L], abs(le22(r3, S) - 3 * le22(od, S + 1)) / L)
        for S in range(med - 2, med + 3):
            c3 = le22(r3, S); cnt22 += 1
            sg22[0] += (c3 - 3 * le22(od, S + 1)) / L         # the statement
            sg22[1] += (c3 - 3 * le22(od, S)) / L             # budget not raised
            sg22[2] += (c3 - 3 * le22(od, S + 2)) / L         # budget raised twice
            sg22[3] += (c3 - 3 * le22(ev, S + 1)) / L         # even members in place of odd ones
            sg22[4] += (c3 - 2.5 * le22(od, S + 1)) / L       # factor 2.5
sg22 = [v / cnt22 for v in sg22]
if not (worst22[256] < 4 * 2 ** -4 and worst22[300] < 4 * 2 ** -4): bad22 += 1
if not (abs(sg22[0]) < 0.03 and sg22[1] > 0.08 and sg22[2] < -0.06 and sg22[3] < -0.1 and sg22[4] > 0.15): bad22 += 1
# (d) the left side of Lemma 48 on windows that do not start at a power of two
def _lhs22(u, Lam, a=1):
    def law(lo, hi):
        odd = _odd_in22(lo, hi); d = {}
        for m in odd:
            c = 0; n = m
            while n != a and n != 1: n = 3 * n + 1; c += 1; n //= (n & -n)
            if n == a: d[c] = d.get(c, 0) + 1
        return {j: v / len(odd) for j, v in d.items()} if odd else {}
    lo, hi = _F22(u), _F22(u) + 2 ** Lam
    g = law(lo, hi); mix = {}
    for k in range(1, 70):
        if 3 * hi / 2 ** k <= 1: break
        for j, pr in law(3 * lo / 2 ** k, 3 * hi / 2 ** k).items(): mix[j + 1] = mix.get(j + 1, 0.0) + 2.0 ** -k * pr
    return sum(abs(g.get(j, 0.0) - mix.get(j, 0.0)) for j in set(g) | set(mix))
l48 = [_lhs22(_rng22.getrandbits(30) | (1 << 29), 10), _lhs22(_rng22.getrandbits(30) | (1 << 29), 13), _lhs22(3 * 2 ** 20 + 12345, 13, 7)]
if not (l48[0] < 6 * 2 ** -5 and l48[1] < 6 * 2 ** -6.5 and l48[2] < 6 * 2 ** -6.5): bad22 += 1
# (e) Corollary 50 (b) for the orbits through 7 and through 5 (invariant above the root), with true fates
def _thr22(n, a):
    while n % 2 == 0: n //= 2
    while n != a and n != 1: n = 3 * n + 1; n //= (n & -n)
    return 1 if n == a else 0
e50 = {}; d50 = {}; f50 = {}
for a in (7, 5):
    e50[a] = 0.0; d50[a] = 0.0; f50[a] = [0.0, 0.0]
    for _ in range(16):
        x = _rng22.getrandbits(28) | (1 << 27); L = 512
        gD = sum(_thr22(n, a) for n in range(x, x + L)); gO = sum(_thr22(2 * n + 1, a) for n in range(x, x + L))
        g2 = sum(_thr22(n, a) for n in range(2 * x, 2 * x + 2 * L)); g3 = sum(_thr22(n, a) for n in range(3 * x, 3 * x + 3 * L))
        if g2 != gD + gO: bad22 += 1
        dG = gD + g2 - g3; dC = (L - gD) + (2 * L - g2) - (3 * L - g3)
        if dG + dC != 0: bad22 += 1
        e50[a] += abs(dG - 2 * (gD - gO)) / L / 16; d50[a] += abs(dG) / L / 16
        f50[a][0] += abs(dG - (gD - gO)) / L / 16; f50[a][1] += abs(dG - 3 * (gD - gO)) / L / 16      # wrong factors 1 and 3
    if not (e50[a] < 4 * 2 ** -4.5 and e50[a] < 0.6 * d50[a] and e50[a] < 0.8 * min(f50[a])): bad22 += 1
print("   | C_S(3D) - 3 O_(S+1) | / L, largest over 12 windows and 61 budgets: %.4f (L = 256), %.4f (L = 300); mean of the signed difference near the median budget: %.4f; with O_S: %.4f, O_(S+2): %.4f, the even members: %.4f, the factor 2.5: %.4f"
      % (worst22[256], worst22[300], sg22[0], sg22[1], sg22[2], sg22[3], sg22[4]))
print("   left side of Lemma 48 on windows at 2^29: %.4f (length 2^10), %.4f (2^13); root 7 at 3 * 2^20: %.4f; Corollary 50 (b), mean |Delta - 2 (Ev - O)| / L and mean |Delta| / L at L = 512: root 7: %.4f, %.4f (with the factors 1 and 3 for 2: %.4f, %.4f); root 5: %.4f, %.4f (%.4f, %.4f)"
      % (l48[0], l48[1], l48[2], e50[7], d50[7], f50[7][0], f50[7][1], e50[5], d50[5], f50[5][0], f50[5][1]))
check("N22 ingredients of Lemma 48, Proposition 49 and Corollary 50: the exact decomposition of the count in 3D by the power of two, the counts in the proof of Lemma 48, the middle step and the one-step relation on real windows, the two-set form for the orbits through 7 and through 5", bad22 == 0)


# ---------------------------------------------------------------------------------------------
# N23. Proposition 51: the point masses of Syrac(Z/3^n) are sums over the levels of a tree.
import math as _m23
from fractions import Fraction as _F23
def _atoms23(nmax):                                           # exact laws of F_n(Geom(2)^n) mod 3^n, n = 0 ... nmax
    P = [_F23(1)]; out = [P]
    for n in range(1, nmax + 1):
        m, mp = 3 ** n, 3 ** (n - 1); per = 2 * mp            # 2 has order 2 * 3^(n-1) modulo 3^n
        Pn = [_F23(0)] * m
        for x in range(m):
            tot = _F23(0); pw = 1
            for a in range(1, per + 1):
                pw = pw * 2 % m
                if (pw * x - 1) % 3 == 0: tot += _F23(1, 2 ** a) * P[((pw * x - 1) % m) // 3]
            Pn[x] = tot / (1 - _F23(1, 2 ** per))             # the valuations a, a + per, a + 2 per, ...
        P = Pn; out.append(P)
    return out
def _level23(a, n, cap):                                      # (N, total valuation, s) for the N <= cap with Syr^n(N) = a and no earlier visit
    lev = [(a, 0, 0.0)]
    for _ in range(n):
        nxt = []
        for M, t, s in lev:
            if M % 3 == 0: continue
            k = 1 if M % 3 == 2 else 2
            while (2 ** k * M - 1) // 3 <= cap:
                N = (2 ** k * M - 1) // 3
                if N != a: nxt.append((N, t + k, s + _m23.log2(1 + 1 / (3 * N))))
                k += 2
        lev = nxt
    return lev
bad23 = 0
_P23 = _atoms23(4)
for n in range(5):
    if sum(_P23[n]) != 1 or any(_P23[n][x] != 0 for x in range(0, 3 ** n, 3) if n >= 1): bad23 += 1
_cap23 = 2 ** 64
for a in (5, 7, 11, 13, 17, 27):                              # not on a cycle
    for n in range(1, 5):
        lev = _level23(a, n, _cap23)
        for N, t, s in lev[:200]:
            c = 0; x = N                                      # the definitions: n Syracuse steps of N end at a with total valuation t
            for _ in range(n): x = 3 * x + 1; v = (x & -x).bit_length() - 1; x >>= v; c += v
            if x != a or c != t: bad23 += 1
            if abs(3.0 ** n * 2.0 ** -t - (a / N) * 2.0 ** -s) > 1e-12 * 3.0 ** n * 2.0 ** -t: bad23 += 1
        atom = float(3 ** n * _P23[n][a % 3 ** n])
        tree = sum(3.0 ** n * 2.0 ** -t for N, t, s in lev)
        if abs(tree - atom) > 1e-9: bad23 += 1
        if not atom <= a * sum(1.0 / N for N, t, s in lev) + 1e-9: bad23 += 1
if any(s < 0 for N, t, s in _level23(7, 3, _cap23)): bad23 += 1
a1_23 = []
for n in range(1, 5):                                         # the root 1, which is fixed with valuation 2
    tot = 0.75 ** n                                           # level 0: N = 1, s = 0
    for j in range(1, n + 1): tot += 0.75 ** (n - j) * sum(3.0 ** j * 2.0 ** -t for N, t, s in _level23(1, j, _cap23))
    a1_23.append(tot)
    if abs(tot - float(3 ** n * _P23[n][1])) > 1e-9: bad23 += 1
print("   3^n P(Syrac(Z/3^n) = a) for n = 1 ... 4: a = 1: %s; a = 5: %s; a = 7: %s"
      % (", ".join("%.5f" % v for v in a1_23), ", ".join("%.5f" % float(3 ** n * _P23[n][5 % 3 ** n]) for n in range(1, 5)), ", ".join("%.5f" % float(3 ** n * _P23[n][7 % 3 ** n]) for n in range(1, 5))))
check("N23 Proposition 51: the exact law of Syrac(Z/3^n) for n <= 4, its point masses against the sums over the levels of the trees of 5, 7, 11, 13, 17, 27 and of the root 1, the weight (a/N) 2^-s of a member", bad23 == 0)


# ---------------------------------------------------------------------------------------------
# N24. The first level sums without sampling, and the first-moment identity behind the centre of a level.
import math as _m24, sys as _s24
_s24.setrecursionlimit(10000)
_th24 = _m24.log2(3); _dl24 = 2 - _th24
_JM24 = 8; _X24 = 1 << 22
_A24 = [[1.0]]                                               # A_m(rho) = 3^m P(Syrac(Z/3^m) = rho), floating point
for m in range(1, _JM24 + 1):
    mod, mp = 3 ** m, 3 ** (m - 1); row = [0.0] * mod
    for x in range(mod):
        if x % 3 == 0: continue
        tot = 0.0; pw = 1
        for k in range(1, 70):
            pw = pw * 2 % mod
            if (pw * x - 1) % 3 == 0: tot += 3.0 / 2.0 ** k * _A24[m - 1][((pw * x - 1) % mod) // 3]
        row[x] = tot
    _A24.append(row)
_cnt24 = [0]
def _rec24(M, m):                                            # sum of 1/N over the N != 1 ... with Syr^m(N) = M, no visit of 1 on the way
    if m == 0: return 1.0 / M
    if M % 3 == 0: return 0.0
    if M * 2 ** m > _X24 * 3 ** m: return _A24[m][M % 3 ** m] / M   # every descendant within m steps exceeds X
    _cnt24[0] += 1
    k = 1 if M % 3 == 2 else 2; tot = 0.0
    while k < 150:
        N = ((M << k) - 1) // 3
        if N != 1: tot += _rec24(N, m - 1)
        k += 2
    return tot
bad24 = 0
_tab24 = {1: 0.263293, 2: 0.453326, 3: 0.145947, 4: 0.204503, 5: 0.310255, 6: 0.275862, 8: 0.150686}   # the table of the note
w24 = []
for j in range(1, _JM24 + 1):
    lo = _rec24(1, j); hi = lo * (1 + 1 / (3 * _X24)) ** j
    w24.append(lo)
    if j in _tab24 and not (lo - 6e-7 <= _tab24[j] <= hi + 6e-7): bad24 += 1
    if hi - lo > 2e-7: bad24 += 1
# int Lambda (V f) = int Lambda f + delta int f, on a test function; and int Lambda (D - V D) = 1 - delta^2/2
def _D24(x): return 1.0 if (-1 < x <= 0 or x > _th24 - 1) else 0.0
def _V24(f, x): return sum(2.0 ** -k * f(x + _th24 - k) for k in range(1, 60))
def _f24(x): return max(0.0, 1 - abs(x - 3.3) / 2.5)
_h24 = 2e-3; _m0 = _m1 = _mv = _mD = 0.0; x = -70.0
while x < 70.0:
    xm = x + _h24 / 2
    fv = _f24(xm); _m0 += fv * _h24; _m1 += xm * fv * _h24; _mv += xm * _V24(_f24, xm) * _h24
    if -3 < xm < 60: _mD += xm * (_D24(xm) - _V24(_D24, xm)) * _h24
    x += _h24
if abs(_mv - _m1 - _dl24 * _m0) > 1e-3: bad24 += 1
if abs(_mD - (1 - _dl24 ** 2 / 2)) > 2e-3: bad24 += 1
if abs((1 - _dl24 ** 2 / 2) / _dl24 - (1 / _dl24 - _dl24 / 2)) > 1e-12 or abs(1 / _dl24 - _dl24 / 2 - 2.2019) > 1e-4: bad24 += 1
print("   W_1 ... W_8 without sampling: %s (%d nodes below the closing bound); int Lambda (D - V D) = %.4f, 1 - delta^2/2 = %.4f"
      % (", ".join("%.7f" % v for v in w24), _cnt24[0], _mD, 1 - _dl24 ** 2 / 2))
check("N24 the level sums W_1 ... W_8 of the tree of 1 without sampling against the table of the note; the first moment under V and the constant 1 - delta^2/2", bad24 == 0)


# ---------------------------------------------------------------------------------------------
# N25. The finite ingredients of Lemma 53 and Theorem 54 (visits to an octave).
import math as _m25, random as _r25, sys as _s25
from fractions import Fraction as _Fr25
MUT25 = 0
_th25 = _m25.log2(3); _dl25 = 2 - _th25
_rn25 = _r25.Random(25)
bad25 = 0
def _syr25(N):
    M = 3 * N + 1; v = (M & -M).bit_length() - 1
    return M >> v, v
def _T25(n): return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
def _Fres25(b, mod):                                          # F_k(b) modulo mod = 3^k', b of length k
    k = len(b); tot = 0
    for i in range(k):
        e = sum(b[i:]) if MUT25 != 1 else sum(b[:i + 1])
        tot += 3 ** (k - 1 - i) * pow(pow(2, e, mod), -1, mod)
    return tot % mod
def _Fex25(a):
    k = len(a); return sum(_Fr25(3 ** (k - 1 - i), 2 ** sum(a[i:])) for i in range(k))
# (1) the T-orbit between two odd points, the residues modulo 3^k0 and the sizes of its points
for _ in range(60):
    N = _rn25.getrandbits(_rn25.randrange(8, 50)) | 1
    zs = [N]; a = []
    for k in range(10):
        z, v = _syr25(zs[-1]); zs.append(z); a.append(v)
    pts = [N]
    for k in range(1, 11):
        top = a[k - 1] - 1 if MUT25 != 2 else a[k - 1]
        pts += [zs[k] << m for m in range(top, -1, -1)]
    t = N; orb = [N]
    for _i in range(len(pts) - 1):
        t = _T25(t); orb.append(t)
    if orb != pts: bad25 += 1
    for k in range(1, 11):
        Fk = _Fex25(a[:k]); s = sum(a[:k])
        if _Fr25(3 ** k * N, 2 ** s) + Fk != zs[k] or not (0 < Fk < _Fr25(3, 2) ** k): bad25 += 1
        for k0 in (1, 2, 3):
            if k < k0: continue
            fr = _Fres25(a[k - k0:k], 3 ** k0)
            for m in range(a[k - 1]):
                if (zs[k] << m) % 3 ** k0 != (fr << m) % 3 ** k0: bad25 += 1
    if any(zs[i + 1] >= 2 * zs[i] for i in range(10)): bad25 += 1
# (2) the counts g_y are the same for N and Syr(N) when both are at least 2y; for the odd points N >= 2y is enough
_y25 = 37.5
def _orbset25(N):
    S = set(); t = N
    while t not in S:
        S.add(t); t = _T25(t)
    return S
_need25 = 0
for r in (1, 2):
    E = [e for e in range(1, 200) if _y25 <= e < 2 * _y25 and e % 3 == r]
    def g(N, odd): return sum(1 for e in E if e in _orbset25(N) and (e % 2 == 1 or not odd))
    for N in range(1, 3000, 2):
        z = _syr25(N)[0]
        if N >= (2 * _y25 if MUT25 != 9 else _y25):
            if g(N, True) != g(z, True): bad25 += 1
            lim = 2 * _y25 if MUT25 != 3 else 0
            if z >= lim:
                if g(N, False) != g(z, False): bad25 += 1
            elif g(N, False) != g(z, False): _need25 += 1
if _need25 == 0: bad25 += 1                                    # the second condition is needed for the even points
# (3) residue classes of the tuples of valuations in [0, H), H a multiple of 2^Q
_h25 = 19.5236; _Q25 = _m25.ceil(3 * _h25 / 4); _H25 = 2 ** _Q25 * int(2 ** (_h25 - _Q25))
if not (_Q25 == 15 and _H25 == 753664 and 2 ** _h25 - 2 ** _Q25 < _H25 <= 2 ** _h25): bad25 += 1
if (_H25 / 2) / (2 ** (_h25 - 1) + 1) < 1 - 2 ** (2 - _h25 / 4): bad25 += 1
_n025 = 4; _k025 = 2; _yy25 = 2 ** 16.5
cls25 = {}
for N in range(1, _H25, 2):
    z = N; a = []
    for k in range(_n025):
        z, v = _syr25(z); a.append(v)
    if sum(a) <= 9: cls25.setdefault(tuple(a), []).append(N)
for a, Ns in cls25.items():
    md = 2 ** (sum(a) + 1) if MUT25 != 10 else 2 ** sum(a)
    if len(Ns) != _H25 // md or any((N - Ns[0]) % md for N in Ns) or not (0 < Ns[0] < md): bad25 += 1
if len(cls25) != 126: bad25 += 1                               # tuples of 4 positive integers with sum at most 9
# (4) the count of the first n0 steps against the model, tuple by tuple: | mean - model | <= 12 (number of pairs) 2^|a| / H
_worst25 = 0.0; _tot25 = [0.0, 0.0]
for r in (1, 2, 4, 5, 7, 8):
    for a, Ns in cls25.items():
        pairs = [(k, m) for k in range(_k025, _n025 + 1) for m in range(a[k - 1])]
        true = 0
        for N in Ns:
            z = N
            for k in range(1, _n025 + 1):
                z = _syr25(z)[0]
                if k >= _k025:
                    for m in range(a[k - 1]):
                        e = z << m
                        if _yy25 <= e < 2 * _yy25 and e % 9 == r: true += 1
        model = 0.0
        for (k, m) in pairs:
            if (_Fres25(a[k - _k025:k], 9) << m) % 9 != r: continue
            ell = 2 ** m * 3 ** k * _H25 / 2 ** sum(a[:k])
            model += min(1.0, 2 * _yy25 / ell) - min(1.0, _yy25 / ell)
        bound = 12 * len(pairs) * 2 ** sum(a) / _H25 if MUT25 != 4 else 0.02 * len(pairs) * 2 ** sum(a) / _H25
        d = abs(true / len(Ns) - model)
        if d > bound: bad25 += 1
        _worst25 = max(_worst25, d / bound)
        _tot25[0] += true / len(Ns) * 2.0 ** -sum(a); _tot25[1] += model * 2.0 ** -sum(a)
# (5) the points that repeat: preimages below X, members of a level below 2^h, the periodic point of a tuple
for z in (1, 5, 7, 11, 13, 4095, 4097):
    X = 1 << 20
    pre = [(z * 2 ** i - 1) // 3 for i in range(1, 60) if (z * 2 ** i - 1) % 3 == 0 and (z * 2 ** i - 1) // 3 < X]
    if any(_syr25(w)[0] != z for w in pre) or len(pre) > _m25.log2(3 * X + 1): bad25 += 1
lev25 = {}
for N in range(1, 1 << 14, 2):
    z = N
    for j in range(1, 4):
        z = _syr25(z)[0]; lev25[(j, z)] = lev25.get((j, z), 0) + 1
if any(c > (14 + j + 2) ** j for (j, z), c in lev25.items()): bad25 += 1
for e in ((2,), (2, 2), (1, 2), (3, 1, 1), (1, 1, 4)):
    p = len(e); z = _Fex25(e) / (1 - _Fr25(3 ** p, 2 ** sum(e)))
    if _Fr25(3 ** p, 2 ** sum(e)) * z + _Fex25(e) != z: bad25 += 1
    if e in ((2,), (2, 2)) and z != 1: bad25 += 1
if sum(2 ** (s - 1) for s in range(1, 21)) >= 2 ** 20: bad25 += 1   # tuples of positive integers with sum at most 20
# (6) the function w and the renewal sum
def _w25(x): return 2.0 ** -max(x - 1, 0.0) - 2.0 ** -max(x, 0.0)
for x in (0.0, 0.3, 0.999, 5.5, -2.25):
    if abs(sum(_w25(x - t) for t in range(-80, 80)) - 1) > 1e-12: bad25 += 1
if abs(sum(_w25(-1 + i * 1e-3 + 5e-4) for i in range(60000)) * 1e-3 - 1) > 1e-6: bad25 += 1
def _lp25(j, s):                                              # log of p_j(s)
    if j == 0: return 0.0 if s == 0 else -1e300
    if s < j: return -1e300
    return _m25.lgamma(s) - _m25.lgamma(j) - _m25.lgamma(s - j + 1) - s * _m25.log(2)
def _ren25(c, n, M1=60):
    tot = 0.0
    for j in range(n + 1):
        x0 = c + j * (_th25 if MUT25 != 8 else _th25 - 0.05)
        for s in range(max(j, _m25.ceil(x0 - M1)), _m25.floor(x0) + 1):
            if j == 0 and s != 0: continue
            wv = _w25(x0 - s)
            if wv > 0: tot += _m25.exp(_lp25(j, s)) * wv
    return tot
ren25 = [(c, _ren25(c, _m25.ceil(5 * c))) for c in (5, 10, 20, 40, 80, 160)]
if any(abs(v - 1 / _dl25) > tol for (c, v), tol in zip(ren25, (0.7, 0.4, 0.2, 0.05, 5e-3, 1e-3))): bad25 += 1
def _bell25(c):
    return sum((4 * _m25.pi * j) ** -0.5 * _m25.exp(-(c - j * _dl25) ** 2 / (4 * j)) for j in range(1, int(6 * c) + 50))
if any(abs(_bell25(c) - 1 / _dl25) > tol for c, tol in ((100, 2e-2), (1000, 2e-3), (10000, 2e-4))): bad25 += 1
_T = 3.0; _c = 4000.0
_part = sum((4 * _m25.pi * j) ** -0.5 * _m25.exp(-(_c - j * _dl25) ** 2 / (4 * j)) for j in range(1, 40000) if abs(j - _c / _dl25) <= _T * _c ** 0.5)
if abs(_part - _m25.erf(_T * (_dl25 ** 3 / 2) ** 0.5 / 2 ** 0.5) / _dl25) > 5e-3: bad25 += 1
# (7) the law of Syrac(Z/3^k0) and the sum over the even points
def _law25(k0, vmax=200):                                     # exact law of (F_k0(b) mod 3^k0, b_k0)
    mod = 3 ** k0; per = 2 * 3 ** (k0 - 1); out = {}
    pre = {0: _Fr25(1)}
    for i in range(k0 - 1):                                   # x -> (1 + 3x) 2^-c
        nxt = {}
        for x, p in pre.items():
            for j in range(1, per + 1):
                x2 = (1 + 3 * x) * pow(pow(2, j, mod), -1, mod) % mod
                nxt[x2] = nxt.get(x2, 0) + p * _Fr25(1, 2 ** j) / (1 - _Fr25(1, 2 ** per))
        pre = nxt
    for x, p in pre.items():
        for v in range(1, vmax):
            x2 = (1 + 3 * x) * pow(pow(2, v, mod), -1, mod) % mod
            out[(x2, v)] = out.get((x2, v), 0) + p * _Fr25(1, 2 ** v)
    return out
rho25 = {}
for k0 in (1, 2, 3):
    L = _law25(k0); mod = 3 ** k0
    rho = {}
    for (x, v), p in L.items(): rho[x] = rho.get(x, 0) + p
    rho25[k0] = rho
    for r in rho:
        tot = sum(p for (x, v), p in L.items() for m in range(v) if (x << m) % mod == r)
        fac = 2 if MUT25 != 5 else _Fr25(3, 2)
        if abs(tot - fac * rho[r]) > _Fr25(1, 2 ** 150): bad25 += 1
    if abs(sum(rho.values()) - 1) > _Fr25(1, 2 ** 150): bad25 += 1
for r, num in ((8, 22), (2, 16), (4, 11), (1, 8), (5, 4), (7, 2)):
    if abs(rho25[2][r] - _Fr25(num, 63)) > _Fr25(1, 2 ** 150): bad25 += 1
# (8) the arithmetic of Lemma 53
for L in (2, 10, 1000, 10 ** 6, 10 ** 12):
    if 3 * (_m25.ceil(L ** 0.125) + 1) > 3 * L ** 0.125 + 6: bad25 += 1
for j0 in list(range(1, 60)) + [200, 1000]:
    sm = sum(2.0 ** (3 * j ** 0.125 - j - (3 * j0 ** 0.125 - j0)) for j in range(j0, j0 + 200))
    if sm > (2.85 if MUT25 != 6 else 1.2): bad25 += 1
if any(3 * (x + 1e-3) ** 0.125 - (x + 1e-3) >= 3 * x ** 0.125 - x for x in (1, 1.5, 2, 10, 100)): bad25 += 1
if 1 / (1 - 2 ** -0.625) > 2.85: bad25 += 1
# (9) the sum of n geometric variables is rarely above h/2 when n <= h/8
for n, h in ((4, 32), (8, 64), (16, 128), (30, 240)):
    tail = 1 - sum(_m25.exp(_lp25(n, s)) for s in range(n, h // 2 + 1))
    b1 = (1 / (2 ** 0.5 - 1)) ** n * 2 ** (-h / 4)
    if not (tail <= b1 <= 2 ** (-h / (12 if MUT25 != 7 else 5))): bad25 += 1
# (10) the walk of the T-orbit: the probability of never rising above the start, and the number of visits of an interval of length 1
def _stay25(n):
    cur = {(0, 0): 1.0}
    for i in range(n):
        nxt = {}
        for (u, z), p in cur.items():
            for (u2, z2) in ((u, z + 1), (u + 1, z)):
                if u2 * (_th25 - 1) - z2 <= 0: nxt[(u2, z2)] = nxt.get((u2, z2), 0.0) + p / 2
        cur = nxt
    return sum(cur.values())
p1_25 = _stay25(400)
if not (p1_25 > 0.2 and _stay25(300) - p1_25 < 1e-4): bad25 += 1
_vis25 = []; _vodd25 = []
for _ in range(6000):
    Wt = 40.0 + _m25.log2(1 - _rn25.random()) + _th25 - 1; v = vo = 0; odd = True   # W_1; it is the first point after the odd start
    i = 0
    while Wt > -30 and i < 5000:
        bit = _rn25.getrandbits(1)                            # 1: the point W_i is odd
        if 0 <= Wt < 1:
            v += 1
            if bit: vo += 1
        Wt += (_th25 - 1) if bit else -1
        i += 1
    _vis25.append(v); _vodd25.append(vo)
mv25 = sum(_vis25) / len(_vis25); mo25 = sum(_vodd25) / len(_vodd25)
if abs(mv25 - 2 / _dl25) > 0.25 or abs(mo25 - 1 / _dl25) > 0.15: bad25 += 1
p0_25 = p1_25 / 2
for i in range(1, 12):
    if sum(1 for v in _vis25 if v >= i + 1) / len(_vis25) > (1 - p0_25) ** i + 0.02: bad25 += 1
# (11) the harmonic mass of an octave
if abs(0.5 * _m25.log(4 / 3) / _dl25 - _m25.log(2) / 2) > 1e-12: bad25 += 1
if abs(sum(1.0 / a for a in range(2 ** 16 + 1, 2 ** 17, 2)) - _m25.log(2) / 2) > 1e-4: bad25 += 1
for a in (1001, 1003, 1005):
    W1 = sum(3.0 / (2 ** k * a - 1) for k in range(1, 80) if (2 ** k * a - 1) % 3 == 0)
    if abs(a * W1 - {2: 2, 1: 1, 0: 0}[a % 3]) > 2e-3: bad25 += 1
# (12) real orbits: the odd points and all points in an octave, per start
_lamr = 30; _yr = 1 << _lamr; _no = _na = 0; _ns25 = 3000
for _ in range(_ns25):
    N = _rn25.getrandbits(90) | (1 << 89) | 1
    while N > 1:
        M = 3 * N + 1; v = (M & -M).bit_length() - 1; N = M >> v
        if _yr <= N < 2 * _yr: _no += 1
        for m in range(v):
            if _yr <= (N << m) < 2 * _yr: _na += 1
if abs(_no / _ns25 - 1 / _dl25) > 0.25 or abs(_na / _ns25 - 2 / _dl25) > 0.4: bad25 += 1
print("   count of the first steps against the model: largest difference %.3f of the bound, totals %.4f and %.4f; renewal sums %s (1/delta = %.4f)"
      % (_worst25, _tot25[0], _tot25[1], ", ".join("%.4f" % v for c, v in ren25), 1 / _dl25))
print("   p_1 = %.4f; walk: %.3f points and %.3f odd points per octave; real orbits at 2^30: %.3f odd points, %.3f points; the second condition matters in %d cases"
      % (p1_25, mv25, mo25, _no / _ns25, _na / _ns25, _need25))
check("N25 Lemma 53 and Theorem 54: the T-orbit and its residues, invariance above 2y, the count of the first steps against the model tuple by tuple, the renewal sum, the law modulo 3^k and the even points, the walk, real orbits", bad25 == 0)

# N26. The finite ingredients of Lemma 56, Lemma 57 and Theorem 58 (the octave law up to the unbounded orbits).
import math as _m26, random as _r26, sys as _s26
from fractions import Fraction as _Fr26
MUT26 = 0
_th26 = _m26.log2(3); _dl26 = 2 - _th26
_rn26 = _r26.Random(26)
bad26 = 0
def _syr26(N):
    M = 3 * N + 1; v = (M & -M).bit_length() - 1
    return M >> v, v
def _T26(n): return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
def _torb26(N):                                               # the T-orbit of N up to the first 1
    o = [N]
    while o[-1] != 1: o.append(_T26(o[-1]))
    return o
# (1) Lemma 57, the martingale: E 2^(theta - a) = 1 exactly, and the maximal inequality on simulated walks
if sum(_Fr26(3, 4 ** a) for a in range(1, 200)) + _Fr26(3, 3 * 4 ** 199) != 1: bad26 += 1     # 3 sum 4^-a = 1
_nw26 = 40000; _sup26 = []
_und26 = [0] * 9; _vis26 = {}
for _ in range(_nw26):
    lam = 0.0; mx = 0.0; done = False
    while lam > -40:
        if not done:
            i = int(lam + 12) if lam >= -12 else -1           # the unit interval [-12 + i, -12 + i + 1) of the level B_0 = -12
            if i >= 0: _vis26[i] = _vis26.get(i, 0) + 1
        a = 1
        while _rn26.random() < 0.5: a += 1
        new = lam + _th26 - a
        if not done and new < -12:                            # the walk ends below B_0 = -12: by how much?
            done = True
            for J in range(9):
                if new < -12 - J: _und26[J] += 1
        lam = new
        if lam > mx: mx = lam
    _sup26.append(mx)
for x in range(1, 9):
    p = sum(1 for s in _sup26 if s > x) / _nw26
    bound = 2.0 ** -x if MUT26 != 1 else 2.0 ** (-1.6 * x)
    if p > bound + 4 * _m26.sqrt(bound / _nw26): bad26 += 1   # P(sup > x) <= 2^-x
    if x <= 5 and p < 0.3 * 2.0 ** -x: bad26 += 1             # and the bound has the right order
_C026 = max(_vis26.values()) / _nw26                          # visits per unit interval above the level, in the mean
if not (2.0 < _C026 < 4.5): bad26 += 1                        # 1/delta = 2.41 in the bulk, one more visit in the interval of the start
for J in range(9):
    fac = 1.0 if MUT26 != 2 else 0.05
    if _und26[J] / _nw26 > fac * _C026 * 2.0 ** -J + 4 * _m26.sqrt(2.0 ** -J / _nw26): bad26 += 1
# (2) Lemma 57: the growth of the iterates and the height L_1
for _ in range(300):
    x = _rn26.getrandbits(_rn26.randrange(3, 60)) | 1; z = x
    for j in range(0, 14):
        if _Fr26(z + 1) > _Fr26(3, 2) ** j * (x + 1): bad26 += 1
        lhs = _Fr26(3 * z + 1, 2)
        rhs = _Fr26(3, 2) ** (j + 1) * (x + 1) if MUT26 != 3 else _Fr26(3, 2) ** j * (x + 1)
        if not lhs < rhs: bad26 += 1
        z = _syr26(z)[0]
for l1 in [12, 20, 37.5, 64, 100, 333.3, 1000, 5000]:
    L1 = l1 - l1 ** 0.125 - (3 if MUT26 != 4 else -1)
    for L in [L1, L1 - 0.37, L1 / 2, 3.0]:
        if L < 1: continue
        n = _m26.ceil(L ** 0.125) + 1
        if n * _m26.log2(1.5) + _m26.log2(2.0 ** min(L, 900) + 1) + max(L - 900, 0) > l1: bad26 += 1
# (3) the sets of the proof on real orbits: U(y) is carried along below y, A(z, y) above z
_y26 = 3000; _z26 = 200
def _inU26(o, y): return any(t >= y for t in o)
def _inA26(o, z, y):
    low = False
    for t in o:
        if low and t >= y: return True
        if t < z: low = True
    return False
_cU26 = 0; _cA26 = 0; _fU26 = 0; _fA26 = 0; _memU26 = 0; _memA26 = 0
for N in range(3, 9001, 2):
    o = _torb26(N); S, _v = _syr26(N); oS = _torb26(S)
    u, uS = _inU26(o, _y26), _inU26(oS, _y26)
    lim = _y26 if MUT26 != 5 else 3 * _y26
    if (3 * N + 1) // 2 < lim and (3 * N + 1) % 2 == 0 or (3 * N + 1) / 2 < lim:
        _cU26 += 1; _memU26 += u
        if u != uS: bad26 += 1
    elif u != uS: _fU26 += 1                                  # above the threshold the relation fails for some N
    aa, aS = _inA26(o, _z26, _y26), _inA26(oS, _z26, _y26)
    zl = _z26 if MUT26 != 6 else 0
    if N >= zl:                                               # (Lemma 53 asks for less: N >= z and Syr(N) >= z)
        _cA26 += 1; _memA26 += aa
        if aa != aS: bad26 += 1
    if N < _z26 and aa != aS: _fA26 += 1                      # below z the relation fails for some N
    if aa and N < _y26 and not u: bad26 += 1                  # a member of A(z, y) below y is in U(y)
if not (_cU26 > 900 and _cA26 > 4000 and _memU26 > 100 and _memA26 > 3 and _fU26 > 0 and _fA26 > 0): bad26 += 1
# the first point >= y after a point below y lies in [y, 2y)
for _ in range(400):
    N = _rn26.getrandbits(_rn26.randrange(6, 40)) | 1; y = _rn26.randrange(2, 5000) + _rn26.random()
    o = _torb26(N)
    for i in range(1, len(o)):
        if o[i - 1] < y <= o[i]:
            if not o[i] < (2 * y if MUT26 != 7 else 1.2 * y): bad26 += 1
# (4) Lemma 56: counting the odd integers, the factor 1/3, and pi([0, 1]) > 0
for _ in range(2000):
    X = _rn26.random() * 2 ** _rn26.randrange(1, 30)
    cnt = sum(1 for _i in ()) if False else (int(_m26.ceil(X)) // 2)      # the odd integers m with 0 <= m < X
    if not ((X - 1) / 2 <= cnt <= (X + 1) / 2): bad26 += 1
for X in [0.5, 1.0, 1.5, 2.0, 3.0, 3.5, 4.0, 7.2, 8.0, 9.0]:
    if int(_m26.ceil(X)) // 2 != len([m for m in range(1, 40, 2) if m < X]): bad26 += 1
for B in range(3, 60):
    low = _Fr26(1, 3) if MUT26 != 8 else _Fr26(2, 5)
    if _Fr26(2 ** (B - 1) - 1, 2 ** B + 1) < low: bad26 += 1
_G26 = set(N for N in range(1, 2 ** 15, 2) if 5 in _torb26(N))            # a test set: the orbits through 5
def _dG26(X):
    c = int(_m26.ceil(X)) // 2
    return sum(1 for N in _G26 if N < X) / c if c else 0.0
for B in range(6, 16):
    base = _dG26(2.0 ** (B - 1))
    for _ in range(6):
        x = _rn26.random()
        if _dG26(2.0 ** (B - x)) < base / 3: bad26 += 1
_nh26 = 40000; _H26 = []
for _ in range(_nh26):                                        # the first positive value H of the walk with steps a - theta
    u = 0.0
    while True:
        a = 1
        while _rn26.random() < 0.5: a += 1
        u += a - _th26
        if u > 0: break
    _H26.append(u)
_pH26 = sum(1 for hh in _H26 if hh > 1) / _nh26; _EH26 = sum(_H26) / _nh26
_k26 = sum(min(hh, 1.0) for hh in _H26) / _nh26 / _EH26       # pi([0, 1]) = E min(H, 1) / E H
if not (_pH26 >= 0.25 - 0.01 and 0.6 < _EH26 < 1.6 and _k26 > 0.25): bad26 += 1
# (5) Theorem 58: the two elementary inequalities for the cut-off counts
for _ in range(3000):
    c1 = _rn26.randrange(0, 12); c2 = _rn26.randrange(0, 12); M = _rn26.randrange(1, 14); Mp = M // 2
    if min(c1 + c2, M) < min(c1, Mp) + min(c2, Mp): bad26 += 1
    e = _rn26.randrange(0, 2); l = _rn26.randrange(0, 3); c = _rn26.randrange(0, 12)
    g = c + e + l                                             # the points of the three parts of the orbit
    if min(g, M) > min(c, M) + M * (1 if e else 0) + M * (1 if l else 0): bad26 += 1
    d = _rn26.randrange(0, 2)                                 # one more point for an unbounded orbit
    corr = (1 if c1 + c2 >= M else 0) if MUT26 != 9 else 0
    if min(c1 + c2 + d, M) < min(c1, Mp) + min(c2, Mp) + d - corr: bad26 += 1
# (6) Theorem 58: the sum of n valuations is rarely below n (theta + 1/4) + 1 (Chebyshev), exactly
def _lp26(j, s): return _m26.lgamma(s) - _m26.lgamma(j) - _m26.lgamma(s - j + 1) - s * _m26.log(2)
_prev26 = 1.0
for n in [60, 120, 240, 480, 960]:
    for shift, gap in ((0.25, 0.16), (1 / 6, 0.24)):
        T = n * (_th26 + shift) + 1
        p = sum(_m26.exp(_lp26(n, s)) for s in range(n, int(_m26.ceil(T))))          # P(|Geom(2)^n| < T)
        mean = sum(s * _m26.exp(_lp26(n, s)) for s in range(n, 12 * n)); var = sum((s - 2 * n) ** 2 * _m26.exp(_lp26(n, s)) for s in range(n, 12 * n))
        if abs(mean - 2 * n) > 1e-6 * n or abs(var - 2 * n) > 1e-6 * n: bad26 += 1
        cheb = 2 * n / (gap * n - 1) ** 2 if MUT26 != 10 else 0.02 * n / (gap * n - 1) ** 2
        if p > cheb: bad26 += 1
        if shift == 0.25:
            if n > 60 and p > _prev26: bad26 += 1
            _prev26 = p
if _prev26 > 1e-3: bad26 += 1
# (7) Theorem 58, Step 3: the whole renewal sum Psi(c) is bounded and tends to 1/delta
def _w26(x): return 2.0 ** -max(x - 1, 0.0) - 2.0 ** -max(x, 0.0)
def _psi26(c):
    tot = _w26(c)                                             # j = 0: S_0 = 0
    for j in range(1, int(8 * max(c, 6)) + 1500):            # 1500 more terms than the place of the peak: the tail of the sum decays slowly
        s0 = int(_m26.floor(c + j * _th26)) + 1               # w(c + j theta - s) > 0 only for s < c + j theta
        for s in range(max(j, s0 - 70), s0):
            tot += _m26.exp(_lp26(j, s)) * _w26(c + j * _th26 - s)
    return tot
_ps26 = {c: _psi26(c) for c in (-6.0, -2.0, 0.0, 1.3, 3.0, 5.0, 10.0, 20.0, 40.0, 80.0, 160.0)}
_tg26 = 1 / _dl26 if MUT26 != 11 else 2 / _dl26
if max(_ps26.values()) > 1 / _dl26 + 0.2: bad26 += 1          # bounded for all c
if abs(_ps26[160.0] - _tg26) > 2e-3 or abs(_ps26[80.0] - _tg26) > 2e-2: bad26 += 1
if not (_ps26[-6.0] < 0.05 and _ps26[-2.0] < _ps26[0.0] < _ps26[3.0]): bad26 += 1
# (8) real orbits: the three parts of the orbit, and what a late visit requires
_lam26 = 22; _b26 = _m26.sqrt(_lam26); _n026 = _m26.ceil(6 * _b26); _yy26 = 2 ** _lam26; _zz26 = _yy26 * 2 ** (-_b26 / 2)
_late26 = 0; _tot26 = 0
for _ in range(1500):
    h = _lam26 + _b26 / 2 + _rn26.random() * _b26 / 2
    N = _rn26.randrange(int(2 ** h)) | 1
    o = _torb26(N)
    odd_idx = [i for i, t in enumerate(o) if t % 2 == 1]
    i0 = odd_idx[_n026] if len(odd_idx) > _n026 else len(o) - 1          # the index of Syr^n0(N) on the T-orbit (or its end at 1)
    g = sum(1 for t in o if _yy26 <= t < 2 * _yy26)
    early = 1 if _yy26 <= N < 2 * _yy26 else 0
    c = sum(1 for t in o[1:i0 + 1] if _yy26 <= t < 2 * _yy26)
    late = sum(1 for t in o[i0 + 1:] if _yy26 <= t < 2 * _yy26)
    if g != early + c + late: bad26 += 1
    _tot26 += 1
    if late:
        _late26 += 1
        _ok26 = o[i0] >= (_zz26 if MUT26 != 12 else 8 * _zz26) or _inA26(o, _zz26, _yy26)   # not `ok`: that is the flag of the whole file
        if not _ok26: bad26 += 1
if not (_tot26 > 1400 and 0.02 < _late26 / _tot26 < 0.4): bad26 += 1
# (9) returns on real orbits: a point >= y after a point below y 2^-beta, against 2^-beta
_ret26 = [0] * 5; _nr26 = 6000; _yr26 = 2 ** 24
for _ in range(_nr26):
    x = _rn26.getrandbits(60) | (1 << 59) | 1; mn = x; best = -1
    while x > 1:
        x = _T26(x)
        if x < mn: mn = x
        elif x >= _yr26 and mn < _yr26: best = max(best, 24 - mn.bit_length())
    for be in range(0, min(best, 4) + 1): _ret26[be] += 1
for be in range(5):
    p = _ret26[be] / _nr26
    lo = 0.45 if MUT26 != 13 else 0.9
    if not (lo * 2.0 ** -be < p < 0.85 * 2.0 ** -be): bad26 += 1
print("   walk: P(sup > x) 2^x = %s; pi([0,1]) = %.3f, E H = %.3f; ren(x) = %s (1/delta = %.4f)"
      % (", ".join("%.2f" % (sum(1 for s in _sup26 if s > x) / _nw26 * 2 ** x) for x in (1, 3, 5)), _k26, _EH26,
         ", ".join("%.4f" % _ps26[c] for c in (0.0, 5.0, 20.0, 80.0, 160.0)), 1 / _dl26))
print("   real orbits: U(y) below y in %d cases (fails above in %d), A(z, y) above z in %d cases; late visits in %d of %d starts; returns from a factor 2^beta below, times 2^beta: %s"
      % (_cU26, _fU26, _cA26, _late26, _tot26, ", ".join("%.2f" % (_ret26[be] / _nr26 * 2 ** be) for be in range(5))))
check("N26 Lemma 56, Lemma 57 and Theorem 58: the martingale and the end of the walk, the growth of the iterates, the sets U(y) and A(z, y) on real orbits, the block against the density, the cut-off counts, the whole renewal sum, late visits and returns", bad26 == 0)

# N27. The finite ingredients of Proposition 60, Lemma 61 and Theorem 62 (the share of an invariant set in an octave).
import math as _m27, random as _r27
from fractions import Fraction as _Fr27
MUT27 = 0
_rn27 = _r27.Random(27)
bad27 = 0
_th27 = _m27.log2(3)
def _T27(n): return n >> 1 if n % 2 == 0 else (3 * n + 1) >> 1
def _met27(n, h, t):                                          # the two T-orbits have the same value after the same number of odd steps at a tick <= t
    a, b, qa, qb = n, n + h, 0, 0
    for _ in range(t):
        if a & 1: a = (3 * a + 1) >> 1; qa += 1
        else: a >>= 1
        if b & 1: b = (3 * b + 1) >> 1; qb += 1
        else: b >>= 1
        if a == b and qa == qb: return True
    return False
_mem27 = {}
def _in27(N, root):                                           # the orbit of N passes through root
    key = (N, root)
    if key in _mem27: return _mem27[key]
    x = N; r = False
    while x > 1:
        if x == root: r = True; break
        x = _T27(x)
    _mem27[key] = r
    return r
# (1) the pair (N, N + c), N odd and c even, is the pair (T(N), T(N) + 3c/2); the count of the unmet pairs in a block is a count over residues
_beta27 = 10; _sig27 = 4
_f27 = {}
for c in range(2, 2 ** _sig27, 2):
    h = 3 * c // 2 if MUT27 != 2 else c
    _f27[c] = sum(1 for n in range(2 ** (_beta27 - 1)) if not _met27(n, h, _beta27 - 1))
for _ in range(300):
    N = _rn27.getrandbits(40) | 1; c = 2 * _rn27.randrange(1, 50)
    if _T27(N + c) != _T27(N) + 3 * c // 2: bad27 += 1
# (2) Proposition 60 as a statement on integers
_viol27 = 0; _cases27 = 0; _worst27 = 0.0
for root in (5, 7, 17):
    N0 = root + 1
    for K in (N0, 37, 1000, 12345):
        X = K * 2 ** _beta27                                  # X >= 2^beta N_0, a multiple of 2^beta
        odd = range(X + 1, X + 2 ** _beta27, 2)
        ind = {N: _in27(N, root) for N in range(X + 1, X + 2 ** _beta27 + 2 ** _sig27, 2)}
        diffmax = 0
        for c in range(2, 2 ** _sig27, 2):
            unmet = 0; diff = 0
            for N in odd:
                m = _met27(N, c, _beta27)
                if not m: unmet += 1
                if ind[N] != ind[N + c]:
                    diff += 1
                    if m: bad27 += 1                          # met and above the threshold: the same membership
            if unmet != _f27[c]: bad27 += 1                   # exactly 2^(beta-1) f_(beta-1)(3c/2)
            if diff > unmet: bad27 += 1
            diffmax = max(diffmax, diff)
        gB = sum(1 for N in odd if ind[N])
        for trial in range(6):
            if trial < 3: psi = {r: _rn27.random() for r in range(1, 2 ** _sig27, 2)}
            else: psi = {r: float(_rn27.randrange(2)) for r in range(1, 2 ** _sig27, 2)}
            pbar = sum(psi.values()) / len(psi)
            if MUT27 == 3: pbar = sum(psi.values()) / 2 ** _sig27
            S0 = sum(psi[N % 2 ** _sig27] for N in odd if ind[N])
            _cases27 += 1
            if abs(S0 - pbar * gB) > diffmax + 2 ** _sig27 + 1e-9: bad27 += 1
            _worst27 = max(_worst27, abs(S0 - pbar * gB) / (diffmax + 2 ** _sig27))
    # without the hypothesis on X: a block at 0 holds pairs that have met and differ
    for c in range(2, 2 ** _sig27, 2):
        for N in range(1, 2 ** _beta27, 2):
            if _met27(N, c, 400) and _in27(N, root) != _in27(N + c, root):
                _viol27 += 1
                if MUT27 == 1: bad27 += 1
if _viol27 == 0: bad27 += 1
# (3) the first n_0 valuations with sum below sigma are a function of N modulo 2^sigma, and each tuple a takes 2^(sigma - |a| - 1) of the odd residues
def _vals27(N, n):
    a = []
    for _ in range(n):
        M = 3 * N + 1; v = (M & -M).bit_length() - 1; a.append(v); N = M >> v
    return tuple(a)
for n0, sg in ((2, 6), (3, 8), (4, 9)):
    X = _rn27.randrange(1, 10 ** 6) * 2 ** sg
    cnt = {}
    for N in range(X + 1, X + 2 ** sg, 2):
        a = _vals27(N, n0)
        if sum(a) < sg:
            cnt[a] = cnt.get(a, 0) + 1
            if _vals27(N + 2 ** sg * _rn27.randrange(1, 10 ** 6), n0) != a: bad27 += 1
    for a, k in cnt.items():
        want = 2 ** (sg - sum(a) - 1) if MUT27 != 4 else 2 ** (sg - sum(a))
        if k != want: bad27 += 1
# (4) the count c(N) of the first n_0 steps as a function c(a; x) of the tuple and of the position; its jump points
def _F27(a):                                                  # F_k(a) = sum_i 3^(k-i) 2^-(a_i + ... + a_k)
    k = len(a); tot = _Fr27(0); tail = 0
    for i in range(k, 0, -1):
        tail += a[i - 1]; tot += _Fr27(3 ** (k - i), 2 ** tail)
    return tot
def _pairs27(a, y, k0, r):                                    # the pairs (k, m) that satisfy the condition on the residue, with their affine maps
    out = []
    for k in range(k0, len(a) + 1):
        Fq = _F27(a[k - k0:k]); Fk = _F27(a[:k]) if MUT27 != 5 else _Fr27(0); sk = sum(a[:k])
        for m in range(a[k - 1]):
            v = 2 ** m * Fq
            if (v.numerator * pow(v.denominator, -1, 3 ** k0)) % 3 ** k0 != r: continue
            out.append((_Fr27(2 ** m * 3 ** k, 2 ** sk), 2 ** m * Fk))
    return out
def _c27(prs, x, y): return sum(1 for (A, Bc) in prs if y <= A * x + Bc < 2 * y)
def _jumps27(prs, y):
    js = []
    for (A, Bc) in prs:
        js.append((y - Bc) / A); js.append((2 * y - Bc) / A)
    return js
_nj27 = 0
for _ in range(400):
    n0 = _rn27.randrange(3, 9); k0 = _rn27.randrange(1, 3); r = _rn27.choice([t for t in range(3 ** k0) if t % 3])
    lam = _rn27.randrange(8, 16); y = _Fr27(_rn27.randrange(2 ** lam, 2 ** (lam + 1)), 1)
    N = _rn27.randrange(2 ** lam, 2 ** (lam + 6)) | 1
    a = _vals27(N, n0)
    if _rn27.random() < 0.5:                                  # y on the orbit itself: then the offset F_k decides whether the point counts
        ks = _rn27.randrange(k0, n0 + 1); x = N
        for k in range(ks):
            Mx = 3 * x + 1; x = Mx >> ((Mx & -Mx).bit_length() - 1)
        ms = _rn27.randrange(a[ks - 1]); y = _Fr27(2 ** ms * x); r = (2 ** ms * x) % 3 ** k0
    prs = _pairs27(a, y, k0, r)
    direct = 0; x = N                                         # directly on the orbit
    for k in range(1, n0 + 1):
        M = 3 * x + 1; v = (M & -M).bit_length() - 1; x = M >> v
        if k >= k0:
            for m in range(v):
                if y <= 2 ** m * x < 2 * y and (2 ** m * x) % 3 ** k0 == r: direct += 1
    if _c27(prs, N, y) != direct: bad27 += 1
    x1 = _Fr27(_rn27.randrange(1, 2 ** (lam + 6))); x2 = x1 + _rn27.randrange(1, 2 ** (lam + 4))
    js = _jumps27(prs, y); between = sum(1 for j in js if x1 < j <= x2)
    if abs(_c27(prs, x2, y) - _c27(prs, x1, y)) > between: bad27 += 1
    _nj27 += between
    # the offset: 2^m F_k = 2^m 3^k 2^-s_k Theta_k with 0 < Theta_k <= 2^(s_(k-1)) / 2
    for k in range(1, n0 + 1):
        th = _F27(a[:k]) * _Fr27(2 ** sum(a[:k]), 3 ** k)
        if th != sum(_Fr27(2 ** sum(a[:i - 1]), 3 ** i) for i in range(1, k + 1)): bad27 += 1
        cap = _Fr27(2 ** sum(a[:k - 1]), 2 if MUT27 != 6 else 6)
        if not (0 < th <= cap): bad27 += 1
# (5) a pair with a jump point in [eta H, H) has its walk value in [lambda - l - 1, lambda + 1]
_win27 = 0
for _ in range(3000):
    n0 = _rn27.randrange(4, 14); a = tuple(min(int(_rn27.expovariate(_m27.log(2))) + 1, 12) for _ in range(n0))
    lam = _rn27.randrange(14, 30); y = 2 ** lam; hh = lam + _rn27.randrange(3, 9); H = 2 ** hh; l = _rn27.randrange(1, 4); eta = _Fr27(1, 2 ** l)
    if 2 ** (sum(a) - 2) > eta * H: continue
    for k in range(1, n0 + 1):
        Fk = _F27(a[:k]); sk = sum(a[:k])
        for m in range(a[k - 1]):
            A = _Fr27(2 ** m * 3 ** k, 2 ** sk); Bc = 2 ** m * Fk
            j1 = (y - Bc) / A; j2 = (2 * y - Bc) / A
            if eta * H <= j1 < H or eta * H <= j2 < H:
                W = m + k * _th27 - sk + hh - l
                lo = lam - l - 1 if MUT27 != 7 else lam - l + 0.5
                _win27 += 1
                if not (lo - 1e-9 <= W <= lam + 1 + 1e-9): bad27 += 1
if _win27 < 500: bad27 += 1
# (6) the walk of the T-orbit visits a unit interval at most 2/p_1 times in the mean (p_1 = 0.286)
_vis27 = 0; _nw27 = 4000
for _ in range(_nw27):
    W = 40.0 + _rn27.random()
    while W > -12:
        if 0 <= W < 1: _vis27 += 1
        W += -1.0 if _rn27.random() < 0.5 else _th27 - 1
_mv27 = _vis27 / _nw27
if not (4.5 < _mv27 < 5.15 and _mv27 < (2 / 0.286 if MUT27 != 9 else 1 / 0.286)): bad27 += 1
# (7) P( sum of n geometric variables >= 4n ) <= (2.4143/4)^n, exactly: fewer than n successes in 4n - 1 fair trials
for n in range(1, 121):
    N = 4 * n - 1
    p = _Fr27(sum(_m27.comb(N, j) for j in range(n)), 2 ** N)
    base = _Fr27(60356, 100000) if MUT27 != 8 else _Fr27(50, 100)
    if p > base ** n: bad27 += 1
# (8) summation by parts
for _ in range(200):
    n = _rn27.randrange(2, 40)
    Ps = [_rn27.random() * 5 for _ in range(n)]; Sx = [_rn27.uniform(-3, 3) for _ in range(n + 1)]
    lhs = abs(sum(Ps[l] * (Sx[l + 1] - Sx[l]) for l in range(n)))
    tv = sum(abs(Ps[l] - Ps[l - 1]) for l in range(1, n))
    if lhs > (Ps[0] + Ps[-1] + tv) * max(abs(v) for v in Sx) + 1e-9: bad27 += 1
# (9) real orbits: the count cut off at M and the membership in a tree are uncorrelated (and a set made from the count is not)
_lam27 = 22; _y27 = 2 ** _lam27; _ns27 = 30000
_rows27 = []
for _ in range(_ns27):
    N = _rn27.getrandbits(27) | (1 << 26) | 1
    g = 0; thr = False; x = N
    while x > 1:
        if _y27 <= x < 2 * _y27: g += 1
        if x == 7: thr = True
        x = _T27(x)
    _rows27.append((g, thr))
_z27 = []
for M in (2, 8):
    if MUT27 != 10: ind = [1.0 if t else 0.0 for (_, t) in _rows27]
    else: ind = [1.0 if g >= 3 else 0.0 for (g, _) in _rows27]
    v = [float(min(g, M)) for (g, _) in _rows27]
    d = sum(ind) / _ns27; mv = sum(v) / _ns27
    pr = [(ind[j] - d) * (v[j] - mv) for j in range(_ns27)]
    cov = sum(pr) / _ns27; se = _m27.sqrt(sum((t - cov) ** 2 for t in pr) / _ns27 / _ns27)
    _z27.append(cov / se)
    if abs(cov) > 4.5 * se: bad27 += 1
print("   Proposition 60 on %d blocks and functions: largest ratio of the two sides %.3f; met pairs that differ in a block at 0: %d; jump points tested: %d; pairs in the window: %d"
      % (_cases27, _worst27, _viol27, _nj27, _win27))
print("   visits of the walk to a unit interval: %.3f (2/p_1 = %.2f); covariance of the tree of 7 and the cut-off count at y = 2^22, in standard errors: %s"
      % (_mv27, 2 / 0.286, ", ".join("%+.1f" % z for z in _z27)))
check("N27 Proposition 60, Lemma 61 and Theorem 62: pairs that have met, the block inequality, the first valuations modulo 2^sigma, the count as a step function of the position, the window of the walk, the tail of the sum, summation by parts, real orbits", bad27 == 0)

# ---------------------------------------------------------------------------------------------
# N28. The finite ingredients of the proof that pairs meet (notes/pair-chain.md: (Q), Lemmas 5 to 7,
# Proposition 6, Theorem 2).  MUT28 = 1..9 puts in a deliberate error; each must make the check fail.
import math, random
from fractions import Fraction as Fr
from collections import deque
MUT28 = 0
random.seed(2828)

def _T28(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def _v2(n):
    if n == 0:
        return 10 ** 9
    v = 0
    while n % 2 == 0:
        n //= 2; v += 1
    return v

def _step28(J, g, ub):
    """one tick of the chain; ub is the parity of u.  Returns (J', g', swapped, nominal multiplier)"""
    if g % 2 == 0:
        if ub == 0:
            return J, g // 2, False, Fr(1, 2)
        if MUT28 == 7:
            return J, (3 * g + 1) // 2, False, Fr(3, 2)
        return J, (3 * g + 1 - 3 ** J) // 2, False, Fr(3, 2)
    if ub == 0:
        return J + 1, (3 * g + 1) // 2, False, Fr(1, 2)
    if J >= 1:
        return J - 1, (g - 3 ** (J - 1)) // 2, False, Fr(5, 4) if MUT28 == 4 else Fr(3, 2)
    return 1, (1 - 3 * g) // 2, True, Fr(3, 2)      # the multiplier depends on the bit only, as in the note

def _q28(J, g):
    return Fr(abs(g), 3 ** J)

# (1) the chain against the two orbits; "met" is the state (0, 0); the unmet residues are counted by the chain
bad = 0
cases = 0
for t, c in ((10, 1), (10, 2), (11, 3), (11, -5), (12, 27), (10, 1001), (12, -1), (9, 96)):
    base = 2 ** t * (3 + abs(c))
    unmet = 0
    for n in range(base, base + 2 ** t):
        u, v, J, g = n, n + c, 0, c
        a, b = n, n + c
        oa = ob = 0
        met_direct = (a == b)
        for _ in range(t):
            ub = u % 2
            J, g, sw, _m = _step28(J, g, ub)
            u, v = _T28(u), _T28(v)
            if sw:
                u, v = v, u
            if v != 3 ** J * u + g:
                bad += 1
            oa += a % 2; ob += b % 2
            a, b = _T28(a), _T28(b)
            if a == b and oa == ob:
                met_direct = True
        if ((J, g) == (0, 0)) != met_direct:
            bad += 1
        unmet += (not met_direct)
        cases += 1
    # exact law of the chain after t fair bits
    dist = {(0, c): 1}
    for _ in range(t):
        nd = {}
        for (J, g), w in dist.items():
            for ub in (0, 1):
                J2, g2, _s, _m = _step28(J, g, ub)
                nd[(J2, g2)] = nd.get((J2, g2), 0) + w
        dist = nd
    chain_unmet = sum(w for (J, g), w in dist.items() if (J, g) != (0, 0))
    if chain_unmet != unmet:
        bad += 1
ok1 = bad == 0

# (2) one tick: q' <= a q + 1/2 with the nominal multiplier a
bad = 0
dmax = Fr(0)
for _ in range(40000):
    J = random.randrange(0, 9)
    g = random.choice((random.randrange(-40, 41), random.randrange(-10 ** 6, 10 ** 6), random.randrange(-3 ** J * 5, 3 ** J * 5 + 1)))
    if (J, g) == (0, 0):
        continue
    for ub in (0, 1):
        J2, g2, _s, a = _step28(J, g, ub)
        d = _q28(J2, g2) - a * _q28(J, g)
        dmax = max(dmax, d)
        if d > (Fr(1, 4) if MUT28 == 1 else Fr(1, 2)):
            bad += 1
ok2 = bad == 0

# (3) along a path: q_n <= Pi_{0,n} q_0 + (1/2) sum_j Pi_{j,n}
bad = 0
for _ in range(300):
    J = random.randrange(0, 6); g = random.randrange(-5000, 5000)
    if (J, g) == (0, 0):
        continue
    q0 = _q28(J, g)
    mults = []
    for n in range(1, 60):
        J, g, _s, a = _step28(J, g, random.randrange(2))
        mults.append(a)
        rhs = q0
        for a_ in mults:
            rhs *= a_
        tail = Fr(1)
        acc = Fr(0)
        for a_ in reversed(mults):
            acc += tail
            tail *= a_
        rhs += acc / 2
        if _q28(J, g) > rhs:
            bad += 1
        if (J, g) == (0, 0):
            break
ok3 = bad == 0

# (4) the wait for the next change of J
def _t28(J):
    return _v2(3 ** J - 1)

bad = 0
gaps = 0
for J in range(1, 13):
    tJ = _t28(J) - (1 if MUT28 == 2 else 0)
    for g in [0] + [random.randrange(-10 ** 5, 10 ** 5) * 2 ** random.randrange(0, 9) for _ in range(14)] + [(3 ** J - 1) * 2, 3 ** J - 1, (3 ** J - 1) // 2]:
        v = _v2(g)
        depth = min(v, tJ) + 9 if v < 10 ** 8 else tJ + 9
        depth = min(depth, 17)
        counts = {}
        stack = [(J, g, 0)]
        while stack:
            J1, g1, n = stack.pop()
            if g1 % 2 == 1:
                counts[n + 1] = counts.get(n + 1, 0) + 2 ** (depth - n)   # the change happens at the next tick
                continue
            if n == depth:
                continue
            for ub in (0, 1):
                J2, g2, _s, _m = _step28(J1, g1, ub)
                stack.append((J2, g2, n + 1))
        gaps += 1
        if v < tJ:
            if counts != {v + 1: 2 ** depth}:
                bad += 1
        else:
            for m in range(1, depth - tJ + 1):
                if counts.get(tJ + m, 0) * 2 ** m != 2 ** depth:
                    bad += 1
            if any(n <= tJ for n in counts):
                bad += 1
for g in [2, 4, 6, 40, -24, 96, 2 ** 11, -3 * 2 ** 7]:      # J = 0: exactly v_2(g) + 1 ticks, whatever the bits
    for _ in range(40):
        J1, g1, n = 0, g, 0
        while g1 % 2 == 0 and J1 == 0:
            J1, g1, _s, _m = _step28(J1, g1, random.randrange(2)); n += 1
        if J1 != 0 or n != _v2(g):
            bad += 1
ok4 = bad == 0

# (5) t_J = v_2(3^J - 1), and its sum
bad = 0
S = 0
worst = 0.0
for k in range(1, 4001):
    tk = _t28(k)
    want = 1 if k % 2 == 1 else (1 if MUT28 == 6 else 2) + _v2(k)
    if tk != want:
        bad += 1
for H in range(3, 5001):
    S += _t28(H - 1) + 2 if H - 1 >= 2 else 0
    lim = (Fr(44, 10) if MUT28 == 8 else Fr(45, 10)) * H
    worst = max(worst, S / H)
    if S > lim:
        bad += 1
ok5 = bad == 0

# (6) the two numerical inequalities, with rational bounds for the square roots
lo2, hi2 = Fr(70710, 100000), Fr(70711, 100000)          # 2^{-1/2}
lo15, hi15 = Fr(122474, 100000), Fr(122475, 100000)      # 1.5^{1/2}
ok6 = lo2 ** 2 < Fr(1, 2) < hi2 ** 2 and lo15 ** 2 < Fr(3, 2) < hi15 ** 2
phi_hi = (hi2 + hi15) / 2
phi_lo = (lo2 + lo15) / 2
r28 = Fr(85, 100) if MUT28 == 3 else Fr(9, 10)
ok6 = ok6 and phi_hi < Fr(96594, 100000) and (hi2 * r28 + hi15 / r28) / 2 <= 1 and phi_hi ** 11 < lo2

# (7) the constant of Lemma 7
Cstar = Fr(1)
for k in range(2, 1500):
    Cstar += 2 * (k - 1) * r28 ** (k - 1) * (_t28(k) + 2)
tail = float(sum(2 * (k - 1) * float(r28) ** (k - 1) * (4 + math.log2(k)) for k in range(1500, 4000)))
Cstar_f = float(Cstar)
ok7 = tail < 1e-40 and 800 < Cstar_f < 801

# (8) the expected number of visits of the walk, killed at 1 and at H
def _green28(H):
    # exact solution of G(a, k) = 1[a = k] + (G(a-1, k) + G(a+1, k))/2 on 2..H-1, G(1, .) = G(H, .) = 0
    n = H - 2
    out = {}
    for k in range(2, H):
        A = [[Fr(0)] * (n + 1) for _ in range(n)]
        for i in range(n):
            a = i + 2
            A[i][i] = Fr(1)
            if a - 1 >= 2: A[i][i - 1] = Fr(-1, 2)
            if a + 1 <= H - 1: A[i][i + 1] = Fr(-1, 2)
            A[i][n] = Fr(1 if a == k else 0)
        for i in range(n):
            p = next(j for j in range(i, n) if A[j][i] != 0)
            A[i], A[p] = A[p], A[i]
            piv = A[i][i]
            A[i] = [x / piv for x in A[i]]
            for j in range(n):
                if j != i and A[j][i] != 0:
                    f = A[j][i]
                    A[j] = [x - f * y for x, y in zip(A[j], A[i])]
        for i in range(n):
            out[(i + 2, k)] = A[i][n]
    return out
bad = 0
for H in (4, 7, 12):
    G = _green28(H)
    for (a, k), val in G.items():
        if val != Fr(2 * (min(a, k) - 1) * (H - max(a, k)), H - 1):
            bad += 1
        if val > (1 if MUT28 == 5 else 2) * (a - 1):
            bad += 1
ok8 = bad == 0

# (9) the drift of q^{1/2}: one tick, and the exact law after s ticks
phi_f = float(phi_hi) if MUT28 != 9 else 0.9
bad = 0
for _ in range(20000):
    J = random.randrange(0, 8)
    g = random.choice((random.randrange(-60, 61), random.randrange(-10 ** 7, 10 ** 7)))
    if (J, g) == (0, 0):
        continue
    q = float(_q28(J, g))
    e = 0.0
    for ub in (0, 1):
        J2, g2, _s, _m = _step28(J, g, ub)
        e += 0.5 * math.sqrt(float(_q28(J2, g2)))
    if e > phi_f * math.sqrt(q) + 1 + 1e-12:
        bad += 1
rows9 = []
for c in (1, 7, 1000, 10 ** 6):
    dist = {(0, c): Fr(1)}
    for s in range(1, 15):
        nd = {}
        for (J, g), w in dist.items():
            for ub in (0, 1):
                J2, g2, _s, _m = _step28(J, g, ub)
                nd[(J2, g2)] = nd.get((J2, g2), 0) + w / 2
        dist = nd
        m = sum(float(w) * math.sqrt(float(_q28(J, g))) for (J, g), w in dist.items())
        if m > phi_f ** s * math.sqrt(c) + 1 / (1 - phi_f) + 1e-9:
            bad += 1
    rows9.append("%d: %.2f" % (c, m))
ok9 = bad == 0

# (10) steering: from every state with J <= 1 and |g| <= 400 some word of parities leads to (0, 0)
bad = 0
longest = 0
for J0 in (0, 1):
    for g0 in range(-400, 401):
        if (J0, g0) == (0, 0):
            continue
        seen = {(J0, g0)}
        dq = deque([(J0, g0, 0)])
        found = None
        while dq and found is None:
            J, g, n = dq.popleft()
            for ub in (0, 1):
                J2, g2, _s, _m = _step28(J, g, ub)
                if (J2, g2) == (0, 0):
                    found = n + 1; break
                if J2 <= 4 and abs(g2) <= 20000 and (J2, g2) not in seen:
                    seen.add((J2, g2)); dq.append((J2, g2, n + 1))
        if found is None:
            bad += 1
        else:
            longest = max(longest, found)
ok10 = bad == 0

# (11) the conclusion on the chain itself: the proportion not met after t ticks, for |c| up to 10^12
def _sim28(c, tmax, ns):
    marks = [tmax // 16, tmax // 4, tmax]
    res = [0, 0, 0]
    for _ in range(ns):
        J, g = 0, c
        n = 0
        for i, tm in enumerate(marks):
            while n < tm and (J, g) != (0, 0):
                J, g, _s, _m = _step28(J, g, random.getrandbits(1)); n += 1
            if (J, g) != (0, 0):
                res[i] += 1
    return [x / ns for x in res]
rows11 = []
bad = 0
for c in (1, 10 ** 3, 10 ** 6, 10 ** 12):
    f28 = _sim28(c, 1600, 500)
    rows11.append("%d: %.2f %.2f %.2f" % (c, f28[0], f28[1], f28[2]))
    if not (f28[0] >= f28[1] >= f28[2]) or f28[2] > f28[0] - 0.15:
        bad += 1
ok11 = bad == 0

_res28 = [ok1, ok2, ok3, ok4, ok5, ok6, ok7, ok8, ok9, ok10, ok11]
print("   the chain on %d pairs; largest q' - a q: %s; waits tested: %d; sum of (t_k + 2) over 2 <= k < H, divided by H, at most %.4f" % (cases, dmax, gaps, worst))
# (12) the arithmetic at the end of the proofs of Theorem 2 and Corollary 3, in exact rationals
#      (log2(2 + |c|) enters only through s_1 = ceil(11 log2(2 + |c|)), so s_1 runs through integers >= 12)
bad = 0
n2_ = 7
for eps in (Fr(1, 10 ** 6), Fr(1, 1000), Fr(1, 50), Fr(1, 7), Fr(1, 3), Fr(1, 2), Fr(9, 10), Fr(999, 1000)):
    for s1 in (12, 13, 18, 23, 40, 111, 1000, 10 ** 5, 10 ** 9):
        Js = math.isqrt((5 * s1 * eps.denominator) // eps.numerator)
        while Fr(Js * Js) < 5 * s1 / eps:
            Js += 1                                  # J^* = ceil( (5 s_1/eps)^{1/2} )
        Hh = -((-10 * Js * eps.denominator) // eps.numerator) + 1
        T1 = -((-90 * Js * Hh * eps.denominator) // eps.numerator)
        lim_T = Fr(10 ** 5 * (s1 + 1)) / eps ** 3
        if MUT28 == 10:
            lim_T = Fr(10 ** 3 * (s1 + 1)) / eps ** 3
        if not (Js * Js <= 10 * s1 / eps + 2 and Hh <= 12 * Js / eps and T1 <= lim_T):
            bad += 1
        # with L = 11 (1 + 10^5/eps^3), t_* = 1 + 2 * 10^5/eps^3 + n_2 and s_1 <= 11 log2(2 + |c|) + 1:
        # s_1 + T_1 + n_2 <= L (s_1 - 1)/11 + t_*   (the right side is at most L log2(2 + |c|) + t_*)
        L_ = 11 * (1 + Fr(10 ** 5) / eps ** 3)
        ts_ = 1 + Fr(2 * 10 ** 5) / eps ** 3 + n2_
        if s1 + T1 + n2_ > L_ * Fr(s1 - 1, 11) + ts_:
            bad += 1
        # Corollary 3: kappa = 1/(2L); for t >= 4L + 2 t_* and |c| <= 2^{kappa t}: L (kappa t + 2) + t_* <= t
        for t_ in (4 * L_ + 2 * ts_, 5 * L_ + 3 * ts_ + 1):
            if L_ * (t_ / (2 * L_) + 2) + ts_ > t_:
                bad += 1
ok12 = bad == 0
_res28.append(ok12)
print("   phi < %.5f; C_* = %.1f; E q_14^{1/2} from (0, c): %s; longest shortest meeting word for J <= 1, |g| <= 400 (searched within J <= 4, |g| <= 20000): %d" % (float(phi_hi), Cstar_f, "; ".join(rows9), longest))
print("   not met after 100, 400, 1600 ticks (500 runs of the chain): " + "; ".join(rows11))
check("N28 pairs meet (notes/pair-chain.md, Lemmas 5 to 7, Proposition 6, Theorem 2): the chain against the orbits, one tick of q, the wait for a change, t_J and its sum, the two inequalities, C_*, the visits of the walk, the drift, steering, the conclusion on the chain, the closing arithmetic", all(_res28))

# ---------------------------------------------------------------------------------------------
# N29. The rate of meeting (notes/pair-chain.md, Lemmas 8 and 9, Theorem 3).  The proofs are by expectation
# over long random times, so apart from the constants this block is a simulation of the chain.
# MUT29 = 1..8 puts in a deliberate error; each must make the check fail.
MUT29 = 0
random.seed(2929)

def _step29(J, g, ub):
    if g % 2 == 0:
        return (J, g // 2) if ub == 0 else (J, (3 * g + 1 - 3 ** J) // 2)
    if ub == 0: return J + 1, (3 * g + 1) // 2
    if J >= 1: return J - 1, (g - 3 ** (J - 1)) // 2
    return 1, (1 - 3 * g) // 2

# (1) the constants, with rational bounds for the two square roots
hi2, hi15 = Fr(70711, 100000), Fr(122475, 100000)
lo2, lo15 = Fr(70710, 100000), Fr(122474, 100000)
r29 = Fr(9, 10)
phi_hi = (hi2 + hi15) / 2
low1 = (hi15 + r29 * hi2) / 2                     # the factor of a change at level 1
ok1 = hi2 ** 2 > Fr(1, 2) and hi15 ** 2 > Fr(3, 2) and low1 < Fr(931, 1000) and low1 < phi_hi < Fr(96594, 100000)
if MUT29 == 1:
    ok1 = ok1 and (hi15 + hi2 / r29) / 2 < 1       # the same factor with the weight of level 2 inverted
Cstar_lo = 800                                    # c_sum falls as C_e grows: a lower bound for C_* is needed
Ce = (2 + Cstar_lo) / 2                           # C_e = (2 + C_*)/2 > 401
phi = float(phi_hi)                               # c_sum grows with phi: an upper bound for phi is needed
Me = 2 * Ce / (1 - phi)
rho2 = (1 + phi) / 2
c_sum = 7 * (math.pi / math.sqrt(6)) / (Me * (1 - rho2) ** 2)
ok1 = ok1 and c_sum < 1.4

# (2) Lemma 8: the way back from level j to level 1, P(tau > T29) <= 9 (j - 1)/sqrt(T29)
def _tau29(j, cap):
    J, g = j, random.randrange(-10 ** 6, 10 ** 6)
    n = 0
    while J != 1 and n < cap:
        J, g = _step29(J, g, random.getrandbits(1)); n += 1
    return n if J == 1 else cap + 1
rows2 = []
bad = 0
for j, runs in ((2, 4000), (4, 2500), (12, 1200)):
    Ts = (64, 400, 2500)
    ts = [_tau29(j, Ts[-1]) for _ in range(runs)]
    for T29 in Ts:
        p = sum(1 for x in ts if x > T29) / runs
        c = p * math.sqrt(T29) / (j - 1)
        rows2.append("%d,%d: %.2f" % (j, T29, c))
        lim = 1.0 if MUT29 == 2 else 9.0
        if c > lim: bad += 1
ok2 = bad == 0

# (3) the low times: from a low state the next low time, the factor of q^{1/2} and the wait
def _next_low29(J, g, cap=20000):
    q0 = abs(g) / 3 ** J
    J, g = _step29(J, g, random.getrandbits(1)); n = 1
    while J > 1 and n < cap:
        J, g = _step29(J, g, random.getrandbits(1)); n += 1
    return J, g, n
bad = 0
rows3 = []
for (J0, g0) in ((1, 10 ** 9 + 1), (1, 10 ** 9), (0, 10 ** 9 + 1), (0, 2 * 10 ** 9), (1, 3 * 10 ** 12 + 1)):
    V0 = math.sqrt(abs(g0) / 3 ** J0)
    acc = 0.0; long_ = 0; runs = 3000; done = 0
    for _ in range(runs):
        J, g, n = _next_low29(J0, g0)
        if J <= 1:
            acc += math.sqrt(abs(g) / 3 ** J); done += 1
        if n > 400: long_ += 1
    ratio = acc / done / V0
    rows3.append("(%d,%.0e): %.3f, %.3f" % (J0, g0, ratio, long_ / runs * 20))
    lim = 0.90 if MUT29 == 3 else phi + 0.02
    if ratio > lim: bad += 1                      # the mean factor is at most phi, up to the sampling error
    if long_ / runs > 7 / 20: bad += 1            # P(wait > 400) <= 7/sqrt(400)
ok3 = bad == 0

# (4) Theorem 3 on the chain: sqrt(t) f_t(c) / sqrt(1 + log2(2 + |c|)) stays bounded
def _unmet29(c, t, ns):
    k = 0
    for _ in range(ns):
        J, g = 0, c; n = 0
        while n < t and (J, g) != (0, 0):
            J, g = _step29(J, g, random.getrandbits(1)); n += 1
        k += (J, g) != (0, 0)
    return k / ns
rows4 = []
bad = 0
for c in (1, 3, 10 ** 4, 10 ** 9, 10 ** 18, -(10 ** 30)):
    for t in (300, 3000):
        f29 = _unmet29(c, t, 300)
        z = f29 * math.sqrt(t) / math.sqrt(1 + math.log2(2 + abs(c)))
        rows4.append("%.0e,%d: %.1f" % (c, t, z))
        if z > (2.0 if MUT29 == 4 else 12.0): bad += 1
ok4 = bad == 0
# (5) Corollary 4, exactly, on blocks of real orbits: sum over the windows of 4^L p (1 - p) against the sum over
#     i < j of the number of unmet pairs, and r(n) != r(n + c) only for unmet pairs
def _T29(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
_memo29 = {}
def _through29(n, root):
    path = []
    m = n
    while m != 1 and m != root and (m, root) not in _memo29:
        path.append(m); m = _T29(m)
    val = _memo29.get((m, root), m == root)
    for q_ in path:
        _memo29[(q_, root)] = val
    return val
def _unmet_pair29(n, c, t):
    a, b, oa, ob = n, n + c, 0, 0
    for _ in range(t):
        oa += a % 2; ob += b % 2
        a, b = _T29(a), _T29(b)
        if a == b and oa == ob:
            return 0
    return 1
def _r29(n):
    k = 0
    while n != 1:
        k += n % 2; n = _T29(n)
    return k
bad = 0
rows5 = []
for t, L, root, X in ((10, 3, 5, 2 ** 14), (11, 4, 7, 2 ** 15 + 12345), (10, 4, 17, 3 * 2 ** 13 + 1)):
    W = 2 ** L
    ft = {c: sum(_unmet_pair29(n, c, t) for n in range(X, X + 2 ** t)) for c in range(1, W)}
    lhs = 0
    for n in range(X, X + 2 ** t):
        k = sum(_through29(n + i, root) for i in range(W))
        lhs += k * (W - k)
    rhs = sum((W - c) * ft[c] for c in range(1, W))
    if MUT29 == 5:
        rhs = sum(ft[c] for c in range(1, W))
    rows5.append("%.3f <= %.3f" % (lhs / W ** 2 / 2 ** t, rhs / W ** 2 / 2 ** t))
    if lhs > rhs:
        bad += 1
    for c in (1, 2, 5):
        d = sum(1 for n in range(X, X + 2 ** t) if _r29(n) != _r29(n + c))
        if d > (ft[c] // 2 if MUT29 == 6 else ft[c]):
            bad += 1
ok5 = bad == 0
print("   blocks of real orbits, mean of p (1 - p) against the bound: " + "; ".join(rows5))
# (6) Corollary 5 (the estimate of the handoff's Step 1), exactly: N consecutive terms of a progression with an
#     odd difference, the number of j with r(a_j + h) != r(a_j) against N f_t(h) + 3 sqrt(N), t = floor(log2(N)/2)
bad = 0
rows6 = []
for N29n, a0, d, h in ((4096, 1, 1, 1), (4096, 1, 1, 6), (5000, 7, 3, 1), (3000, 2, 5, 10), (4096, 1, 7, 3), (6000, 999, 1, 2)):
    t = 0
    while 4 ** (t + 1) <= N29n:
        t += 1
    ft_ = sum(_unmet_pair29(n, h, t) for n in range(2 ** t + 1, 2 ** (t + 1) + 1)) / 2 ** t
    cnt = sum(1 for j in range(N29n) if _r29(a0 + d * j) != _r29(a0 + d * j + h))
    bound = N29n * ft_ + 3 * math.sqrt(N29n)
    if MUT29 == 7:
        bound = N29n * ft_ / 2
    rows6.append("%d <= %.0f" % (cnt, bound))
    if cnt > bound:
        bad += 1
ok6 = bad == 0
print("   progressions with an odd difference, the number of j with r(a_j + h) != r(a_j) against the bound: " + "; ".join(rows6))
# (7) Corollary 6 (a), exactly: the number of n in B with n, ..., n + W - 1 all in G is at least
#     #(G cap B) - (W - 1)(2^t Phi_W + 1/2); for the orbits through a root (N_0 = root + 1, block from 2^t N_0 on)
#     and for their complements
bad = 0
rows7 = []
for t, root, X in ((10, 5, 2 ** 10 * 6), (11, 7, 2 ** 11 * 8 + 777), (10, 17, 2 ** 10 * 18), (11, 5, 2 ** 14 + 1)):
    ftc = {c: sum(_unmet_pair29(n, c, t) for n in range(X, X + 2 ** t)) for c in range(1, 8)}
    mem = [_through29(n, root) for n in range(X, X + 2 ** t + 8)]
    for W in (2, 3, 5, 8):
        phiW = max(ftc[c] for c in range(1, W))                      # 2^t Phi_W
        for kind in (True, False):
            size = sum(1 for i in range(2 ** t) if mem[i] == kind)
            runs = sum(1 for i in range(2 ** t) if all(mem[i + k] == kind for k in range(W)))
            bound = size - (W - 1) * (phiW + 0.5)
            if MUT29 == 8:
                bound = size - 0.2 * (W - 1) * phiW
            if runs < bound:
                bad += 1
            if W == 5 and kind:
                rows7.append("%d >= %.0f (of %d)" % (runs, bound, size))
ok7 = bad == 0
print("   runs of 5 consecutive members of a tree in a block against the bound: " + "; ".join(rows7))
_res29 = [ok1, ok2, ok3, ok4, ok5, ok6, ok7]
print("   factor of a change at level 1 < %.4f; M_e = %.0f; rho_2 = %.5f; constant of the sum %.2f" % (float(low1), Me, rho2, c_sum))
print("   way back, sqrt(T) P(tau > T)/(j - 1) for j,T: " + "; ".join(rows2))
print("   low times, mean factor of q^{1/2} and sqrt(400) P(wait > 400): " + "; ".join(rows3))
print("   sqrt(t) f_t(c)/sqrt(1 + log2(2 + |c|)) for c,t: " + "; ".join(rows4))
check("N29 the rate of meeting (notes/pair-chain.md, Lemmas 8 and 9, Theorem 3, Corollaries 4 to 6): the constants, the way back to level 1, the low times, the rate on the chain, windows, progressions and runs of real orbits", all(_res29))

sys.exit(0 if ok else 1)
