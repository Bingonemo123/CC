#!/usr/bin/env python3
"""Returns and climbs of real orbits (the measurements quoted after Theorem 58 of notes/window-mixing.md).

(a) Returns.  For random starts far above y: the proportion of the starts whose T-orbit has a point
    >= y after a point below y 2^-beta.  In the model this is at most 2^-beta (the martingale of
    Lemma 57).  Theorem 58 says that for beta = sqrt(log2 y)/2 -> infinity only unbounded orbits return.
(b) Climbs.  The proportion of the odd N < 2^h whose T-orbit reaches 2^(h + beta).

usage: returns.py [starts, default 200000] [seed, default 8]
"""
import random, sys

def T(n): return n >> 1 if n & 1 == 0 else (3 * n + 1) >> 1

def returns(lam, bits, ns, rnd, bmax=12):
    y = 1 << lam; cnt = [0] * (bmax + 1)
    for _ in range(ns):
        x = rnd.getrandbits(bits) | (1 << (bits - 1)) | 1
        mn = x; best = -1
        while x > 1:
            x = T(x)
            if x < mn: mn = x
            elif x >= y and mn < y:                  # at or above y after the minimum mn < y: a return from below 2^(lam - beta)
                be = lam - mn.bit_length()           # for every beta <= lam - (number of binary digits of mn)
                if be > best: best = be
        for be in range(0, min(best, bmax) + 1): cnt[be] += 1
    return cnt

def climbs(h, ns, rnd, bmax=12):
    cnt = [0] * (bmax + 1)
    for _ in range(ns):
        x = rnd.getrandbits(h) | 1; mx = x
        while x > 1:
            x = T(x)
            if x > mx: mx = x
        e = mx.bit_length() - 1 - h                  # the maximum is >= 2^(h + beta) exactly for beta <= e
        for be in range(0, min(e, bmax) + 1): cnt[be] += 1
    return cnt

if __name__ == "__main__":
    ns = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 8)
    print("(a) returns: P( a point >= y after a point < y 2^-beta ) * 2^beta,  %d starts" % ns)
    for lam, bits in ((30, 100), (45, 130)):
        c = returns(lam, bits, ns, rnd)
        print("  y = 2^%d: " % lam + "  ".join("beta=%d: %.3f (%d)" % (be, c[be] / ns * 2 ** be, c[be]) for be in range(0, 13, 2)))
    print("(b) climbs: P( the orbit of an odd N < 2^h reaches 2^(h+beta) ) * 2^beta,  %d starts" % ns)
    for h in (30, 60):
        c = climbs(h, ns, rnd)
        print("  h = %d: " % h + "  ".join("beta=%d: %.3f (%d)" % (be, c[be] / ns * 2 ** be, c[be]) for be in range(0, 13, 2)))
