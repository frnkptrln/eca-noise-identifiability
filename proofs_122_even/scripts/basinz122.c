/* basinz122.c -- the basin Z of the zero state of rule 122 on the ring of n cells (4 <= n <= 126), enumerated
 * backwards with one representative per rotation class, and the test whether a periodic state other than 0 and the
 * checkerboard states lies at Hamming distance 1 from Z.
 *
 * Z is the set of states whose orbit reaches 0: the tree of iterated preimages of 0 (0 itself is its own preimage
 * and is not entered again; its only other preimage is the all-ones state).
 *
 * Rotation classes. F commutes with the rotation sigma, so the preimages of sigma^a y are the rotations by a of the
 * preimages of y. Let y be visited and let p be the least positive integer with sigma^p y = y (p divides n). The
 * preimages of y are permuted by sigma^p; two preimages of y lie in the same rotation class iff they differ by a
 * power of sigma^p (if x and sigma^a x are preimages of y, then sigma^a y = y, so p divides a). The search visits a
 * preimage x of y iff x is the numerically smallest of the states sigma^(ap) x, a = 0, 1, ... . By induction on the
 * depth, every rotation class of Z is visited exactly once: a class [x] at depth d+1 has F[x] = [y'] at depth d,
 * whose visited representative is y = sigma^c y'; sigma^c x is a preimage of y, and exactly one state of its
 * orbit under sigma^p is visited from y.
 *
 * For every visited b and every cell j the state x = b + e_j is tested (all single flips of all rotations of b are
 * rotations of these): x counts as a hit if x is periodic and is none of 0, c_odd, c_even. The flips that give c_odd
 * or c_even are skipped: that CB has no edge into {0} when n + 2 is not a power of two is Proposition 4(b) of
 * PROOF_122_even.md, not a result of this program. A periodic state other
 * than the checkerboard states has no code 010 (Theorem 122:thm:checker), so the periodicity test (Brent) is only
 * run on states without 010.
 *
 * Usage: basinz122 N TESTFLIPS(0|1) [MAXCLASSES [STOP(0|1)]]
 * Output: key=value lines; truncated=1 if more than MAXCLASSES classes were found (MAXCLASSES = 0: no limit).
 * With STOP = 1 the search ends at the first hit (stopped_at_first_hit=1); the counts of classes and states are then
 * those of the part of the basin visited so far. A hit is a certain statement (the witness is printed: a periodic
 * state b + e_j with b in the basin); "no hit" is a statement only if truncated=0.
 * Memory: the recursion stack only.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;

static int n; static u128 MASK, CBO, CBE;
static int divs[64], ndivs = 0;       /* proper divisors of n, ascending */
static inline u128 rotl1(u128 x){ return ((x<<1)|(x>>(n-1))) & MASK; }
static inline u128 rotr1(u128 x){ return ((x>>1)|(x<<(n-1))) & MASK; }
static inline u128 rotl(u128 x, int a){ return ((x<<a)|(x>>(n-a))) & MASK; }   /* 0 < a < n */
static inline u128 step(u128 x){ u128 l = rotl1(x), r = rotr1(x); return (l|r) & ~(l&x&r) & MASK; }
static inline int f122(int a, int b, int c){ return (122 >> (4*a+2*b+c)) & 1; }

static u64 ncls = 0, maxcls = 0, nper_tests = 0, nhits = 0, maxdepth = 0, ntests = 0;
static u128 nstates = 0;
static int truncated = 0, testflips = 1, stopathit = 0, stopped = 0;
static u128 hit_b = 0; static int hit_j = -1;
#define MAXD 4096
static u64 perdepth[MAXD];

static int is_periodic(u128 x){
    u64 power = 1, lam = 1; u128 tort = x, hare = step(x);
    while (tort != hare){ if (power == lam){ tort = hare; power <<= 1; lam = 0; } hare = step(hare); lam++; }
    u128 y = x; for (u64 i = 0; i < lam; i++) y = step(y);
    return y == x;
}
static inline int period_of(u128 y){      /* least p > 0 with sigma^p y = y */
    for (int i = 0; i < ndivs; i++) if (rotl(y, divs[i]) == y) return divs[i];
    return n;
}

static void visit(u128 b, u64 depth);
static int cur_p;   /* period of the state whose preimages are being enumerated (set per call of visit) */

