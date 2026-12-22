#!/usr/bin/env python3
"""Analyze window records written by bin/win (world +1).

For every budget R and response gap Delta the script evaluates the handoff's Section-4 average

    E(R, R+Delta) = mean over windows of  1[p_R(D) in J] * [C_R(D) + C_R(2D) - C_{R+Delta}(3D)]_+ / L

exactly from the per-window odd-step counts, together with the pair bound that replaces the positive
part by the sum of the one-sided losses, and basic split statistics.

usage: analyze_win.py file [band_lo band_hi]
"""
import sys, math
import numpy as np

def parse(path):
    wins = []
    meta = {}
    with open(path) as f:
        for line in f:
            if line.startswith("#"):
                for tok in line[1:].split():
                    k, v = tok.split("=")
                    meta[k] = int(v)
                continue
            parts = line.split("|")
            if len(parts) != 3:
                continue
            rec = []
            for p in parts:
                kv = [t.split(":") for t in p.split()]
                rec.append((np.array([int(a) for a, _ in kv]), np.array([int(b) for _, b in kv])))
            wins.append(rec)
    return meta, wins

DELTAS = [0, 1, 2, 3, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 10**9]

def analyze(path, band=(0.49, 0.51), quiet=False):
    meta, wins = parse(path)
    K, L, n = meta["K"], meta["L"], len(wins)
    i_level = 2 * K
    # pooled r distribution over D
    allr = np.concatenate([w[0][0] for w in wins]); allc = np.concatenate([w[0][1] for w in wins])
    order = np.argsort(allr); rs = allr[order]; cs = np.cumsum(allc[order]) / allc.sum()
    def quant(q): return int(rs[np.searchsorted(cs, q)])
    rmed = quant(0.5); rsd = math.sqrt(np.average((allr - np.average(allr, weights=allc)) ** 2, weights=allc))
    rmin, rmax = int(allr.min()) - 2, int(allr.max()) + 2
    W = rmax - rmin + 1
    E = np.zeros((len(DELTAS), W)); band_cnt = np.zeros(W); h_pos = np.zeros(W)
    ncl = np.array([len(w[0][0]) for w in wins])
    lo_b, hi_b = band
    gaps = []
    for rec in wins:
        (rD, cD), (r2, c2), (r3, c3) = rec
        if len(rD) < 2:
            continue
        FD = np.cumsum(cD)
        # budgets R with p_R(D) in band: R in [rD[k], rD[k+1]) for the k with FD[k]/L in band
        for k in range(len(rD) - 1):
            p = FD[k] / L
            if p < lo_b or p > hi_b:
                continue
            R = np.arange(rD[k], rD[k + 1])
            F2 = np.concatenate([[0], np.cumsum(c2)]); F3 = np.concatenate([[0], np.cumsum(c3)])
            a = FD[k] + F2[np.searchsorted(r2, R, side="right")]
            idx = R - rmin
            band_cnt[idx] += 1
            gaps.append(int(rD[k + 1] - rD[k]))
            for di, D in enumerate(DELTAS):
                s3 = F3[np.searchsorted(r3, R + D, side="right")]
                v = np.maximum(a - s3, 0) / L
                E[di, idx] += v
                if D == 0:
                    h_pos[idx] += (a - s3 > 0)
    E /= n; band_cnt /= n; h_pos /= n
    res = dict(K=K, L=L, n=n, i=i_level, rmed=rmed, rsd=rsd, p_pure=float((ncl == 1).mean()),
               ncl_mean=float(ncl.mean()), rmin=rmin, E=E, band=band_cnt, quant=quant, gaps=np.array(gaps))
    if quiet:
        return res
    si = math.sqrt(i_level)
    print(f"# {path}: K={K} L={L} windows={n} i=2K={i_level}  r median={rmed} sd={rsd:.1f}  band={band}")
    print(f"# P(D pure)={res['p_pure']:.4f}  mean #clusters={res['ncl_mean']:.3f}  1/sqrt(i)={1/si:.5f}  1/(sqrt(i) ln^2 i)={1/(si*math.log(i_level)**2):.6f}")
    qs = [0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 0.999]
    print("# rows: budget quantile q, R, P(band) ; then sqrt(i)*E(R,R+Delta) for Delta =", [d if d < 10**9 else 'inf' for d in DELTAS])
    for q in qs:
        R = quant(q); idx = R - rmin
        print(f"q={q:<6} R={R:<7} Pband={band_cnt[idx]:.5f} | " + " ".join(f"{si*E[di, idx]:.4f}" for di in range(len(DELTAS))))
    print("sup_R                         | " + " ".join(f"{si*E[di].max():.4f}" for di in range(len(DELTAS))))
    print("sum_R E(R,R+Delta) / rsd       | " + " ".join(f"{si*E[di].sum()/rsd:.4f}" for di in range(len(DELTAS))))
    if len(gaps):
        g = np.array(gaps)
        print(f"# band splits: {len(g)} ({len(g)/n:.4f} per window), gap r_high-r_low: mean={g.mean():.1f} median={np.median(g):.0f} "
              f"gap/sqrt(K): mean={g.mean()/math.sqrt(K):.3f} q90={np.quantile(g,0.9)/math.sqrt(K):.3f} q99={np.quantile(g,0.99)/math.sqrt(K):.3f}")
    return res

if __name__ == "__main__":
    band = (0.49, 0.51)
    if len(sys.argv) >= 4:
        band = (float(sys.argv[2]), float(sys.argv[3]))
    analyze(sys.argv[1], band)
