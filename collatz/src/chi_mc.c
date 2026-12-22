// Monte Carlo estimate of |E e(-2^j Y_n / 3^n)|, the Fourier coefficients of Tao's Syracuse random
// variable Y_n = Syrac(Z/3^n) at the frequencies 2^j (Y_k = 2^{-a_k}(3 Y_{k-1} + 1) mod 3^n, a_k ~ Geom(2)),
// for n <= 40 and j = jlo..jhi. Prints n, j, the estimate and its noise 1/sqrt(samples).
// Usage: chi_mc n jlo jhi samples seed     (notes/window-mixing.md, remark after Lemma 19;
// src/syrac_fourier.py gives the exact values for n <= 17)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
static uint64_t s[2];
static inline uint64_t rotl(const uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnd(void) { uint64_t s0 = s[0], s1 = s[1], r = s0 + s1; s1 ^= s0;
  s[0] = rotl(s0, 24) ^ s1 ^ (s1 << 16); s[1] = rotl(s1, 37); return r; }
static uint64_t Mod;
static inline uint64_t mulmod(uint64_t a, uint64_t b) { return (uint64_t)((u128)a * b % Mod); }
int main(int argc, char **argv) {
  int n = atoi(argv[1]), jlo = atoi(argv[2]), jhi = atoi(argv[3]); long long S = atoll(argv[4]);
  s[0] = 0x9E3779B97F4A7C15ULL ^ (uint64_t)atoll(argv[5]); s[1] = 0xD1B54A32D192ED03ULL;
  for (int i = 0; i < 20; i++) rnd();
  Mod = 1; for (int i = 0; i < n; i++) Mod *= 3;
  uint64_t inv2 = (Mod + 1) / 2, ip[65]; ip[0] = 1; for (int a = 1; a <= 64; a++) ip[a] = mulmod(ip[a-1], inv2);
  int J = jhi - jlo + 1; uint64_t p2[256]; double C[256] = {0}, Sn[256] = {0};
  for (int t = 0; t < J; t++) { uint64_t v = 1 % Mod; for (int i = 0; i < jlo + t; i++) v = mulmod(v, 2); p2[t] = v; }
  for (long long it = 0; it < S; it++) {
    uint64_t Y = 0;
    for (int k = 0; k < n; k++) {
      uint64_t r = rnd(); int a = r ? __builtin_ctzll(r) + 1 : 64;
      Y = mulmod(ip[a], (uint64_t)(((u128)3 * Y + 1) % Mod));
    }
    for (int t = 0; t < J; t++) {
      double ph = 2 * M_PI * (double)mulmod(p2[t], Y) / (double)Mod;
      C[t] += cos(ph); Sn[t] += sin(ph);
    }
  }
  for (int t = 0; t < J; t++)
    printf("%d %d %.6e %.2e\n", n, jlo + t, sqrt(C[t]*C[t] + Sn[t]*Sn[t]) / S, 1 / sqrt((double)S));
  return 0;
}