static void pre(u128 y, int p, u128 x, int pos, u64 depth){
    if (truncated) return;
    if (pos == n){
        int x0 = (int)(x & 1), x1 = (int)((x>>1) & 1), xl = (int)((x>>(n-1)) & 1), xl2 = (int)((x>>(n-2)) & 1);
        if (f122(xl2, xl, x0) != (int)((y>>(n-1)) & 1)) return;
        if (f122(xl, x0, x1) != (int)(y & 1)) return;
        if (x == 0) return;
        if (p < n){ u128 z = x; for (int a = p; a < n; a += p){ z = rotl(z, p); if (z < x) return; } }
        visit(x, depth + 1);
        return;
    }
    int a = (int)((x>>(pos-2)) & 1), b = (int)((x>>(pos-1)) & 1), t = (int)((y>>(pos-1)) & 1);
    for (int c = 0; c < 2; c++) if (f122(a, b, c) == t) pre(y, p, x | ((u128)c << pos), pos + 1, depth);
}

static void visit(u128 b, u64 depth){
    if (truncated) return;
    int p = period_of(b);
    ncls++; nstates += (u128)p; if (depth < MAXD) perdepth[depth]++;
    if (depth > maxdepth) maxdepth = depth;
    if (maxcls && ncls > maxcls){ truncated = 1; return; }
    if (testflips) for (int j = 0; j < n; j++){
        u128 x = b ^ ((u128)1 << j);
        ntests++;
        if (x == 0 || x == CBO || x == CBE) continue;
        u128 xl = rotl1(x), xr = rotr1(x);
        if (~xl & x & ~xr & MASK) continue;
        nper_tests++;
        if (is_periodic(x)){ if (!nhits){ hit_b = b; hit_j = j; } nhits++; if (stopathit){ stopped = 1; truncated = 1; return; } }
    }
    for (int s = 0; s < 4; s++) pre(b, p, (u128)s, 2, depth);
    (void)cur_p;
}

static void print128(u128 x){ printf("%016llx%016llx", (unsigned long long)(x>>64), (unsigned long long)x); }
static void printdec(u128 x){ char buf[64]; int k = 0; if (!x) buf[k++] = '0'; while (x){ buf[k++] = (char)('0' + (int)(x % 10)); x /= 10; }
    while (k) putchar(buf[--k]); }

int main(int argc, char **argv){
    if (argc < 3){ fprintf(stderr, "usage: %s N TESTFLIPS [MAXCLASSES]\n", argv[0]); return 1; }
    n = atoi(argv[1]); testflips = atoi(argv[2]); if (argc >= 4) maxcls = strtoull(argv[3], NULL, 10);
    if (argc >= 5) stopathit = atoi(argv[4]);
    if (n < 4 || n > 126){ fprintf(stderr, "n must be 4..126\n"); return 1; }
    MASK = (((u128)1) << n) - 1;
    for (int d = 1; d < n; d++) if (n % d == 0) divs[ndivs++] = d;
    CBO = 0; for (int i = 1; i < n; i += 2) CBO |= (u128)1 << i;
    CBE = CBO ^ MASK; if (n & 1){ CBO = 0; CBE = 0; }
    visit(0, 0);
    if (stopped) truncated = 0;
    printf("rule=122\nn=%d\ntruncated=%d\nstopped_at_first_hit=%d\nrotation_classes_in_basin_of_zero=%llu\nstates_in_basin_of_zero=", n, truncated, stopped, (unsigned long long)ncls);
    printdec(nstates);
    printf("\nmax_depth=%llu\nclasses_per_depth=", (unsigned long long)maxdepth);
    for (u64 d = 0; d <= maxdepth && d < MAXD; d++) printf("%llu%s", (unsigned long long)perdepth[d], d == maxdepth? "" : ",");
    printf("\ntestflips=%d\nsingle_flips_tested=%llu\nperiodicity_tests=%llu\nperiodic_states_outside_P_next_to_basin_of_zero=%llu\n",
           testflips, (unsigned long long)ntests, (unsigned long long)nper_tests, (unsigned long long)nhits);
    if (nhits){ printf("witness_b="); print128(hit_b); printf("\nwitness_j=%d\n", hit_j); }
    printf("no_edge_into_zero=%s\n", !testflips ? "not_tested" : nhits ? "0" : truncated ? "undecided" : "1");
    return 0;
}
