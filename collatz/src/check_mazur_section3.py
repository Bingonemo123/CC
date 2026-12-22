#!/usr/bin/env python3
"""Checks of Sections 3 to 5 of L. Mazur, "Explicit positive-density Collatz convergence in
logarithmic time" (v2.1), the estimates (3.6) to (3.11), Proposition 3.1 and Proposition 5.2.
The derivations are in notes/literature-2026.md (entry on that paper); this script checks
the parts that are computations.

  1. The concentration bound P(|A_1 + ... + A_t - 2t| > v) <= 2 exp(-min(v^2/(32t), v/8))
     for independent A_i with P(A = a) = 2^-a: the cumulant bound psi(l) <= 8 l^2 on
     |l| <= 1/4 that gives it, and the exact tails for small t and every real v (the sum is
     an integer, so for v in [k, k+1) the worst case is the left limit v -> k+1).
  2. The numerical constants: C_s, G, q_1, q_2, the moduli, Section 8.3 with b = 2^80,
     4 * 6! * 2560000^6 <= C_s, r_b >= 0 and the positive word (1, 2, ..., 2, 3).
  3. The transfer identities behind (3.7), exactly modulo 3^Q for small Q: Lemma 2.1, the
     formula for F_w, sum over a prefix-free V of T_w rho_{Q-|w|} = rho_Q on the prefix events
     (so it is <= rho_Q with missing mean (2/3)(1 - p(V))), and that a nonempty residue
     fibre is an actual inverse Syracuse orbit with the given valuations, whose source x
     has the fibre's residue (F_w(x mod 3^t) = R mod 3^(t+|w|) for t <= 3).
  4. The valuation range used in (3.9): sum_j sB(d_j - b_j) is within 2n of B(D) - B(B*),
     and the rounding factor 2^sB(x) 3^-x lies in [1, 2) for x >= 0 and (1/2, 1] for x < 0
     (the per-word bound of Proposition 5.2 is derived from it in the note; no words are
     tested here).
  5. Lemma 4.1: (4^j - 1)/3 runs through every class modulo 3^q.

Run: python3 src/check_mazur_section3.py   (about a minute)
"""
import math
import random
from fractions import Fraction

from mpmath import mp, mpf, binomial, exp, log, factorial

mp.dps = 60
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        fails += 1


# 1. Concentration -------------------------------------------------------------------
def psi(l):  # log E exp(l (A - 2))
    return -l - log(2 - exp(l))


grid = [mpf(k) / 4000 for k in range(-1000, 1001) if k != 0]
ratio = max(psi(l) / l ** 2 for l in grid)
check("psi(l) <= 8 l^2 on |l| <= 1/4 (grid of step 1/4000)", ratio <= 8,
      "max psi/l^2 = %.4f" % float(ratio))
# psi is analytic there; between grid points psi/l^2 changes by far less than the margin 6.6.

worst, where = mpf(0), None
for t in list(range(1, 41)) + [100, 400]:
    F = 40 * t + 600
    pmf = [binomial(t + f - 1, f) * mpf(2) ** (-(t + f)) for f in range(F + 1)]
    rest = pmf[F] * mpf("2.1")  # pmf ratio beyond F is below 0.52
    up, acc = [mpf(0)] * (F + 2), rest
    for f in range(F, -1, -1):
        up[f] = acc
        acc += pmf[f]
    lo, acc = [mpf(0)] * (F + 1), mpf(0)
    for f in range(F + 1):
        lo[f] = acc
        acc += pmf[f]
    for v in range(0, 30 * t + 400):
        if t + v > F:
            break
        p = up[t + v] + (lo[t - v] if t - v >= 0 else 0)
        # P(|S - 2t| > u) is the same for all real u in [v, v + 1): test the left limit v + 1
        u = mpf(v + 1)
        r = p / (2 * exp(-min(u ** 2 / (32 * t), u / 8)))
        if r > worst:
            worst, where = r, (t, v + 1)
check("exact tails <= 2 exp(-min(v^2/32t, v/8)), all real v, t <= 40, 100, 400", worst <= 1,
      "max ratio %.5f at (t, v -> %s from below)" % (float(worst), where))

