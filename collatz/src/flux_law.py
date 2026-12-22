#!/usr/bin/env python3
"""Does the Section-4 average follow the density of the odd-step count at the budget?

For one window file prints, in bins of z = (R - mean r)/sd(r):
  rho  = P(r(n) = R) averaged over the bin (from the D members),
  E    = E(R, R+2) averaged over the bin,
  E/rho, and the late fraction P(r > R) at the bin centre.
usage: flux_law.py file [band_lo band_hi]
"""
import sys, math
import numpy as np
from analyze_win import analyze_multi, DELTAS

def flux_law(path, band=(0.4, 0.6), width=0.5):
    res = analyze_multi(path, [band])[band]
    rs, cdf, rmin, E = res["rs"], res["cdf"], res["rmin"], res["E"][DELTAS.index(2)]
    mean, sd = res["rmean"], res["rsd"]
    pmf = np.diff(np.concatenate([[0.0], cdf]))
    rho = np.zeros(len(E)); rho[rs - rmin] = pmf
    late = np.ones(len(E)); late[rs - rmin] = 1 - cdf
    for j in range(1, len(late)):
        if rho[j] == 0: late[j] = late[j - 1]
    R = np.arange(len(E)) + rmin
    z = (R - mean) / sd
    rows = []
    for lo in np.arange(-3.5, 4.01, width):
        m = (z >= lo) & (z < lo + width)
        if m.sum() == 0 or rho[m].sum() == 0: continue
        c = int(np.argmin(np.abs(z - (lo + width / 2))))
        rows.append((lo + width / 2, rho[m].mean(), E[m].mean(), E[m].sum() / rho[m].sum(), late[c]))
    return res, rows, float(E.sum())

if __name__ == "__main__":
    band = (0.4, 0.6)
    if len(sys.argv) >= 4: band = (float(sys.argv[2]), float(sys.argv[3]))
    res, rows, total = flux_law(sys.argv[1], band)
    si = math.sqrt(res["i"])
    print(f"# {sys.argv[1]} K={res['K']} L={res['L']} band={band} mean r={res['rmean']:.1f} sd={res['rsd']:.1f}  sum_R E(R,R+2)={total:.3f}")
    print("# z_mid   rho(R)      E(R,R+2)    E/rho   sqrt(i)*E   late fraction   sqrt(i)*E/late")
    for zc, rho, E, ratio, late in rows:
        print(f"{zc:6.2f}  {rho:.3e}  {E:.3e}  {ratio:6.3f}  {si*E:9.5f}  {late:.3e}  {si*E/late if late > 0 else float('nan'):8.3f}")
