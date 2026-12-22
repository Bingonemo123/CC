/* Same first passage for two independent random starts.

   For pairs of random odd starts of L+1 binary digits and z = 2^t, t = 1..40: the proportion of
   pairs whose Syracuse orbits have the same first odd point below z, printed with 2^t times it.
   (notes/window-mixing.md, the section "Where two independent orbits meet";
   notes/first-passage.md, Lemma 14 and the paragraph before it, for the map T.)

   Usage:  first_passage_pairs L pairs seed      output lines:  t count 2^t*P
   Build:  gcc -O2 -Wall -o first_passage_pairs first_passage_pairs.c
   The note's numbers: L = 60, 5e7 pairs each with seeds 61..64. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnd(void) { uint64_t s0 = s[0], s1 = s[1], r = s0 + s1; s1 ^= s0;
  s[0] = rotl(s0, 24) ^ s1 ^ (s1 << 16); s[1] = rotl(s1, 37); return r; }
static inline u128 syr(u128 n) { if (n >> 125) { fprintf(stderr, "overflow\n"); exit(2); } n = 3 * n + 1; while (!(n & 1)) n >>= 1; return n; }
#define TMAX 40
int main(int argc, char **argv) {
  int L = atoi(argv[1]); long long P = atoll(argv[2]);
  s[0] = 0x9E3779B97F4A7C15ULL ^ (uint64_t)atoll(argv[3]); s[1] = 0xABCDEFULL; for (int i = 0; i < 20; i++) rnd();
  long long same[TMAX + 1] = {0};
  u128 mask = ((u128)1 << L) - 1;
  for (long long p = 0; p < P; p++) {
    u128 pa[TMAX + 1], pb[TMAX + 1];
    for (int w = 0; w < 2; w++) {
      u128 n = ((u128)1 << L) | ((((u128)rnd() << 64) | rnd()) & mask) | 1;
      u128 *ps = w ? pb : pa; int t = TMAX;
      // first passage below 2^t for t = TMAX down to 1: walk once, record when n first drops below each level
      while (t >= 1) {
        while (t >= 1 && n < ((u128)1 << t)) { ps[t] = n; t--; }
        if (t < 1) break;
        n = syr(n);
      }
    }
    for (int t = 1; t <= TMAX; t++) if (pa[t] == pb[t]) same[t]++;
  }
  for (int t = 1; t <= TMAX; t++) printf("%d %lld %.4f\n", t, same[t], (double)same[t] / P * (double)((u128)1 << t));
  return 0;
}