# 2. Constants ----------------------------------------------------------------------
Cs = 8 * factorial(35) * mpf(576) ** 35
check("log2 C_s <= 457", log(Cs, 2) <= 457, "log2 C_s = %.3f" % float(log(Cs, 2)))
G = mpf(2013) / 2000
check("(101/100)^(3/5) <= G = 2013/2000", (mpf(101) / 100) ** (mpf(3) / 5) <= G)
q1, q2 = G * (mpf(200) / 201) ** 6, G * mpf(2) ** (-mpf(1) / 100)
check("q_1 = G (200/201)^6 < 1 and q_2 = G 2^(-1/100) < 1", q1 < 1 and q2 < 1,
      "q_1 = %.5f, q_2 = %.6f" % (float(q1), float(q2)))
check("moduli: 8/5 + 101/400 < 2 and 8/5 + 1/4 < 2", Fraction(8, 5) + Fraction(101, 400) < 2)
ok = True
for b in [325, 10 ** 3, 10 ** 5, 10 ** 8, 2 ** 25, 2 ** 80, 2 ** 200]:
    b = mpf(b)
    m = mp.ceil(b ** (mpf(3) / 5))
    ok &= (4 * b + 4) * exp(-m ** 2 / (576 * b)) <= Cs / b ** 6
check("strip bound (4b+4) e^(-m_b^2/(576 b)) <= C_s / b^6 at sample b", ok)
check("4 * 6! * 2560000^6 <= C_s", 4 * factorial(6) * mpf(2560000) ** 6 <= Cs)
b = mpf(2) ** 80
check("Section 8.3: 2^457 / b^6 = 2^-23 for b = 2^80", mpf(2) ** 457 / b ** 6 <= mpf(2) ** -23)
check("Section 8.3: (200/201)^6 and 2^(-1/100) <= 199/200",
      (mpf(200) / 201) ** 6 <= mpf(199) / 200 and mpf(2) ** (-mpf(1) / 100) <= mpf(199) / 200)
check("(8.7): 200 (2^-23 + 2^-16) <= 1/256", 200 * (mpf(2) ** -23 + mpf(2) ** -16) <= mpf(1) / 256)


def B(j):  # ceil(j log2 3), exactly: 3^j is not a power of 2 for j >= 1
    return (3 ** j).bit_length() if j > 0 else 0


assert all(2 ** B(j) >= 3 ** j > 2 ** (B(j) - 1) for j in range(1, 300))
bad = 0
for bb in range(200, 3000):
    w, e = 3 * bb // 5, bb // 100
    r = 2 * w - B(w) - 2 * e
    if r < 0:
        bad += 1
    for s in range(bb - w, bb):  # word (1, 2, ..., 2, 3): partial sum 2s - 1 below 2b - B(b - s)
        if 2 * s - 1 >= 2 * bb - B(bb - s):
            bad += 1
            break
    # Prop. 5.2: barrier at l_b at least 2 e_b above 2 l_b, at h_b at least 2 e_b below 2 h_b
    lb, hb = bb - w, bb + w
    for u in (0, 2 * r):
        if 2 * bb - B(w) + u - r < 2 * lb + 2 * e or 2 * bb + B(w) + u - r > 2 * hb - 2 * e:
            bad += 1
    if e < bb / 200:
        bad += 1
check("r_b >= 0, word (1,2,...,2,3), barrier margins 2 e_b, e_b >= b/200 (200 <= b < 3000)",
      bad == 0)

# 3. Transfer identities modulo 3^Q ---------------------------------------------------
Q = 5


def geom_mod(q):  # law of A mod ord_{3^q}(2) = 2 * 3^(q-1), as P(A = a) for a = 1..p (folded)
    p = 2 * 3 ** (q - 1)
    return p, [Fraction(2 ** (p - a), 2 ** p - 1) for a in range(1, p + 1)]


