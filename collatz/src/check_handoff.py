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


sys.exit(0 if ok else 1)
