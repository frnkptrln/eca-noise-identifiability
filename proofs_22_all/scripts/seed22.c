/* seed22.c -- rule 22 on the ring of n cells: the orbit of a state with a single one (the seed orbit).
 * For every n of the range: does the orbit reach the zero state, the time of the first zero state or, if it does
 * not reach it, the transient mu and the period lambda of the orbit (Brent's algorithm), and the codes that occur
 * on the cycle on which the orbit ends.
 *
 * Usage: seed22 NMIN NMAX STEP BUDGET [RESIDUE MODULUS]
 *   n runs from NMIN to NMAX in steps of STEP; if RESIDUE and MODULUS are given only n = RESIDUE (mod MODULUS).
 *   BUDGET = largest number of steps of the first phase of Brent's algorithm (hare steps); if it is exhausted the
 *   line says undecided.
 * Output: one line per n:  n returns time_or_mu lambda codes_on_cycle steps
 *   returns = 1 (reaches zero; third column = first time with the zero state, lambda = 1, codes = 0),
 *             0 (does not; third column = mu, the first time at which the state is periodic),
 *            -1 (undecided within the budget).
 *   codes_on_cycle = the codes v = 4a+2b+c that occur in the states of the cycle, as digits.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define MAXW 64
static int n, W; static uint64_t TOP;
typedef struct { uint64_t w[MAXW]; } st;
static inline void step(const st *x, st *y){
    uint64_t hi = (x->w[W-1] >> ((n-1) & 63)) & 1ULL;   /* bit n-1 */
    uint64_t lo = x->w[0] & 1ULL;                       /* bit 0 */
    for (int k = 0; k < W; k++){
        uint64_t l = (x->w[k] << 1) | (k? (x->w[k-1] >> 63) : hi);
        uint64_t r = (x->w[k] >> 1) | ((k+1 < W)? (x->w[k+1] << 63) : 0);
        if (k == W-1){ r |= lo << ((n-1) & 63); }
        uint64_t v = x->w[k];
        y->w[k] = (l ^ v ^ r) & ~(l & v & r);
    }
    y->w[W-1] &= TOP;
}
static inline int eq(const st *a, const st *b){ for (int k = 0; k < W; k++) if (a->w[k] != b->w[k]) return 0; return 1; }
static inline int iszero(const st *a){ for (int k = 0; k < W; k++) if (a->w[k]) return 0; return 1; }
static int codes_of(const st *x){
    int c = 0;
    for (int i = 0; i < n; i++){
        int a = (x->w[((i+n-1)%n) >> 6] >> (((i+n-1)%n) & 63)) & 1, b = (x->w[i >> 6] >> (i & 63)) & 1, d = (x->w[((i+1)%n) >> 6] >> (((i+1)%n) & 63)) & 1;
        c |= 1 << (4*a + 2*b + d);
    }
    return c;
}
int main(int argc, char **argv){
    if (argc < 5){ fprintf(stderr, "usage: %s NMIN NMAX STEP BUDGET [RESIDUE MODULUS]\n", argv[0]); return 1; }
    int nmin = atoi(argv[1]), nmax = atoi(argv[2]), dn = atoi(argv[3]); unsigned long long budget = strtoull(argv[4], NULL, 10);
    int res = -1, mod = 1; if (argc > 6){ res = atoi(argv[5]); mod = atoi(argv[6]); }
    printf("# n returns time_or_mu lambda codes_on_cycle steps\n");
    for (n = nmin; n <= nmax; n += dn){
        if (res >= 0 && n % mod != res) continue;
        if (n < 3 || n > 64*MAXW){ fprintf(stderr, "n out of range\n"); return 1; }
        W = (n + 63) / 64; TOP = (n & 63)? ((1ULL << (n & 63)) - 1ULL) : ~0ULL;
        st x0; memset(&x0, 0, sizeof x0); x0.w[0] = 1ULL;
        st tort = x0, hare, tmp; step(&x0, &hare);
        unsigned long long power = 1, lam = 1, steps = 1; int decided = 1;
        while (!eq(&tort, &hare)){
            if (power == lam){ tort = hare; power <<= 1; lam = 0; }
            step(&hare, &tmp); hare = tmp; lam++; steps++;
            if (steps > budget){ decided = 0; break; }
        }
        if (!decided){ printf("%d -1 -1 -1 - %llu\n", n, steps); fflush(stdout); continue; }
        /* mu: two pointers at distance lam */
        st a = x0, b = x0; for (unsigned long long i = 0; i < lam; i++){ step(&b, &tmp); b = tmp; }
        unsigned long long mu = 0; while (!eq(&a, &b)){ step(&a, &tmp); a = tmp; step(&b, &tmp); b = tmp; mu++; }
        if (iszero(&a)){ printf("%d 1 %llu 1 0 %llu\n", n, mu, steps); fflush(stdout); continue; }
        int cm = 0; st c = a; for (unsigned long long i = 0; i < lam; i++){ cm |= codes_of(&c); step(&c, &tmp); c = tmp; if (cm == 255) break; }
        printf("%d 0 %llu %llu ", n, mu, lam); for (int v = 0; v < 8; v++) if ((cm >> v) & 1) printf("%d", v); printf(" %llu\n", steps); fflush(stdout);
    }
    return 0;
}
