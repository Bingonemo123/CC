/* Where the orbits of two independent random starts meet.

   For a pair of random odd starts x, y of L+1 binary digits, c = c(x, y) is the first point
   of the Syracuse orbit of y that lies on the orbit of x (notes/window-mixing.md, the section
   "Where two independent orbits meet"). Then O(x) ∩ O(y) = O(c), the orbit of c.

   Usage:  meet_pairs L pairs seed

   Output, lines starting with
     c  a count               pairs with c = a, for a in a fixed list
     h  i count               pairs with floor(16 log2 c) = i
     o  t P(c>=2^t)*2^t  y*mean#common  above  inside  below
                              for the octave [y, 2y), y = 2^t: the mean number of common odd
                              points in it times y (= y sum d(P(a))^2 by Lemma 68 (c)), split by
                              c >= 2y, c in [y, 2y), c < y
   All orbits in the range reach 1, so c is always finite here.

   Build:  gcc -O2 -Wall -o meet_pairs meet_pairs.c -lm
   The note's numbers: L = 60, seeds 51..54 with 1.5e8 pairs each, plus 31..33 with 1.5e7
   (the tail uses all seven seeds; the table of the list uses 31..33), and 21..24 with 1e7 (octave table); L = 90 for the check of the start
   height. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnd(void) { uint64_t s0 = s[0], s1 = s[1], r = s0 + s1; s1 ^= s0;
  s[0] = rotl(s0, 24) ^ s1 ^ (s1 << 16); s[1] = rotl(s1, 37); return r; }
#define HS 4096
static u128 tab[HS]; static int used[HS], stamp = 0;
static inline unsigned h(u128 x) { uint64_t v = (uint64_t)x ^ (uint64_t)(x >> 64); v *= 0x9E3779B97F4A7C15ULL; return v >> 52; }
static inline u128 syr(u128 n) { if (n >> 125) { fprintf(stderr, "overflow\n"); exit(2); } n = 3 * n + 1; while (!(n & 1)) n >>= 1; return n; }
static inline int lg(u128 n) { int t = -1; while (n) { n >>= 1; t++; } return t; }
static const long LIST[] = {1, 5, 11, 13, 17, 23, 29, 47, 91, 911, 4255, 77671};
#define NL (sizeof LIST / sizeof LIST[0])
#define T 128
int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: meet_pairs L pairs seed\n"); return 1; }
  int L = atoi(argv[1]); long long P = atoll(argv[2]);
  if (L < 2 || L > 100) { fprintf(stderr, "L must be in [2, 100]\n"); return 1; }
  s[0] = 0x9E3779B97F4A7C15ULL ^ (uint64_t)atoll(argv[3]); s[1] = 0x1234567ULL;
  for (int i = 0; i < 20; i++) rnd();
  static long long hist[16 * T], ge[T], vis[3][T]; long long cl[NL] = {0};
  u128 mask = ((u128)1 << L) - 1;
  for (long long p = 0; p < P; p++) {
    stamp++;
    u128 a = ((u128)1 << L) | ((((u128)rnd() << 64) | rnd()) & mask) | 1;
    u128 b = ((u128)1 << L) | ((((u128)rnd() << 64) | rnd()) & mask) | 1;
    for (u128 n = a;; n = syr(n)) {
      unsigned k = h(n);
      while (used[k] == stamp) k = (k + 1) & (HS - 1);
      used[k] = stamp; tab[k] = n;
      if (n == 1) break;
    }
    u128 c = 0;
    for (u128 n = b;; n = syr(n)) {
      unsigned k = h(n); int hit = 0;
      while (used[k] == stamp) { if (tab[k] == n) { hit = 1; break; } k = (k + 1) & (HS - 1); }
      if (hit) { c = n; break; }
    }
    int tc = lg(c);
    hist[(int)(16 * log2((double)c))]++;
    for (int t = 0; t <= tc; t++) ge[t]++;
    for (unsigned i = 0; i < NL; i++) if (c == (u128)LIST[i]) cl[i]++;
    int cnt[T] = {0};
    for (u128 n = c;; n = syr(n)) { cnt[lg(n)]++; if (n == 1) break; }
    for (int t = 0; t < T; t++) if (cnt[t]) vis[tc > t ? 0 : (tc == t ? 1 : 2)][t] += cnt[t];
  }
  printf("# pairs %lld L %d seed %s\n", P, L, argv[3]);
  for (unsigned i = 0; i < NL; i++) printf("c %ld %lld\n", LIST[i], cl[i]);
  for (int i = 0; i < 16 * T; i++) if (hist[i]) printf("h %d %lld\n", i, hist[i]);
  for (int t = 0; t < T; t++) {
    double y = ldexp(1.0, t);
    long long tot = vis[0][t] + vis[1][t] + vis[2][t];
    if (!tot && !ge[t]) continue;
    printf("o %d %.4f %.3f %.3f %.3f %.3f\n", t, ge[t] * y / P, tot * y / P,
           vis[0][t] * y / P, vis[1][t] * y / P, vis[2][t] * y / P);
  }
  return 0;
}
