/* floor.c - how the members of a window reach the floor of the window.

     floor k [windows=4] [seed=1] [extra=20] [mode=0]

   For each of `windows` integers x with k + extra binary digits, every n in [x, x + 2^k) is
   followed to its first value below Y = 2x/2^k.  mode 0: x random.  mode 1: the single
   window that ends at a power of two, x = 2^(k+extra) - 2^k.  Printed per window: the
   probability that two members have the same pair (ticks, odd steps) at that passage, the
   probability that they have the same pair and are on the same value, the largest share of
   one pair, and the number of pairs and of (pair, value) combinations that occur.

   Hypothesis P(alpha) of notes/first-passage.md says that the first probability is at most
   a constant times k^(-alpha).  Corollary 17 there shows what follows from it. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

typedef unsigned __int128 u128;
static uint64_t s[2];
static uint64_t rnd(void) {                       /* xorshift128+ */
    uint64_t a = s[0], b = s[1]; s[0] = b; a ^= a << 23; s[1] = a ^ b ^ (a >> 17) ^ (b >> 26);
    return s[1] + b;
}
#define OMAX 1024
#define TMAX 2048

int main(int argc, char **argv) {
    int k = argc > 1 ? atoi(argv[1]) : 20;
    int windows = argc > 2 ? atoi(argv[2]) : 4;
    uint64_t seed = argc > 3 ? strtoull(argv[3], 0, 10) : 1;
    int extra = argc > 4 ? atoi(argv[4]) : 20;
    int mode = argc > 5 ? atoi(argv[5]) : 0;
    if (mode == 1) windows = 1;
    if (k < 2 || k > 34 || extra < 1 || k + extra > 62) { fprintf(stderr, "need 2 <= k <= 34, extra >= 1, k + extra <= 62\n"); return 1; }
    s[0] = seed * 0x9E3779B97F4A7C15ULL + 1; s[1] = seed ^ 0xD1B54A32D192ED03ULL;
    for (int i = 0; i < 20; i++) rnd();
    uint64_t H = 1ULL << k;
    uint32_t *cls = malloc(sizeof(uint32_t) * OMAX * TMAX);
    const uint64_t HS = 1ULL << 24;                 /* hash table for (value, pair) */
    uint64_t *hk = malloc(sizeof(uint64_t) * HS); uint32_t *hc = malloc(sizeof(uint32_t) * HS);
    double m_same = 0, m_met = 0, m_top = 0, x_top = 0;
    printf("# k = %d, x with %d binary digits, Y = 2x/2^k\n", k, k + extra);
    printf("# window   same pair   pair+value   largest share   pairs   combinations   sqrt(k)*same\n");
    for (int w = 0; w < windows; w++) {
        u128 x = ((u128)1 << (k + extra - 1)) | (((u128)rnd() << 64 | rnd()) & (((u128)1 << (k + extra - 1)) - 1));
        if (mode == 1) x = ((u128)1 << (k + extra)) - H;
        u128 Yc = (2 * x + H - 1) >> k;                 /* v < Y  <=>  v < ceil(2x/2^k) */
        uint64_t ylo = (uint64_t)(Yc / 2) - 2, ylen = (uint64_t)Yc - ylo + 2;
        memset(cls, 0, sizeof(uint32_t) * OMAX * TMAX);
        memset(hk, 0xff, sizeof(uint64_t) * HS); memset(hc, 0, sizeof(uint32_t) * HS);
        long nvals = 0;
        for (uint64_t i = 0; i < H; i++) {
            u128 v = x + i; int o = 0, t = 0;
            while (v >= Yc) {
                if (v & 1) { v = (3 * v + 1) >> 1; o++; } else v >>= 1;
                t++;
            }
            if (o >= OMAX || t >= TMAX || (uint64_t)v < ylo) { fprintf(stderr, "out of range\n"); return 1; }
            cls[o * TMAX + t]++;
            uint64_t key = (((uint64_t)v & ((1ULL << 40) - 1)) * OMAX + o) * TMAX + t;   /* same pair: values differ by less than 2^40 */
            uint64_t q = (key * 0x9E3779B97F4A7C15ULL) >> 40;
            while (hk[q] != key && hk[q] != ~0ULL) q = (q + 1) & (HS - 1);
            if (hk[q] == ~0ULL) { hk[q] = key; if (++nvals > (long)(HS / 2)) { fprintf(stderr, "table full\n"); return 1; } }
            hc[q]++;
        }
        double same = 0, met = 0, top = 0; long npairs = 0;
        for (long j = 0; j < (long)OMAX * TMAX; j++) if (cls[j]) {
            double p = (double)cls[j] / (double)H; same += p * p; if (p > top) top = p; npairs++;
        }
        for (uint64_t j = 0; j < HS; j++) if (hc[j]) { double p = (double)hc[j] / (double)H; met += p * p; }
        (void)ylen;
        printf("  %2d       %.5f     %.5f      %.5f         %4ld    %5ld    %.4f\n", w, same, met, top, npairs, nvals, sqrt(k) * same);
        fflush(stdout);
        m_same += same; m_met += met; m_top += top; if (top > x_top) x_top = top;
    }
    printf("# mean over %d windows: same pair %.5f (times sqrt(k): %.4f), same pair and value %.5f, largest share %.5f (largest %.5f)\n",
           windows, m_same / windows, sqrt(k) * m_same / windows, m_met / windows, m_top / windows, x_top);
    return 0;
}
