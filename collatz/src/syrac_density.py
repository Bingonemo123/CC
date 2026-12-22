#!/usr/bin/env python3
"""The laws mu_k of Tao's Syracuse random variables modulo 3^k and the densities
rho_k = (2/3) 3^k mu_k of Mazur's papers (notes/predecessor-constant.md).

Y_0 = 0, Y_k = 2^{-A_k} (3 Y_{k-1} + 1) mod 3^k with independent P(A = a) = 2^-a. Since 2 is a
primitive root modulo 3^k, multiplying by 2^{-A} is a shift of the discrete logarithm, so each
level costs O(3^k) (floating point; the folded geometric law is summed exactly up to 2^-80).

Printed for each k: <rho_k^p>_k for p = 1.5, 2, 2.5; max rho_k and rho_k(-1); the
cross-correlations G_j(k) = <rho_k * (rho_k o Psi_j)>_k with Psi_j(z) = 4^j z + (4^j - 1)/3;
kappa_k = 2 sum_j 4^-j G_j(k); and the check of the exact recursion
<rho_{k+1}^2> = <rho_k^2> + kappa_k (Lemma C of the note), which must hold to rounding.

Run: python3 src/syrac_density.py [KMAX]   (KMAX = 13 takes a few seconds, 15 about a minute)
"""
import sys

import numpy as np


def next_level(law, s):
    """law of Y_{s-1} mod 3^(s-1) -> law of Y_s mod 3^s"""
    M, N = 3 ** s, 2 * 3 ** (s - 1)
    pow2 = np.empty(N, dtype=np.int64)
    c = 1
    blk = min(N, 4096)
    for i in range(blk):
        pow2[i] = c
        c = c * 2 % M
    step, i, base = c, blk, c
    while i < N:
        n = min(blk, N - i)
        pow2[i:i + n] = pow2[:n] * base % M
        base = base * step % M
        i += n
    dlog = np.full(M, -1, dtype=np.int64)
    dlog[pow2] = np.arange(N)
    z = (3 * np.arange(3 ** (s - 1), dtype=np.int64) + 1) % M
    g = np.zeros(N)
    np.add.at(g, dlog[z], law)
    # h(t) = sum_{a >= 1} 2^-a g(t + a) on Z/N, i.e. h(t) = (g(t+1) + h(t+1))/2 around the cycle
    a = np.arange(1, min(N, 80) + 1)
    hlast = np.sum(g[(N - 1 + a) % N] * 0.5 ** a) / (1 - 0.5 ** min(N, 1000))
    h = np.empty(N)
    h[N - 1] = hlast
    gg = g[1:][::-1]
    out = np.empty(N - 1)
    x, CH = hlast, 512
    w = 0.5 ** np.arange(1, CH + 1)
    for st in range(0, N - 1, CH):
        seg = gg[st:st + CH]
        L = len(seg)
        res = w[:L] * x + np.convolve(seg, w[:L])[:L]
        out[st:st + L] = res
        x = res[-1]
    h[:N - 1] = out[::-1]
    new = np.zeros(M)
    new[pow2] = h
    return new / new.sum()


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 13
    law = np.array([1.0])
    prev = None
    worst = 0.0
    print(" k  <rho^1.5>  <rho^2>  <rho^2.5>    max rho  rho(-1)/1.5^k     G_1     G_2     G_3   kappa_k   recursion error")
    for k in range(1, K + 1):
        law = next_level(law, k)
        M = 3 ** k
        rho = (2.0 / 3.0) * M * law
        z = np.arange(M, dtype=np.int64)
        G = []
        for j in range(1, 41):
            psi = (pow(4, j, M) * z + ((4 ** j - 1) // 3) % M) % M
            G.append(float(np.mean(rho * rho[psi])))
        kappa = 2 * sum(4.0 ** -(j + 1) * G[j] for j in range(len(G)))
        sq = float(np.mean(rho ** 2))
        err = abs(prev[0] + prev[1] - sq) if prev else 0.0
        worst = max(worst, err)
        print("%2d  %8.4f  %8.4f  %8.4f  %9.3f  %8.4f     %7.4f %7.4f %7.4f  %7.4f   %.1e" % (
            k, np.mean(rho ** 1.5), sq, np.mean(rho ** 2.5), rho.max(), rho[M - 1] / 1.5 ** k,
            G[0], G[1], G[2], kappa, err))
        assert rho.max() == rho[M - 1]
        prev = (sq, kappa)
    print("largest recursion error %.1e (%s)" % (worst, "PASS" if worst < 1e-9 else "FAIL"))
    # Lemma C's bound <rho_k^2> <= (4/9)(5/3)^k
    print("bound (4/9)(5/3)^k at k = %d: %.1f" % (K, 4 / 9 * (5 / 3) ** K))


if __name__ == "__main__":
    main()
