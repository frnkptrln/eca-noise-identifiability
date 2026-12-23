/* basin122.c -- the basin B of the pair P = {{0}, CB} of rule 122 on the ring of n cells (n even, 4 <= n <= 126),
 * enumerated backwards, and the test of the "source criterion" (Theorem 7(d) of PROOF_122_even.md):
 *
 *   is there a periodic state x outside {0} and CB and a cell j with x + e_j in B ?
 *
 * B is the set of states whose orbit ends on {0} or on CB. It is the union of the trees of iterated preimages of the
 * three states 0, c_odd, c_even (each of the three is its own preimage or the preimage of another of the three;
 * the search does not descend into these three again). Every state b of B is visited once (the preimage trees of a
 * map are disjoint below the three roots). For every b in B and every cell j the state b + e_j is tested:
 * it is "periodic outside P" if it is periodic and not one of 0, c_odd, c_even. The flips that give c_odd or c_even
 * are skipped; that CB has no edge into {0} when n + 2 is not a power of two is Proposition 4(b) of the document.
 *
 * Preimages of a state y: all x with f(x_{i-1}, x_i, x_{i+1}) = y_i for every i, by a depth-first search over
 * x_0, x_1, ..., x_{n-1}; for rule 122, f(a,0,c) = a OR c and f(a,1,c) = a XOR c.
 *
 * Usage: basin122 N [MAXSTATES]
 * Output: key=value lines. If MAXSTATES is given and B has more states, the program stops and reports truncated=1.
 * Memory: the recursion stack only.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;

static int n; static u128 MASK, CBO, CBE;
static inline u128 rotl1(u128 x){ return ((x<<1)|(x>>(n-1))) & MASK; }
static inline u128 rotr1(u128 x){ return ((x>>1)|(x<<(n-1))) & MASK; }
static inline u128 step(u128 x){ u128 l = rotl1(x), r = rotr1(x); return (l|r) & ~(l&x&r) & MASK; }
static inline int f122(int a, int b, int c){ return (122 >> (4*a+2*b+c)) & 1; }

static u64 nB = 0, nB0 = 0, nBcb = 0, maxstates = 0, ntests = 0, nhits = 0, nper_tests = 0, maxdepth = 0;
static int truncated = 0, which = 0;
static u128 hit_b = 0; static int hit_j = -1;

static int is_periodic(u128 x){
    /* Brent: a state z of the limit cycle and its period lam; x is periodic iff F^lam(x) = x */
    u64 power = 1, lam = 1; u128 tort = x, hare = step(x);
    while (tort != hare){ if (power == lam){ tort = hare; power <<= 1; lam = 0; } hare = step(hare); lam++; }
    u128 y = x; for (u64 i = 0; i < lam; i++) y = step(y);
    return y == x;
}

static void visit(u128 b, u64 depth);

/* depth-first search for the preimages of y: bits 0..pos-1 of x are chosen */
static void pre(u128 y, u128 x, int pos, u64 depth){
    if (truncated) return;
    if (pos == n){
        int x0 = (int)(x & 1), x1 = (int)((x>>1) & 1), xl = (int)((x>>(n-1)) & 1), xl2 = (int)((x>>(n-2)) & 1);
        if (f122(xl2, xl, x0) != (int)((y>>(n-1)) & 1)) return;
        if (f122(xl, x0, x1) != (int)(y & 1)) return;
        if (x == 0 || x == CBO || x == CBE) return;      /* the three roots are not entered again */
        visit(x, depth + 1);
        return;
    }
    /* choose bit pos (pos >= 2) so that f(x_{pos-2}, x_{pos-1}, x_pos) = y_{pos-1} */
    int a = (int)((x>>(pos-2)) & 1), b = (int)((x>>(pos-1)) & 1), t = (int)((y>>(pos-1)) & 1);
    for (int c = 0; c < 2; c++) if (f122(a, b, c) == t) pre(y, x | ((u128)c << pos), pos + 1, depth);
}

static void visit(u128 b, u64 depth){
    if (truncated) return;
    nB++; if (which == 0) nB0++; else nBcb++;
    if (depth > maxdepth) maxdepth = depth;
    if (maxstates && nB > maxstates){ truncated = 1; return; }
    /* single flips of b */
    u128 l = rotl1(b), r = rotr1(b);
    for (int j = 0; j < n; j++){
        u128 x = b ^ ((u128)1 << j);
        ntests++;
        if (x == 0 || x == CBO || x == CBE) continue;
        /* a periodic state other than the checkerboard states has no code 010 (Theorem 122:thm:checker);
           this cheap test is applied first, the periodicity test only if it passes */
        u128 xl = rotl1(x), xr = rotr1(x);
        if (~xl & x & ~xr & MASK) continue;
        nper_tests++;
        if (is_periodic(x)){ if (!nhits){ hit_b = b; hit_j = j; } nhits++; }
    }
    (void)l; (void)r;
    for (int s = 0; s < 4; s++) pre(b, (u128)s, 2, depth);
}

static void print128(u128 x){ printf("%016llx%016llx", (unsigned long long)(x>>64), (unsigned long long)x); }

int main(int argc, char **argv){
    if (argc < 2){ fprintf(stderr, "usage: %s N [MAXSTATES]\n", argv[0]); return 1; }
    n = atoi(argv[1]); if (argc >= 3) maxstates = strtoull(argv[2], NULL, 10);
    if (n < 4 || n > 126 || (n & 1)){ fprintf(stderr, "n must be even, 4..126\n"); return 1; }
    MASK = (((u128)1) << n) - 1;
    CBO = 0; for (int i = 1; i < n; i += 2) CBO |= (u128)1 << i;
    CBE = CBO ^ MASK;
    which = 0; visit(0, 0);
    which = 1; visit(CBO, 0); visit(CBE, 0);
    printf("rule=122\nn=%d\ntruncated=%d\nbasin_states=%llu\nbasin_of_zero=%llu\nbasin_of_cb=%llu\nmax_depth=%llu\n",
           n, truncated, (unsigned long long)nB, (unsigned long long)nB0, (unsigned long long)nBcb, (unsigned long long)maxdepth);
    printf("single_flips_tested=%llu\nperiodicity_tests=%llu\nperiodic_states_outside_P_next_to_basin=%llu\n",
           (unsigned long long)ntests, (unsigned long long)nper_tests, (unsigned long long)nhits);
    if (nhits){ printf("witness_b="); print128(hit_b); printf("\nwitness_j=%d\n", hit_j); }
    printf("pair_is_source=%d\n", (!truncated && nhits == 0) ? 1 : 0);
    return 0;
}