def mu(q):  # law of Y_q mod 3^q, Y_0 = 0, Y_{q+1} = 2^-A (3 Y_q + 1)
    law = {0: Fraction(1)}
    for s in range(1, q + 1):
        M = 3 ** s
        p, pa = geom_mod(s)
        inv2 = pow(2, -1, M)
        new = {}
        for y, py in law.items():
            base = (3 * y + 1) % M
            x = base
            for a in range(1, p + 1):
                x = x * inv2 % M
                new[x] = new.get(x, 0) + py * pa[a - 1]
        law = new
    return law


def rho(q):
    lq = mu(q)
    return {y: Fraction(2, 3) * 3 ** q * lq.get(y, 0) for y in range(3 ** q)}


def F(w, z, mod):  # 3^d 2^-A z + sum_j 3^(j-1) 2^-(a_1+...+a_j)
    inv2 = pow(2, -1, mod)
    d, A = len(w), sum(w)
    val = pow(3, d, mod) * pow(inv2, A, mod) * z
    s = 0
    for j in range(1, d + 1):
        s += w[j - 1]
        val += pow(3, j - 1, mod) * pow(inv2, s, mod)
    return val % mod


def Fcomp(w, z, mod):  # f_{a_1} o ... o f_{a_d}(z), f_a(z) = (3z + 1) 2^-a
    inv2 = pow(2, -1, mod)
    for a in reversed(w):
        z = (3 * z + 1) * pow(inv2, a, mod) % mod
    return z


def T(w, g, t):  # (T_w g)(y) on G_{t+d}
    d, mod = len(w), 3 ** (t + len(w))
    out = {}
    for z in range(3 ** t):
        y = F(w, z, mod)
        out[y] = out.get(y, 0) + Fraction(3 ** d, 2 ** sum(w)) * g[z]
    return out


rng = random.Random(1)
ok = True
for _ in range(300):
    w = [rng.randint(1, 6) for _ in range(rng.randint(1, 4))]
    z = rng.randrange(3 ** 6)
    ok &= F(w, z, 3 ** 9) == Fcomp(w, z, 3 ** 9)
check("explicit formula for F_w equals f_{a_1} o ... o f_{a_d}", ok)

ok = True
for _ in range(40):
    t = rng.randint(1, 3)
    w = [rng.randint(1, 5) for _ in range(rng.randint(1, 2))]
    g = [Fraction(rng.randint(-5, 5)) for _ in range(3 ** t)]
    Tg = T(w, g, t)
    lhs = sum(abs(v) for v in Tg.values()) / 3 ** (t + len(w))
    rhs = Fraction(1, 2 ** sum(w)) * sum(abs(v) for v in g) / 3 ** t
    ok &= lhs == rhs and len(Tg) == 3 ** t
check("Lemma 2.1: F_w injective and <|T_w g|>_{t+d} = 2^-A(w) <|g|>_t", ok)

rhos = {q: rho(q) for q in range(0, Q + 1)}
check("<rho_q>_q = 2/3 and rho_q vanishes on nonunits (q <= %d)" % Q,
      all(sum(rhos[q].values()) / 3 ** q == Fraction(2, 3) for q in range(Q + 1))
      and all(rhos[q][y] == 0 for q in range(1, Q + 1) for y in range(0, 3 ** q, 3)))

# Exact law of (letters A_Q, ..., A_{Q-d+1}, Y_Q): with letters w, Y_Q = F_w(Y_{Q-d}).
# So T_w rho_{Q-d} is rho_Q restricted to the prefix event {letters = w}; check it by
# computing that restriction directly from the chain, letter by letter.
ok = True
for w in ([1], [2], [3, 1], [1, 1, 2], [2, 4, 1]):
    d = len(w)
    lawQd = mu(Q - d)
    restricted = {}
    for y0, p0 in lawQd.items():  # run the last d steps with the fixed letters
        y = y0
        for s, a in zip(range(Q - d + 1, Q + 1), reversed(w)):
            y = (3 * y + 1) * pow(pow(2, -1, 3 ** s), a, 3 ** s) % 3 ** s
        restricted[y] = restricted.get(y, 0) + p0 * Fraction(1, 2 ** sum(w))
    lhs = T(w, rhos[Q - d], Q - d)
    for y in range(3 ** Q):
        if lhs.get(y, 0) != Fraction(2, 3) * 3 ** Q * restricted.get(y, 0):
            ok = False
