/* win.c -- exact odd-step counts for the three windows D, 2D, 3D at random huge positions.
 *
 * usage: win world K L nwin seed outfile [root]
 *   world  +1 (3n+1 on positive integers) or -1 (3n-1 on positive integers = 3n+1 on negatives)
 *   K      number of bits of the left endpoint x (x uniform in [2^(K-1), 2^K))
 *   L      window length
 * world +1:  D=[x,x+L)   2D=[2x,2x+2L)   3D=[3x,3x+3L)
 * world -1:  D=(x-L,x]   2D=(2x-2L,2x]   3D=(3x-3L,3x]      (mirror image)
 *
 * One output line per window:
 *   <key:count ...> | <key:count ...> | <key:count ...>
 * for D, 2D, 3D, where key = r (odd steps before the first visit to the target) in world +1
 * and key = 1000000*cycle + r in world -1.  With the optional argument root (world +1 only),
 * key = 1000000 + r for the members whose orbit passes through the odd number root < 2^22.
 */
#include "big.h"
#include <omp.h>

static int cmp_int(const void *a, const void *b) { int x = *(const int *)a, y = *(const int *)b; return (x > y) - (x < y); }

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: win world K L nwin seed outfile [root]\n"); return 1; }
    int world = atoi(argv[1]), K = atoi(argv[2]), L = atoi(argv[3]); long nwin = atol(argv[4]);
    uint64_t seed = strtoull(argv[5], 0, 10); const char *outname = argv[6];
    if (K < 24) { fprintf(stderr, "K too small\n"); return 1; }
    core_init(); big_init_tabs();
    if (argc > 7 && world > 0) core_set_root((uint32_t)strtoul(argv[7], 0, 10));
    int direct = K <= 120;
    int nlimb = (K + 63) / 64, hlen = direct ? 0 : nlimb - 1;
    if (!direct) big_init_pow3((int)(0.72 * (64.0 * hlen + 66)) + 300);
    FILE *out = fopen(outname, "w");
    if (!out) { perror("open"); return 1; }
    fprintf(out, "# world=%d K=%d L=%d nwin=%ld seed=%llu\n", world, K, L, nwin, (unsigned long long)seed);
    int nmem = 6 * L;
    long tot_ms = 0, tot_ml = 0;
#pragma omp parallel reduction(+ : tot_ms, tot_ml)
    {
        eng_t E; eng_init(&E, world, nmem + 8, (size_t)nmem * (size_t)(nlimb + 8) / 4 + 4096);
        rng_t g; rng_seed(&g, seed * 0x9e3779b97f4a7c15ULL + 1000003ULL * (uint64_t)omp_get_thread_num());
        int *pw_init = malloc(nmem * sizeof(int)); u128 *C_init = malloc(nmem * sizeof(u128));
        uint64_t *x = malloc((nlimb + 2) * sizeof(uint64_t)), *h = malloc((nlimb + 2) * sizeof(uint64_t));
        int *keys = malloc(3 * L * sizeof(int));
        size_t bcap = 1 << 20, blen = 0; char *buf = malloc(bcap);
#pragma omp for schedule(dynamic, 4)
        for (long wdx = 0; wdx < nwin; wdx++) {
            /* random K-bit x */
            for (int i = 0; i < nlimb; i++) x[i] = rng_next(&g);
            int topbits = K - 64 * (nlimb - 1);
            if (topbits < 64) x[nlimb - 1] &= (1ULL << topbits) - 1;
            x[nlimb - 1] |= 1ULL << (topbits - 1);
            int m = 0;
            if (direct) {
                u128 xv = nlimb == 2 ? (((u128)x[1] << 64) | x[0]) : (u128)x[0];
                for (int d = 0; d < L; d++, m++) { E.pw0[m] = 0; pw_init[m] = 0; C_init[m] = world > 0 ? xv + d : xv - d; }
                for (int d = 0; d < 2 * L; d++, m++) {
                    u128 v = world > 0 ? 2 * xv + d : 2 * xv - d; int o; u128 c; sim_ticks(world, v, 1, &o, &c);
                    E.pw0[m] = 0; pw_init[m] = o; C_init[m] = c;
                }
                for (int d = 0; d < 3 * L; d++, m++) { E.pw0[m] = 1; pw_init[m] = 1; C_init[m] = world > 0 ? 3 * xv + d : 3 * xv - d; }
            } else {
                uint64_t xlo = x[0];
                for (int i = 0; i < hlen; i++) h[i] = x[i + 1];
                u128 base1 = xlo, base2 = (u128)2 * xlo, base3 = (u128)3 * xlo;
                if (world < 0) {
                    /* h <- h - 1, and add 2^64 (resp. 2^65, 3*2^64) to the low parts */
                    int i = 0; while (h[i] == 0) { h[i] = ~0ULL; i++; } h[i]--;
                    base1 += (u128)1 << 64; base2 += (u128)1 << 65; base3 += (u128)3 << 64;
                }
                int o; u128 c;
                for (int d = 0; d < L; d++, m++) {
                    sim_ticks(world, world > 0 ? base1 + d : base1 - d, 64, &o, &c);
                    E.pw0[m] = 0; pw_init[m] = o; C_init[m] = c;
                }
                for (int d = 0; d < 2 * L; d++, m++) {
                    sim_ticks(world, world > 0 ? base2 + d : base2 - d, 65, &o, &c);
                    E.pw0[m] = 0; pw_init[m] = o; C_init[m] = c;
                }
                for (int d = 0; d < 3 * L; d++, m++) {
                    sim_ticks(world, world > 0 ? base3 + d : base3 - d, 64, &o, &c);
                    E.pw0[m] = 1; pw_init[m] = o + 1; C_init[m] = c;
                }
            }
            int hl = hlen; while (hl > 0 && h[hl - 1] == 0) hl--;
            eng_run(&E, nmem, pw_init, C_init, h, hl);
            /* output */
            int start[4] = {0, L, 3 * L, 6 * L};
            if (blen + (size_t)nmem * 24 + 64 > bcap) {
#pragma omp critical
                { fwrite(buf, 1, blen, out); }
                blen = 0;
            }
            for (int w = 0; w < 3; w++) {
                int n = start[w + 1] - start[w];
                for (int i = 0; i < n; i++) keys[i] = E.res_r[start[w] + i] + 1000000 * E.res_c[start[w] + i];
                qsort(keys, n, sizeof(int), cmp_int);
                for (int i = 0; i < n;) {
                    int j = i; while (j < n && keys[j] == keys[i]) j++;
                    blen += (size_t)sprintf(buf + blen, "%d:%d ", keys[i], j - i);
                    i = j;
                }
                blen += (size_t)sprintf(buf + blen, w < 2 ? "| " : "\n");
            }
        }
#pragma omp critical
        { fwrite(buf, 1, blen, out); }
        tot_ms += E.merges_shared; tot_ml += E.merges_late;
    }
    fclose(out);
    fprintf(stderr, "done: merges in shared phase %ld, later %ld\n", tot_ms, tot_ml);
    return 0;
}
