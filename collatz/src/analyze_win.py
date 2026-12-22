#!/usr/bin/env python3
"""Analyze window records written by bin/win (world +1).

For every budget R and response gap Delta the script evaluates the handoff's Section-4 average

    E(R, R+Delta) = mean over windows of  1[p_R(D) in J] * [C_R(D) + C_R(2D) - C_{R+Delta}(3D)]_+ / L

exactly from the per-window odd-step counts, for one or several bands J at once.

usage: analyze_win.py file [band_lo band_hi]
"""
import sys, math
import numpy as np

DELTAS = [0, 1, 2, 3, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 10**9]

def analyze_multi(path, bands):
    """one pass over the file; returns {band: result dict}"""
    meta = {}
    pooled = {}                      # r -> count over D members
    ncl_hist = {}
    contrib = {b: [] for b in bands}  # per band: list of (R array, values[len(DELTAS)] array)
    gaps = {b: [] for b in bands}
    n = 0
    with open(path) as f:
        for line in f:
            if line[0] == "#":
                for tok in line[1:].split():
                    k, v = tok.split("="); meta[k] = int(v)
                L = meta["L"]
                continue
            parts = line.split("|")
            if len(parts) != 3: continue
            n += 1
            dtok = parts[0].split()
            ncl_hist[len(dtok)] = ncl_hist.get(len(dtok), 0) + 1
            if len(dtok) == 1:
                r = int(dtok[0].split(":")[0]); pooled[r] = pooled.get(r, 0) + L
                continue
            rD = []; cD = []
            for t in dtok:
                a, b = t.split(":"); a = int(a); b = int(b); rD.append(a); cD.append(b); pooled[a] = pooled.get(a, 0) + b
            FD = np.cumsum(cD)
            ks = [(k, FD[k] / L) for k in range(len(rD) - 1)]
            need = [(b, k) for b in bands for k, p in ks if b[0] <= p <= b[1]]
            if not need: continue
            kv2 = [t.split(":") for t in parts[1].split()]; kv3 = [t.split(":") for t in parts[2].split()]
            r2 = np.array([int(a) for a, _ in kv2]); F2 = np.concatenate([[0], np.cumsum([int(b) for _, b in kv2])])
            r3 = np.array([int(a) for a, _ in kv3]); F3 = np.concatenate([[0], np.cumsum([int(b) for _, b in kv3])])
            cache = {}
            for b, k in need:
                if k not in cache:
                    R = np.arange(rD[k], rD[k + 1])
                    a = FD[k] + F2[np.searchsorted(r2, R, side="right")]
                    vals = np.empty((len(DELTAS), len(R)))
                    for di, D in enumerate(DELTAS):
                        vals[di] = np.maximum(a - F3[np.searchsorted(r3, R + D, side="right")], 0) / L
                    cache[k] = (R, vals)
                contrib[b].append(cache[k]); gaps[b].append(rD[k + 1] - rD[k])
    K = meta["K"]; i_level = 2 * K
    rs = np.array(sorted(pooled)); cs = np.array([pooled[r] for r in rs], dtype=float)
    cdf = np.cumsum(cs) / cs.sum()
    def quant(q): return int(rs[min(np.searchsorted(cdf, q), len(rs) - 1)])
    mean = float((rs * cs).sum() / cs.sum()); rsd = math.sqrt(float(((rs - mean) ** 2 * cs).sum() / cs.sum()))
    rmin, rmax = int(rs.min()) - 2, int(rs.max()) + 2; W = rmax - rmin + 1
    out = {}
    for b in bands:
        E = np.zeros((len(DELTAS), W)); band_cnt = np.zeros(W)
        for R, vals in contrib[b]:
            idx = R - rmin; E[:, idx] += vals; band_cnt[idx] += 1
        out[b] = dict(K=K, L=L, n=n, i=i_level, rmed=quant(0.5), rsd=rsd, rmean=mean, rmin=rmin, E=E / n, band=band_cnt / n,
                      quant=quant, gaps=np.array(gaps[b]), p_pure=ncl_hist.get(1, 0) / n,
                      ncl_mean=sum(k * v for k, v in ncl_hist.items()) / n, rs=rs, cdf=cdf)
    return out

def analyze(path, band=(0.49, 0.51), quiet=False):
    res = analyze_multi(path, [band])[band]
    if quiet: return res
    K, L, n, i_level, E, band_cnt, rmin, quant = res["K"], res["L"], res["n"], res["i"], res["E"], res["band"], res["rmin"], res["quant"]
    si = math.sqrt(i_level)
    print(f"# {path}: K={K} L={L} windows={n} i=2K={i_level}  r median={res['rmed']} sd={res['rsd']:.1f}  band={band}")
    print(f"# P(D pure)={res['p_pure']:.4f}  mean #clusters={res['ncl_mean']:.3f}  1/sqrt(i)={1/si:.5f}  1/(sqrt(i) ln^2 i)={1/(si*math.log(i_level)**2):.6f}")
    print("# rows: budget quantile q, R, P(band) ; then sqrt(i)*E(R,R+Delta) for Delta =", [d if d < 10**9 else 'inf' for d in DELTAS])
    for q in [0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 0.999]:
        R = quant(q); idx = R - rmin
        print(f"q={q:<6} R={R:<7} Pband={band_cnt[idx]:.5f} | " + " ".join(f"{si*E[di, idx]:.4f}" for di in range(len(DELTAS))))
    print("sup_R                         | " + " ".join(f"{si*E[di].max():.4f}" for di in range(len(DELTAS))))
    print("sum_R E(R,R+Delta) / rsd       | " + " ".join(f"{si*E[di].sum()/res['rsd']:.4f}" for di in range(len(DELTAS))))
    g = res["gaps"]
    if len(g):
        print(f"# band splits: {len(g)} ({len(g)/n:.4f} per window), gap r_high-r_low: mean={g.mean():.1f} median={np.median(g):.0f} "
              f"gap/sqrt(K): mean={g.mean()/math.sqrt(K):.3f} q90={np.quantile(g,0.9)/math.sqrt(K):.3f} q99={np.quantile(g,0.99)/math.sqrt(K):.3f}")
    return res

if __name__ == "__main__":
    band = (0.49, 0.51)
    if len(sys.argv) >= 4: band = (float(sys.argv[2]), float(sys.argv[3]))
    analyze(sys.argv[1], band)
