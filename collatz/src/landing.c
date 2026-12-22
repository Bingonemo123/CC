/* landing.c -- how evenly are the starts with exactly o odd steps in t ticks spread
 * over short intervals?
 *
 * T^t(n) = (3^o/2^t) n + (term of order one), so the starts of an interval of length
 * ell = h * 2^t / 3^o that make exactly o odd steps land in a window of length about h.
 * If S_o = {n : o_t(n) = o} had density binom(t,o)/2^t in every such interval, every
 * landing window would receive its fair share.  This program measures the ratio
 *
 *     rho = #{n in [x, x+ell) : o_t(n) = o} / (ell * binom(t,o) / 2^t)
 *
 * for random x (mode 0) or for x = 2^K, starts with a long run of zero bits (mode 1).
 *
 * usage: landing t h nwin mode [K] [seed]
 * Parities of the first t <= 120 ticks are computed with wrap-around 128-bit arithmetic:
 * after k ticks the low 128-k bits of the residue are still exact.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
static uint64_t s[4];
static uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static uint64_t next(void) {
    uint64_t r = rotl(s[1] * 5, 7) * 9, t = s[1] << 17;
    s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45);
    return r;
}
static void seed(uint64_t z) {
    for (int i = 0; i < 4; i++) { z += 0x9e3779b97f4a7c15ULL; uint64_t x = z;
        x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL; x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; s[i] = x ^ (x >> 31); }
}
static double lbinom(int n, int k) { return lgamma(n + 1.0) - lgamma(k + 1.0) - lgamma(n - k + 1.0); }

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: landing t h nwin mode [K] [seed]\n"); return 1; }
    int t = atoi(argv[1]); double h = atof(argv[2]); long nwin = atol(argv[3]); int mode = atoi(argv[4]);
    int K = argc > 5 ? atoi(argv[5]) : 100; seed(argc > 6 ? strtoull(argv[6], 0, 10) : 12345);
    if (t > 120 || t < 4) return 1;
    int o0 = t / 2, span = 2;                       /* classes o0-span .. o0+span */
    double ell_d = h * pow(2.0, t) / pow(3.0, o0);
    uint64_t ell = (uint64_t)ell_d;
    double sum[5] = {0}, sq[5] = {0}, mx[5] = {0}, mn[5] = {1e9, 1e9, 1e9, 1e9, 1e9}, pc[5];
    for (int j = 0; j < 5; j++) pc[j] = exp(lbinom(t, o0 - span + j) - t * log(2.0));
    long *cnt = calloc(t + 1, sizeof(long));
    for (long w = 0; w < nwin; w++) {
        u128 x;
        if (mode == 0) { x = ((u128)next() << 64) | next(); x |= (u128)1 << 127; }
        else { x = (u128)1 << K; x += (u128)w * ell; }     /* consecutive intervals just above 2^K */
        for (int j = 0; j <= t; j++) cnt[j] = 0;
        for (uint64_t d = 0; d < ell; d++) {
            u128 n = x + d; int o = 0;
            for (int k = 0; k < t; k++) {
                if (n & 1) { n = (n + (n << 1) + 1) >> 1; o++; } else n >>= 1;
            }
            cnt[o]++;
        }
        for (int j = 0; j < 5; j++) {
            double rho = cnt[o0 - span + j] / (ell * pc[j]);
            sum[j] += rho; sq[j] += rho * rho; if (rho > mx[j]) mx[j] = rho; if (rho < mn[j]) mn[j] = rho;
        }
    }
    printf("# t=%d h=%g ell=%llu windows=%ld mode=%d%s\n", t, h, (unsigned long long)ell, nwin, mode, mode ? " (x = 2^K + w*ell)" : " (random x)");
    printf("# o   expected   mean(rho)  sd(rho)   binomial-sd   sd/binomial   min      max\n");
    for (int j = 0; j < 5; j++) {
        double m = sum[j] / nwin, v = sq[j] / nwin - m * m, b = sqrt((1 - pc[j]) / (ell * pc[j]));
        printf("%3d  %9.1f  %8.5f  %8.5f  %8.5f     %6.2f     %7.4f  %7.4f\n", o0 - span + j, ell * pc[j], m, sqrt(v > 0 ? v : 0), b, sqrt(v > 0 ? v : 0) / b, mn[j], mx[j]);
    }
    return 0;
}
