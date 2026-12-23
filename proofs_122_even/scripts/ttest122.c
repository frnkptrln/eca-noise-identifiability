/* ttest122.c -- tests of Theorem 2 (the orbit of T = e_{-1} + e_0 + e_1 under rule 122 on the ring of n = 2m cells
 * is the doubled rule-90 orbit of a single seed on the ring of n + 2 cells) and of its corollaries, for every even n
 * with NMIN <= n <= NMAX <= 122 (the test of Lemma R3 needs a ring of n + 6 <= 128 cells in one machine word).
 *
 * For every n one output line with the columns
 *   n        ring size
 *   a        the exponent of 2 in n + 2
 *   TR       1 if F^t(T) equals the doubled image of A_t = L^(t+1) e_0 (L = rule 90 on n + 2 cells) for t = 0..8n
 *   DT       1 if F^(m-1)(D_n) = F^(m-1)(T), where D_n = c_odd + e_0 is the checkerboard with one defect
 *   R3       1 if F^t(D_n) agrees with the formula of Lemma R3 (PROOF_154.md) for t = 0..m-1
 *   found    1 if the cycle of the orbit of T was found within the step limit (2^24 steps of Brent's search)
 *   mu       the number of steps before the orbit of T becomes periodic (if found), else -1
 *   mu_thm   the value of Corollary 3: 0 if 4 | n, else 2^(a-1) - 1
 *   lambda   the period of the cycle Omega (if found), else -1
 *   zero     1 if the orbit of T reaches the zero state (decided if found; otherwise -1)
 *   zero_thm 1 if n + 2 is a power of two
 *   codes    the codes that occur in the states F^t(T), mu_thm <= t <= mu_thm + 8n (all of them periodic states by
 *            Corollary 3), as digits v = 4a+2b+c
 *   mid      1 if the state F^t(T) at t = 2^(a+1) - 3 has the code 101 at the cell 0 (used in Proposition 5; -1 if 4 | n)
 * Conventions: cell i is bit i; (Fx)_i = f(x_{i-1}, x_i, x_{i+1}).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;

static int n, N2; static u128 MASK, MASK2;
static inline u128 rotl1(u128 x){ return ((x<<1)|(x>>(n-1))) & MASK; }
static inline u128 rotr1(u128 x){ return ((x>>1)|(x<<(n-1))) & MASK; }
static inline u128 step(u128 x){ u128 l = rotl1(x), r = rotr1(x); return (l|r) & ~(l&x&r) & MASK; }
static inline u128 step90(u128 a){ return (((a<<1)|(a>>(N2-1))) ^ ((a>>1)|(a<<(N2-1)))) & MASK2; }   /* on n+2 cells */
static inline int bit(u128 x, int i, int len){ i %= len; if (i < 0) i += len; return (int)((x >> i) & 1); }
static int codes_of(u128 x){
    u128 l = rotl1(x), r = rotr1(x); int c = 0;
    for (int v = 0; v < 8; v++){ u128 t = ((v&4)? l : ~l) & ((v&2)? x : ~x) & ((v&1)? r : ~r) & MASK; if (t) c |= 1<<v; }
    return c;
}
/* the doubled image of a (a state on n+2 cells) at time t: Y_j = a(|j|) if |j| = t+1 (mod 2), a(|j|+1) otherwise */
static u128 doubled(u128 a, int t){
    int m = n/2; u128 y = 0;
    for (int j = -m+1; j <= m; j++){
        int aj = j < 0 ? -j : j;
        int v = ((aj - (t+1)) % 2 == 0) ? bit(a, aj, N2) : bit(a, aj+1, N2);
        if (v) y |= (u128)1 << ((j + n) % n);
    }
    return y;
}

int main(int argc, char **argv){
    int nmin = argc > 1 ? atoi(argv[1]) : 4, nmax = argc > 2 ? atoi(argv[2]) : 122;
    if (nmin < 4 || nmax > 122){ fprintf(stderr, "range 4..122\n"); return 1; }
    printf("n a TR DT R3 found mu mu_thm lambda zero zero_thm codes mid\n");
    for (n = nmin + (nmin & 1); n <= nmax; n += 2){
        int m = n/2; N2 = n + 2;
        MASK = (((u128)1) << n) - 1; MASK2 = (((u128)1) << N2) - 1;
        int a = 0; while (((n+2) >> a) % 2 == 0) a++;
        u128 T = ((u128)1) | ((u128)1 << 1) | ((u128)1 << (n-1));
        /* TR */
        int TR = 1; u128 x = T, A = (((u128)1 << 1) | ((u128)1 << (N2-1)));   /* A_0 = L e_0 */
        for (int t = 0; t <= 8*n; t++){ if (x != doubled(A, t)){ TR = 0; break; } x = step(x); A = step90(A); }
        /* DT and R3: D_n = c_odd + e_0; rows of rule 90 on Z (no wrap for t+1 <= m <= 62 < 128 cells: computed on a
           ring of 2m+6 cells, on which the seed has not wrapped at time m) */
        u128 D = 1; for (int i = 1; i < n; i += 2) D |= (u128)1 << i;
        int DT, R3 = 1;
        { u128 d = D, tt = T; int W = 2*m + 6; u128 MW = (W == 128) ? ~(u128)0 : ((((u128)1) << W) - 1);
          u128 R = 1;   /* R_0 on W cells, centre at cell 0 */
          for (int t = 0; t <= m-1; t++){
              /* R := R_(t+1) */
              R = (((R<<1)|(R>>(W-1))) ^ ((R>>1)|(R<<(W-1)))) & MW;
              for (int j = -m+1; j <= m; j++){
                  int aj = j < 0 ? -j : j, want;
                  if ((aj - (t+1)) % 2 == 0) want = (aj <= t+1) ? bit(R, aj, W) : 1; else want = bit(R, aj+1, W);
                  if (bit(d, j, n) != want) R3 = 0;
              }
              if (t < m-1){ d = step(d); tt = step(tt); }
          }
          DT = (d == tt); }
        /* Brent on T */
        u64 limit = 1ull << 24, power = 1, lam = 1, total = 0; u128 tort = T, hare = step(T); int found = 1;
        while (tort != hare){ if (power == lam){ tort = hare; power <<= 1; lam = 0; } hare = step(hare); lam++; if (++total > limit){ found = 0; break; } }
        long long mu = -1, lambda = -1; int zero = -1;
        if (found){
            lambda = (long long)lam; u128 p = T, q = T; for (u64 i = 0; i < lam; i++) q = step(q);
            mu = 0; while (p != q){ p = step(p); q = step(q); mu++; }
            zero = (p == 0);
        }
        long long mu_thm = (n % 4 == 0) ? 0 : ((1LL << (a-1)) - 1);
        int zero_thm = ((n+2) & (n+1)) == 0;
        int codes = 0; x = T; for (long long t = 0; t < mu_thm; t++) x = step(x);
        for (int t = 0; t <= 8*n; t++){ codes |= codes_of(x); x = step(x); }
        int mid = -1;
        if (n % 4 != 0 && !zero_thm){ x = T; long long tm = (1LL << (a+1)) - 3; for (long long t = 0; t < tm; t++) x = step(x);
            mid = (bit(x, 0, n) == 0 && bit(x, 1, n) == 1 && bit(x, -1, n) == 1); }
        printf("%d %d %d %d %d %d %lld %lld %lld %d %d ", n, a, TR, DT, R3, found, mu, mu_thm, lambda, zero, zero_thm);
        for (int v = 0; v < 8; v++) if (codes & (1<<v)) printf("%d", v);
        printf(" %d\n", mid);
    }
    return 0;
}
