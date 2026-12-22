/* big.h -- exact fates of whole windows of huge starts, with lineage merging.
 *
 * All starts of a window are written relative to one shared high part h (an array of
 * 64-bit limbs):  value = 3^pw * h_k + C,  where h_k = h >> 64k is the part of h not yet
 * consumed and C is a (growing) multi-limb integer.  One "chunk" advances every lineage
 * by exactly 64 shortcut ticks  T(n) = n/2 (n even), (3n+q)/2 (n odd), q = world = +-1,
 * using  T^64(2^64 a + b) = 3^{o(b)} a + T^64(b).
 * Lineages with equal (pw, C) at the same tick have merged for ever ("synchronous
 * meeting": same tick count, same power of three) and are processed once.
 *
 * pw counts odd steps taken so far plus the initial offset pw0 of the member
 * (0 for members of D and 2D, 1 for members of 3D whose start is written 3h+...).
 * A member's exact odd-step count to the target is  (final pw of its lineage) - pw0.
 */
#ifndef BIG_H
#define BIG_H
#include "core.h"
#include <string.h>

/* ---------- 16-tick tables ---------- */
static uint8_t *o16tab[2];   /* [0]: world +1, [1]: world -1 */
static uint32_t *c16tab[2];
static uint64_t pow3_64[41]; /* 3^0..3^40 */
static void big_init_tabs(void) {
    pow3_64[0] = 1;
    for (int i = 1; i <= 40; i++) pow3_64[i] = pow3_64[i - 1] * 3;
    for (int w = 0; w < 2; w++) {
        o16tab[w] = malloc(65536); c16tab[w] = malloc(65536 * sizeof(uint32_t));
        for (uint32_t b = 0; b < 65536; b++) {
            uint64_t x = b; int o = 0;
            for (int t = 0; t < 16; t++) {
                if (x & 1) { x = w == 0 ? (3 * x + 1) >> 1 : (3 * x - 1) >> 1; o++; } else x >>= 1;
            }
            o16tab[w][b] = (uint8_t)o; c16tab[w][b] = (uint32_t)x;
        }
    }
}
/* nt ticks, tick by tick (used for stage 0; x < 2^67, nt <= 65) */
static inline void sim_ticks(int world, u128 x, int nt, int *o, u128 *c) {
    int oo = 0;
    if (world > 0) { for (int t = 0; t < nt; t++) { if (x & 1) { x = (3 * x + 1) >> 1; oo++; } else x >>= 1; } }
    else { for (int t = 0; t < nt; t++) { if (x & 1) { x = (3 * x - 1) >> 1; oo++; } else x >>= 1; } }
    *o = oo; *c = x;
}
/* 64 ticks of a 64-bit value via four table steps */
static inline void sim64(int world, uint64_t ll, int *o, u128 *c) {
    int w = world > 0 ? 0 : 1, oo = 0; u128 x = ll;
    for (int k = 0; k < 4; k++) {
        uint32_t b = (uint32_t)x & 0xffff; int o1 = o16tab[w][b];
        x = (x >> 16) * (u128)pow3_64[o1] + c16tab[w][b]; oo += o1;
    }
    *o = oo; *c = x;
}

/* ---------- powers of three as multi-limb integers ---------- */
static uint64_t *P3buf; static size_t *P3off; static int *P3len; static int P3max = -1;
static void big_init_pow3(int pmax) {
    size_t total = 0;
    for (int p = 0; p <= pmax; p++) total += (size_t)(1.5849625007211563 * p / 64.0) + 2;
    P3buf = malloc(total * sizeof(uint64_t)); P3off = malloc((pmax + 1) * sizeof(size_t)); P3len = malloc((pmax + 1) * sizeof(int));
    P3off[0] = 0; P3len[0] = 1; P3buf[0] = 1; size_t used = 1;
    for (int p = 1; p <= pmax; p++) {
        uint64_t *src = P3buf + P3off[p - 1], *dst = P3buf + used; int len = P3len[p - 1]; uint64_t carry = 0;
        for (int i = 0; i < len; i++) { u128 t = (u128)src[i] * 3 + carry; dst[i] = (uint64_t)t; carry = (uint64_t)(t >> 64); }
        if (carry) dst[len++] = carry;
        P3off[p] = used; P3len[p] = len; used += (size_t)len;
        if (used > total) { fprintf(stderr, "pow3 table overflow\n"); exit(2); }
    }
    P3max = pmax;
}

/* ---------- engine ---------- */
typedef struct {
    int world;
    int nmem, cap_mem;
    int *pw0;        /* member offset */
    int *mnext;      /* linked list of members inside an item */
    int *res_r;      /* result: odd steps to target */
    int8_t *res_c;   /* result: cycle id (world -1), 0 in world +1 */
    /* items (current generation) */
    int nit, cap_it;
    int *ipw, *ilen, *ihead, *itail; size_t *ioff;
    int *jpw, *jlen, *jhead, *jtail; size_t *joff; /* next generation */
    uint64_t *arena[2]; size_t acap[2], aused[2]; int cur;
    /* hash */
    int *htab; int hcap;
    uint64_t *tmp; size_t tmpcap;
    /* statistics */
    long merges_shared, merges_late;
} eng_t;

