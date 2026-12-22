#!/usr/bin/env python3
"""Build the summary tables in results/ from a directory of window records (see run_grid.sh).

usage: summarize.py GRIDDIR OUTDIR
"""
import sys, os, math, glob
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyze_win as aw
import analyze_neg as an

BANDS = [(0.49, 0.51), (0.4, 0.6), (0.25, 0.75)]
QS = [0.5, 0.9, 0.99, 0.999]

def interp_delta(E_row_by_delta, deltas, target):
    """smallest Delta (log-interpolated) at which E drops to target"""
    prev_d, prev_e = None, None
    for d, e in zip(deltas, E_row_by_delta):
        if e <= target:
            if prev_d is None or prev_e <= target or prev_e <= 0: return float(d)
            # interpolate in log(1+d)
            t = (prev_e - target) / (prev_e - e)
            return math.exp(math.log(1 + prev_d) + t * (math.log(1 + d) - math.log(1 + prev_d))) - 1
        prev_d, prev_e = d, e
    return float("inf")

def main(grid, out):
    os.makedirs(out, exist_ok=True)
    files = sorted(glob.glob(os.path.join(grid, "p_*_*.txt")), key=lambda f: tuple(int(t) for t in os.path.basename(f)[2:-4].split("_")))
    rows1, rows2, rows3 = [], [], []
    for f in files:
        if not os.path.exists(f + ".done"): continue
        allres = aw.analyze_multi(f, BANDS)
        for band in BANDS:
            r = allres[band]
            K, L, n, i = r["K"], r["L"], r["n"], r["i"]; si = math.sqrt(i); E = r["E"]; D = aw.DELTAS
            if band == (0.49, 0.51) and L < 50 and L % 2: continue
            idx = r["rmed"] - r["rmin"]
            pb = r["band"][idx]
            e2 = E[2, idx]
            g = r["gaps"]
            rows1.append((K, L, n, band, r["p_pure"], pb, si * e2, si * E[2].max(), si * E[len(D) - 1].max(),
                          e2 / pb if pb > 0 else float("nan"), si * E[2].sum() / r["rsd"],
                          g.mean() / math.sqrt(K) if len(g) else float("nan")))
            if band == (0.4, 0.6):
                tgt = e2 / math.log(i) ** 2
                dstar = interp_delta(E[:, idx], D, tgt)
                dhalf = interp_delta(E[:, idx], D, E[0, idx] / 2)
                rows2.append((K, L, r["rsd"], dhalf, dhalf / math.sqrt(K), dstar, dstar / math.sqrt(K),
                              [E[di, idx] / E[0, idx] if E[0, idx] > 0 else float("nan") for di in range(len(D))]))
                qrow = []
                for q in QS:
                    R = r["quant"](q); qrow.append((R, r["band"][R - r["rmin"]], si * E[2, R - r["rmin"]]))
                rows3.append((K, L, r["rmed"], r["rsd"], qrow))
        print("summarized", f, flush=True)
    with open(os.path.join(out, "positive_bulk.tsv"), "w") as fo:
        fo.write("# World +1 (3n+1).  E(R,S) = mean over windows of 1[p_R(D) in band]*[C_R(D)+C_R(2D)-C_S(3D)]_+/L, i = 2K.\n")
        fo.write("# Rmed = median odd-step count at this height; 'sup' = supremum over all budgets R.\n")
        fo.write("K\tL\twindows\tband\tP(D_pure)\tP(band|Rmed)\tsqrt(i)*E(Rmed,Rmed+2)\tsup_R_sqrt(i)*E(R,R+2)\tsup_R_sqrt(i)*E(R,inf)\tmean_shortfall_given_band\tsum_R_sqrt(i)E(R,R+2)/sd(r)\tmean_gap/sqrt(K)\n")
        for r in rows1:
            fo.write(f"{r[0]}\t{r[1]}\t{r[2]}\t[{r[3][0]},{r[3][1]}]\t{r[4]:.4f}\t{r[5]:.5f}\t{r[6]:.4f}\t{r[7]:.4f}\t{r[8]:.4f}\t{r[9]:.4f}\t{r[10]:.4f}\t{r[11]:.3f}\n")
    with open(os.path.join(out, "positive_response.tsv"), "w") as fo:
        fo.write("# World +1, band [0.4,0.6], budget R = median.  How large must the response S-R be?\n")
        fo.write("# Delta_half: S-R at which E(R,S) = E(R,R)/2;  Delta_star: S-R at which E(R,S) = E(R,R+2)/ln(i)^2.\n")
        fo.write("K\tL\tsd(r)\tDelta_half\tDelta_half/sqrt(K)\tDelta_star\tDelta_star/sqrt(K)\t" + "\t".join(f"E(R,R+{d})/E(R,R)" for d in aw.DELTAS[:-1]) + "\n")
        for r in rows2:
            fo.write(f"{r[0]}\t{r[1]}\t{r[2]:.1f}\t{r[3]:.1f}\t{r[4]:.3f}\t{r[5]:.1f}\t{r[6]:.3f}\t" + "\t".join(f"{v:.4f}" for v in r[7][:-1]) + "\n")
    with open(os.path.join(out, "positive_quantiles.tsv"), "w") as fo:
        fo.write("# World +1, band [0.4,0.6], S = R+2.  Budget R placed at the q-quantile of the odd-step distribution of the level.\n")
        fo.write("K\tL\tRmed\tsd(r)\t" + "\t".join(f"R(q={q})\tP(band)\tsqrt(i)*E" for q in QS) + "\n")
        for r in rows3:
            fo.write(f"{r[0]}\t{r[1]}\t{r[2]}\t{r[3]:.1f}\t" + "\t".join(f"{a}\t{b:.6f}\t{c:.5f}" for a, b, c in r[4]) + "\n")
    files = sorted(glob.glob(os.path.join(grid, "n_*_*.txt")), key=lambda f: tuple(int(t) for t in os.path.basename(f)[2:-4].split("_")))
    with open(os.path.join(out, "control_world.tsv"), "w") as fo:
        fo.write("# World -1 (3n-1 on positive integers; cycles through 1, 5, 17).  True fates (infinite budgets, S = infinity).\n")
        fo.write("# E+ = mean 1[p(D) in band]*[C(D)+C(2D)-C(3D)]_+/L for the basin of the named cycle; E- = same for its complement.\n")
        fo.write("K\tL\twindows\tband\tP(D_pure)\tdens1\tdens5\tdens17\t" + "\t".join(f"P(band){t}\tsqrt(i)E+{t}\tsqrt(i)E-{t}" for t in ("{1}", "{5}", "{17}")) + "\n")
        for f in files:
            if not os.path.exists(f + ".done"): continue
            for band in BANDS:
                r = an.analyze(f, band, quiet=True)
                K, L = r["K"], r["L"]; si = math.sqrt(2 * K)
                if band == (0.49, 0.51) and L < 50 and L % 2: continue
                fo.write(f"{K}\t{L}\t{r['n']}\t[{band[0]},{band[1]}]\t{r['pure']:.4f}\t{r['dens'][0]:.4f}\t{r['dens'][1]:.4f}\t{r['dens'][2]:.4f}\t"
                         + "\t".join(f"{r[t][2]:.5f}\t{si*r[t][0]:.4f}\t{si*r[t][1]:.4f}" for t in ("{1}", "{5}", "{17}")) + "\n")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
