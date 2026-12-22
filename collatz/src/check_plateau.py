"""Checks of the plateau handoff (Collatz-plateau-handoff, 22 December 2026); notes/plateau.md.

Recomputes its worked examples, the constants of its Section 6, the range of its parity count
(Section 3B), and the share of the classes modulo 2^k that the stopping-time sieve leaves for a
sole missing start (Section 5), and the backward sieve modulo 3^k (Section 7, task 1).   Usage:  python3 src/check_plateau.py
"""
import math
def r(n):                       # odd operations until the first visit to 1
    c = 0
    while n != 1:
        if n % 2: n = 3*n + 1; c += 1
        else: n //= 2
    return c
def x1(n):                      # next odd state after the odd part of n
    while n % 2 == 0: n //= 2
    n = 3*n + 1
    while n % 2 == 0: n //= 2
    return n
print("depths of odd 1..23:", [r(n) for n in range(1, 24, 2)])
print("counts on [7,9] at budgets 0..6:", [sum(r(n) <= R for n in (7, 8, 9)) for R in range(7)])
print("[25,28]: r =", {n: r(n) for n in range(25, 29)}, " x1(25) =", x1(25), "r =", r(x1(25)), " x1(27) =", x1(27), "r =", r(x1(27)))
print("size test 28*(3+1/25) =", 28*(3+1/25), "< 100")
# Section 6: the exponent, and the best exponent from the same counting with a power theta in place of 1/2
a = (2/3)*math.log2(1 + math.sqrt(3))
best = min((math.log2(1 + 3**th)/(1 + th), th) for th in [i/1000 for i in range(1, 2000)])
print("alpha(1/2) = %.4f   best over theta: %.4f at theta = %.3f" % (a, best[0], best[1]))
print("(22/7)^3 =", (22/7)**3, " powers of two in (3^p, (22/7)^p]:", [(p, [2**e for e in range(1, 30) if 3**p < 2**e <= (22/7)**p]) for p in range(1, 9)])
# Section 3B: the parity count forces entry below m only when t > log2(b/m)/(1 - log2(3)/2) and 2^t <= L <= b,
# that is for b < m^(log 4/log 3)
print("parity-count range: b < m^%.4f" % (math.log(4)/math.log(3)))
# Terras sieve for a sole missing start [n, n]: residues mod 2^k whose first k ticks cannot certify a drop below n
def surv(k):
    s = 0
    for res in range(2**k):
        if res == 0: continue
        # track coefficient: T^t(n) = (3^c n + d)/2^t for n = res mod 2^k, t <= k
        c, d, ok = 0, 0, True
        x = res
        for t in range(1, k + 1):
            if x % 2: x = (3*x + 1)//2; c += 1; d = 3*d + 2**(t-1)
            else: x //= 2
            if 3**c < 2**t: ok = False; break    # T^t(n) < n for every large n in this class
        s += ok
    return s
for k in (8, 12, 16, 20):
    S = surv(k); print("k=%2d  classes mod 2^k left: %7d  share %.5f" % (k, S, S/2**k))

# Section 7, task 1: the backward sieve. A least counterexample n is the least member of its tree P(n).
# Backward sieve for a least counterexample n: no member of the backward tree P(n) may lie below n.
# A node is y = (2^J n - e)/3^s; for large n it is below n iff 2^J < 3^s. Its residue mod 3 is fixed by n mod 3^(s+1).
L3 = math.log2(3)
def survives(r, b):
    # explore nodes up to depth s <= b-1 (so that y mod 3 is determined by r mod 3^b)
    stack = [(0, 0, r)]          # (J, s, y(r)) with y(r) = (2^J r - e)/3^s evaluated at the representative r
    while stack:
        J, s, y = stack.pop()
        if s >= 1 and J < s * L3: return False
        if s >= b - 1: continue
        if y % 3 == 0: continue                      # multiples of 3 have no predecessors
        j0 = 1 if y % 3 == 2 else 2                  # least admissible exponent; then j0 + 2i
        for j in range(j0, 200, 2):
            # prune: after this step the deficit J+j - (s+1) log2 3 must be recoverable in the remaining depth
            if J + j - (s + 1) * L3 > (b - 2 - s) * (L3 - 1) + 1e-9: break
            stack.append((J + j, s + 1, (2**j * y - 1) // 3))
    return True
for b in range(3, 10):
    M = 3**b
    S = sum(survives(r + M, b) for r in range(M))
    print("backward sieve mod 3^%d: %d of %d classes survive, share %.4f" % (b, S, M, S / M))

# The forward sieve to large k by an exact count over the number of odd ticks.
def fwd_shares(K):
    cnt, out = {0: 1}, {}
    for t in range(1, K + 1):
        new = {}
        for c, w in cnt.items():
            for cc in (c, c + 1):
                if cc * math.log2(3) >= t: new[cc] = new.get(cc, 0) + w
        cnt = new; out[t] = sum(cnt.values())
    return out
FS = fwd_shares(2000)
for k in (20, 100, 1000, 2000):
    print("forward sieve, k = %4d: share %.3e, -log2(share)/k = %.4f" % (k, FS[k] / 2**k, -math.log2(FS[k] / 2**k) / k))
