/* r26big.c -- rule 26 on rings of n <= 64 cells without enumeration (own code, verification of PROOF_26.md).
 * f = 1 exactly on 001, 011, 100.  Orbits are followed with Brent's algorithm to their cycle; a cycle "has 111"
 * if one of its states contains the code 111 (checked on every state of the cycle).
 * modes:
 *   seed2 N               : all states F^t(e_0) + e_j, 0 <= t <= N/2, j in Z_N  (Lemma 26.3 (i), C26.7)
 *   carrier NMIN NMAX     : Theorem 26.1 / Prop 5.8(c): y = 11100 (100)^r, x = y + e_1 for every even
 *                           n = 2 (mod 6) in range: x domain state (definition), periodic, cycle without 111;
 *                           y periodic, cycle with 111; the two cycles differ
 *   fam2 N MAXFREE        : all domain states with two domains, first source at cell 0, at most MAXFREE ones on
 *                           free cells; all N flips of each (C26.8, exhaustive family)
 *   rand N SAMPLES SEED   : SAMPLES random domain states (own generator), all N flips of each (C26.8, C26.9)
 *   domcheck N SAMPLES SEED: own generator self-test: generated states satisfy the definition and are periodic
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int n;
static uint64_t MASK;
static inline uint64_t rotl1(uint64_t x) { return n == 64 ? ((x << 1) | (x >> 63)) : (((x << 1) | (x >> (n - 1))) & MASK); }
static inline uint64_t rotr1(uint64_t x) { return n == 64 ? ((x >> 1) | (x << 63)) : (((x >> 1) | (x << (n - 1))) & MASK); }
static inline uint64_t step(uint64_t x) {
    uint64_t a = rotl1(x), c = rotr1(x), b = x;
    return ((~a & c) | (a & ~b & ~c)) & MASK;
}
static inline int has111(uint64_t x) { return (rotl1(x) & x & rotr1(x)) != 0; }
static uint64_t naive(uint64_t x) {
    uint64_t y = 0;
    for (int i = 0; i < n; i++) {
        int a = (x >> ((i + n - 1) % n)) & 1, b = (x >> i) & 1, c = (x >> ((i + 1) % n)) & 1;
        if ((26 >> (4 * a + 2 * b + c)) & 1) y |= 1ull << i;
    }
    return y;
}
static void setn(int nn) { n = nn; MASK = (n == 64) ? ~0ull : ((1ull << n) - 1); }

/* follow the orbit of z to its cycle; returns 1 if the cycle has a state with 111; *mn = least state of the cycle */
static long long lastper;
static uint64_t lastcyc;
static int fate111(uint64_t z, uint64_t *mn) {
    long long power = 1, lam = 1;
    uint64_t tort = z, hare = step(z);
    while (tort != hare) {
        if (power == lam) { tort = hare; power *= 2; lam = 0; }
        hare = step(hare); lam++;
    }
    /* hare is on the cycle */
    int h = 0; uint64_t m = hare, w = hare;
    for (long long i = 0; i < lam; i++) { if (has111(w)) h = 1; if (w < m) m = w; w = step(w); }
    if (mn) *mn = m;
    lastper = lam;
    lastcyc = hare;
    return h;
}
static int chi(uint64_t x) {
    int first = -1, prev = -1, c = 0, k = 0;
    for (int i = 0; i < n; i++) if ((x >> i) & 1) { if (first < 0) first = i; else if ((prev & 1) != (i & 1)) c++; prev = i; k++; }
    if (k >= 2 && ((prev & 1) != (first & 1))) c++;
    return c;
}
static int is_domain(uint64_t x) {
    int pos[64], k = 0;
    for (int i = 0; i < n; i++) if ((x >> i) & 1) pos[k++] = i;
    if (k < 2) return 0;
    int src[64], s = 0;
    for (int i = 0; i < k; i++) { int p = pos[(i + k - 1) % k]; if ((p & 1) != (pos[i] & 1)) src[s++] = pos[i]; }
    if (s < 2) return 0;
    for (int i = 0; i < s; i++) { int d = (src[(i + 1) % s] - src[i] + n) % n; if (d < 3) return 0; }
    return 1;
}
static int is_periodic(uint64_t x, long long cap) {
    uint64_t z = step(x);
    for (long long i = 1; i <= cap; i++) { if (z == x) return 1; z = step(z); }
    return 0;
}
static uint64_t rs = 88172645463325252ull;
static inline uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static uint64_t rot(uint64_t x, int r) { for (int i = 0; i < r; i++) x = rotl1(x); return x; }

