// First-passage ("landing") statistics for T(n) = n/2, (3n+1)/2.
//
//   passage K kY [kZ]
//
// For every n in [2^K, 2^(K+1)) follow the trajectory until it first drops below Y = 2^kY.
// Let y be that value (Y/2 <= y < Y), t the number of ticks and o the number of odd steps.
// Prints
//   - the distribution of N(y) = #{n : first passage at y} against its mean 2X/Y,
//   - the largest class count max_{y,o} N(y,o) against the bound of the tree-size lemma,
//   - how much mass lands in a thin test set: the y in [Y/2, Y) that do not drop below
//     Z = 2^kZ within kY-1 ticks (default kZ = round(0.85*(kY-1))).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: passage K kY [kZ]\n"); return 1; }
    int K = atoi(argv[1]), kY = atoi(argv[2]);
    int kZ = argc > 3 ? atoi(argv[3]) : (int)floor(0.85 * (kY - 1) + 0.5);
    uint64_t X = 1ULL << K, Y = 1ULL << kY, Z = 1ULL << kZ, half = Y / 2;
    uint32_t *N = calloc(half, sizeof(uint32_t));
    // per (y, o) counts only for a sample of y (every y would need too much memory)
    int OMAX = 8 * K + 64;
    int stride = half > 4096 ? (int)(half / 4096) : 1;
    int nsamp = (int)(half / stride);
    uint32_t *Nyo = calloc((size_t)nsamp * OMAX, sizeof(uint32_t));
    uint64_t *osum = calloc(half, sizeof(uint64_t));
    double worst = 0; uint64_t maxo = 0, nopass = 0;
    for (uint64_t n = X; n < 2 * X; n++) {
        u128 x = n; int o = 0, t = 0;
        while (x >= Y) {
            if (x & 1) { x = (3 * x + 1) >> 1; o++; } else x >>= 1;
            if (++t > 100000) { nopass++; break; }
        }
        if (x >= Y) continue;
        uint64_t y = (uint64_t)x - half;
        N[y]++; osum[y] += o;
        if ((uint64_t)o > maxo) maxo = o;
        if (y % stride == 0 && y / stride < (uint64_t)nsamp && o < OMAX) Nyo[(y / stride) * OMAX + o]++;
    }
    // distribution of N(y)
    double mean = 2.0 * X / Y; uint32_t mx = 0; uint64_t arg = 0, zero = 0;
    for (uint64_t y = 0; y < half; y++) { if (N[y] > mx) { mx = N[y]; arg = y; } if (!N[y]) zero++; }
    printf("K=%d kY=%d  X/Y=2^%d  mean N(y)=%.1f  max N(y)=%u at y=%llu (y mod 9=%llu)  max/mean=%.3f\n",
           K, kY, K - kY, mean, mx, (unsigned long long)(arg + half), (unsigned long long)((arg + half) % 9), mx / mean);
    printf("  y with no ancestor in [X,2X): %.4f   no passage: %llu   largest odd count: %llu\n",
           (double)zero / half, (unsigned long long)nopass, (unsigned long long)maxo);
    // quantiles of N/mean weighted by landing mass (bins of width 1/8 up to 64)
    { int B = 512; double *h = calloc(B + 1, sizeof(double)); double tot = 0, m2 = 0;
      for (uint64_t y = 0; y < half; y++) { double r = N[y] / mean; int b = (int)(r * 8); if (b > B) b = B; h[b] += N[y]; tot += N[y]; m2 += (double)N[y] * r; }
      printf("  landing mass by N(y)/mean:");
      double acc = 0; double qs[] = {0.5, 0.9, 0.99, 0.999, 0.9999}; int qi = 0;
      for (int b = 0; b <= B && qi < 5; b++) { acc += h[b]; while (qi < 5 && acc >= qs[qi] * tot) { printf("  q%.4g<=%.3f", qs[qi], (b + 1) / 8.0); qi++; } }
      printf("   mean of N(y)/mean under the landing law = %.3f\n", m2 / tot); free(h); }
    // tree-size lemma: N(y,o) <= 2*(o*X/(y - o/2) + 1)   (two admissible t per o)
    for (int s = 0; s < nsamp; s++) {
        double y = (double)s * stride + half;
        for (int o = 0; o < OMAX; o++) {
            uint32_t c = Nyo[(size_t)s * OMAX + o]; if (!c) continue;
            double bound = 2.0 * (o * (double)X / (y - o / 2.0) + 1.0);
            double r = c / bound; if (r > worst) worst = r;
        }
    }
    printf("  tree-size lemma: max over sampled (y,o) of N(y,o)/bound = %.4f  (must be <= 1)\n", worst);
    // thin test set at the lower level
    uint64_t bad = 0, land = 0;
    for (uint64_t y = 0; y < half; y++) {
        u128 x = y + half; int ok = 0;
        for (int t = 0; t < kY - 1; t++) { if (x & 1) x = (3 * x + 1) >> 1; else x >>= 1; if (x < Z) { ok = 1; break; } }
        if (!ok) { bad++; land += N[y]; }
    }
    printf("  test set {y: no value below 2^%d within %d ticks}: density %.5f, landing probability %.5f, ratio %.3f\n",
           kZ, kY - 1, (double)bad / half, (double)land / X, ((double)land / X) / ((double)bad / half));
    // how far the landing density is from a function of the residue modulo 3^m:
    // u(y) = y N(y), normalized to mean 1 (the factor y removes the 1/y slope inside the block)
    { double *u = malloc(half * sizeof(double)); double su = 0;
      for (uint64_t y = 0; y < half; y++) { u[y] = (double)(y + half) * N[y]; su += u[y]; }
      for (uint64_t y = 0; y < half; y++) u[y] *= half / su;
      double var = 0; for (uint64_t y = 0; y < half; y++) var += (u[y] - 1) * (u[y] - 1);
      var /= half;
      printf("  landing density against its mean over classes (residue mod 3^m) x (position bin), classes of at least 64 points:\n");
      printf("    m   bins   L1 distance   share of variance not explained\n");
      for (int nb = 1; nb <= 64; nb *= 8) {
        uint64_t q = 1;
        for (int m = 0; ; m++) {
          if (m) q *= 3;
          if (half / (q * nb) < 64) break;
          size_t nc = (size_t)q * nb;
          double *cs = calloc(nc, sizeof(double)); uint32_t *cn = calloc(nc, sizeof(uint32_t));
          for (uint64_t y = 0; y < half; y++) { size_t r = ((y + half) % q) * nb + (size_t)(y * nb / half); cs[r] += u[y]; cn[r]++; }
          double l1 = 0, rv = 0;
          for (uint64_t y = 0; y < half; y++) { size_t r = ((y + half) % q) * nb + (size_t)(y * nb / half); double d = u[y] - cs[r] / cn[r]; l1 += fabs(d); rv += d * d; }
          printf("   %2d   %3d   %8.4f      %8.4f\n", m, nb, l1 / half, rv / half / var);
          free(cs); free(cn);
        }
      }
      free(u);
    }
    return 0;
}
