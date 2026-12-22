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
sys.exit(0 if ok else 1)
