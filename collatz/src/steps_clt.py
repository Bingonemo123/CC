#!/usr/bin/env python3
"""steps_clt.py - the number of Syracuse steps down to the floor against the normal law.

    steps_clt.py [bits=400] [samples=4000] [B=20] [seed=1] [xbits=0]

Random odd N with the given number of bits (the block [2^h, 2^(h+1)), h = bits - 1).  With
xbits > bits the starts are taken instead from one window [X, X + 2^h) with a random X of
xbits bits (or, for negative xbits, the window that ends at 2^|xbits|); then only kappa is
reported, with the threshold 2^B (1 + X/2^h).  For each start:
  kappa = the least k with Syr^k(N) < 2^(B+1)   (the threshold of Corollary 26 of
          notes/window-mixing.md for X = 2^h),
  r     = the number of Syracuse steps before the first visit to 1.
Both are standardised with the mean h/delta and the variance 2h/delta^3, delta = 2 - log2(3),
and compared with the normal law (kappa also after adding (B + 1)/delta, the steps that the
last B + 1 binary digits would take at the mean rate; the corollary does not need this, its
error term is o(sqrt(h)) and B is small against sqrt(h) there): mean, standard deviation, and the largest difference between
the empirical distribution function and Phi.  The last column is the sampling error to expect
for that many samples (about 1.36/sqrt(samples) at the 95% level for the largest difference).
"""
import sys, math, random

def main():
    bits = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    B = int(sys.argv[3]) if len(sys.argv) > 3 else 20
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    xbits = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    rng = random.Random(seed)
    h = bits - 1
    if xbits:
        return window_mode(h, samples, B, rng, xbits)
    delta = 2 - math.log2(3)
    mean = h / delta; sd = math.sqrt(2 * h / delta ** 3)
    thr = 1 << (B + 1)
    ks, rs = [], []
    for _ in range(samples):
        n = (1 << h) | rng.getrandbits(h) | 1
        k = 0; kap = None
        while n != 1:
            if kap is None and n < thr: kap = k
            n = 3 * n + 1
            n >>= (n & -n).bit_length() - 1
            k += 1
        if kap is None: kap = k
        ks.append(kap); rs.append(k)
    def report(name, xs):
        z = sorted((x - mean) / sd for x in xs)
        m = sum(z) / len(z); s = math.sqrt(sum((v - m) ** 2 for v in z) / len(z))
        d = 0.0
        for i, v in enumerate(z):
            p = 0.5 * (1 + math.erf(v / math.sqrt(2)))
            d = max(d, abs((i + 1) / len(z) - p), abs(i / len(z) - p))
        print("%-6s standardised mean %+.3f  sd %.3f  largest difference from Phi %.4f   (sampling: %.4f)"
              % (name, m, s, d, 1.36 / math.sqrt(len(z))))
    print("h = %d: mean h/delta = %.1f, standard deviation sqrt(2h/delta^3) = %.1f, B = %d, %d samples"
          % (h, mean, sd, B, samples))
    report("kappa", ks)
    report("kappa+", [k + (B + 1) / delta for k in ks])      # kappa with the last B + 1 binary digits added back
    report("r", rs)
    print("mean of r - kappa: %.2f" % (sum(r - k for r, k in zip(rs, ks)) / samples))

def window_mode(h, samples, B, rng, xbits):
    delta = 2 - math.log2(3)
    mean = h / delta; sd = math.sqrt(2 * h / delta ** 3)
    X = ((1 << (-xbits)) - (1 << h)) if xbits < 0 else ((1 << (xbits - 1)) | rng.getrandbits(xbits - 1))
    thr = ((X + (1 << h)) << B) >> h                 # 2^B (1 + X/2^h), rounded down
    z = []
    for _ in range(samples):
        n = (X + rng.getrandbits(h)) | 1
        k = 0
        while n >= thr:
            n = 3 * n + 1
            n >>= (n & -n).bit_length() - 1
            k += 1
        z.append((k + B / delta - mean) / sd)
    z.sort()
    m = sum(z) / len(z); s = math.sqrt(sum((v - m) ** 2 for v in z) / len(z)); d = 0.0
    for i, v in enumerate(z):
        p = 0.5 * (1 + math.erf(v / math.sqrt(2)))
        d = max(d, abs((i + 1) / len(z) - p), abs(i / len(z) - p))
    print("window of 2^%d starts at a %s: kappa + B/delta standardised: mean %+.3f  sd %.3f  largest difference from Phi %.4f   (sampling: %.4f)"
          % (h, ("%d-bit X" % xbits) if xbits > 0 else ("window ending at 2^%d" % -xbits), m, s, d, 1.36 / math.sqrt(len(z))))

if __name__ == "__main__":
    main()
