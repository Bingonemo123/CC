// Basins of the maps 3n + k (notes/findings.md, section 4.3, "Positive rationals").
// Build: gcc -O2 -o basins src/basins_3npk.c ; run: ./basins KMAX NMAX
// For T_k(n) = n/2 (n even), (3n+k)/2 (n odd), k odd, 3 not dividing k:
// label every n in [1, NMAX] coprime to k by the minimum of the cycle its orbit reaches.
// Print, per k: the cycles (by minimum), the share of each basin, and N1 = least n
// (coprime to k) not in the basin of the cycle reached from 1.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static unsigned gcdu(unsigned a, unsigned b){ while(b){unsigned t=a%b;a=b;b=t;} return a; }
int main(int argc, char **argv){
  unsigned KMAX = atoi(argv[1]); unsigned NMAX = atoi(argv[2]);
  unsigned *lab = malloc(sizeof(unsigned)*(NMAX+1));
  for (unsigned k = 1; k <= KMAX; k += 2){
    if (k % 3 == 0) continue;
    memset(lab, 0, sizeof(unsigned)*(NMAX+1));
    unsigned cmin[64]; unsigned long cnt[64]; int nc = 0; unsigned long tot = 0; int overflow = 0;
    for (unsigned n = 1; n <= NMAX; n++){
      if (gcdu(n, k) != 1) continue;
      tot++;
      // Brent cycle detection, stopping early at a labelled value below n
      u128 x = n; unsigned L = 0; int done = 0; unsigned steps = 0;
      u128 power = 1, lam = 1, tort = x, hare = x;
      // first walk down: if orbit hits a labelled value <= NMAX, take it
      for (;;){
        hare = (hare & 1) ? (3*hare + k) >> 1 : hare >> 1;
        steps++;
        if (hare < n && lab[(unsigned)hare]) { L = lab[(unsigned)hare]; done = 1; break; }
        if (tort == hare) break;               // in a cycle
        if (power == lam){ tort = hare; power <<= 1; lam = 0; }
        lam++;
        if (steps > 100000000u || (hare >> 100)) { overflow = 1; break; }
      }
      if (!done){
        if (overflow) { lab[n] = 63; continue; }
        // hare is on a cycle; find its minimum
        u128 m = hare, y = hare;
        do { y = (y & 1) ? (3*y + k) >> 1 : y >> 1; if (y < m) m = y; } while (y != hare);
        int id = -1;
        for (int i = 0; i < nc; i++) if (cmin[i] == (unsigned)m) id = i;
        if (id < 0){ if (nc >= 62) { lab[n] = 63; continue; } id = nc; cmin[nc] = (unsigned)m; cnt[nc] = 0; nc++; }
        L = id + 1;
      }
      lab[n] = L; cnt[L-1]++;
    }
    unsigned first = lab[1], N1 = 0;
    for (unsigned n = 1; n <= NMAX; n++) if (lab[n] && lab[n] != first && gcdu(n,k)==1){ N1 = n; break; }
    printf("k=%u cycles=%d N1=%u N1/k=%.1f |", k, nc, N1, (double)N1/k);
    for (int i = 0; i < nc; i++) printf(" min %u: %.4f", cmin[i], (double)cnt[i]/tot);
    if (overflow) printf(" OVERFLOW");
    printf("\n");
  }
  return 0;
}
