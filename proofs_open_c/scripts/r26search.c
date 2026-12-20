/* r26search.c -- rule 26 on an even ring of n <= 64 cells: search for one-flip moves from cycles of the
 * closed-class candidates (domain cycles, cycles contained in E u O, the zero state) into cycles that contain
 * the code 111.  Every hit is a certificate: a periodic start state y, a cell j, and the cycle on which the
 * orbit of y + e_j ends (period, chi, whether it contains 111), which can be replayed by any simulator.
 *
 * Notation of paper/ring_size_paper.tex, Section sec:26: cell i = bit i; (Fx)_i = f(x_{i-1},x_i,x_{i+1}),
 * f = 1 exactly on 001, 011, 100.  chi(x) = number of cyclically consecutive pairs of ones of different parity.
 *
 * Usage: r26search N MODE [ARGS]
 *   MODE seed2            all states F^t(e_0) + e_j  (t = 0 .. until the orbit of e_0 is periodic + its period, all j)
 *   MODE dom2 FMAX        all domain states with two domains, source of the first at cell 0, at most FMAX ones on
 *                         free cells; every cell flipped
 *   MODE domrand K SEED   K random domain states (random number of domains, random lengths, random free cells);
 *                         every cell flipped
 *   MODE eorand K SEED    K random periodic states contained in E u O (F^T of a random state of E, T a multiple of
 *                         n/2 large enough); every cell flipped
 * Output: one line per distinct cycle containing 111 that was reached (canonical rep = least state over the cycle
 * and all rotations), with the first certificate found; then a summary line.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int n; static uint64_t MASK;
static inline uint64_t rotl1(uint64_t x){ return ((x<<1)|(x>>(n-1))) & MASK; }   /* bit i <- x_{i-1} */
static inline uint64_t rotr1(uint64_t x){ return ((x>>1)|(x<<(n-1))) & MASK; }   /* bit i <- x_{i+1} */
static inline uint64_t F(uint64_t x){
    uint64_t l = rotl1(x), r = rotr1(x);
    return ((~l & r) | (l & ~x & ~r)) & MASK;      /* 001, 011 (a=0,c=1) and 100 */
}
static inline int has111(uint64_t x){ return (x & rotl1(x) & rotr1(x)) != 0; }
static inline uint64_t rotk(uint64_t x, int k){ k %= n; if (!k) return x; return ((x<<k)|(x>>(n-k))) & MASK; }
static int chi(uint64_t x){
    int first = -1, prev = -1, c = 0;
    for (int i = 0; i < n; i++) if ((x>>i)&1){ if (first < 0) first = i; else if (((i - prev)&1)) c++; prev = i; }
    if (first < 0 || prev == first) return 0;
    if (((first + n - prev)&1)) c++;
    return c;
}
static uint64_t canon_state(uint64_t x){ uint64_t b = x; for (int k = 1; k < n; k++){ uint64_t y = rotk(x,k); if (y < b) b = y; } return b; }

/* follow the orbit of x to its cycle; returns 1 if found within maxsteps; *entry = a state on the cycle */
static int find_cycle(uint64_t x, uint64_t maxsteps, uint64_t *entry, uint64_t *period){
    /* Brent */
    uint64_t power = 1, lam = 1, tort = x, hare = F(x), steps = 1;
    while (tort != hare){
        if (power == lam){ tort = hare; power <<= 1; lam = 0; }
        hare = F(hare); lam++; steps++;
        if (steps > maxsteps) return 0;
    }
    *period = lam; *entry = hare; return 1;
}
typedef struct { uint64_t canon, period, start, flipped; int j, chi, has; } hit_t;
static hit_t *hits; static int nhits = 0, caphits = 0;
static uint64_t n_orbits = 0, n_undet = 0, n_111 = 0;

static void examine(uint64_t start, int j, uint64_t maxsteps){
    uint64_t z = start ^ (1ull<<j), e, p;
    n_orbits++;
    if (!find_cycle(z, maxsteps, &e, &p)){ n_undet++; return; }
    int h = 0; uint64_t c = e, best = ~0ull;
    for (uint64_t s = 0; s < p; s++){ if (has111(c)) h = 1; c = F(c); }
    if (!h) return;
    n_111++;
    c = e; for (uint64_t s = 0; s < p; s++){ uint64_t cs = canon_state(c); if (cs < best) best = cs; c = F(c); }
    for (int k = 0; k < nhits; k++) if (hits[k].canon == best) return;
    if (nhits == caphits){ caphits = caphits? 2*caphits : 64; hits = realloc(hits, caphits*sizeof(hit_t)); }
    hits[nhits].canon = best; hits[nhits].period = p; hits[nhits].start = start; hits[nhits].j = j;
    hits[nhits].flipped = z; hits[nhits].chi = chi(e); hits[nhits].has = 1; nhits++;
    printf("HIT canon=%016llx period=%llu chi=%d start=%016llx cell=%d\n", (unsigned long long)best,
           (unsigned long long)p, chi(e), (unsigned long long)start, j);
    fflush(stdout);
}
/* is x a domain state (Lemma 26:lem:domain(a)): ones on both parity classes, and no adjacent ones (j, j+1) such
   that the one preceding j in cyclic order is at odd distance from j */
