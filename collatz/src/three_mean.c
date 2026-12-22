// The mean of the signed three-count of the handoff, per member of D:
//   f_R(n) + f_R(2n) + f_R(2n+1) - f_S(3n) - f_S(3n+1) - f_S(3n+2),   f_T(m) = 1[r(m) <= T],
// over random n with a given number of binary digits (at most 100), for S = R-1, R, R+2, R+3,
// divided by the proportion rho(R) of the n with r(n) = R.  Both are averaged over nine
// consecutive budgets, because the count with exactly R odd steps oscillates with R
// (Theorem 47 of notes/window-mixing.md).  Heuristic values: (4/delta - 3 (S + 1 - R)) at the
// mean count, delta = 2 - log2 3, that is 9.64, 6.64, 0.64, -2.36.
// usage: three_mean digits samples
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static uint64_t s[2] = {0x9E3779B97F4A7C15ULL, 0xD1B54A32D192ED03ULL};
static inline uint64_t rnd(void) { uint64_t a = s[0], b = s[1]; s[0] = b; a ^= a << 23; s[1] = a ^ b ^ (a >> 17) ^ (b >> 26); return s[1] + b; }
static int lost = 0;
static int r(u128 n) {                       // odd steps to 1; the orbit must stay below 2^126
    int c = 0;
    while (n != 1) {
        if (n & 1) { if (n >> 124) { lost++; return 1 << 20; } n = 3 * n + 1; c++; }
        while (!(n & 1)) n >>= 1;
    }
    return c;
}
enum { M = 4000 };
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: three_mean digits samples\n"); return 1; }
    int bits = atoi(argv[1]); long ns = atol(argv[2]);
    if (bits < 8 || bits > 100) { fprintf(stderr, "digits must be between 8 and 100\n"); return 1; }
    static double cD[M], cO[M], c3[M], FD[M], FO[M], F3[M];
    for (long i = 0; i < ns; i++) {
        u128 n = (((u128)rnd() << 64) | rnd()) & ((((u128)1) << (bits - 1)) - 1);
        n |= (u128)1 << (bits - 1);
        int a = r(n), b = r(2 * n + 1), c0 = r(3 * n), c1 = r(3 * n + 1), c2 = r(3 * n + 2);
        if (a < M) cD[a]++;
        if (b < M) cO[b]++;
        if (c0 < M) c3[c0]++;
        if (c1 < M) c3[c1]++;
        if (c2 < M) c3[c2]++;
    }
    double mean = 0, a = 0, b = 0, c = 0;
    for (int j = 0; j < M; j++) { mean += j * cD[j]; a += cD[j]; b += cO[j]; c += c3[j]; FD[j] = a; FO[j] = b; F3[j] = c; }
    mean /= ns;
    printf("# %d binary digits, %ld samples, %d orbits lost, mean of r(n) = %.2f\n", bits, ns, lost, mean);
    printf("# R, rho(R), mean signed three-count / rho(R) at S = R-1, R, R+2, R+3\n");
    static const int ds[4] = {-1, 0, 2, 3};
    for (int R = (int)mean - 60; R <= (int)mean + 60; R += 12) {
        if (R < 6 || R + 8 >= M) continue;
        double rho = 0, v[4] = {0, 0, 0, 0};
        for (int j = R - 4; j <= R + 4; j++) {
            rho += cD[j];
            for (int k = 0; k < 4; k++) v[k] += 2 * FD[j] + FO[j] - F3[j + ds[k]];     // C_R(D) + C_R(2D) = 2 Ev_R + O_R
        }
        printf("%d %.6f  %.2f %.2f %.2f %.2f\n", R, rho / 9 / ns, v[0] / rho, v[1] / rho, v[2] / rho, v[3] / rho);
    }
    return 0;
}
