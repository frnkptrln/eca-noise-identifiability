/* Orbits of e_0 and 1 + e_0 under rule 45 on n <= 64 cells: steps before the cycle, length and least spatial period of the cycle (Brent); and whether the two cycles are the same, or rotations of each other.
   Usage: orbit45 n [n ...]        cell i = bit i; the rule enters by its number */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u;
static int n; static u full;
static inline u left(u x) { return ((x << 1) | (x >> (n - 1))) & full; }           /* x_(i-1) */
static inline u right(u x) { return ((x >> 1) | (x << (n - 1))) & full; }          /* x_(i+1) */
static inline u slow(u x) { u a = left(x), c = right(x), y = 0;
  for (int v = 0; v < 8; v++) if (45 >> v & 1) y |= (v & 4 ? a : ~a) & (v & 2 ? x : ~x) & (v & 1 ? c : ~c); return y & full; }
static inline u F(u x) { return (left(x) ^ (x | ~right(x))) & full; }
static int period(u x) { for (int p = 1; p < n; p++) if (n % p == 0 && ((((x << p) | (x >> (n - p))) & full) == x)) return p; return n; }
int main(int argc, char **argv) {
  for (int k = 1; k < argc; k++) {
    n = atoi(argv[k]); full = n == 64 ? ~0ull : (1ull << n) - 1;
    u r = 88172645463325252ull; for (int i = 0; i < 100000; i++) { r ^= r << 13; r ^= r >> 7; r ^= r << 17; if (F(r & full) != slow(r & full)) return 1; }
    u first = 0, flen = 0;
    for (int one = 0; one < 2; one++) {
      u s = one ? full ^ 1 : 1, power = 1, len = 1, a = s, b = F(s), before = 0;
      while (a != b) { if (power == len) { a = b; power *= 2; len = 0; } b = F(b); len++; }
      a = b = s; for (u i = 0; i < len; i++) b = F(b);
      while (a != b) { a = F(a); b = F(b); before++; }
      printf("n = %d, orbit of %s: cycle of length %llu after %llu steps, period of its states %d%s\n", n, one ? "1 + e_0" : "e_0", (unsigned long long)len,
             (unsigned long long)before, period(a), a == 0 || a == full ? ", the cycle {0, 1}" : ""); fflush(stdout);
      if (!one) { first = a; flen = len; continue; }
      int j = n;                                                                   /* the least j such that the first cycle, moved by j cells, is the second one */
      if (len == flen) for (u i = 0; i < len && j; i++, a = F(a)) for (int m = 0; m < j; m++) if (a == ((m ? first << m | first >> (n - m) : first) & full)) j = m;
      if (j == n) printf("n = %d, the two cycles are different, also up to rotation\n", n);
      else if (j) printf("n = %d, the second cycle is the first one moved by %d cell%s, and not the same\n", n, j, j > 1 ? "s" : "");
      else printf("n = %d, the two cycles are the same\n", n);
      fflush(stdout);
    }
  }
  return 0;
}