static void eng_init(eng_t *E, int world, int cap_mem, size_t arena_limbs) {
    memset(E, 0, sizeof(*E));
    E->world = world; E->cap_mem = cap_mem; E->cap_it = cap_mem;
    E->pw0 = malloc(cap_mem * sizeof(int)); E->mnext = malloc(cap_mem * sizeof(int));
    E->res_r = malloc(cap_mem * sizeof(int)); E->res_c = malloc(cap_mem);
    E->ipw = malloc(cap_mem * sizeof(int)); E->ilen = malloc(cap_mem * sizeof(int));
    E->ihead = malloc(cap_mem * sizeof(int)); E->itail = malloc(cap_mem * sizeof(int)); E->ioff = malloc(cap_mem * sizeof(size_t));
    E->jpw = malloc(cap_mem * sizeof(int)); E->jlen = malloc(cap_mem * sizeof(int));
    E->jhead = malloc(cap_mem * sizeof(int)); E->jtail = malloc(cap_mem * sizeof(int)); E->joff = malloc(cap_mem * sizeof(size_t));
    for (int a = 0; a < 2; a++) { E->arena[a] = malloc(arena_limbs * sizeof(uint64_t)); E->acap[a] = arena_limbs; E->aused[a] = 0; }
    E->hcap = 1; while (E->hcap < 4 * cap_mem) E->hcap <<= 1;
    E->htab = malloc(E->hcap * sizeof(int));
    E->tmpcap = 1 << 16; E->tmp = malloc(E->tmpcap * sizeof(uint64_t));
}
static inline uint64_t hash_item(int pw, const uint64_t *l, int len) {
    uint64_t h = 0x9e3779b97f4a7c15ULL ^ (uint64_t)pw * 0xff51afd7ed558ccdULL;
    for (int i = 0; i < len; i++) { h ^= l[i]; h *= 0xc4ceb9fe1a85ec53ULL; h ^= h >> 29; }
    return h;
}
static inline void arena_need(eng_t *E, int a, size_t n) {
    if (E->aused[a] + n > E->acap[a]) {
        while (E->aused[a] + n > E->acap[a]) E->acap[a] *= 2;
        E->arena[a] = realloc(E->arena[a], E->acap[a] * sizeof(uint64_t));
    }
}
/* insert candidate item (pw, limbs at arena[a]+off, len) with member list (head,tail) into the j-arrays,
 * merging with an identical one if present.  nj is the running count. Returns 1 if merged. */
static inline int eng_put(eng_t *E, int a, int *nj, int pw, size_t off, int len, int head, int tail) {
    uint64_t *base = E->arena[a]; uint64_t hsh = hash_item(pw, base + off, len); int mask = E->hcap - 1;
    for (int p = (int)(hsh & (uint64_t)mask);; p = (p + 1) & mask) {
        int k = E->htab[p];
        if (k < 0) {
            k = (*nj)++; E->htab[p] = k;
            E->jpw[k] = pw; E->jlen[k] = len; E->joff[k] = off; E->jhead[k] = head; E->jtail[k] = tail;
            return 0;
        }
        if (E->jpw[k] == pw && E->jlen[k] == len && memcmp(base + E->joff[k], base + off, (size_t)len * 8) == 0) {
            E->mnext[E->jtail[k]] = head; E->jtail[k] = tail; /* concatenate member lists */
            return 1;
        }
    }
}
static inline void eng_swap(eng_t *E, int nj) {
    int *t; size_t *s;
    t = E->ipw; E->ipw = E->jpw; E->jpw = t; t = E->ilen; E->ilen = E->jlen; E->jlen = t;
    t = E->ihead; E->ihead = E->jhead; E->jhead = t; t = E->itail; E->itail = E->jtail; E->jtail = t;
    s = E->ioff; E->ioff = E->joff; E->joff = s;
    E->nit = nj; E->cur ^= 1;
}
static inline void eng_finish_item(eng_t *E, int pw, u128 v, int head) {
    int r, c = 0;
    if (E->world > 0) r = r_pos_through(v, &c); else c = fate_neg(v, &r);
    for (int m = head; m >= 0; m = E->mnext[m]) { E->res_r[m] = pw + r - E->pw0[m]; E->res_c[m] = (int8_t)c; }
}

/* Run a prepared member set.  The caller fills, for each member m = 0..nmem-1:
 *   pw0[m], and the stage-0 landing (pw_init[m], C_init[m] as u128) relative to shared h.
 * h has hlen limbs (may be 0). */
