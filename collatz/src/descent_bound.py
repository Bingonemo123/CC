#!/usr/bin/env python3
"""Evaluate the bound of Theorem 5 in notes/first-passage.md.

For starts n in [2^K, 2^(K+1)) the theorem bounds the fraction whose trajectory never goes
below 2^(l_m + 1), through the stage levels l_0 = K, l_(j+1) = ceil(theta l_j) + 1:

    2^(-c_0 K) + sum_{j=1}^{m-1} [ 2^(-c_j l_j) O(O+1) / (2 - O 2^(-l_j-1)) + 2 (O+1) 2^(l_j (1-c_j) - K) ]

with O = l_0 + ... + l_(m-1).  Here 2^(-c_j l_j) is replaced by the exact binomial tail
P(Bin(l_j, 1/2) > (ceil(theta l_j)) / log2 3), computed in logarithms.

usage: descent_bound.py K [theta]     prints, for each stage, the height reached and the bound
"""
import sys, math
from math import lgamma, log, log2, ceil

def log2_binom_tail(n, thr):
    """log2 P(Bin(n, 1/2) > thr), exact summation in logs."""
    j0 = math.floor(thr) + 1
    if j0 > n: return -math.inf
    if j0 <= n / 2: return 0.0
    def lc(j): return (lgamma(n + 1) - lgamma(j + 1) - lgamma(n - j + 1)) / log(2) - n
    top = lc(j0); s = 0.0
    for j in range(j0, n + 1):
        d = lc(j) - top
        if d < -80: break
        s += 2.0 ** d
    return top + log2(s)

def main():
    K = int(sys.argv[1]); theta = float(sys.argv[2]) if len(sys.argv) > 2 else 0.99
    L3 = log2(3)
    ls = [K]
    while True:
        nxt = ceil(theta * ls[-1]) + 1
        if nxt >= ls[-1]: break
        ls.append(nxt)
    c = 1 - (lambda p: -p * log2(p) - (1 - p) * log2(1 - p))(theta / L3)
    print(f"# K={K} theta={theta} c(theta)={c:.5f}  stages available: {len(ls) - 1}")
    print("# m   height 2^(l_m+1): l_m+1   O     log2(bound on the exceptional fraction)")
    for m in range(1, len(ls)):
        O = sum(ls[:m])
        if O > 2 ** min(ls[m - 1], 1000): break
        terms = [log2_binom_tail(K, ceil(theta * K) / L3)]
        for j in range(1, m):
            l = ls[j]
            lt = log2_binom_tail(l, ceil(theta * l) / L3)
            terms.append(lt + log2(O * (O + 1)) - log2(2 - O * 2.0 ** (-(l + 1)) if l < 1000 else 2))
            terms.append(log2(2 * (O + 1)) + l + lt - K)
        mx = max(terms); tot = mx + log2(sum(2.0 ** (t - mx) for t in terms if t > mx - 80))
        print(f"{m:3d}  {ls[m] + 1:8d}  {O:10d}  {tot:10.2f}")

main()
