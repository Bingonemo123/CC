#!/usr/bin/env python3
"""How much of a sub-window one class (odd steps, ticks) can hold.

    subwindow.py bits h b [seed=1]

Takes a random X with the given number of binary digits (at most 44, so that the trajectories
fit into 64-bit integers) and the window [X, X + 2^h).  Every start is followed to its first
value below Y = (X / 2^h) 2^(b+1).  The window is cut into the 2^b sub-windows of length
2^(h-b); Y is between one and two times (left end)/(length) of each of them, so this passage
is the descent of a sub-window to its own floor.  For every sub-window the script finds the
largest share held by one pair (odd steps, ticks) and the probability that two of its members
have the same pair.

Proposition 16 of notes/first-passage.md: the factor sqrt(h) in Theorem 12 can be replaced by
sqrt(h) times the largest share.  If that share is O(1/sqrt(h - b)), the factor disappears.
"""
import sys, math, random
import numpy as np


def measure(bits, h, b, seed=1):
    random.seed(seed)
    X = random.getrandbits(bits) | (1 << (bits - 1))
    H = 1 << h
    assert bits <= 44 and X >= H and 0 <= b < h
    Yc = -(-(X * (2 << b)) // H)                   # x < Y  <=>  x < Yc
    x = np.arange(X, X + H, dtype=np.uint64)
    o = np.zeros(H, dtype=np.int64); t = np.zeros(H, dtype=np.int64)
    act = np.nonzero(x >= np.uint64(Yc))[0]
    while len(act):
        xa = x[act]
        assert int(xa.max()) < (1 << 61), "trajectory too high for 64-bit arithmetic"
        odd = (xa & np.uint64(1)).astype(bool)
        xa = np.where(odd, (xa * np.uint64(3) + np.uint64(1)) >> np.uint64(1), xa >> np.uint64(1))
        x[act] = xa; o[act] += odd; t[act] += 1
        act = act[xa >= np.uint64(Yc)]
    cls = o * 100000 + t
    size = 1 << (h - b)
    key = (np.arange(H, dtype=np.int64) >> (h - b)) * 10 ** 11 + cls
    uk, ck = np.unique(key, return_counts=True)
    j = uk // 10 ** 11
    top = np.zeros(1 << b); same = np.zeros(1 << b)
    np.maximum.at(top, j, ck / size)
    np.add.at(same, j, (ck / size) ** 2)
    _, call = np.unique(cls, return_counts=True)
    # two members of a sub-window in the same class on the same value (met at the same tick)
    met = np.zeros(1 << b)
    order = np.lexsort((x, cls, np.arange(H, dtype=np.int64) >> (h - b)))
    xs = x[order]; cs = cls[order]; js = (np.arange(H, dtype=np.int64) >> (h - b))[order]
    brk = np.nonzero((xs[1:] != xs[:-1]) | (cs[1:] != cs[:-1]) | (js[1:] != js[:-1]))[0] + 1
    starts = np.concatenate(([0], brk)); lens = np.diff(np.concatenate((starts, [H])))
    np.add.at(met, js[starts], (lens / size) ** 2)
    return top, same, call / H, met


if __name__ == "__main__":
    bits, h, b = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    top, same, p, met = measure(bits, h, b, seed)
    r = math.sqrt(h - b)
    print("window of 2^%d starts at a %d-bit X, first passage below (X/2^%d) 2^%d; %d sub-windows of 2^%d"
          % (h, bits, h, b + 1, 1 << b, h - b))
    print("  whole window:  %d classes, largest share %.4f, two members in the same class with probability %.4f"
          % (len(p), p.max(), (p ** 2).sum()))
    print("  sub-windows:   largest share of one class: mean %.4f, largest %.4f   (times sqrt(h-b): %.3f, %.3f)"
          % (top.mean(), top.max(), top.mean() * r, top.max() * r))
    print("                 two members in the same class: mean probability %.4f   (times sqrt(h-b): %.3f)"
          % (same.mean(), same.mean() * r))
    print("                 same class and same value:      mean probability %.4f" % met.mean())
