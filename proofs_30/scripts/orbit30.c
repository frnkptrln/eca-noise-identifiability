/* Orbits under rule 30 on n <= 64 cells of e_0, of the flips of (11100)^(n/5) if 5 | n, and of the flips of (111110000100)^(n/12) if 12 | n:
   steps before the cycle, length and least spatial period of the cycle (Brent), and the codes that occur in its states.
   Usage: orbit30 n [n ...]        cell i = bit i; the steps use formula (1), which is compared with the rule number on 100 000 random states */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u;
static int n; static u full;
static inline u left(u x) { return ((x << 1) | (x >> (n - 1))) & full; }           /* x_(i-1) */
static inline u right(u x) { return ((x >> 1) | (x << (n - 1))) & full; }          /* x_(i+1) */
static inline u where(u x, int v) { u a = left(x), c = right(x); return (v & 4 ? a : ~a) & (v & 2 ? x : ~x) & (v & 1 ? c : ~c) & full; }
static inline u slow(u x) { u y = 0; for (int v = 0; v < 8; v++) if (30 >> v & 1) y |= where(x, v); return y; }
static inline u F(u x) { return left(x) ^ (x | right(x)); }
static int period(u x) { for (int p = 1; p < n; p++) if (n % p == 0 && ((((x << p) | (x >> (n - p))) & full) == x)) return p; return n; }
static void orbit(const char *name, u s) {
  u power = 1, len = 1, a = s, b = F(s), before = 0;
  while (a != b) { if (power == len) { a = b; power *= 2; len = 0; } b = F(b); len++; }
  a = b = s; for (u i = 0; i < len; i++) b = F(b);
  while (a != b) { a = F(a); b = F(b); before++; }
  int codes = 0; u i = 0; for (b = a; i < len && codes != 255; i++, b = F(b)) for (int v = 0; v < 8; v++) if (where(b, v)) codes |= 1 << v;
  printf("n = %d, orbit of %s: cycle of length %llu after %llu steps, period of its states %d, %s\n", n, name, (unsigned long long)len,
         (unsigned long long)before, period(a), codes == 255 ? "all eight codes" : a == 0 ? "the cycle {0}" : "a code is missing"); fflush(stdout); }
int main(int argc, char **argv) {
  for (int k = 1; k < argc; k++) {
    n = atoi(argv[k]); full = n == 64 ? ~0ull : (1ull << n) - 1;
    u r = 88172645463325252ull; for (int i = 0; i < 100000; i++) { r ^= r << 13; r ^= r >> 7; r ^= r << 17; if (F(r & full) != slow(r & full)) return 1; }
    orbit("e_0", 1);
    const char *word[2] = {"11100", "111110000100"};
    for (int c = 0; c < 2; c++) { int p = strlen(word[c]); if (n % p) continue;
      u x = 0; for (int i = 0; i < n; i++) if (word[c][i % p] == '1') x |= 1ull << i;
      for (int j = 0; j < p; j++) { char name[64]; sprintf(name, "(%s)^%d + e_%d", word[c], n / p, j); orbit(name, x ^ 1ull << j); } }
  }
  return 0;
}
