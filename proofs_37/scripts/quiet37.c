// Rule 37: all quiet states with floor(n/6) runs of ones (up to rotation), all flips: does the orbit end on a quiet cycle?
// Usage: quiet37 NMIN NMAX   (n <= 120).  Excesses s[0], ..., s[2m-1] of the runs, zeros first.
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 U;
static int n, m, s[64]; static U M;
static long flips, bad, latest;
static U step(U x) { U l = (x << 1 | x >> (n - 1)) & M, r = (x >> 1 | x << (n - 1)) & M; return ((~l & ~r) | (l & r & ~x)) & M; }
static U rot(U x, int k) { return (x >> k | x << (n - k)) & M; }                          // cell i reads cell i + k
static int quiet(U x) {
  if (x == 0 || x == M) return 1;
  U l = (x << 1 | x >> (n - 1)) & M, r = rot(x, 1);
  if (x & ~l & ~r) return 0;                                                              // a single one
  return !(~x & M & l & (r | rot(x, 2) | rot(x, 3)));                                     // a run of at most three zeros
}
static void check(void) {
  U x = 0; int c = 0;
  for (int i = 0; i < 2 * m; i++) if (i % 2) for (int k = 0; k < s[i] + 2; k++) x |= (U)1 << c++; else c += s[i] + 4;
  for (int j = 0; j < n; j++) { U y = x ^ (U)1 << j; long t = 0; while (!quiet(y) && t < 100L * n) y = step(y), t++;
    flips++; if (!quiet(y)) bad++; else if (t > latest) latest = t; }
}
static void rec(int i, int left) { if (i == 2 * m - 1) { s[i] = left; check(); return; } for (int v = 0; v <= left; v++) { s[i] = v; rec(i + 1, left - v); } }
int main(int ac, char **av) {
  if (ac < 3) return 1;
  for (n = atoi(av[1]); n <= atoi(av[2]); n++) {
    M = ((U)1 << n) - 1; m = n / 6; flips = bad = latest = 0; rec(0, n % 6);
    printf("n = %d = 6*%d + %d: %ld flips, %ld of them do not end on a quiet cycle; the others are quiet after at most %ld steps\n", n, m, n % 6, flips, bad, latest); fflush(stdout); }
  return 0; }
