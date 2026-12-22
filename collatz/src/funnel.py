#!/usr/bin/env python3
"""Where the starts of a short window land.

    funnel.py bits h b [seed=1]

Takes a random integer X with the given number of binary digits and the window
[X, X + 2^h).  Every start is followed to its first value below Y = (X / 2^h) 2^(b+1), that
is, until it has come down by the factor 2^(h-b-1).  Prints how many integers receive the
starts, how they are grouped by (odd steps, ticks), and how unequal the load is.

Corollary 13 of notes/first-passage.md: for all but a small part of the window the landing
points lie in O(sqrt(h log h)) intervals of length about 2^(b+1), whatever X is.
"""
import sys, random, math
from collections import Counter, defaultdict

bits, h, b = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
random.seed(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
X = random.getrandbits(bits) | (1 << (bits - 1))
H = 1 << h
assert X >= H and b < h
num, den = X * (2 << b), H                    # Y = num/den

land = Counter(); cls = defaultdict(list); odd = Counter()
for n in range(X, X + H):
    x, o, t = n, 0, 0
    while x * den >= num:
        if x & 1: x = (3 * x + 1) >> 1; o += 1
        else: x >>= 1
        t += 1
    land[x] += 1; cls[(o, t)].append(x); odd[o] += 1

load = sorted(land.values(), reverse=True)
def carriers(frac):
    acc = 0
    for i, v in enumerate(load, 1):
        acc += v
        if acc >= frac * H: return i
spans = sorted(max(v) - min(v) + 1 for v in cls.values())
big = [k for k, v in cls.items() if len(v) >= H / 1000]
mean_o = sum(o * c for o, c in odd.items()) / H
sd_o = math.sqrt(sum((o - mean_o) ** 2 * c for o, c in odd.items()) / H)
print("window of 2^%d starts at a %d-bit X, followed down by the factor 2^%d" % (h, bits, h - b - 1))
print("  landing points: %d   (the level has %s integers)" % (len(land), "2^%.1f" % (math.log2(num // den) - 1)))
print("  points carrying 50%% / 90%% / 99%% of the starts: %d / %d / %d" % (carriers(0.5), carriers(0.9), carriers(0.99)))
print("  classes (odd steps, ticks): %d, of which %d hold at least 0.1%% of the starts" % (len(cls), len(big)))
print("  length of a class interval: largest %d, median %d   (2^(b+1) = %d)" % (spans[-1], spans[len(spans) // 2], 2 << b))
print("  odd steps: mean %.2f (model (h-b-1)/g = %.2f), standard deviation %.2f, range %d..%d"
      % (mean_o, (h - b - 1) / (2 - math.log2(3)), sd_o, min(odd), max(odd)))
print("  largest load of one point: %d starts (mean over used points %.1f)" % (load[0], H / len(land)))
coll = sum(v * v for v in load) / H ** 2
print("  two random starts of the window land on the same point with probability %.5f = 1/%.0f" % (coll, 1 / coll))
