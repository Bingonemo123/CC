"""From the fourteenth review (notes/window-mixing.md, "Where two independent orbits meet").
Usage: python3 src/constant_heuristic.py

Refinement of the note's heuristic constant for P(c >= z) ~ C/z, using the octave law's
residue dependence: E[phi(p)] = mu * rho_k(p mod 3^k), mu = 3/ln(4/3), rho_k = (2/3) 3^k P_k with
P_k the law of Syrac(Z/3^k Z); the phi(p_j) of distinct predecessors otherwise independent.
k = 0 means rho = 2/3 everywhere (the note's model: mean phi_odd on all odd numbers);
k = 1 sets phi = 0 on multiples of 3 and weights the classes 1, 2 mod 3 by 2/3, 4/3.
C_k = (1/3) * mean over unit classes a mod 3^(k+1) of sum_{j != j'} w_j w_j' mu^2 rho(p_j) rho(p_j'),
w_j = 3/2^j, p_j = (2^j a - 1)/3, j admissible."""
import math
from fractions import Fraction

mu = 3 / math.log(4 / 3)


def syrac_law(k):
    M = 3 ** k
    if k == 0:
        return [1.0]
    per = 2 * 3 ** (k - 1)          # order of 2 modulo 3^k
    inv2 = pow(2, -1, M)
    # P(a = r mod per), a >= 1 geometric(1/2)
    pa = [0.0] * (per + 1)
    for r in range(1, per + 1):
        pa[r] = 2.0 ** (-r) / (1 - 2.0 ** (-per))
    law = [0.0] * M
    law[0] = 1.0
    for _ in range(k + 2):
        new = [0.0] * M
        for x in range(M):
            if law[x] == 0:
                continue
            y = (3 * x + 1) % M
            for r in range(1, per + 1):
                new[(y * pow(inv2, r, M)) % M] += law[x] * pa[r]
        law = new
    return law


for k in range(0, 6):
    M = 3 ** k
    P = syrac_law(k)
    rho = [(2 / 3) * M * p for p in P] if k > 0 else [2 / 3]
    tot = 0.0
    cnt = 0
    MM = 3 ** (k + 1)
    for a in range(1, MM):
        if a % 3 == 0:
            continue
        J = [j for j in range(1, 80) if (pow(2, j, 3) * a) % 3 == 1]
        x = []
        for j in J:
            p = ((pow(2, j, 3 * MM) * a - 1) % (3 * MM)) // 3      # p_j mod 3^(k+1)
            r = rho[p % M] if k > 0 else rho[0]
            x.append(3 / 2 ** j * mu * r)
        s1 = sum(x)
        s2 = sum(v * v for v in x)
        tot += s1 * s1 - s2
        cnt += 1
    C = tot / cnt / 3
    print(f"k = {k}: heuristic constant C_k = {C:6.2f}   (measured about 11; ratio {11 / C:.3f})")
