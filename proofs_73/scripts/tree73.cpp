// Rule 73, Section 6.6 of PROOF_73.md: all odd states that are symmetric under i -> -i, with a base-class cell at 0, and have a depth.
// Usage: tree73 n1 n2 ...   (n divisible by 12, n <= 200).  Level by level backwards from the alternating state; prints the numbers and the depth.
// The preimages are found from the rule number alone: a symmetric state is given by its cells 0..N, N = n/2; the search goes from cell 0 to cell N
// and compares the image with the target; only odd states are kept (a zero on a base-class cell has zeros on both sides).
#include <cstdio>
#include <cstdlib>
#include <vector>
typedef unsigned __int128 U;
static int N, W[130]; static U target; static std::vector<U> *out;
static int bit(U x, int j) { return (int)(x >> j & 1); }
static int f(int a, int b, int c) { return 73 >> (4 * a + 2 * b + c) & 1; }
static bool pair_ok(int i, int a, int b) { return i % 2 == 0 ? (a || !b) : (b || !a); }   // cells i, i + 1; the even one is of the base class
static void search(int i) {                                                              // W[0..i] chosen, image compared at the cells < i
  if (i == N) { if (f(W[N - 1], W[N], W[N - 1]) != bit(target, N)) return;
    U x = 0; for (int k = 0; k <= N; k++) if (W[k]) x |= (U)1 << k; out->push_back(x); return; }
  for (int b = 0; b < 2; b++) { if (!pair_ok(i, W[i], b)) continue;
    if (f(i ? W[i - 1] : b, W[i], b) != bit(target, i)) continue;
    W[i + 1] = b; search(i + 1); } }
int main(int ac, char **av) {
  for (int k = 1; k < ac; k++) { int n = atoi(av[k]); N = n / 2; if (n % 4 || N > 126) return 1;
    U alternating = 0; for (int i = 0; i <= N; i += 2) alternating |= (U)1 << i;
    std::vector<U> level = {alternating}; int depth = 0; bool seed = false; printf("n=%d symmetric odd states by depth:", n);
    while (!level.empty()) { depth++; printf(" %zu", level.size()); for (U x : level) if (x == 1) seed = true;   // x = 1: the state e_0
      std::vector<U> next; out = &next; for (U x : level) { target = x; for (int a = 0; a < 2; a++) { W[0] = a; search(0); } }
      level.swap(next); }
    printf("; largest depth %d; e_0 has a depth: %s\n", depth, seed ? "yes" : "no"); fflush(stdout); }
  return 0; }
