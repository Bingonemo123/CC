"""Exact Fourier coefficients of Tao's Syracuse random variable at the frequencies 2^j.

The Syracuse variable modulo 3^n is x_n = 2^{-a_n}(1 + 3 x_{n-1}) mod 3^n, x_0 = 0, with the
a_i independent and P(a = k) = 2^{-k}, k >= 1. Its coefficient at xi is
chi_n(xi) = E e(-xi x_n / 3^n), and

    chi_k(xi) = sum_{a >= 1} 2^{-a} e(-u_a/3^k) chi_{k-1}(u_a mod 3^{k-1}),   u_a = xi 2^{-a} mod 3^k.

For xi = 2^j every frequency reached at level k is 2^{j-s}, where s is the sum of the
valuations used so far (2 is a unit, so negative powers are inverses modulo 3^k). So
G_k(s) = chi_k(2^{j-s}) satisfies

    G_k(s) = sum_{a >= 1} 2^{-a} P_k(s+a) G_{k-1}(s+a),    P_k(t) = e(-(2^{j-t} mod 3^k)/3^k),

which is the one-sided geometric filter G_k(s) = (H(s+1) + G_k(s+1))/2 with H = P_k G_{k-1}.
The cost is O(n * S) per j, with S about 2n plus a margin. The only approximation is the
cut of s at S: the neglected paths have probability P(a_1 + ... + a_n > S), printed as
`cut`.

Since 2 is a primitive root modulo 3^n, every primitive frequency is some 2^j (with j modulo
2 * 3^{n-1}), and chi(-xi) is the conjugate of chi(xi). This program scans
0 <= j <= n log2 3 + extra, where the maximum sat for every n <= 17
(src/syrac_fourier.py checks all frequencies there).

Usage:  python3 chi_pow2.py N1 [N2 ...] [--extra=E] [--window=W] [--all]
  prints, for each n: the largest |chi_n(2^j)| over the scanned j, its j, n log2 3 - j,
  |chi_n(1)|, and the cut; with --all, every |chi_n(2^j)|. With --window=W only the j with
  n log2 3 - W <= j <= n log2 3 + E are scanned (and j = 0); the maximum sat at
  n log2 3 - j between 3.8 and 7 for every n from 10 to 1000 that was computed.
The note's table: python3 chi_pow2.py 5 10 15 20 30 40 60 100 200 400 700 1000 --window=14
(a few minutes; n = 1000 takes the longest). The recursion works for any frequency xi, with
the phases e(-(xi 2^{-s} mod 3^k)/3^k); chi_pow2 uses xi = 2^j.
Checked: equal to the FFT of src/syrac_fourier.py for n <= 17, and to a 60-digit evaluation
(mpmath) at n = 60 and 100, also for |chi_n(1)| of order 1e-25: the rounding errors are
contracted by the same recursion.
"""
import math
import sys

import numpy as np
from scipy.signal import lfilter


def phases(n, jmax, smax):
    """ph[k][t - tmin] = e(-(2^t mod 3^k)/3^k) for t in [tmin, jmax], k = 1..n."""
    tmin = -smax - 1
    out = [None]
    for k in range(1, n + 1):
        mod = 3 ** k
        v = pow(2, tmin, mod)  # modular inverse power for negative tmin
        vals = np.empty(jmax - tmin + 1)
        for i in range(jmax - tmin + 1):
            vals[i] = v / mod
            v = (2 * v) % mod
        out.append(np.exp(-2j * math.pi * vals))
    return out, tmin


def chi_pow2(n, js, smax=None):
    """Return {j: chi_n(2^j)} and the cut probability."""
    if smax is None:
        smax = int(2 * n + 14 * math.sqrt(n) + 80)
    jmax = max(js)
    ph, tmin = phases(n, jmax, smax)
    res = {}
    for j in js:
        g = np.ones(smax + 2, dtype=complex)  # level 0: chi_0 = 1; index s = 0..smax+1
        for k in range(1, n + 1):
            # H(s') = P_k(s') G_{k-1}(s') for s' = 0..smax+1, P_k(s') = ph[k][j - s' - tmin]
            idx = j - np.arange(smax + 2) - tmin
            h = ph[k][idx] * g
            h[-1] = 0.0  # cut: G_{k-1}(s') = 0 beyond smax
            # G_k(s) = 1/2 H(s+1) + 1/2 G_k(s+1), computed from s = smax down to 0
            x = h[1:][::-1]
            y = lfilter([0.5], [1.0, -0.5], x)[::-1]
            g = np.concatenate([y, [0.0]])
        res[j] = g[0]
    # cut probability: P(sum of n geometric > smax) = P(Binomial(smax, 1/2) < n)
    cut = sum(math.comb(smax, i) for i in range(n)) / (1 << smax)
    return res, cut


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    extra = 3
    window = None
    show_all = False
    for a in sys.argv[1:]:
        if a.startswith("--extra="):
            extra = int(a.split("=")[1])
        if a.startswith("--window="):
            window = int(a.split("=")[1])
        if a == "--all":
            show_all = True
    for n in map(int, args):
        jtop = int(n * math.log2(3)) + extra
        jlo = 0 if window is None else max(0, int(n * math.log2(3)) - window)
        res, cut = chi_pow2(n, [0] + list(range(max(1, jlo), jtop + 1)))
        jbest = max(res, key=lambda j: abs(res[j]))
        m = abs(res[jbest])
        print("n=%4d  max|chi_n(2^j)| = %.6e at j=%d (n log2 3 - j = %.2f)  ln max = %.4f  "
              "|chi_n(1)| = %.3e  cut = %.1e" % (n, m, jbest, n * math.log2(3) - jbest, math.log(m),
                                                  abs(res[0]), cut))
        if show_all:
            for j in sorted(res):
                print("   j=%3d  |chi| = %.6e" % (j, abs(res[j])))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
