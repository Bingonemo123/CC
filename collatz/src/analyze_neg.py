#!/usr/bin/env python3
"""Analyze window records of the control world (world -1: 3n-1 on positive integers, three cycles).

Labels are *true fates* (infinite budget): a start is a hit when it ends in the target set of cycles.
For every target set T the script evaluates, over windows,

    E+ = mean 1[p(D) in J] * [C(D)+C(2D)-C(3D)]_+ / L        (the handoff's Section-4 average, S = infinity)
    E- = the same with the opposite sign (equivalently E+ of the complementary target)

usage: analyze_neg.py file [band_lo band_hi]
"""
import sys, math
import numpy as np

def parse(path):
    meta = {}; recs = []
    with open(path) as f:
        for line in f:
            if line.startswith("#"):
                for tok in line[1:].split():
                    k, v = tok.split("="); meta[k] = int(v)
                continue
            parts = line.split("|")
            if len(parts) != 3: continue
            cnt = np.zeros((3, 3), dtype=np.int64)
            for w, p in enumerate(parts):
                for t in p.split():
                    a, b = t.split(":"); cnt[w, int(a) // 1000000] += int(b)
            recs.append(cnt)
    return meta, np.array(recs)

def analyze(path, band=(0.49, 0.51), quiet=False):
    meta, C = parse(path)
    K, L, n = meta["K"], meta["L"], len(C)
    i_level = 2 * K; si = math.sqrt(i_level)
    dens = C[:, 0, :].sum(axis=0) / (n * L)
    pure = (C[:, 0, :].max(axis=1) == L).mean()
    out = dict(K=K, L=L, n=n, dens=dens, pure=pure)
    if not quiet:
        print(f"# {path}: K={K} L={L} windows={n} i=2K={i_level} band={band}")
        print(f"# basin densities (cycles 1,5,17): {dens.round(4)}   P(D pure)={pure:.4f}   1/sqrt(i)={1/si:.5f}")
        print("# target  density  P(band)  sqrt(i)*E+  sqrt(i)*E-  sqrt(i)*mean|sigma|(all windows)  mean sigma | band")
    for name, T in (("{1}", [0]), ("{5}", [1]), ("{17}", [2])):
        cD = C[:, 0, T].sum(axis=1); c2 = C[:, 1, T].sum(axis=1); c3 = C[:, 2, T].sum(axis=1)
        p = cD / L; sig = (cD + c2 - c3) / L
        inb = (p >= band[0]) & (p <= band[1])
        Ep = (inb * np.maximum(sig, 0)).mean(); Em = (inb * np.maximum(-sig, 0)).mean()
        out[name] = (Ep, Em, inb.mean())
        if not quiet:
            ms = sig[inb].mean() if inb.any() else float("nan")
            print(f"{name:6} {dens[T].sum():.4f}  {inb.mean():.5f}  {si*Ep:.4f}  {si*Em:.4f}  {si*np.abs(sig).mean():.4f}  {ms:+.4f}")
    return out

if __name__ == "__main__":
    band = (0.49, 0.51)
    if len(sys.argv) >= 4: band = (float(sys.argv[2]), float(sys.argv[3]))
    analyze(sys.argv[1], band)