static void eng_run(eng_t *E, int nmem, const int *pw_init, const u128 *C_init, const uint64_t *h, int hlen) {
    if (nmem > E->cap_mem) { fprintf(stderr, "too many members\n"); exit(2); }
    E->nmem = nmem;
    /* generation 0 */
    int a = E->cur ^ 1; E->aused[a] = 0; arena_need(E, a, (size_t)nmem * 2 + 2);
    memset(E->htab, 0xff, E->hcap * sizeof(int));
    int nj = 0;
    for (int m = 0; m < nmem; m++) {
        E->mnext[m] = -1;
        size_t off = E->aused[a]; uint64_t *d = E->arena[a] + off;
        d[0] = (uint64_t)C_init[m]; d[1] = (uint64_t)(C_init[m] >> 64);
        int len = d[1] ? 2 : 1;
        if (!eng_put(E, a, &nj, pw_init[m], off, len, m, m)) E->aused[a] += (size_t)len;
    }
    eng_swap(E, nj);
    int world = E->world;
    for (int k = 0; E->nit > 0; k++) {
        uint64_t ell = k < hlen ? h[k] : 0; int shared = k < hlen;
        int cur = E->cur, nx = cur ^ 1; E->aused[nx] = 0;
        memset(E->htab, 0xff, E->hcap * sizeof(int));
        nj = 0;
        for (int it = 0; it < E->nit; it++) {
            int pw = E->ipw[it], len = E->ilen[it]; const uint64_t *C = E->arena[cur] + E->ioff[it];
            /* V = C + 3^pw * ell  (the complete value once k >= hlen-1) */
            const uint64_t *V = C; int vlen = len;
            if (ell) {
                if (pw > P3max) { fprintf(stderr, "pow3 table too small (pw=%d)\n", pw); exit(2); }
                const uint64_t *P = P3buf + P3off[pw]; int plen = P3len[pw];
                int need = (plen > len ? plen : len) + 2;
                if ((size_t)need > E->tmpcap) { E->tmpcap = (size_t)need * 2; E->tmp = realloc(E->tmp, E->tmpcap * sizeof(uint64_t)); }
                uint64_t *t = E->tmp; uint64_t carry = 0; int i = 0;
                for (; i < plen; i++) {
                    u128 x = (u128)P[i] * ell + carry + (i < len ? C[i] : 0);
                    t[i] = (uint64_t)x; carry = (uint64_t)(x >> 64);
                }
                for (; i < len; i++) { u128 x = (u128)C[i] + carry; t[i] = (uint64_t)x; carry = (uint64_t)(x >> 64); }
                if (carry) t[i++] = carry;
                V = t; vlen = i;
            }
            if (k >= hlen - 1) {
                /* V is the whole value: small enough to finish exactly? (value < 2^73) */
                if (vlen == 1 || (vlen == 2 && V[1] < 512)) {
                    u128 v = vlen == 2 ? (((u128)V[1] << 64) | V[0]) : (u128)V[0];
                    eng_finish_item(E, pw, v, E->ihead[it]);
                    continue;
                }
            }
            int o; u128 c; sim64(world, V[0], &o, &c);
            /* out = (V >> 64) * 3^o + c */
            int hl = vlen - 1; const uint64_t *hh = V + 1;
            arena_need(E, nx, (size_t)hl + 4);
            size_t off = E->aused[nx]; uint64_t *out = E->arena[nx] + off;
            int o1 = o > 40 ? 40 : o, o2 = o - o1; uint64_t m1 = pow3_64[o1], cy = 0; int olen = 0;
            for (int i = 0; i < hl; i++) { u128 x = (u128)hh[i] * m1 + cy; out[i] = (uint64_t)x; cy = (uint64_t)(x >> 64); }
            olen = hl; if (cy) out[olen++] = cy;
            if (o2) {
                uint64_t m2 = pow3_64[o2]; cy = 0;
                for (int i = 0; i < olen; i++) { u128 x = (u128)out[i] * m2 + cy; out[i] = (uint64_t)x; cy = (uint64_t)(x >> 64); }
                if (cy) out[olen++] = cy;
            }
            { u128 carry = c; int i = 0;
              while (carry) {
                  if (i == olen) out[olen++] = 0;
                  u128 sum = (u128)out[i] + (uint64_t)carry; out[i] = (uint64_t)sum; carry = (carry >> 64) + (sum >> 64); i++;
              } }
            while (olen > 1 && out[olen - 1] == 0) olen--;
            if (olen == 0) { out[0] = 0; olen = 1; }
            if (!eng_put(E, nx, &nj, pw + o, off, olen, E->ihead[it], E->itail[it])) E->aused[nx] += (size_t)olen;
            else { if (shared) E->merges_shared++; else E->merges_late++; }
        }
        eng_swap(E, nj);
    }
}
#endif
