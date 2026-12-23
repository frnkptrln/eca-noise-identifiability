/* sample122.c -- a sampled test for rule 122 on the ring of n cells (4 <= n <= 62): cycles found from random start
 * states, and whether a single flip of a state of the cycle leads to the zero state.
 *
 * For each of SAMPLES pseudo-random start states (xorshift64*, seed SEED) the orbit is followed to its cycle C
 * (Brent's search, at most 2^26 steps; a start for which the search does not end is counted under "search_not_ended").
 * Cycles are identified by the smallest rotation over the first MAXSTATES states of the cycle, counted from the state
 * at which the cycle search stopped (over the whole cycle, if it has at most MAXSTATES states). So a rotation class
 * of a longer cycle could be counted twice. In the stored sample at n = 62 it is not: an exact count gives 341
 * classes as well (VERIFICATION_122_even.md, finding V8). For a cycle other than {0}, the program goes through at most MAXSTATES states y of the cycle and
 * all cells j and follows the orbit of y + e_j for at most 64 n steps; it records whether the all-ones state (whose
 * image is the zero state) is met. "edge found" is therefore certain; "no edge found" is not a proof that there is
 * none when the cycle has more than MAXSTATES states or an orbit needs more than 64 n steps.
 *
 * Usage: sample122 N SAMPLES SEED [MAXSTATES]
 * Output: key=value lines.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int n; static u64 MASK;
static inline u64 rotl1(u64 x){ return ((x<<1)|(x>>(n-1))) & MASK; }
static inline u64 rotr1(u64 x){ return ((x>>1)|(x<<(n-1))) & MASK; }
static inline u64 step(u64 x){ u64 l = rotl1(x), r = rotr1(x); return (l|r) & ~(l&x&r) & MASK; }
static u64 rs;
static inline u64 rnd(void){ rs ^= rs >> 12; rs ^= rs << 25; rs ^= rs >> 27; return rs * 2685821657736338717ULL; }
static inline u64 canon(u64 x){ u64 c = x, y = x; for (int a = 1; a < n; a++){ y = rotl1(y); if (y < c) c = y; } return c; }

int main(int argc, char **argv){
    if (argc < 4){ fprintf(stderr, "usage: %s N SAMPLES SEED [MAXSTATES]\n", argv[0]); return 1; }
    n = atoi(argv[1]); long samples = atol(argv[2]); rs = strtoull(argv[3], NULL, 10) * 0x9E3779B97F4A7C15ULL + 1;
    u64 maxstates = argc >= 5 ? strtoull(argv[4], NULL, 10) : 4096;
    if (n < 4 || n > 62){ fprintf(stderr, "n out of range\n"); return 1; }
    MASK = (1ull << n) - 1;
    u64 *keys = malloc(samples * sizeof(u64)); long nkeys = 0;
    long zero_hits = 0, notended = 0, with_edge = 0, without_edge = 0, truncated_cycles = 0; u64 maxper = 0, kink_hist[64] = {0};
    for (long s = 0; s < samples; s++){
        u64 x = rnd() & MASK;
        u64 power = 1, lam = 1, total = 0, tort = x, hare = step(x); int ok = 1;
        while (tort != hare){ if (power == lam){ tort = hare; power <<= 1; lam = 0; } hare = step(hare); lam++; if (++total > (1ull<<26)){ ok = 0; break; } }
        if (!ok){ notended++; continue; }
        u64 z = hare;
        if (z == 0){ zero_hits++; continue; }
        /* key of the cycle: smallest canonical form over (at most maxstates of) its states */
        u64 key = canon(z), y = step(z), per = 1;
        while (y != z && per < (1ull<<22)){ if (per < maxstates){ u64 c = canon(y); if (c < key) key = c; } y = step(y); per++; }
        if (per > maxper) maxper = per;
        int dup = 0; for (long q = 0; q < nkeys; q++) if (keys[q] == key){ dup = 1; break; }
        if (dup) continue;
        keys[nkeys++] = key;
        /* number of odd runs of z */
        { u64 b = z ^ rotr1(z); int k = 0, len = 0, first = -1, i0 = -1;
          for (int i = 0; i < n; i++) if ((b >> i) & 1){ i0 = i; break; }
          if (i0 >= 0){ for (int q = 1; q <= n; q++){ int i = (i0 + q) % n; len++; if ((b >> i) & 1){ if (len & 1) k++; len = 0; } } }
          (void)first; kink_hist[k < 63 ? k : 63]++; }
        int found = 0; u64 cnt = 0; y = z;
        do {
            for (int j = 0; j < n && !found; j++){
                u64 w = y ^ (1ull << j);
                for (int t = 0; t < 64*n; t++){ if (w == MASK){ found = 1; break; } if (w == 0) break; w = step(w); }
            }
            y = step(y); cnt++;
        } while (!found && y != z && cnt < maxstates);
        if (found) with_edge++; else { without_edge++; if (y != z) truncated_cycles++; }
    }
    printf("rule=122\nn=%d\nsamples=%ld\nstarts_ending_on_zero=%ld\nsearch_not_ended=%ld\ndistinct_rotation_classes_of_cycles_other_than_zero=%ld\n",
           n, samples, zero_hits, notended, nkeys);
    printf("classes_with_an_edge_into_zero_found=%ld\nclasses_without_such_an_edge_found=%ld\nof_these_not_searched_completely=%ld\nlargest_period_met=%llu\n",
           with_edge, without_edge, truncated_cycles, (unsigned long long)maxper);
    printf("classes_by_number_of_odd_runs=");
    for (int k = 0; k < 64; k++) if (kink_hist[k]) printf("%d:%llu ", k, (unsigned long long)kink_hist[k]);
    printf("\n");
    return 0;
}
