#!/usr/bin/env python3
"""Evaluate Theorem 8 of notes/first-passage.md (the refined descent bound).

    descent_bound2.py K [log2_eps=-10] [M] [--window]

Without M several stage budgets are tried and the best is printed.

With --window the bound of Theorem 12(i) is evaluated instead: K is then the number h of
binary digits of the window length, the starts are any 2^h consecutive integers n >= 2^h, and
the result is the factor by which all but the fraction eps of them come down.  The stage cost
has 3 in place of 2 for the number of tick counts, the extra factor
(2 + kappa_j 2^-b_j)/(1 - rho_j) + 1 for the residues in a class interval, and rho_j is taken
at its largest value kappa_j 2^-(b_j+1) (X = H).

Levels are chosen greedily: every stage gets the budget eps/M, half for the
set F_j of Lemma 4 and half for the set Bad_j of words with a prefix whose
number of ones deviates from half its length by more than w_j.  Stage j costs

    ( |F_j| + |Bad_j| ) / 2^{l_j}  *  ( D_j + 1 )  *  ( 2 kappa_j / (1 - kappa_j / Y_j) + Y_j / X )

relative to 2^K, as in the theorem, with D_j = min(Delta_j, l_0 + ... + l_{j-1}) and with
|F_j u Bad_j| replaced by the sum of the two binomial bounds of Lemma 7(d); binomial tails are
exact up to rounding (log-gamma, terms below 2^-70 of the largest dropped).  The levels are a
greedy choice and not optimal.
Prints the levels and the total.  The last line is the lowest height reached
with total at most eps.
"""
import sys
from math import lgamma, log, log2, floor, ceil, sqrt

L3 = log2(3.0)
G2 = 2.0 - L3                      # 2*gamma = 0.41504


def log2_tail(l, a_min):
    """log2 of #{words of length l with at least a_min ones} / 2^l."""
    if a_min <= 0:
        return 0.0
    if a_min > l:
        return float('-inf')
    if 2 * a_min <= l + 2:                    # at least about half of all words: bound by 1
        return 0.0
    lc = lambda a: (lgamma(l + 1) - lgamma(a + 1) - lgamma(l - a + 1)) / log(2.0)
    top = lc(a_min)
    s, a = 0.0, a_min
    while a <= l:
        d = lc(a) - top
        if d < -70:
            break
        s += 2.0 ** d
        a += 1
    return top + log2(s) - l


def lowest(lo, hi, ok):
    """least integer v in [lo, hi] with ok(v), ok monotone (False ... True); hi must be ok."""
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def run(K, log2_eps, M, verbose=True, window=False):
    share = log2_eps - log2(M) - 1.0          # log2 of the budget of one exceptional set
    levels = [K]
    odd_max = []                              # o_i^max per stage
    width = 0.0                               # Delta_j
    O = 0                                     # all ticks so far
    total = float('-inf')
    rows = []
    j = 0
    while True:
        l = levels[-1]
        # loss factor of this stage (1 for the top block)
        if j == 0:
            lloss, kappa, cnt = 0.0, 0.0, 1
        else:
            kappa = 0.5 * sum(om * 2.0 ** (l - levels[i + 1]) for i, om in enumerate(odd_max)
                              if l - levels[i + 1] > -200)
            cnt = min(width, O) + 1.0
            small = l < 1000
            if small and kappa >= 2.0 ** l:   # needs kappa <= Y_j / 2
                break
            ratio = kappa / 2.0 ** (l + 1) if small else 0.0
            if window:
                gfac = (2.0 + (kappa * 2.0 ** (-l) if small else 0.0)) / (1.0 - ratio) + 1.0
                lloss = log2(3.0 * cnt) + log2(gfac) + log2(kappa / (1.0 - ratio) + 2.0 ** max(l - K, -1000))
            else:
                lloss = log2(cnt) + log2(2.0 * kappa / (1.0 - ratio) + 2.0 ** max(l + 1 - K, -1000))
        # F_j: next level as low as the budget allows.  k = l_{j+1} + 1, need words with
        # more than (k-2)/log2(3) ones to be rare enough.
        def okF(k):
            a_min = floor((k - 2) / L3) + 1
            return log2_tail(l, a_min) + lloss <= share
        if not okF(l):                        # even staying at this level is too expensive
            break
        k = lowest(2, l, okF)                 # l_{j+1} = k - 1 <= l - 1
        nxt = k - 1
        if nxt >= l:
            break
        fcost = log2_tail(l, floor((k - 2) / L3) + 1) + lloss
        # Bad_j: smallest deviation w with 4 P(Bin(l,1/2) > l/2 + w) within budget
        def okB(w2):                          # w2 = 2w, integer
            a_min = floor(l / 2.0 + w2 / 2.0) + 1
            return 2.0 + log2_tail(l, a_min) + lloss <= share
        w2 = lowest(0, 2 * l, okB)
        w = w2 / 2.0
        bcost = 2.0 + log2_tail(l, floor(l / 2.0 + w) + 1) + lloss
        d = l - nxt
        om = min(l, floor((d + 2 + 2 * w) / G2))
        rows.append((j, l, nxt, w, om, kappa, cnt, fcost, bcost))
        for c in (fcost, bcost):
            hi_, lo_ = max(total, c), min(total, c)
            total = hi_ if lo_ == float('-inf') else hi_ + log2(1.0 + 2.0 ** (lo_ - hi_))
        odd_max.append(om)
        width += (3 + 4 * w) / G2
        O += l
        levels.append(nxt)
        j += 1
        if j >= M:
            break
    if verbose:
        print("# K=%d  eps=2^%g  M=%d" % (K, log2_eps, M))
        print("# stage  level  next  w  odd_max  kappa  counts  log2(F cost)  log2(Bad cost)")
        for r in rows:
            if r[0] < 6 or r[0] >= len(rows) - 6:
                print("%4d %8d %8d %8.1f %8d %10.1f %12.0f %8.2f %8.2f" % r)
            elif r[0] == 6:
                print("  ...")
        if window:
            print("stages %d   of any 2^%d consecutive integers n >= 2^%d, all but the fraction 2^%.2f come below n / 2^%d"
                  % (len(rows), K, K, total, K - levels[-1] - 1))
        else:
            print("stages %d   height reached 2^%d   log2(total) = %.2f" % (len(rows), levels[-1] + 1, total))
    return levels[-1] + 1, len(rows), total


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--window"]
    win = "--window" in sys.argv[1:]
    K = int(args[0])
    le = float(args[1]) if len(args) > 1 else -10.0
    if len(args) > 2:
        run(K, le, int(args[2]), window=win)
    else:                                     # try several stage budgets, keep the best
        best = None
        for M in (8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512):
            h, st, tot = run(K, le, M, verbose=False, window=win)
            if st < M and (best is None or h < best[0]):
                best = (h, M)
        run(K, le, best[1], window=win)
