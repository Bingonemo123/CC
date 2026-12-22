/* levels.c - the levels of the tree of 1 in the Syracuse graph (notes/window-mixing.md,
   section "The levels of the tree of 1").

   r(N) is the number of Syracuse steps from the odd N to 1, B_j = { N : r(N) = j } is the
   level j, W_j = sum over B_j of 1/N its reciprocal mass, and xi(N) = frac(log2 N + r(N) theta),
   theta = log2 3.

   usage: levels sum X [jmax [a]]    the odd N < 2^X: for each level j the part of W_j below
                                     2^X, 2^(X-2), 2^(X-4), 2^(X-6), and then the histogram of
                                     xi on 128 bins with the weights 2/N
          levels sample A B n [a]    n odd N with log2 N uniform on [A, B), 30 <= A < B <= 126:
                                     for each level j the estimate (ln 2 / 2)(B - A) P(r = j)
                                     of the part of W_j in [2^A, 2^B), the number of hits, and
                                     the histogram of xi as a density
          levels block L             the law of r on the odd integers of [2^L, 2^(L+1)), real L
          levels profile n [a]       n pairs (Lambda, N): Lambda uniform on [0, 126), N uniform
                                     among the odd integers of [2^Lambda, 2^(Lambda+1)).  For each
                                     level j: the estimate of the integral of g_j, the mean and
                                     the variance of Lambda on the level; and for the j that are
                                     multiples of 20, g_j on bins of width 1/8 in Lambda
          levels step L              sum_j | g_j(L) - sum_a 2^-a g_{j-1}(L + theta - a) |, where
                                     g_j(L) is the proportion of the odd integers of
                                     [2^L, 2^(L+1)) that lie in B_j (the left side of Lemma 45)

   With an odd a > 1 (below 2^24) as the last argument of sum or sample, r(N) is the number
   of steps to the first visit of a, and the levels are those of the set of the N whose
   orbit passes through a; the N whose orbit misses a are in no level.

   Every orbit met here reaches 1 (the starts are below 2^126 and each orbit is followed
   until it is below 2^24, where a table is used); an orbit whose values leave 192 bits would
   be reported.  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define JM 1500
#define NB 128
#define TB 24
#define NEVER 0xFFFF
static uint16_t *tr;
static const uint64_t TL = 1ULL << TB;
static uint64_t TA = 1;                          /* the target */
static void table(void) {                        /* steps to the first visit of TA, for N < 2^24 */
    tr = malloc(sizeof(uint16_t) * (TL / 2));
    tr[0] = TA == 1 ? 0 : NEVER;
    for (uint64_t N = 3; N < TL; N += 2) {
        if (N == TA) { tr[N / 2] = 0; continue; }
        u128 n = N; int r = 0;
        for (;;) {
            n = 3 * n + 1; n >>= __builtin_ctzll((uint64_t)n); r++;
            if (n == TA) { tr[N / 2] = (uint16_t)r; break; }
            if (n < N) { uint16_t v = tr[(uint64_t)n / 2]; tr[N / 2] = v == NEVER ? NEVER : (uint16_t)(r + v); break; }
        }
    }
}
static inline int r64(uint64_t N) {              /* N odd, below 2^62; JM if the target is missed */
    u128 n = N; int r = 0;
    while (n >= TL) { n = 3 * n + 1; n >>= __builtin_ctzll((uint64_t)n); r++; }
    uint16_t v = tr[(uint64_t)n / 2];
    return v == NEVER ? JM : r + v;
}
static inline uint64_t rng(uint64_t *s) { uint64_t x = *s; x ^= x << 13; x ^= x >> 7; x ^= x << 17; return *s = x; }

