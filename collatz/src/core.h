/* core.h -- exact Collatz fates for 64-bit starts (128-bit heights, unrestricted).
 *
 * world +1 : positive integers, n odd -> 3n+1, n even -> n/2, target {1}.
 *            r_pos(n) = number of odd steps before the first visit to 1.
 * world -1 : the same map on the negative integers, written on m = -n > 0:
 *            m odd -> 3m-1, m even -> m/2.  Three known cycles:
 *              id 0: {1,2}
 *              id 1: {5,14,7,20,10}
 *              id 2: {17,50,25,74,37,110,55,164,82,41,122,61,182,91,272,136,68,34}
 *            fate_neg(m,&r) = cycle id, r = odd steps before the first visit to that cycle.
 */
#ifndef CORE_H
#define CORE_H
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef unsigned __int128 u128;
#define TABBITS 22
#define TABN (1u << TABBITS)
#define RINF 0x7fff

static uint16_t *rtab;  /* world +1 */
static uint16_t *rntab; /* world -1 : odd steps before first visit to own cycle */
static uint8_t *ctab;   /* world -1 : cycle id */

static const int CYC1[] = {5, 14, 7, 20, 10};
static const int CYC2[] = {17, 50, 25, 74, 37, 110, 55, 164, 82, 41, 122, 61, 182, 91, 272, 136, 68, 34};
static uint8_t iscyc[273];

static void core_init(void) {
    rtab = malloc(TABN * sizeof(uint16_t));
    rntab = malloc(TABN * sizeof(uint16_t));
    ctab = malloc(TABN);
    rtab[0] = RINF; rtab[1] = 0;
    for (uint32_t n = 2; n < TABN; n++) {
        uint64_t m = n; int c = 0;
        while (m >= n) {
            if (m & 1) { m = 3 * m + 1; c++; } else m >>= 1;
        }
        rtab[n] = (uint16_t)(c + rtab[m]);
    }
    for (int i = 0; i < 273; i++) iscyc[i] = 0;
    iscyc[1] = 1; iscyc[2] = 1;
    for (unsigned i = 0; i < sizeof(CYC1) / sizeof(int); i++) iscyc[CYC1[i]] = 2;
    for (unsigned i = 0; i < sizeof(CYC2) / sizeof(int); i++) iscyc[CYC2[i]] = 3;
    rntab[0] = RINF; ctab[0] = 255;
    for (uint32_t n = 1; n < TABN; n++) {
        if (n <= 272 && iscyc[n]) { rntab[n] = 0; ctab[n] = (uint8_t)(iscyc[n] - 1); continue; }
        uint64_t m = n; int c = 0;
        while (m >= n) {
            if (m & 1) { m = 3 * m - 1; c++; } else m >>= 1;
            if (m <= 272 && iscyc[m]) break;
        }
        /* m < n, or m is a cycle element first reached now */
        if (m <= 272 && iscyc[m]) { rntab[n] = (uint16_t)c; ctab[n] = (uint8_t)(iscyc[m] - 1); }
        else { rntab[n] = (uint16_t)(c + rntab[m]); ctab[n] = ctab[m]; }
    }
}

/* optional second label in world +1: does the orbit pass through the odd number `root`? */
static uint8_t *thtab;
static void core_set_root(uint32_t root) {
    thtab = malloc(TABN);
    thtab[0] = 0; thtab[1] = (uint8_t)(root == 1);
    for (uint32_t n = 2; n < TABN; n++) {
        uint64_t m = n; int hit = (n == root);
        while (m >= n && !hit) {
            if (m & 1) m = 3 * m + 1; else m >>= 1;
            if (m == root) hit = 1;
        }
        thtab[n] = hit ? 1 : thtab[m];
    }
}

static inline int r_pos(u128 n) {
    int c = 0;
    while (n >= TABN) {
        uint64_t lo = (uint64_t)n;
        if (lo & 1) {
            if (__builtin_expect((uint64_t)(n >> 64) >> 61, 0)) { fprintf(stderr, "overflow\n"); exit(2); }
            n = 3 * n + 1; c++;
            lo = (uint64_t)n;
        }
        if (lo) n >>= __builtin_ctzll(lo); else n >>= 64;
    }
    return c + rtab[(uint32_t)n];
}

/* r_pos, and in *through the label of core_set_root (0 if no root was set) */
static inline int r_pos_through(u128 n, int *through) {
    int c = 0;
    while (n >= TABN) {
        uint64_t lo = (uint64_t)n;
        if (lo & 1) {
            if (__builtin_expect((uint64_t)(n >> 64) >> 61, 0)) { fprintf(stderr, "overflow\n"); exit(2); }
            n = 3 * n + 1; c++;
            lo = (uint64_t)n;
        }
        if (lo) n >>= __builtin_ctzll(lo); else n >>= 64;
    }
    *through = thtab ? thtab[(uint32_t)n] : 0;
    return c + rtab[(uint32_t)n];
}

static inline int fate_neg(u128 m, int *r) {
    int c = 0;
    while (m >= TABN) {
        uint64_t lo = (uint64_t)m;
        if (lo & 1) {
            if (__builtin_expect((uint64_t)(m >> 64) >> 61, 0)) { fprintf(stderr, "overflow\n"); exit(2); }
            m = 3 * m - 1; c++;
            lo = (uint64_t)m;
        }
        if (lo) m >>= __builtin_ctzll(lo); else m >>= 64;
    }
    *r = c + rntab[(uint32_t)m];
    return ctab[(uint32_t)m];
}

/* xoshiro256** */
typedef struct { uint64_t s[4]; } rng_t;
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rng_next(rng_t *g) {
    uint64_t *s = g->s, result = rotl(s[1] * 5, 7) * 9, t = s[1] << 17;
    s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45);
    return result;
}
static inline void rng_seed(rng_t *g, uint64_t seed) {
    for (int i = 0; i < 4; i++) {
        seed += 0x9e3779b97f4a7c15ULL;
        uint64_t z = seed;
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
        g->s[i] = z ^ (z >> 31);
    }
}
/* uniform in [lo, hi) for hi-lo < 2^63 */
static inline uint64_t rng_range(rng_t *g, uint64_t lo, uint64_t hi) {
    uint64_t span = hi - lo;
    return lo + (uint64_t)(((u128)rng_next(g) * span) >> 64);
}
/* floor(2^(j/2)) for 0 <= j <= 126 */
static inline uint64_t half_level(int j) {
    if (j % 2 == 0) return 1ULL << (j / 2);
    /* floor(sqrt(2) * 2^((j-1)/2)) via integer sqrt of 2^j */
    u128 target = (u128)1 << j;
    uint64_t lo = 1ULL << ((j - 1) / 2), hi = 1ULL << ((j + 1) / 2);
    while (hi - lo > 1) {
        uint64_t mid = lo + (hi - lo) / 2;
        if ((u128)mid * mid <= target) lo = mid; else hi = mid;
    }
    return lo;
}
#endif
