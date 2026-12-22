#!/usr/bin/env python3
"""The largest primitive Fourier coefficient of Tao's Syracuse random variable modulo 3^n.

chi_n(xi) = E exp(-2 pi i xi Syrac(Z/3^n Z) / 3^n). Tao's Proposition 1.17 says that
max over xi prime to 3 of |chi_n(xi)| is at most C_A n^{-A} for every A. This prints, for each n,
that maximum, n^2 times it, and where it is attained (always at xi = +-2^j here), from the exact
law modulo 3^n (src/syrac_density.py) and a fast Fourier transform. For n > 17 use
src/chi_pow2.py, which computes single frequencies exactly.

Run: python3 src/syrac_fourier.py [NMAX]   (NMAX = 15 takes a minute; 17 needs several GB)
"""
import sys

import numpy as np

from syrac_density import next_level


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    law = np.array([1.0])
    for n in range(1, nmax + 1):
        law = next_level(law, n)
        M = 3 ** n
        chi = np.abs(np.fft.fft(law))
        chi[::3] = 0
        i = int(np.argmax(chi))
        best = max(range(int(np.log2(M)) + 2), key=lambda j: chi[pow(2, j, M)])
        where = "2^%d" % best if abs(chi[pow(2, best, M)] - chi[i]) < 1e-12 else "xi = %d" % i
        print("n = %2d  max |chi_n| = %.6f  n^2 max = %.3f  at %s (j / (n log2 3) = %.2f)"
              % (n, chi[i], n * n * chi[i], where, best / (n * np.log2(3))))
        del chi


if __name__ == "__main__":
    main()
