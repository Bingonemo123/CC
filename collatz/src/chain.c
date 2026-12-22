/* chain.c -- exact pair chain for two shortcut trajectories u_t, v_t started at (n, n+h).
 *
 * For n uniform modulo 2^T the parity of the trajectory of n is a fresh fair bit at each of the
 * first T ticks.  Write J = (odd steps of v) - (odd steps of u) and
 *      v = 3^J u + g   if J >= 0,        u = 3^{-J} v + g   if J < 0.
 * With b = "the element that is behind (fewer odd steps) is odd" the pair evolves as
 *      g even, behind even:  g <- g/2
 *      g even, behind odd :  g <- (3g + 1 - 3^|J|)/2
 *      g odd , behind even:  |J| <- |J|+1, g <- (3g+1)/2
 *      g odd , behind odd :  |J| <- |J|-1, g <- (g - 3^(|J|-1))/2     (|J| >= 1)
 *                            roles swap,   g <- (1 - 3g)/2, |J| <- 1  (J = 0)
 * The two trajectories have met synchronously (same tick, same odd count) iff J = 0 and g = 0.
 * J moves exactly when g is odd, and then up or down with probability 1/2 each:
 * the sequence of moves of J is a simple symmetric random walk.
 *
 * usage: chain T nsamp h [j0 g0] [seed]
 * prints the survival function P(no meeting within t ticks) at t = 2^k and statistics of survivors.
 */
#include "core.h"
#include <math.h>
#include <omp.h>
#include <string.h>

#define W 1024 /* limbs for g (two's complement) */

typedef struct { uint64_t l[W]; int len; } big_t; /* len = limbs in use, sign = top bit of l[len-1] */

