/* stages.c - sums of Syracuse valuations over successive stages, beyond the free binary digits.

     stages h mode extra n_1 n_2 ... n_J        (J <= 4, h <= 34)

   For all odd N in the window [X, X + 2^h): t_1 is the sum of the first n_1 Syracuse valuations,
   t_2 the sum of the next n_2, and so on.  Printed: the sum of |empirical - product| between the
   joint law of (t_1, ..., t_J) and the product of the laws P(|Geom(2)^n| = t) = C(t-1, n-1)/2^t,
   and the same for each stage alone.  Lemma 21 of notes/window-mixing.md predicts that both tend
   to zero even when 2 (n_1 + ... + n_J) is larger than h.

   mode 0: X = 2^h.   mode 1: X = 2^(h+extra) - 2^h (window ending at a power of two).
   mode >= 2: X random with h + extra bits (the mode is the seed).   Needs h + extra <= 62 and
   values below 2^127 along the way (not checked beyond the trailing-zero test). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
static int TM = 64;                         /* largest stage sum + 1, set from the number of stages */
static double nb(int n, int t) {            /* P(|Geom(2)^n| = t) = C(t-1, n-1) 2^-t */
    if (t < n) return 0;
    double c = 1;
    for (int i = 1; i <= n - 1; i++) c = c * (t - i) / i;
    return c * pow(2.0, -t);
}
int main(int argc, char **argv) {
    if (argc < 5 || argc > 8) { fprintf(stderr, "usage: stages h mode extra n_1 ... n_J (J <= 4)\n"); return 1; }
    int h = atoi(argv[1]); int mode = atoi(argv[2]); int ex = atoi(argv[3]); int J = argc - 4; int n[8];
    if (h < 2 || h > 34 || ex < 0 || h + ex > 62) { fprintf(stderr, "need 2 <= h <= 34, h + extra <= 62\n"); return 1; }
    for (int j = 0; j < J; j++) n[j] = atoi(argv[4 + j]);
    TM = J == 1 ? 4096 : J == 2 ? 512 : 64;
    u128 X;
    if (mode == 0) X = (u128)1 << h;                         /* lowest window */
    else if (mode == 1) X = ((u128)1 << (h + ex)) - ((u128)1 << h);   /* ends at a power of two */
    else { srand48(mode); X = ((u128)1 << (h + ex - 1)) | (((u128)lrand48() << 62 ^ (u128)lrand48() << 31 ^ lrand48()) & (((u128)1 << (h + ex - 1)) - 1)); }
    uint64_t H = 1ULL << h;
    size_t sz = 1; for (int j = 0; j < J; j++) sz *= TM;
    uint32_t *cnt = calloc(sz, sizeof(uint32_t)); uint64_t tot = 0, over = 0;
    for (uint64_t i = 0; i < H; i++) {
        u128 v = X + i; if (!(v & 1)) continue;
        size_t idx = 0; int ok = 1;
        for (int j = 0; j < J && ok; j++) {
            int t = 0;
            for (int s = 0; s < n[j]; s++) { v = 3 * v + 1; int a = __builtin_ctzll((uint64_t)v); if ((uint64_t)v == 0) { fprintf(stderr, "ctz\n"); return 1; } v >>= a; t += a; }
            if (t >= TM) ok = 0; else idx = idx * TM + t;
        }
        tot++; if (ok) cnt[idx]++; else over++;
    }
    /* marginals and total variation to the product of negative binomials */
    double tv = 0, mass = 0;
    for (size_t idx = 0; idx < sz; idx++) {
        size_t r = idx; double p = 1; for (int j = J - 1; j >= 0; j--) { p *= nb(n[j], r % TM); r /= TM; }
        tv += fabs((double)cnt[idx] / tot - p); mass += p;
    }
    tv += 1 - mass;
    printf("h=%d mode=%d ex=%d stages", h, mode, ex); for (int j = 0; j < J; j++) printf(" %d", n[j]);
    printf(":  sum |empirical - product| = %.4f   (overflow share %.5f)\n", tv, (double)over / tot);
    /* per-stage marginal distance */
    for (int j = 0; j < J; j++) {
        double *m = calloc(TM, sizeof(double));
        for (size_t idx = 0; idx < sz; idx++) if (cnt[idx]) { size_t r = idx; for (int q = J - 1; q > j; q--) r /= TM; m[r % TM] += cnt[idx]; }
        double d = 0; for (int t = 0; t < TM; t++) d += fabs(m[t] / tot - nb(n[j], t));
        printf("   stage %d (n=%d): marginal distance %.4f\n", j + 1, n[j], d); free(m);
    }
    return 0;
}