check("T_w rho_{Q-|w|} = (2/3) 3^Q P(Y_Q = y, letters = w), Q = %d" % Q, ok)

# A prefix-free family: the first-crossing words of the walk A_s over the barrier 2s,
# truncated at length 3 (every word of length <= 3 whose partial sums first exceed 2s at its end).
V = []


def grow(w):
    if len(w) > 3:
        return
    if w and sum(w) > 2 * len(w):
        V.append(list(w))
        return
    for a in range(1, 9):
        grow(w + [a])


grow([])
pV = sum(Fraction(1, 2 ** sum(w)) for w in V)
tot = {}
for w in V:
    for y, v in T(w, rhos[Q - len(w)], Q - len(w)).items():
        tot[y] = tot.get(y, 0) + v
check("prefix-free V (%d words): sum_w T_w rho_{Q-|w|} <= rho_Q pointwise" % len(V),
      all(tot.get(y, 0) <= rhos[Q][y] for y in range(3 ** Q)))
check("... with missing mean exactly (2/3)(1 - p(V))",
      sum(rhos[Q][y] - tot.get(y, 0) for y in range(3 ** Q)) / 3 ** Q == Fraction(2, 3) * (1 - pV))


def syr_word(x, d):  # valuations of the first d Syracuse steps of x, from the R end outwards
    vals = []
    for _ in range(d):
        y = 3 * x + 1
        a = (y & -y).bit_length() - 1
        vals.append(a)
        x = y >> a
    return x, list(reversed(vals))


ok = True
for _ in range(3000):
    w = [rng.randint(1, 4) for _ in range(rng.randint(1, 4))]
    d = len(w)
    R = 2 * rng.randrange(1, 10 ** 6) + 1
    hit = R % 3 ** d == F(w, 0, 3 ** d)
    # build the inverse orbit R_{i+1} = (2^{a_{i+1}} R_i - 1)/3
    x, integral = R, True
    for a in w:
        num = (x << a) - 1
        if num % 3:
            integral = False
            break
        x = num // 3
    if hit != integral:
        ok = False
    if integral:
        end, vals = syr_word(x, d)
        ok &= end == R and vals == w and x % 2 == 1 and x > 0
        for t in range(1, 4):  # the source has the fibre's residue modulo 3^t
            ok &= F(w, x % 3 ** t, 3 ** (d + t)) == R % 3 ** (d + t)
check("nonempty residue fibre <=> actual odd inverse orbit with exactly these valuations,"
      " and its source x has F_w(x mod 3^t) = R mod 3^(t+d), t <= 3", ok)

# 4. Valuation range for (3.9) and the per-word factor in (3.5) -------------------------
def sB(x):
    return B(x) if x >= 0 else -B(-x)


ok = True
for _ in range(2000):
    n = rng.randint(1, 30)
    bs = [rng.randint(200, 5000) for _ in range(n)]
    xs = [rng.randint(-math.ceil(b ** 0.6), math.ceil(b ** 0.6)) for b in bs]
    Bst, D = sum(bs), sum(bs) + sum(xs)
    diff = sum(sB(x) for x in xs) - (B(D) - B(Bst))
    ok &= abs(diff) <= 2 * n
check("|sum_j sB(d_j - b_j) - (B(D) - B(B*))| <= 2n (random histories)", ok)
ok = True
for x in range(-500, 501):
    v = Fraction(2 ** B(x), 3 ** x) if x >= 0 else Fraction(3 ** (-x), 2 ** B(-x))
    ok &= Fraction(1, 2) < v < 2 and ((x >= 0 and v >= 1) or (x < 0 and v <= 1))
check("2^sB(x) 3^-x in [1, 2) for x >= 0 and (1/2, 1] for x < 0 (|x| <= 500)", ok)

# 5. Lemma 4.1 ------------------------------------------------------------------------
ok = True
for q in range(1, 8):
    M = 3 ** q
    ok &= len({(4 ** j - 1) // 3 % M for j in range(M)}) == M
check("Lemma 4.1: (4^j - 1)/3, 0 <= j < 3^q, hits every class mod 3^q (q <= 7)", ok)

print("\n%d failures" % fails)