static uint64_t *P3; static int *P3len; static int P3n;
static void init_pow3(int n) {
    P3 = calloc((size_t)(n + 1) * W, 8); P3len = malloc((n + 1) * sizeof(int)); P3n = n;
    P3[0] = 1; P3len[0] = 1;
    for (int p = 1; p <= n; p++) {
        uint64_t *s = P3 + (size_t)(p - 1) * W, *d = P3 + (size_t)p * W, c = 0; int len = P3len[p - 1];
        for (int i = 0; i < len; i++) { u128 t = (u128)s[i] * 3 + c; d[i] = (uint64_t)t; c = (uint64_t)(t >> 64); }
        if (c) d[len++] = c;
        if (len >= W - 2) { fprintf(stderr, "pow3 too large\n"); exit(2); }
        P3len[p] = len;
    }
}
static inline int big_is_zero(const big_t *g) { return g->len == 1 && g->l[0] == 0; }
static inline void big_norm(big_t *g) {
    while (g->len > 1) {
        uint64_t top = g->l[g->len - 1], nxt = g->l[g->len - 2];
        if ((top == 0 && !(nxt >> 63)) || (top == ~0ULL && (nxt >> 63))) g->len--; else break;
    }
}
static inline void big_neg(big_t *g) {
    int n = g->len + 1; uint64_t ext = (g->l[g->len - 1] >> 63) ? ~0ULL : 0; g->l[g->len] = ext;
    uint64_t c = 1;
    for (int i = 0; i < n; i++) { uint64_t x = ~g->l[i] + c; c = (c && x == 0) ? 1 : 0; g->l[i] = x; }
    g->len = n; big_norm(g);
}
/* g <- (a*g + c + b*3^p)/2 with a in {1,3}, c in {0,1}, b in {-1,0}; the numerator is even */
static inline void big_step(big_t *g, int a, int c, int b, int p) {
    int plen = b ? P3len[p] : 0; const uint64_t *P = b ? P3 + (size_t)p * W : 0;
    int n = (g->len > plen ? g->len : plen) + 2;
    if (n >= W) { fprintf(stderr, "g overflow\n"); exit(2); }
    uint64_t ext = (g->l[g->len - 1] >> 63) ? ~0ULL : 0;
    for (int i = g->len; i < n; i++) g->l[i] = ext;
    __int128 carry = c;
    for (int i = 0; i < n; i++) {
        __int128 t = (__int128)((u128)g->l[i] * (unsigned)a) + carry;
        if (b && i < plen) t -= (__int128)P[i];
        g->l[i] = (uint64_t)t; carry = t >> 64; /* arithmetic shift */
    }
    /* arithmetic shift right by one over n limbs */
    for (int i = 0; i < n - 1; i++) g->l[i] = (g->l[i] >> 1) | (g->l[i + 1] << 63);
    g->l[n - 1] = (uint64_t)((int64_t)g->l[n - 1] >> 1);
    g->len = n; big_norm(g);
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: chain T nsamp h [j0 g0] [seed]\n"); return 1; }
    long T = atol(argv[1]), nsamp = atol(argv[2]); long h = atol(argv[3]);
    int j0 = argc > 5 ? atoi(argv[4]) : 0; long g0 = argc > 5 ? atol(argv[5]) : h;
    uint64_t seed = argc > 6 ? strtoull(argv[6], 0, 10) : (argc == 5 ? strtoull(argv[4], 0, 10) : 1);
    int pmax = (int)(12 * sqrt((double)T)) + 64; if (pmax > 38000) pmax = 38000;
    init_pow3(pmax);
    int nk = 0; while ((1L << nk) <= T) nk++;
    long *surv = calloc(nk + 1, sizeof(long));      /* alive after 2^k ticks */
    long *surv_pos = calloc(nk + 1, sizeof(long));  /* alive and J>0 */
    long *surv_neg = calloc(nk + 1, sizeof(long));
    long *surv_zero = calloc(nk + 1, sizeof(long));
    double *sumabsj = calloc(nk + 1, sizeof(double));
    long *nocross = calloc(nk + 1, sizeof(long));   /* alive and J never returned to 0 after its first move */
    long tot_moves = 0, tot_ticks = 0;
#pragma omp parallel
    {
        long *s = calloc(nk + 1, sizeof(long)), *sp = calloc(nk + 1, sizeof(long)), *sn = calloc(nk + 1, sizeof(long)),
             *sz = calloc(nk + 1, sizeof(long)), *nc = calloc(nk + 1, sizeof(long));
        double *sa = calloc(nk + 1, sizeof(double)); long mv = 0, tk = 0;
        rng_t r; rng_seed(&r, seed * 7777777ULL + (uint64_t)omp_get_thread_num() * 1315423911ULL);
        big_t *g = malloc(sizeof(big_t));
#pragma omp for schedule(dynamic, 64)
        for (long it = 0; it < nsamp; it++) {
            int J = j0; /* signed */
            g->len = 1; g->l[0] = (uint64_t)g0; /* small, sign-extended automatically */
            if (g0 < 0) { g->l[0] = (uint64_t)g0; }
            uint64_t bits = 0; int nb = 0, k = 0, returned = 0, moved = 0; long t = 0;
            for (;;) {
                if (t == (1L << k)) {
                    s[k]++; if (J > 0) sp[k]++; else if (J < 0) sn[k]++; else sz[k]++;
                    sa[k] += fabs((double)J); if (!returned) nc[k]++;
                    k++;
                }
                if (t >= T) break;
                if (nb == 0) { bits = rng_next(&r); nb = 64; }
                int odd = (int)(bits & 1); bits >>= 1; nb--;
                int aj = J < 0 ? -J : J, godd = (int)(g->l[0] & 1);
                if (aj >= P3n - 1) { fprintf(stderr, "J too large\n"); exit(2); }
                if (!godd) {
                    if (!odd) big_step(g, 1, 0, 0, 0);
                    else big_step(g, 3, 1, -1, aj);
                } else {
                    mv++;
                    if (!odd) { big_step(g, 3, 1, 0, 0); J += (J >= 0) ? 1 : -1; if (aj == 0 && moved) { /* cannot happen */ } }
                    else if (aj >= 1) { big_step(g, 1, 0, -1, aj - 1); J += (J > 0) ? -1 : 1; if (J == 0) returned = 1; }
                    else { big_neg(g); big_step(g, 3, 1, 0, 0); J = -1; }
                    moved = 1;
                }
                t++; tk++;
                if (J == 0 && big_is_zero(g)) break; /* met */
            }
        }
#pragma omp critical
        {
            for (int k = 0; k <= nk; k++) { surv[k] += s[k]; surv_pos[k] += sp[k]; surv_neg[k] += sn[k]; surv_zero[k] += sz[k]; sumabsj[k] += sa[k]; nocross[k] += nc[k]; }
            tot_moves += mv; tot_ticks += tk;
        }
    }
    printf("# pair chain: T=%ld nsamp=%ld h=%ld j0=%d g0=%ld   fraction of ticks on which J moves: %.4f\n", T, nsamp, h, j0, g0,
           (double)tot_moves / (double)tot_ticks);
    printf("# t  P(alive)  sqrt(t)*P(alive)  P(J>0|alive) P(J<0|alive) P(J=0|alive)  E|J|/sqrt(t)  P(never back at 0|alive)  SRW lower bound\n");
    for (int k = 0; k < nk; k++) {
        double t = (double)(1L << k), p = (double)surv[k] / (double)nsamp, a = (double)surv[k];
        /* P(simple random walk has no return to 0 within t steps) ~ sqrt(2/(pi t)) */
        double lb = exp(lgamma(t + 1 + ((long)t & 1)) - 2 * lgamma((t + ((long)t & 1)) / 2 + 1) - (t + ((long)t & 1)) * log(2.0));
        printf("%8.0f %.6f %.4f  %.4f %.4f %.4f  %.4f  %.4f  %.6f\n", t, p, sqrt(t) * p, surv_pos[k] / a, surv_neg[k] / a, surv_zero[k] / a,
               sumabsj[k] / a / sqrt(t), nocross[k] / a, lb);
    }
    return 0;
}
