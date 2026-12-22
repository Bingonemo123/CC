// Two trees inside the 3n+1 map.  G = the positive integers whose orbit passes through the odd
// number a (for a = 7 its density is 0.19, for a = 5 it is 0.94); the complement is the rest
// of the tree of 1.  For random windows D = [x, x + L), x with a given number of binary digits,
// the program computes with true fates the three-count of the handoff for G,
//     Delta = #(G in D) + #(G in 2D) - #(G in 3D),
// and the imbalance  2 (Ev - O)  between the even and the odd members of 2D (Corollary 50 of
// notes/window-mixing.md).  It prints the means of [Delta]_+/L, [-Delta]_+/L,
// |Delta - 2 (Ev - O)|/L, the proportion of windows that are divided between the two sets,
// and the proportion of D that lies in G.
// usage: tree_gap digits L windows a [seed]          (digits at most 110)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128;
enum { TB = 22 };
static uint8_t *fate;                 // fate[N] for odd N < 2^TB: 1 if the orbit of N passes through a
static uint64_t A;
static int small_fate(uint64_t N) {
    u128 c = N;
    for (;;) {
        if (c == A) return 1;
        if (c == 1) return 0;
        if (c < N) return fate[(uint64_t)c];
        c = 3 * c + 1;
        while (!(c & 1)) c >>= 1;
    }
}
static int big_fate(u128 n) {         // -1 if the orbit leaves the range of the arithmetic
    while (!(n & 1)) n >>= 1;
    while (n >> TB) {
        if (n >> 124) return -1;
        n = 3 * n + 1;
        while (!(n & 1)) n >>= 1;
    }
    return fate[(uint64_t)n];
}
int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: tree_gap digits L windows a [seed]\n"); return 1; }
    int bits = atoi(argv[1]); long L = atol(argv[2]), W = atol(argv[3]); A = strtoull(argv[4], 0, 10);
    uint64_t seed = argc > 5 ? strtoull(argv[5], 0, 10) : 1;
    if (bits < TB + 2 || bits > 110 || L < 1 || !(A & 1) || A >= (1ULL << TB)) { fprintf(stderr, "bad arguments\n"); return 1; }
    fate = calloc(1ULL << TB, 1);
    for (uint64_t N = 1; N < (1ULL << TB); N += 2) fate[N] = (uint8_t)small_fate(N);
    double sp = 0, sm = 0, se = 0, smix = 0, sden = 0, s2 = 0; long used = 0, lost = 0;
    #pragma omp parallel reduction(+:sp,sm,se,smix,sden,s2,used,lost)
    {
        uint64_t s0 = 0x9E3779B97F4A7C15ULL * (seed + 1) + 0x632BE59BD9B4E019ULL * (uint64_t)(omp_get_thread_num() + 1), s1 = s0 ^ 0xD1B54A32D192ED03ULL;
        #pragma omp for schedule(dynamic, 16)
        for (long w = 0; w < W; w++) {
            uint64_t r[2];
            for (int q = 0; q < 2; q++) { uint64_t a = s0, b = s1; s0 = b; a ^= a << 23; s1 = a ^ b ^ (a >> 17) ^ (b >> 26); r[q] = s1 + b; }
            u128 x = (((u128)r[0] << 64) | r[1]) & ((((u128)1) << (bits - 1)) - 1);
            x |= (u128)1 << (bits - 1);
            long gD = 0, gO = 0, g3 = 0; int bad = 0;
            for (long i = 0; i < L && !bad; i++) {
                int f = big_fate(x + i), g = big_fate(2 * (x + i) + 1);
                if (f < 0 || g < 0) { bad = 1; break; }
                gD += f; gO += g;
            }
            for (long i = 0; i < 3 * L && !bad; i++) {
                int f = big_fate(3 * x + i);
                if (f < 0) { bad = 1; break; }
                g3 += f;
            }
            if (bad) { lost++; continue; }
            long d = 2 * gD + gO - g3, e = 2 * (gD - gO);
            long tot = gD + gO + g3;
            used++;
            if (d > 0) sp += (double)d / L; else sm += (double)(-d) / L;
            se += fabs((double)(d - e)) / L;
            s2 += (double)d * d / ((double)L * L);
            smix += (tot != 0 && tot != 5 * L);
            sden += (double)gD / L;
        }
    }
    printf("# digits %d, L %ld, a %llu: %ld windows used, %ld lost\n", bits, L, (unsigned long long)A, used, lost);
    printf("# mean [Delta]+/L, mean [-Delta]+/L, mean |Delta - 2(Ev - O)|/L, P(window divided), density of G in D, sqrt(digits) * mean |Delta|/L\n");
    printf("%.6f %.6f %.6f %.4f %.4f %.4f\n", sp / used, sm / used, se / used, smix / used, sden / used, sqrt((double)bits) * (sp + sm) / used);
    return 0;
}
