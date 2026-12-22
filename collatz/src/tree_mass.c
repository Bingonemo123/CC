// The densities d(P(a)) of the trees of the odd a in one octave, by sampling.
//
//   tree_mass L Y M seed > counts.bin
//
// Draws M odd starts N uniformly from [2^L, 2^(L+1)) (L <= 100), follows each Syracuse orbit
// down to below 256, and counts for every odd a in [2^Y, 2^(Y+1)) the number of orbits that
// pass through a (each orbit at most once per a). Writes the counts as uint32, index (a - 2^Y)/2.
// count/M estimates d(P(a)) among the odd integers (Theorem 54 of notes/window-mixing.md:
// these densities exist). Used for Corollary 65 there (src/least_ancestor.py).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static uint64_t s[2] = {0x9E3779B97F4A7C15ULL, 0xD1B54A32D192ED03ULL};
static inline uint64_t rnd(void) { uint64_t a = s[0], b = s[1], r = a + b; b ^= a;
  s[0] = ((a << 55) | (a >> 9)) ^ b ^ (b << 14); s[1] = (b << 36) | (b >> 28); return r; }
int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: tree_mass L Y M seed\n"); return 1; }
  int L = atoi(argv[1]), Y = atoi(argv[2]); long long M = atoll(argv[3]);
  s[0] ^= (uint64_t)atoll(argv[4]);
  if (L > 100 || Y < 9 || Y >= L) { fprintf(stderr, "need 9 <= Y < L <= 100\n"); return 1; }
  uint64_t y = 1ULL << Y;
  uint32_t *cnt = calloc(y / 2, sizeof(uint32_t));
  uint32_t *seen = calloc(y / 2, sizeof(uint32_t));
  for (long long i = 1; i <= M; i++) {
    u128 n = ((u128)1 << L) | (((u128)rnd() << 64 | rnd()) & (((u128)1 << L) - 1)) | 1;
    while (n >= 256) {
      if (n & 1) {
        if (n >= y && n < 2 * (u128)y) { uint64_t k = ((uint64_t)n - y) >> 1;
          if (seen[k] != (uint32_t)i) { seen[k] = (uint32_t)i; cnt[k]++; } }
        n = (3 * n + 1) >> 1;
      } else n >>= 1;
    }
  }
  fwrite(cnt, sizeof(uint32_t), y / 2, stdout);
  return 0;
}
