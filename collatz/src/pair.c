/* pair.c -- how often do nearby starts disagree?
 *
 * For n uniform in the half-level [2^(j/2), 2^((j+1)/2)) and a shift h this estimates
 *   world +1:  P(r(n+h) != r(n)), and the signed parts P(r(n+h) > r(n)), P(<)
 *   world -1:  P(cycle(n+h) != cycle(n))  and  P(r differs or cycle differs)
 * and the special "edge" statistic for n = 8a:  a vs 6a+1 (equivalently 8a vs 8a+1).
 *
 * usage: pair world jmin jmax jstep nsamp h [seed]
 */
#include "core.h"
#include <math.h>
#include <omp.h>

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: pair world jmin jmax jstep nsamp h [seed]\n"); return 1; }
    int world = atoi(argv[1]), jmin = atoi(argv[2]), jmax = atoi(argv[3]), jstep = atoi(argv[4]);
    long nsamp = atol(argv[5]); uint64_t h = strtoull(argv[6], 0, 10);
    uint64_t seed = argc > 7 ? strtoull(argv[7], 0, 10) : 1;
    core_init();
    printf("# world=%d h=%llu nsamp=%ld\n", world, (unsigned long long)h, nsamp);
    if (world > 0)
        printf("# j  log2n  P(r!=)  P(r(n+h)>r(n))  P(<)  P_edge(r(8a+1)!=r(8a))  P_edge(>)  P_edge(<)  sqrt(lnN)*P(r!=)  sqrt(lnN)*P_edge\n");
    else
        printf("# j  log2n  P(cyc!=)  P(r or cyc !=)  d0 d1 d2  P_edge(cyc!=)  sqrt(lnN)*P(cyc!=)  sqrt(lnN)*P(any!=)\n");
    for (int j = jmin; j <= jmax; j += jstep) {
        uint64_t lo = half_level(j), hi = half_level(j + 1);
        long ne = 0, gt = 0, lt = 0, ene = 0, egt = 0, elt = 0, cne = 0, d[3] = {0, 0, 0};
#pragma omp parallel reduction(+ : ne, gt, lt, ene, egt, elt, cne, d[:3])
        {
            rng_t g; rng_seed(&g, seed * 1000003ULL + (uint64_t)j * 7919 + (uint64_t)omp_get_thread_num());
#pragma omp for schedule(static)
            for (long t = 0; t < nsamp; t++) {
                uint64_t n = rng_range(&g, lo, hi);
                uint64_t a = n >> 3; /* edge start 8a */
                if (world > 0) {
                    int r0 = r_pos(n), r1 = r_pos((u128)n + h);
                    ne += r0 != r1; gt += r1 > r0; lt += r1 < r0;
                    int e0 = r_pos((u128)8 * a), e1 = r_pos((u128)8 * a + 1);
                    ene += e0 != e1; egt += e1 > e0; elt += e1 < e0;
                } else {
                    int r0, r1, c0 = fate_neg(n, &r0), c1 = fate_neg((u128)n + h, &r1);
                    cne += c0 != c1; ne += (c0 != c1) || (r0 != r1); d[c0]++;
                    int e0, e1, f0 = fate_neg((u128)8 * a, &e0), f1 = fate_neg((u128)8 * a - 1, &e1);
                    ene += f0 != f1;
                }
            }
        }
        double N = (double)nsamp, lnN = 0.5 * j * log(2.0), s = sqrt(lnN);
        if (world > 0)
            printf("%d %.1f %.6f %.6f %.6f %.6f %.6f %.6f %.4f %.4f\n", j, 0.5 * j, ne / N, gt / N, lt / N, ene / N, egt / N,
                   elt / N, s * ne / N, s * ene / N);
        else
            printf("%d %.1f %.6f %.6f %.4f %.4f %.4f %.6f %.4f %.4f\n", j, 0.5 * j, cne / N, ne / N, d[0] / N, d[1] / N, d[2] / N,
                   ene / N, s * cne / N, s * ne / N);
        fflush(stdout);
    }
    return 0;
}
