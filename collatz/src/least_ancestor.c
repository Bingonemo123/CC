// The least ancestor m(a) (the least odd number whose Syracuse orbit contains a) of every
// odd a in [2^Y, 2^(Y+1)).
//
//   least_ancestor Y > m.bin
//
// Sweeps b = 3, 5, 7, ... < 2^(Y+1) and follows the orbit of b until it first drops below b
// (from there on it is the orbit of a smaller start, swept before); every point of the octave
// met on the way that has no ancestor yet gets b. Writes uint32, index (a - 2^Y)/2.
// Used for Corollary 65 of notes/window-mixing.md (src/least_ancestor.py).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "usage: least_ancestor Y\n"); return 1; }
  int Y = atoi(argv[1]); uint64_t y = 1ULL << Y;
  uint32_t *m = calloc(y / 2, sizeof(uint32_t));
  for (uint64_t b = 3; b < 2 * y; b += 2) {
    unsigned __int128 n = b;
    for (;;) {
      if (n >= y && n < 2 * y) { uint64_t k = ((uint64_t)n - y) >> 1; if (!m[k]) m[k] = (uint32_t)b; }
      n = 3 * n + 1; while (!(n & 1)) n >>= 1;
      if (n < b) break;
    }
  }
  fwrite(m, sizeof(uint32_t), y / 2, stdout);
  return 0;
}
