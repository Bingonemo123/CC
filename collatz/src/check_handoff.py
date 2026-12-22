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

sys.exit(0 if ok else 1)
