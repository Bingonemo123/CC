/* The densities of the trees of a few points and of their predecessors, from single orbits.

   For a in a fixed list: d(P(a)), the proportion of random starts of L+1 binary digits whose
   Syracuse orbit passes a, and its split by the odd predecessor p from which the orbit first
   enters a. Prints d(P(a))^2 - sum_p d(P(p))^2, which by Lemma 68 (b) of
   notes/window-mixing.md is the pair density of {c(x, y) = a} (for a = 1 the predecessor 1
   is left out). The squares are corrected for the sampling bias (n^2 - n)/M^2.

   Usage:  pred_split L starts seed
   Build:  gcc -O2 -Wall -o pred_split pred_split.c
   The note's numbers: L = 60, 2e7 starts, seed 41. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnd(void) { uint64_t s0 = s[0], s1 = s[1], r = s0 + s1; s1 ^= s0;
  s[0] = rotl(s0, 24) ^ s1 ^ (s1 << 16); s[1] = rotl(s1, 37); return r; }
static inline u128 syr(u128 n) { if (n >> 125) { fprintf(stderr, "overflow\n"); exit(2); } n = 3 * n + 1; while (!(n & 1)) n >>= 1; return n; }
static const long LIST[] = {1, 5, 11, 13, 17, 23, 29, 47, 91, 911, 4255, 77671};
#define NL (sizeof LIST / sizeof LIST[0])
#define MP 64
int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: pred_split L starts seed\n"); return 1; }
  int L = atoi(argv[1]); long long M = atoll(argv[2]);
  if (L < 20 || L > 100) { fprintf(stderr, "L must be in [20, 100]\n"); return 1; }
  s[0] = 0x9E3779B97F4A7C15ULL ^ (uint64_t)atoll(argv[3]); s[1] = 0x7654321ULL;
  for (int i = 0; i < 20; i++) rnd();
  static u128 pv[NL][MP]; static long long pc[NL][MP]; int np[NL] = {0}, lost = 0;
  long long pass[NL] = {0};
  u128 mask = ((u128)1 << L) - 1;
  for (long long m = 0; m < M; m++) {
    u128 n = ((u128)1 << L) | ((((u128)rnd() << 64) | rnd()) & mask) | 1, prev = 0;
    for (;;) {
      if (n < 100000)
        for (unsigned i = 0; i < NL; i++) if (n == (u128)LIST[i]) {
          pass[i]++;
          int j; for (j = 0; j < np[i]; j++) if (pv[i][j] == prev) break;
          if (j == np[i]) { if (np[i] < MP) { pv[i][j] = prev; np[i]++; } else lost++; }
          if (j < MP) pc[i][j]++;
        }
      if (n == 1) break;   /* the first visit to 1 is the only one counted */
      prev = n; n = syr(n);
    }
  }
  if (lost) fprintf(stderr, "warning: %d predecessors beyond the table\n", lost);
  for (unsigned i = 0; i < NL; i++) {
    double d = (double)pass[i] / M, s2 = 0;
    for (int j = 0; j < np[i]; j++) s2 += ((double)pc[i][j] * pc[i][j] - pc[i][j]) / ((double)M * M);
    double d2 = d * d - (double)pass[i] / ((double)M * M);
    printf("%ld d=%.6f d^2=%.6f sum_p_d(p)^2=%.6f pair_density_c=a:%.6f predecessors=%d\n",
           LIST[i], d, d2, s2, d2 - s2, np[i]);
  }
  return 0;
}