/* the law of r on the odd integers of [2^L, 2^(L+1)); returns their number */
static long long block(double L, double *law) {
    uint64_t lo = (uint64_t)ceil(pow(2.0, L)), hi = (uint64_t)ceil(pow(2.0, L + 1));
    if (lo < 1) lo = 1;
    if (!(lo & 1)) lo++;
    long long tot = 0; int nt = omp_get_max_threads();
    long long (*C)[JM] = calloc(nt, sizeof(*C));
    #pragma omp parallel
    {
        int t = omp_get_thread_num();
        #pragma omp for schedule(static) reduction(+:tot)
        for (uint64_t N = lo; N < hi; N += 2) { int r = r64(N); tot++; if (r < JM) C[t][r]++; }
    }
    for (int j = 0; j < JM; j++) { long long c = 0; for (int t = 0; t < nt; t++) c += C[t][j]; law[j] = tot ? c / (double)tot : 0.0; }
    free(C);
    return tot;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: see the head of src/levels.c\n"); return 2; }
    const double th = log2(3.0);
    if (!strcmp(argv[1], "sum") && argc > 4) TA = strtoull(argv[4], 0, 10);
    if (!strcmp(argv[1], "sample") && argc > 5) TA = strtoull(argv[5], 0, 10);
    if (!strcmp(argv[1], "profile") && argc > 3) TA = strtoull(argv[3], 0, 10);
    if (!(TA & 1) || TA >= TL) { fprintf(stderr, "the target must be odd and below 2^24\n"); return 2; }
    table();
    int nt = omp_get_max_threads();
    if (!strcmp(argv[1], "sum")) {
        int X = atoi(argv[2]), jmax = argc > 3 ? atoi(argv[3]) : 200;
        if (X < 8 || X > 40 || jmax >= JM) { fprintf(stderr, "8 <= X <= 40\n"); return 2; }
        uint64_t lim = 1ULL << X;
        double (*Hc)[JM][4] = calloc(nt, sizeof(*Hc));
        double (*Hi)[JM][NB] = calloc(nt, sizeof(*Hi));
        #pragma omp parallel
        {
            int t = omp_get_thread_num();
            #pragma omp for schedule(dynamic, 1 << 16)
            for (uint64_t N = 1; N < lim; N += 2) {
                int r = r64(N);
                if (r >= JM) continue;
                double w = 1.0 / (double)N, lg = log2((double)N);
                int c = (int)((X - lg) / 2); if (c > 3) c = 3;
                Hc[t][r][c] += w;
                double x = lg + r * th; x -= floor(x);
                int b = (int)(x * NB); if (b >= NB) b = NB - 1;
                Hi[t][r][b] += 2 * w;
            }
        }
        printf("# levels sum: odd N < 2^%d, target %llu; ln(4/3)/2 = %.6f\n", X, (unsigned long long)TA, log(4.0 / 3) / 2);
        printf("# j, the part of W_j below 2^X, 2^(X-2), 2^(X-4), 2^(X-6), then 128 bins of xi (weights 2/N)\n");
        for (int j = 0; j <= jmax; j++) {
            double cut[4] = {0, 0, 0, 0}, a = 0;
            for (int c = 3; c >= 0; c--) { for (int t = 0; t < nt; t++) a += Hc[t][j][c]; cut[c] = a; }
            printf("%d %.7f %.7f %.7f %.7f", j, cut[0], cut[1], cut[2], cut[3]);
            for (int b = 0; b < NB; b++) { double v = 0; for (int t = 0; t < nt; t++) v += Hi[t][j][b]; printf(" %.7f", v); }
            printf("\n");
        }
        return 0;
    }
    if (!strcmp(argv[1], "sample")) {
        if (argc < 5) return 2;
        int A0 = atoi(argv[2]), B0 = atoi(argv[3]); long long ns = atoll(argv[4]);
        if (A0 < 30 || B0 > 126 || A0 >= B0) { fprintf(stderr, "30 <= A < B <= 126\n"); return 2; }
        long long (*C)[JM] = calloc(nt, sizeof(*C));
        long long (*Hi)[JM][NB] = calloc(nt, sizeof(*Hi));
        long long lost = 0;
        #pragma omp parallel reduction(+:lost)
        {
            int t = omp_get_thread_num(); uint64_t s = 0x9E3779B97F4A7C15ULL * (uint64_t)(t + 1) + 12345;
            for (int i = 0; i < 20; i++) rng(&s);
            #pragma omp for schedule(static)
            for (long long it = 0; it < ns; it++) {
                double U = A0 + (B0 - A0) * ((double)(rng(&s) >> 11) * (1.0 / 9007199254740992.0));
                int e = (int)floor(U);
                uint64_t m = (uint64_t)(pow(2.0, U - e) * 4503599627370496.0);   /* 2^52 <= m < 2^53 */
                if (m >> 53) m = (1ULL << 53) - 1;
                /* N = m 2^(e - 52) + random lower bits, made odd; three 64-bit limbs */
                uint64_t l[3] = {0, 0, 0};
                int sh = e - 52;
                if (sh < 0) l[0] = m >> (-sh);
                else {
                    l[0] = rng(&s); l[1] = rng(&s);
                    if (sh < 64) { l[0] &= (sh ? (~0ULL >> (64 - sh)) : 0); l[1] = 0; }
                    else l[1] &= (sh > 64 ? (~0ULL >> (128 - sh)) : 0);
                    int q = sh / 64, b = sh % 64;
                    l[q] |= m << b; if (b) l[q + 1] |= m >> (64 - b);
                }
                l[0] |= 1;
                int r = 0, bad = 0;
                while (l[2] || (l[1] >> 20)) {                                   /* 192-bit steps */
                    u128 c = (u128)l[0] * 3 + 1; l[0] = (uint64_t)c; c >>= 64;
                    c += (u128)l[1] * 3; l[1] = (uint64_t)c; c >>= 64;
                    c += (u128)l[2] * 3; l[2] = (uint64_t)c; if (c >> 64) { bad = 1; break; }
                    for (;;) {
                        if (!l[0]) { l[0] = l[1]; l[1] = l[2]; l[2] = 0; continue; }
                        int z = __builtin_ctzll(l[0]);
                        if (!z) break;
                        l[0] = (l[0] >> z) | (l[1] << (64 - z)); l[1] = (l[1] >> z) | (l[2] << (64 - z)); l[2] >>= z;
                    }
                    r++;
                }
                u128 n = ((u128)l[1] << 64) | l[0];
                while (!bad && n >= TL) {
                    if (n >> 125) { bad = 1; break; }
                    n = 3 * n + 1;
                    while (!((uint64_t)n & 1)) n >>= 1;
                    r++;
                }
                if (bad) { lost++; continue; }
                if (tr[(uint64_t)n / 2] == NEVER) continue;                      /* misses the target */
                r += tr[(uint64_t)n / 2];
                if (r >= JM) { lost++; continue; }
                C[t][r]++;
                double x = U + r * th; x -= floor(x);
                int b = (int)(x * NB); if (b >= NB) b = NB - 1;
                Hi[t][r][b]++;
            }
        }
        double sc = log(2.0) / 2 * (B0 - A0) / (double)ns;
        printf("# levels sample: log2 N uniform on [%d, %d), target %llu, %lld samples, %lld not followed to the end\n", A0, B0, (unsigned long long)TA, ns, lost);
        printf("# j, estimate of the part of W_j in [2^A, 2^B), hits, then 128 bins of xi (density of weights 2/N)\n");
        for (int j = 0; j < JM; j++) {
            long long c = 0; for (int t = 0; t < nt; t++) c += C[t][j];
            if (!c) continue;
            printf("%d %.7f %lld", j, c * sc, c);
            for (int b = 0; b < NB; b++) { long long v = 0; for (int t = 0; t < nt; t++) v += Hi[t][j][b]; printf(" %.6f", v * 2 * sc * NB); }
            printf("\n");
        }
        return 0;
    }
    if (!strcmp(argv[1], "profile")) {
        long long ns = atoll(argv[2]);
        enum { PJ = 1200, PB = 126 * 8 };
        long long (*C)[PJ] = calloc(nt, sizeof(*C));
        double (*S1)[PJ] = calloc(nt, sizeof(*S1)), (*S2)[PJ] = calloc(nt, sizeof(*S2));
        int (*Hp)[PJ / 20][PB] = calloc(nt, sizeof(*Hp));
        long long lost = 0, empty = 0;
        #pragma omp parallel reduction(+:lost,empty)
        {
            int t = omp_get_thread_num(); uint64_t s = 0xD1B54A32D192ED03ULL * (uint64_t)(t + 1) + 777;
            for (int i = 0; i < 20; i++) rng(&s);
            #pragma omp for schedule(static)
            for (long long it = 0; it < ns; it++) {
                double U = 126.0 * ((double)(rng(&s) >> 11) * (1.0 / 9007199254740992.0));
                uint64_t l[3] = {0, 0, 0};
                if (U < 52.0) {                                                  /* the block exactly (below 2^53) */
                    uint64_t lo = (uint64_t)ceil(pow(2.0, U)), hi = (uint64_t)ceil(pow(2.0, U + 1));
                    if (!(lo & 1)) lo++;
                    if (lo >= hi) { empty++; continue; }
                    uint64_t cnt = (hi - lo + 1) / 2;                            /* odd integers in [lo, hi) */
                    l[0] = lo + 2 * (uint64_t)(((u128)rng(&s) * cnt) >> 64);
                } else {                                                         /* N = y 2^sh + random lower bits, y uniform on [m, 2m) */
                    int e = (int)floor(U);
                    uint64_t m = (uint64_t)(pow(2.0, U - e) * 4503599627370496.0);
                    uint64_t y = m + (uint64_t)(((u128)rng(&s) * m) >> 64);      /* below 2^54 */
                    int sh = e - 52;                                             /* 0 <= sh <= 73 */
                    u128 lowbits = ((u128)rng(&s) << 64) | rng(&s);
                    lowbits = sh ? (lowbits >> (128 - sh)) : 0;
                    u128 v = ((u128)y << sh) | lowbits;                          /* below 2^127 */
                    l[0] = (uint64_t)v; l[1] = (uint64_t)(v >> 64);
                    l[0] |= 1;
                }
                int r = 0, bad = 0;
                while (l[2] || (l[1] >> 20)) {                                   /* 192-bit steps */
                    u128 c = (u128)l[0] * 3 + 1; l[0] = (uint64_t)c; c >>= 64;
                    c += (u128)l[1] * 3; l[1] = (uint64_t)c; c >>= 64;
                    c += (u128)l[2] * 3; l[2] = (uint64_t)c; if (c >> 64) { bad = 1; break; }
                    for (;;) {
                        if (!l[0]) { l[0] = l[1]; l[1] = l[2]; l[2] = 0; continue; }
                        int z = __builtin_ctzll(l[0]);
                        if (!z) break;
                        l[0] = (l[0] >> z) | (l[1] << (64 - z)); l[1] = (l[1] >> z) | (l[2] << (64 - z)); l[2] >>= z;
                    }
                    r++;
                }
                u128 n = ((u128)l[1] << 64) | l[0];
                while (!bad && n >= TL) {
                    if (n >> 125) { bad = 1; break; }
                    n = 3 * n + 1;
                    while (!((uint64_t)n & 1)) n >>= 1;
                    r++;
                }
                if (bad) { lost++; continue; }
                if (tr[(uint64_t)n / 2] == NEVER) continue;                      /* misses the target */
                r += tr[(uint64_t)n / 2];
                if (r >= PJ) { lost++; continue; }
                C[t][r]++; S1[t][r] += U; S2[t][r] += U * U;
                if (r % 20 == 0) { int b = (int)(U * 8); if (b >= PB) b = PB - 1; Hp[t][r / 20][b]++; }
            }
        }
        printf("# levels profile: Lambda uniform on [0, 126), target %llu, %lld samples, %lld not followed to the end, %lld with an empty block\n", (unsigned long long)TA, ns, lost, empty);
        printf("# j, estimate of the integral of g_j, hits, mean of Lambda on the level, variance; for 20 | j a second line: g_j on the 1008 bins of width 1/8\n");
        for (int j = 0; j < PJ; j++) {
            long long c = 0; double a1 = 0, a2 = 0;
            for (int t = 0; t < nt; t++) { c += C[t][j]; a1 += S1[t][j]; a2 += S2[t][j]; }
            if (!c) continue;
            printf("%d %.6f %lld %.4f %.4f\n", j, 126.0 * c / (double)ns, c, a1 / c, a2 / c - (a1 / c) * (a1 / c));
            if (j % 20 == 0) {
                printf("h %d", j);
                for (int b = 0; b < PB; b++) { long long v = 0; for (int t = 0; t < nt; t++) v += Hp[t][j / 20][b]; printf(" %.6f", v * (double)PB / (double)ns); }
                printf("\n");
            }
        }
        return 0;
    }
    if (!strcmp(argv[1], "block")) {
        double L = atof(argv[2]);
        if (L < 0 || L > 40) { fprintf(stderr, "0 <= L <= 40\n"); return 2; }
        static double law[JM];
        long long tot = block(L, law);
        printf("# levels block: the %lld odd integers of [2^%g, 2^%g)\n", tot, L, L + 1);
        for (int j = 0; j < JM; j++) if (law[j] > 0) printf("%d %.9f\n", j, law[j]);
        return 0;
    }
    if (!strcmp(argv[1], "step")) {
        double L = atof(argv[2]);
        if (L < 2 || L > 38) { fprintf(stderr, "2 <= L <= 38\n"); return 2; }
        static double g[JM], mix[JM], law[JM];
        block(L, g);
        memset(mix, 0, sizeof mix);
        for (int a = 1; a <= 60; a++) {
            double La = L + th - a;
            if (La <= -1) break;
            long long tot = block(La, law);
            if (!tot) continue;
            for (int j = 1; j < JM; j++) mix[j] += ldexp(law[j - 1], -a);
        }
        double e = 0;
        for (int j = 0; j < JM; j++) e += fabs(g[j] - mix[j]);
        printf("%g %.6e\n", L, e);
        return 0;
    }
    fprintf(stderr, "unknown mode\n");
    return 2;
}
