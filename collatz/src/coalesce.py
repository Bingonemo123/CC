#!/usr/bin/env python3
"""How the starts of a short window coalesce as they come down.

    coalesce.py bits h [seed=1]

A random X with the given number of binary digits, the window [X, X + 2^h).  For a list of
depths d, every start is followed to its first value below X / 2^d.  Printed: the number of
distinct values, how many of them carry 50%, 90%, 99% of the starts, the probability that two
random starts of the window sit on the same value, and the same with equal numbers of odd
steps in addition.

Two phases are visible.  Down to d = h (the digits in which the starts differ) the number of
values falls to about a hundred: this is Corollary 13 of notes/first-passage.md.  Below that
the values keep merging slowly, which is the subject of the pair estimate of the handoff.
"""
import sys, random
from collections import Counter

bits, h = int(sys.argv[1]), int(sys.argv[2])
random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
X = random.getrandbits(bits) | (1 << (bits - 1)); H = 1 << h
depths = sorted({d for d in (h // 2, h - 6, h - 3, h, h + 4, h + 8, h + 16, h + 32, h + 64, h + 128,
                             bits - 40, bits - 8) if 0 < d < bits})
state = [(n, 0) for n in range(X, X + H)]          # (value, odd steps so far)
print("X has %d binary digits, the window 2^%d starts" % (bits, h))
print("  depth   values    50%    90%    99%   P(same value)   P(same value, same odd steps)")
for d in depths:
    Y = X >> d
    nxt = []
    for x, o in state:
        while x >= Y:
            if x & 1: x = (3 * x + 1) >> 1; o += 1
            else: x >>= 1
        nxt.append((x, o))
    state = nxt
    by_value = Counter(x for x, o in state); by_both = Counter(state)
    load = sorted(by_value.values(), reverse=True)
    def carriers(frac):
        acc = 0
        for i, v in enumerate(load, 1):
            acc += v
            if acc >= frac * H: return i
    print("%7d %8d %6d %6d %6d      %.5f          %.5f"
          % (d, len(by_value), carriers(0.5), carriers(0.9), carriers(0.99),
             sum(v * v for v in load) / H ** 2, sum(v * v for v in by_both.values()) / H ** 2))
