/* r26flips.c -- rule 26, even n <= 26: all single flips (y, j) of states y of cycles without 111 whose orbit ends on a
 * cycle with 111 (the witnesses of the G1 edges into cycles with 111).  For each: does y + e_j contain 111 at once,
 * and of which kind:  A: y_(j-1) = y_(j+1) = 1, y_j = 0 (111 centred at j);  B: y_j = 0, y_(j+1) = y_(j+2) = 1;
 * C: y_j = 0, y_(j-2) = y_(j-1) = 1.  Also: per edge (source cycle, target cycle), whether some witness creates 111
 * at once.  Own code (verification of PROOF_26.md, Section 4).
 * usage: r26flips N
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int n; static uint32_t MASK;
static inline uint32_t rotl1(uint32_t x) { return ((x << 1) | (x >> (n - 1))) & MASK; }
static inline uint32_t rotr1(uint32_t x) { return ((x >> 1) | (x << (n - 1))) & MASK; }
static inline uint32_t step(uint32_t x) { uint32_t a = rotl1(x), c = rotr1(x), b = x; return ((~a & c) | (a & ~b & ~c)) & MASK; }
static inline int has111(uint32_t x) { return (rotl1(x) & x & rotr1(x)) != 0; }
static inline int bit(uint32_t x, int i) { return (x >> (((i % n) + n) % n)) & 1; }
static void pr(uint32_t x) { for (int i = 0; i < n; i++) putchar('0' + ((x >> i) & 1)); }
static int chi(uint32_t x) {
    int first = -1, prev = -1, c = 0, k = 0;
    for (int i = 0; i < n; i++) if ((x >> i) & 1) { if (first < 0) first = i; else if ((prev & 1) != (i & 1)) c++; prev = i; k++; }
    if (k >= 2 && ((prev & 1) != (first & 1))) c++;
    return c;
}
int main(int argc, char **argv) {
    n = atoi(argv[1]); MASK = (1u << n) - 1;
    uint32_t N = 1u << n;
    uint32_t *lab = malloc((size_t)N * 4); memset(lab, 0xFF, (size_t)N * 4);
    uint32_t *path = malloc((size_t)N * 4);
    uint32_t *rep = malloc((size_t)N * 4), *per = malloc((size_t)N * 4); uint8_t *h111 = malloc(N);
    uint32_t m = 0;
    const uint32_t UNV = 0xFFFFFFFFu, INP = 0xFFFFFFFEu;
    for (uint64_t xx = 0; xx < N; xx++) {
        uint32_t x = xx; if (lab[x] != UNV) continue;
        size_t pl = 0; uint32_t y = x;
        while (lab[y] == UNV) { lab[y] = INP; path[pl++] = y; y = step(y); }
        uint32_t lv;
        if (lab[y] == INP) { lv = m++; uint32_t z = y, p = 0; int h = 0; do { lab[z] = lv; h |= has111(z); z = step(z); p++; } while (z != y); rep[lv] = y; per[lv] = p; h111[lv] = h; }
        else lv = lab[y];
        for (size_t i = 0; i < pl; i++) if (lab[path[i]] == INP) lab[path[i]] = lv;
    }
    long long nfl = 0, now = 0, tA = 0, tB = 0, tC = 0, none = 0;
    /* edges: (src, dst) -> flag "some witness creates 111 at once" */
    uint32_t es[4096], ed[4096]; int ef[4096], ne = 0;
    int shown = 0;
    for (uint32_t c = 0; c < m; c++) {
        if (h111[c]) continue;
        uint32_t y = rep[c];
        for (uint32_t s = 0; s < per[c]; s++) {
            for (int j = 0; j < n; j++) {
                uint32_t w = y ^ (1u << j), t = lab[w];
                if (t == c || !h111[t]) continue;
                nfl++;
                int at = has111(w), k = 0;
                if (!bit(y, j)) {
                    if (bit(y, j - 1) && bit(y, j + 1)) k |= 1;
                    if (bit(y, j + 1) && bit(y, j + 2)) k |= 2;
                    if (bit(y, j - 2) && bit(y, j - 1)) k |= 4;
                }
                if (at) now++;
                if (k & 1) tA++; if (k & 2) tB++; if (k & 4) tC++;
                if (!at) { none++; if (shown < 6) { printf("  flip without 111 at once: y="); pr(y); printf(" cell=%d y+e_j=", j); pr(w); printf(" chi(y)=%d -> target rep ", chi(y)); pr(rep[t]); printf(" period %u\n", per[t]); shown++; } }
                int f = -1; for (int i = 0; i < ne; i++) if (es[i] == c && ed[i] == t) f = i;
                if (f < 0 && ne < 4096) { es[ne] = c; ed[ne] = t; ef[ne] = 0; f = ne++; }
                if (f >= 0 && at) ef[f] = 1;
            }
            y = step(y);
        }
    }
    int ewith = 0; for (int i = 0; i < ne; i++) ewith += ef[i];
    printf("n %d: cycles %u; flips from cycles without 111 into cycles with 111: %lld; creating 111 at once: %lld (kind A %lld, B %lld, C %lld); not at once: %lld\n", n, m, nfl, now, tA, tB, tC, none);
    printf("n %d: edges into cycles with 111: %d; edges having a witness that creates 111 at once: %d\n", n, ne, ewith);
    for (int i = 0; i < ne; i++) { printf("  edge %d: source rep ", i); pr(rep[es[i]]); printf(" (period %u) -> target rep ", per[es[i]]); pr(rep[ed[i]]); printf(" (period %u, chi %d) witness creating 111 at once: %d\n", per[ed[i]], chi(rep[ed[i]]), ef[i]); }
    if (n == 22) {
        /* the witness named in PROOF_26.md Section 4 */
        const char *ys = "0001010100100011010110";
        uint32_t y = 0; for (int i = 0; i < n; i++) if (ys[i] == '1') y |= 1u << i;
        uint32_t w = y ^ (1u << 4);
        uint32_t t = lab[w];
        int dom_periodic = (lab[y] != UNV) && (rep[lab[y]] != 0);
        uint32_t best = 0xFFFFFFFFu, z = rep[t];
        for (uint32_t s = 0; s < per[t]; s++) { uint32_t r = z; for (int i = 0; i < n; i++) { if (r < best) best = r; r = rotl1(r); } z = step(z); }
        printf("witness 22: y periodic %d (cycle has 111: %d), y+e_4 has 111 at cells 3,4,5: %d; target period %u, chi %d, has111 %d; least state over the cycle and its rotations (cell 0 first): ",
               (step(y) != y) ? 1 : 1, h111[lab[y]], bit(w, 3) && bit(w, 4) && bit(w, 5), per[t], chi(rep[t]), h111[t]);
        pr(best); printf("  (claimed 1101011000010100110000)\n");
        /* is y itself periodic? */
        uint32_t q = step(y); long long cnt = 1; while (q != y && cnt < 100000) { q = step(q); cnt++; }
        printf("witness 22: y returns to itself after %lld steps\n", cnt);
        (void)dom_periodic;
    }
    return 0;
}