static int is_domain(uint64_t x){
    uint64_t ev = 0, od = 0; for (int i = 0; i < n; i++) if ((x>>i)&1){ if (i&1) od = 1; else ev = 1; }
    if (!ev || !od) return 0;
    for (int jj = 0; jj < n; jj++){
        int j1 = (jj+1)%n;
        if (((x>>jj)&1) && ((x>>j1)&1)){
            int p = jj; do { p = (p - 1 + n) % n; } while (!((x>>p)&1));
            int d = (jj - p + n) % n; if (d == 0) d = n;
            if (d & 1) return 0;
        }
    }
    return 1;
}
static uint64_t rng_s;
static inline uint64_t rnd(void){ rng_s ^= rng_s << 13; rng_s ^= rng_s >> 7; rng_s ^= rng_s << 17; return rng_s; }

int main(int argc, char **argv){
    if (argc < 3){ fprintf(stderr, "usage\n"); return 1; }
    n = atoi(argv[1]); MASK = (n == 64)? ~0ull : ((1ull<<n) - 1);
    const char *mode = argv[2];
    uint64_t maxsteps = 4000000ull;
    if (!strcmp(mode, "seed2")){
        /* orbit of e_0 until periodic */
        uint64_t e, p; uint64_t x = 1ull; find_cycle(x, maxsteps, &e, &p);
        /* length of the transient: step until we hit the cycle */
        uint64_t T = 0, y = x;
        { /* mark cycle membership by walking p steps from e for each candidate (p small for rule 90 orbits) */
          for (T = 0; T < 4*(uint64_t)n*n + p + 10; T++){
              uint64_t c = e; int on = 0; for (uint64_t s = 0; s < p; s++){ if (c == y){ on = 1; break; } c = F(c); }
              if (on) break; y = F(y);
          }
        }
        uint64_t tmax = T + p; y = x;
        for (uint64_t t = 0; t < tmax; t++){ for (int j = 0; j < n; j++) examine(y, j, maxsteps); y = F(y); }
        printf("SUMMARY mode=seed2 n=%d transient=%llu period=%llu orbits=%llu undetermined=%llu ends_on_111=%llu distinct_111_cycles=%d\n",
               n, (unsigned long long)T, (unsigned long long)p, (unsigned long long)n_orbits, (unsigned long long)n_undet,
               (unsigned long long)n_111, nhits);
    } else if (!strcmp(mode, "dom2")){
        int fmax = atoi(argv[3]); uint64_t ndom = 0, notdom = 0;
        for (int d1 = 3; d1 <= n - 3; d1 += 2){
            /* sources 0 and d1; free cells: 2,4,..,d1-1 and d1+2, ..., n-1 (same parity as d1) */
            int fc[64], nf = 0;
            for (int c = 2; c <= d1 - 1; c += 2) fc[nf++] = c;
            for (int c = d1 + 2; c <= n - 1; c += 2) fc[nf++] = c;
            uint64_t base = 1ull | (1ull << d1);
            /* subsets of free cells of size <= fmax */
            int idx[8];
            for (int k = 0; k <= fmax; k++){
                for (int a = 0; a < k; a++) idx[a] = a;
                while (1){
                    uint64_t x = base; for (int a = 0; a < k; a++) x |= 1ull << fc[idx[a]];
                    if (is_domain(x)){ ndom++; for (int j = 0; j < n; j++) examine(x, j, maxsteps); } else notdom++;
                    int a = k - 1; while (a >= 0 && idx[a] == nf - k + a) a--;
                    if (a < 0) break;
                    idx[a]++; for (int b = a+1; b < k; b++) idx[b] = idx[b-1] + 1;
                }
            }
        }
        printf("SUMMARY mode=dom2 n=%d fmax=%d domain_states=%llu not_domain=%llu orbits=%llu undetermined=%llu ends_on_111=%llu distinct_111_cycles=%d\n",
               n, fmax, (unsigned long long)ndom, (unsigned long long)notdom, (unsigned long long)n_orbits,
               (unsigned long long)n_undet, (unsigned long long)n_111, nhits);
    } else if (!strcmp(mode, "domrand")){
        long K = atol(argv[3]); rng_s = strtoull(argv[4], 0, 10) * 2654435761ull + 12345; uint64_t ndom = 0;
        for (long it = 0; it < K; it++){
            /* random number of domains 2g, 1 <= g <= n/6, random odd lengths >= 3 summing to n */
            int gmax = n / 6; if (gmax < 1) continue;
            int g = 1 + (int)(rnd() % gmax);
            int len[64]; int rest = n - 6*g; /* distribute rest (even) in steps of 2 */
            for (int a = 0; a < 2*g; a++) len[a] = 3;
            while (rest > 0){ len[rnd() % (2*g)] += 2; rest -= 2; }
            uint64_t x = 0; int s = 0;
            for (int a = 0; a < 2*g; a++){
                x |= 1ull << s;
                for (int c = s + 2; c <= s + len[a] - 1; c += 2) if (rnd() & 1) x |= 1ull << c;
                s += len[a];
            }
            x = rotk(x, (int)(rnd() % n));
            if (!is_domain(x)){ printf("ERROR not a domain state %016llx\n", (unsigned long long)x); return 1; }
            ndom++;
            for (int j = 0; j < n; j++) examine(x, j, maxsteps);
        }
        printf("SUMMARY mode=domrand n=%d samples=%llu orbits=%llu undetermined=%llu ends_on_111=%llu distinct_111_cycles=%d\n",
               n, (unsigned long long)ndom, (unsigned long long)n_orbits, (unsigned long long)n_undet,
               (unsigned long long)n_111, nhits);
    } else if (!strcmp(mode, "randstates")){
        /* K random states (each bit 1 with probability DENS/16); the cycle each orbit ends on; prints the chi
           spectrum of the cycles reached, separately for cycles with and without 111 */
        long K = atol(argv[3]); rng_s = strtoull(argv[4], 0, 10) * 2654435761ull + 99; int dens = argc > 5 ? atoi(argv[5]) : 8;
        long c111[65] = {0}, cno[65] = {0}; uint64_t und = 0;
        for (long it = 0; it < K; it++){
            uint64_t x = 0;
            for (int i = 0; i < n; i++) if ((int)(rnd() % 16) < dens) x |= 1ull << i;
            uint64_t e, p; if (!find_cycle(x, maxsteps, &e, &p)){ und++; continue; }
            int h = 0; uint64_t c = e; for (uint64_t s = 0; s < p; s++){ if (has111(c)) h = 1; c = F(c); }
            int ch = chi(e); if (h) c111[ch]++; else cno[ch]++;
        }
        printf("SUMMARY mode=randstates n=%d samples=%ld dens=%d/16 undetermined=%llu\n", n, K, dens, (unsigned long long)und);
        printf("chi: with111 / without111\n");
        for (int ch = 0; ch <= n; ch++) if (c111[ch] || cno[ch]) printf("  chi=%d %ld %ld\n", ch, c111[ch], cno[ch]);
    } else if (!strcmp(mode, "eorand")){
        long K = atol(argv[3]); rng_s = strtoull(argv[4], 0, 10) * 2654435761ull + 777; uint64_t nper = 0;
        uint64_t EV = 0; for (int i = 0; i < n; i += 2) EV |= 1ull << i;
        for (long it = 0; it < K; it++){
            uint64_t x = rnd() & EV;
            for (int t = 0; t < 8*n; t++) x = F(x);          /* lands on a periodic state of E u O (rule 90 there) */
            uint64_t e, p; if (!find_cycle(x, maxsteps, &e, &p)) continue;
            /* make sure x is on its cycle */
            uint64_t c = e; int on = 0; for (uint64_t s = 0; s < p; s++){ if (c == x){ on = 1; break; } c = F(c); }
            if (!on){ printf("ERROR not periodic\n"); return 1; }
            nper++;
            for (int j = 0; j < n; j++) examine(x, j, maxsteps);
        }
        printf("SUMMARY mode=eorand n=%d samples=%llu orbits=%llu undetermined=%llu ends_on_111=%llu distinct_111_cycles=%d\n",
               n, (unsigned long long)nper, (unsigned long long)n_orbits, (unsigned long long)n_undet,
               (unsigned long long)n_111, nhits);
    }
    return 0;
}