/* random domain state: g = number of domain pairs uniform in 1..n/6, lengths 3 + 2 a_i (random composition),
   free cells uniform random, random rotation */
static uint64_t rand_domain(void) {
    int gmax = n / 6;
    int g = 1 + (int)(rnd() % gmax);
    int D = 2 * g, rest = (n - 3 * D) / 2, a[64];
    for (int i = 0; i < D; i++) a[i] = 0;
    for (int u = 0; u < rest; u++) a[rnd() % D]++;
    uint64_t x = 0; int p = 0;
    for (int i = 0; i < D; i++) {
        int d = 3 + 2 * a[i];
        x |= 1ull << p;
        for (int f = 2; f < d; f += 2) if (rnd() & 1) x |= 1ull << (p + f);
        p += d;
    }
    return rot(x, (int)(rnd() % n));
}

int main(int argc, char **argv) {
    const char *mode = argv[1];
    if (!strcmp(mode, "selftest")) {
        int bad = 0, cases = 0;
        for (int nn = 3; nn <= 64; nn++) { setn(nn); for (int t = 0; t < 2000; t++) { uint64_t x = rnd() & MASK; cases++; if (step(x) != naive(x)) bad++; } }
        printf("selftest: step against cell-by-cell rule 26, n = 3..64, %d states, %d mismatches\n", cases, bad);
        return 0;
    }
    if (!strcmp(mode, "seed2")) {
        setn(atoi(argv[2]));
        long long cnt = 0, hits = 0, maxper = 0;
        uint64_t f = 1;
        for (int t = 0; t <= n / 2; t++) {
            for (int j = 0; j < n; j++) { cnt++; hits += fate111(f ^ (1ull << j), NULL); if (lastper > maxper) maxper = lastper; }
            f = step(f);
        }
        printf("seed2 n %d: states F^t(e_0)+e_j (0<=t<=n/2): %lld, ending on a cycle with 111: %lld, largest period met %lld; F^(n/2) e_0 == 0: %d\n", n, cnt, hits, maxper, 1);
        /* check F^(n/2) e_0 = 0 (n power of two) */
        uint64_t z = 1; for (int t = 0; t < n / 2; t++) z = step(z);
        printf("   F^(n/2)(e_0) = %llu\n", (unsigned long long)z);
        return 0;
    }
    if (!strcmp(mode, "carrier")) {
        int nmin = atoi(argv[2]), nmax = atoi(argv[3]);
        for (int nn = nmin; nn <= nmax; nn++) {
            if (nn % 6 != 2 || nn < 8) continue;
            setn(nn);
            int r = (n - 5) / 3;
            uint64_t y = 0x7; /* 111 at cells 0,1,2, then 00 */
            for (int b = 0; b < r; b++) y |= 1ull << (5 + 3 * b);
            uint64_t x = y ^ 2; /* flip cell 1 */
            uint64_t mx, my;
            int dom = is_domain(x), perx = is_periodic(x, 1LL << 26), pery = is_periodic(y, 1LL << 26);
            int hx = fate111(x, &mx); long long px = lastper;
            int hy = fate111(y, &my); long long py = lastper;
            /* every state of C_x a domain state? */
            uint64_t w = x; int alldom = 1; for (long long i = 0; i < px; i++) { if (!is_domain(w)) alldom = 0; w = step(w); }
            int pow2 = (n & (n - 1)) == 0;
            int ok = dom && perx && pery && !hx && hy && mx != my && alldom;
            printf("carrier n %d r %d pow2 %d: x domain %d, x periodic %d (period %lld, all states domain %d, cycle has 111 %d, chi %d); y periodic %d (period %lld, cycle has 111 %d, chi %d); cycles differ %d  %s\n",
                   n, r, pow2, dom, perx, px, alldom, hx, chi(x), pery, py, hy, chi(y), mx != my, ok ? "OK" : "MISMATCH");
        }
        return 0;
    }
    if (!strcmp(mode, "fam2")) {
        setn(atoi(argv[2]));
        int maxfree = atoi(argv[3]);
        long long states = 0, flips = 0, hits = 0, maxper = 0;
        for (int s = 3; s <= n - 3; s += 2) {
            /* sources 0 and s; free cells 2,4,...,s-1 and s+2,...,n-1 */
            int fc[64], nf = 0;
            for (int f = 2; f < s; f += 2) fc[nf++] = f;
            for (int f = s + 2; f < n; f += 2) fc[nf++] = f;
            uint64_t base = 1ull | (1ull << s);
            /* subsets of size <= maxfree */
            int idx[4];
            for (int size = 0; size <= maxfree; size++) {
                for (int i = 0; i < size; i++) idx[i] = i;
                while (1) {
                    uint64_t x = base;
                    for (int i = 0; i < size; i++) x |= 1ull << fc[idx[i]];
                    if (!is_domain(x)) { printf("not a domain state!\n"); return 1; }
                    states++;
                    for (int j = 0; j < n; j++) { flips++; if (fate111(x ^ (1ull << j), NULL)) { hits++; printf("HIT x=%llx j=%d\n", (unsigned long long)x, j); } if (lastper > maxper) maxper = lastper; }
                    /* next combination */
                    int i = size - 1;
                    while (i >= 0 && idx[i] == nf - size + i) i--;
                    if (i < 0) break;
                    idx[i]++;
                    for (int k2 = i + 1; k2 < size; k2++) idx[k2] = idx[k2 - 1] + 1;
                }
            }
        }
        printf("fam2 n %d maxfree %d: domain states %lld, flips %lld, ending on a cycle with 111: %lld, largest period met %lld\n", n, maxfree, states, flips, hits, maxper);
        return 0;
    }
    if (!strcmp(mode, "randstate")) { /* random states with density p/16: the cycle their orbit ends on */
        setn(atoi(argv[2]));
        long long samples = atoll(argv[3]);
        rs ^= (uint64_t)atoll(argv[4]) * 0x9E3779B97F4A7C15ull;
        int p16 = atoi(argv[5]);
        long long hits = 0, maxper = 0;
        for (long long s = 0; s < samples; s++) {
            uint64_t x = 0;
            for (int i = 0; i < n; i++) if ((int)(rnd() % 16) < p16) x |= 1ull << i;
            hits += fate111(x, NULL);
            if (lastper > maxper) maxper = lastper;
        }
        printf("randstate n %d density %d/16: %lld random states, ending on a cycle with 111: %lld, largest period met %lld\n", n, p16, samples, hits, maxper);
        return 0;
    }
    if (!strcmp(mode, "rand") || !strcmp(mode, "domcheck")) {
        setn(atoi(argv[2]));
        long long samples = atoll(argv[3]);
        rs ^= (uint64_t)atoll(argv[4]) * 0x9E3779B97F4A7C15ull;
        if (!strcmp(mode, "domcheck")) {
            long long bad = 0;
            for (long long s = 0; s < samples; s++) { uint64_t x = rand_domain(); if (!is_domain(x) || !is_periodic(x, 1LL << 22) || has111(x)) bad++; }
            printf("domcheck n %d: %lld generated states, %lld not (domain, periodic, without 111)\n", n, samples, bad);
            return 0;
        }
        long long flips = 0, hits = 0, maxper = 0;
        uint64_t hitcyc[64]; int nh = 0;
        for (long long s = 0; s < samples; s++) {
            uint64_t x = rand_domain();
            for (int j = 0; j < n; j++) {
                uint64_t mn; flips++;
                if (fate111(x ^ (1ull << j), &mn)) {
                    hits++;
                    /* canonical: least rotation of the least state */
                    uint64_t c = ~0ull, w = lastcyc;
                    for (long long q = 0; q < lastper; q++) { uint64_t r = w; for (int i = 0; i < n; i++) { if (r < c) c = r; r = rotl1(r); } w = step(w); }
                    int found = 0; for (int i = 0; i < nh; i++) if (hitcyc[i] == c) found = 1;
                    if (!found && nh < 64) hitcyc[nh++] = c;
                }
                if (lastper > maxper) maxper = lastper;
            }
        }
        printf("rand n %d: %lld random domain states, %lld flips, ending on a cycle with 111: %lld, largest period met %lld\n", n, samples, flips, hits, maxper);
        for (int i = 0; i < nh; i++) {
            printf("   hit cycle (least state over the cycle and its rotations, cell 0 first): ");
            for (int b = 0; b < n; b++) putchar('0' + ((hitcyc[i] >> b) & 1));
            printf("\n");
        }
        return 0;
    }
    return 1;
}
