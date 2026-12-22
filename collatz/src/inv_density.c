/* inv_density.c - density of an invariant set at the scale 2^L, and its harmonic relation.

   usage: inv_density maxbits a            3N + 1: the odd N whose orbit passes through the odd a
          inv_density maxbits 0            3N - 1: the odd N whose orbit ends in the cycle of 1
          inv_density maxbits a spectrum   Fourier amplitudes of f on the windows [k, k+1)
          inv_density maxbits a classes q  the proportion in each residue class modulo q,
                                           among the odd N of [2^(maxbits-1), 2^maxbits)
          inv_density maxbits a fine k n   f(L) for L = k, k + 1/n, ..., k + 1
          inv_density maxbits a average    the proportion, its average int f(B - x) pi(dx) of
                                           Theorem 32 and its averages over one and two binary
                                           digits (Theorem 44), for B = 18, 18.5, ...

   f(L) is the proportion of the odd N in [2^L, 2^(L+1)) that lie in the set, for real L.
   Both kinds of set are invariant above a threshold.  The harmonic relation (Corollary 31
   of notes/window-mixing.md, proved for 3N + 1 only) reads
   f(L) = sum_a 2^-a f(L + log2(3) - a).  A function e^(sL) satisfies it exactly when
   e^(s log2 3) = 2 e^s - 1.  For each j with j log2 3 close to an integer there is a root s
   near 2 pi i j with a small negative real part (-4 pi^2 ||j log2 3||^2 / delta^3 to leading
   order as ||j log2 3|| -> 0, delta = 2 - log2 3; for j = 53 this is 4% off, for j = 12 it is
   twice the true value), so a component of f of frequency j should lose the factor exp(Re s)
   per unit of L.  The spectrum mode solves the equation by Newton's method and prints that
   factor next to the measured amplitudes and their mean ratio.  Needs 2^(maxbits-1) bytes. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <complex.h>
static uint8_t *bas; static uint64_t LIM;
static int basin_small(uint64_t n) {             /* follow until a known cycle element */
    for (;;) {
        if (n == 1) return 0;
        if (n == 5 || n == 7) return 1;
        if (n == 17 || n == 25 || n == 37 || n == 55 || n == 41 || n == 61 || n == 91) return 2;
        n = 3 * n - 1; n >>= __builtin_ctzll(n);
    }
}
int main(int argc, char **argv) {
    int mb = argc > 1 ? atoi(argv[1]) : 26;
    uint64_t tgt = argc > 2 ? strtoull(argv[2], 0, 10) : 0;
    LIM = 1ULL << mb;
    bas = malloc(LIM / 2);                         /* index (N-1)/2; 0 = in the set */
    if (!bas) return 1;
    if (tgt == 0) for (uint64_t N = 1; N < LIM; N += 2) {
        if (N < 128) { bas[N / 2] = basin_small(N); continue; }
        unsigned __int128 n = N;
        for (;;) {
            n = 3 * n - 1; n >>= __builtin_ctzll((uint64_t)n);
            if (n < N) { bas[N / 2] = bas[(uint64_t)n / 2]; break; }
        }
    }
    else for (uint64_t N = 1; N < LIM; N += 2) {   /* 3N + 1: does the orbit of N pass through tgt? */
        unsigned __int128 n = N;
        for (;;) {
            if (n == tgt) { bas[N / 2] = 0; break; }
            if (n < N || n == 1) { bas[N / 2] = n == 1 ? 1 : bas[(uint64_t)n / 2]; break; }
            n = 3 * n + 1; n >>= __builtin_ctzll((uint64_t)n);
        }
    }
    /* prefix counts of basin 0 at fine resolution */
    uint64_t *pre = malloc((LIM / 2 / 1024 + 2) * sizeof(uint64_t));
    uint64_t c = 0;
    for (uint64_t i = 0; i < LIM / 2; i++) { if (i % 1024 == 0) pre[i / 1024] = c; c += (bas[i] == 0); }
    pre[LIM / 2 / 1024] = c;
    #define CNT(x) ({ uint64_t _i = (uint64_t)(x) / 2; if (_i > LIM / 2) _i = LIM / 2; uint64_t _b = _i / 1024, _s = pre[_b]; for (uint64_t _j = _b * 1024; _j < _i; _j++) _s += (bas[_j] == 0); _s; })
    double l3 = log2(3.0);
    if (argc > 3 && argv[3][0] == 'a') {              /* the average of Theorem 32 */
        /* g(B) = int f(B - x) pi(dx), pi with density P(H > x)/E H, H the first positive value of
           the walk with steps a - log2 3.  Since int_0^inf f(B - x) P(H > x) dx = E int_0^H f(B - x) dx,
           g(B) = E[ I(B) - I(B - H) ] / E H with I an antiderivative of f.  H is sampled. */
        const int G = 2048; const double Lmin = 0.0; int NL = (int)((mb - Lmin) * G) + 1;   /* f = 0 below L = 0 */
        double *Ic = malloc(sizeof(double) * NL), *I1 = malloc(sizeof(double) * NL), pc = 0, p1 = 0;
        for (int i = 0; i < NL; i++) {
            double L = Lmin + (double)i / G; uint64_t lo = (uint64_t)ceil(pow(2, L)), hi = (uint64_t)ceil(pow(2, L + 1));
            double fc = lo / 2 ? (double)CNT(lo) / (double)(lo / 2) : 0;
            double f1 = hi <= LIM && hi / 2 > lo / 2 ? (double)(CNT(hi) - CNT(lo)) / (double)(hi / 2 - lo / 2) : 0;
            Ic[i] = i ? Ic[i - 1] + (pc + fc) / (2 * G) : 0; I1[i] = i ? I1[i - 1] + (p1 + f1) / (2 * G) : 0;
            pc = fc; p1 = f1;
        }
        #define AT(T, L) ({ double _x = ((L) - Lmin) * G; if (_x < 0) _x = 0; int _i = (int)_x; if (_i >= NL - 1) _i = NL - 2; (T)[_i] + ((T)[_i + 1] - (T)[_i]) * (_x - _i); })
        /* H = phi + i with phi in (0, 1] and i geometric, P(i >= m) = 2^-m, independent of phi
           (the step that crosses 0 is geometric and has no memory).  phi is sampled, i is summed. */
        const int NS = 1000000; double *Hs = malloc(sizeof(double) * NS), EH = 0;
        uint64_t st = 0x9E3779B97F4A7C15ULL;
        for (int i = 0; i < NS; i++) {
            double U = 0;
            do { st ^= st << 13; st ^= st >> 7; st ^= st << 17; U += 1 + __builtin_ctzll(st | (1ULL << 63)) - l3; } while (U <= 0);
            Hs[i] = U - ceil(U) + 1; EH += Hs[i];
        }
        EH = EH / NS + 1;
        int js[] = {12, 41, 53}; double th[] = {0.25, 0.5};
        printf("E H = %.5f (%d samples of its fractional part).  |1 - E exp(-s H)| at the roots near 2 pi i j:", EH, NS);
        for (int q = 0; q < 3; q++) {
            double x = js[q] * l3, eta = x - floor(x + 0.5), dl = 2 - l3;
            double complex e = I * 2 * M_PI * eta / dl, rot = cexp(I * 2 * M_PI * eta), acc = 0;
            for (int it = 0; it < 60; it++) { double complex F = rot * cexp(e * l3) - 2 * cexp(e) + 1, dF = l3 * rot * cexp(e * l3) - 2 * cexp(e); e -= F / dF; }
            double complex sr = I * 2 * M_PI * js[q] + e;
            for (int i = 0; i < NS; i++) acc += cexp(-sr * Hs[i]);
            printf("  j = %d: %.4f", js[q], cabs(1 - acc / NS / (2 - cexp(-sr))));
        }
        printf(";  at 2 pi i j without a root:");
        for (int q = 0; q < 2; q++) { double complex sr = I * 2 * M_PI * (7 + th[q]), acc = 0; for (int i = 0; i < NS; i++) acc += cexp(-sr * Hs[i]); printf("  %.2f: %.3f", 7 + th[q], cabs(1 - acc / NS / (2 - cexp(-sr)))); }
        /* F1(B) = int_0^1 f(B + t) dt and F2(B) = int_0^1 F1(B + t) dt (Theorem 44), f on [0, 2^L) */
        double *II = malloc(sizeof(double) * NL);
        for (int i = 0; i < NL; i++) II[i] = i ? II[i - 1] + (Ic[i - 1] + Ic[i]) / (2 * G) : 0;
        printf("\n    B     f on [0, 2^B)   pi-average   one digit    two digits    f on [2^B, 2^(B+1))   pi-average\n");
        for (double B = 18; B <= mb + 1e-9; B += 0.5) {
            double gc = 0, g1 = 0;
            for (int m = 0; m <= (int)B + 1; m++) {
                double w = ldexp(1.0, -m - 1), sc = 0, s1 = 0;
                for (int i = 0; i < NS; i++) { sc += AT(Ic, B) - AT(Ic, B - Hs[i] - m); if (B <= mb - 1) s1 += AT(I1, B) - AT(I1, B - Hs[i] - m); }
                gc += w * sc; g1 += w * s1;
            }
            uint64_t lo = (uint64_t)ceil(pow(2, B)), hi = (uint64_t)ceil(pow(2, B + 1));
            printf("%6.1f   %.6f        %.6f", B, (double)CNT(lo) / (double)(lo / 2), gc / NS / EH);
            if (B <= mb - 1) printf("     %.6f", AT(Ic, B + 1) - AT(Ic, B)); else printf("             ");
            if (B <= mb - 2) printf("     %.6f", AT(II, B + 2) - 2 * AT(II, B + 1) + AT(II, B)); else printf("             ");
            if (B <= mb - 1) printf("      %.6f              %.6f", (double)(CNT(hi) - CNT(lo)) / (double)(hi / 2 - lo / 2), g1 / NS / EH);
            printf("\n");
        }
        return 0;
    }
    if (argc > 5) {                                   /* f on [k, k + 1] in steps of 1/steps */
        int k = atoi(argv[4]), steps = atoi(argv[5]); if (steps < 1 || k + 2 > mb) return 1;
        for (int i = 0; i <= steps; i++) {
            double L = k + (double)i / steps, lo = pow(2, L), hi = pow(2, L + 1);
            printf("%.6f %.6f\n", L, (double)(CNT(hi) - CNT(lo)) / ((hi - lo) / 2));
        }
        return 0;
    }
    if (argc > 4) {                                   /* residue classes modulo q on the top block */
        int q = atoi(argv[4]); if (q < 1) return 1;
        uint64_t *tot = calloc(q, 8), *hit = calloc(q, 8), T = 0, H = 0;
        for (uint64_t N = LIM / 2 + 1; N < LIM; N += 2) { int in = bas[N / 2] == 0; tot[N % q]++; hit[N % q] += in; T++; H += in; }
        double d = (double)H / T, worst = 0;
        printf("all classes: %.5f  (%llu odd N)\n", d, (unsigned long long)T);
        for (int r = 0; r < q; r++) if (tot[r]) {
            double x = (double)hit[r] / tot[r], z = (x - d) / sqrt(d * (1 - d) / tot[r]);
            if (fabs(z) > worst) worst = fabs(z);
            printf("r = %3d   %.5f   %+.5f   %+.1f sd\n", r, x, x - d, z);
        }
        printf("largest deviation: %.1f standard deviations of a binomial sample\n", worst);
        return 0;
    }
    if (argc > 3) {                                   /* spectrum of f on unit windows */
        int js[] = {5, 12, 24, 29, 41, 53, 65, 94, 106}; int nj = sizeof js / sizeof js[0];
        double dl = 2 - l3; int a0 = 20, a1 = mb - 2; if (a1 < a0) { a0 = mb - 6; }
        const int PTS = 2000;
        double *fv = malloc(sizeof(double) * PTS * (a1 - a0 + 1));
        for (int a = a0; a <= a1; a++) for (int i = 0; i < PTS; i++) {
            double L = a + (double)i / PTS, lo = pow(2, L), hi = pow(2, L + 1);
            fv[(a - a0) * PTS + i] = (double)(CNT(hi) - CNT(lo)) / ((hi - lo) / 2);
        }
        printf("  j  ||j log2 3||  factor per unit of L: root, measured   amplitude on [a, a+1), a = %d .. %d\n", a0, a1);
        for (int q = 0; q < nj; q++) {
            int j = js[q]; double x = j * l3, eta = x - floor(x + 0.5);
            double complex e = I * 2 * M_PI * eta / dl, rot = cexp(I * 2 * M_PI * eta);
            for (int it = 0; it < 60; it++) {         /* root of e^(s log2 3) = 2 e^s - 1, s = 2 pi i j + e */
                double complex F = rot * cexp(e * l3) - 2 * cexp(e) + 1, dF = l3 * rot * cexp(e * l3) - 2 * cexp(e);
                e -= F / dF;
            }
            double first = 0, last = 0, amp[64];
            for (int a = a0; a <= a1; a++) {
                double m = 0, re = 0, im = 0;
                for (int i = 0; i < PTS; i++) m += fv[(a - a0) * PTS + i];
                m /= PTS;
                for (int i = 0; i < PTS; i++) { double ph = 2 * M_PI * j * (double)i / PTS, v = fv[(a - a0) * PTS + i] - m; re += v * cos(ph); im -= v * sin(ph); }
                amp[a - a0] = 2 * sqrt(re * re + im * im) / PTS;
                if (a == a0) first = amp[0];
                last = amp[a - a0];
            }
            printf("%3d   %.5f                %.4f  %.4f            ", j, fabs(eta), exp(creal(e)), a1 > a0 ? pow(last / first, 1.0 / (a1 - a0)) : 0.0);
            for (int a = a0; a <= a1; a++) printf(" %.1e", amp[a - a0]);
            printf("\n");
        }
        return 0;
    }
    for (double L = 10.0; L <= mb - 1 + 1e-9; L += 0.25) {
        double lo = pow(2, L), hi = pow(2, L + 1);
        double f = (double)(CNT(hi) - CNT(lo)) / ((hi - lo) / 2);
        double pred = 0, wsum = 0;
        for (int a = 1; a <= 60; a++) {              /* all a; an interval without odd integers counts 0 */
            double La = L + l3 - a; if (La + 1 > mb) continue;
            uint64_t l2 = (uint64_t)ceil(pow(2, La)), h2 = (uint64_t)ceil(pow(2, La + 1));
            if (h2 / 2 > l2 / 2) pred += ldexp(1.0, -a) * (double)(CNT(h2) - CNT(l2)) / (double)(h2 / 2 - l2 / 2);
            wsum += ldexp(1.0, -a);
        }
        printf("L=%6.2f  f=%.5f", L, f);
        if (wsum > 0.49) printf("  harmonic mean over a>=%d: %.5f (weight %.3f)  diff %+.5f", wsum > 0.99 ? 1 : 2, pred / wsum, wsum, f - pred / wsum);
        printf("\n");
    }
    return 0;
}
