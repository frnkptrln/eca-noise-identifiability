/* sample22.c -- rule 22 on the ring of n cells (n <= 62), a sample of cycles and their paths of G1 to {0}.
 *
 * This is a sample, not an enumeration: the cycles are those on which the orbits of NSAMPLES pseudo-random states
 * end, together with the cycles that the search below meets.  For every such cycle (one per rotation class) the
 * program looks for a state y of the cycle and a cell j such that the orbit of y + e_j reaches the zero state
 * (an edge of G1 to {0}, Lemma lem:edge).  If there is none, it looks for a flip that leads to a cycle for which
 * such a flip was found (two edges), and so on (breadth-first search over the classes met).
 *
 * Usage: sample22 N NSAMPLES SEED
 * Output: key=value lines and one line per class: rep(hex) length distance_to_zero (-1: none found).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int n; static uint64_t MASK;
static inline uint64_t rotl1(uint64_t x){ return ((x<<1)|(x>>(n-1))) & MASK; }
static inline uint64_t rotr1(uint64_t x){ return ((x>>1)|(x<<(n-1))) & MASK; }
static inline uint64_t step(uint64_t x){ uint64_t l = rotl1(x), r = rotr1(x); return (l ^ x ^ r) & ~(l & x & r); }
static inline uint64_t canon(uint64_t y){ uint64_t b = y, r = y; for (int i = 1; i < n; i++){ r = rotl1(r); if (r < b) b = r; } return b; }
static uint64_t rs;
static inline uint64_t rnd(void){ rs ^= rs >> 12; rs ^= rs << 25; rs ^= rs >> 27; return rs * 0x2545F4914F6CDD1DULL; }
/* a periodic state of the orbit of w, and the number of steps used */
static uint64_t to_cycle(uint64_t w, uint64_t *steps){
    uint64_t tort = w, hare = step(w), power = 1, lam = 1, s = 1;
    while (tort != hare){ if (power == lam){ tort = hare; power <<= 1; lam = 0; } hare = step(hare); lam++; s++; }
    *steps += s; return hare;
}
typedef struct { uint64_t rep, len; int dist; } cls_t;
static cls_t *cls; static size_t ncls = 0, capcls = 0;
static size_t find_or_add(uint64_t p){          /* class of the cycle through the periodic state p */
    uint64_t m = canon(p), L = 1, y = step(p);
    while (y != p){ uint64_t c = canon(y); if (c < m) m = c; y = step(y); L++; }
    for (size_t i = 0; i < ncls; i++) if (cls[i].rep == m) return i;
    if (ncls == capcls){ capcls = capcls? 2*capcls : 256; cls = realloc(cls, capcls*sizeof(cls_t)); }
    cls[ncls].rep = m; cls[ncls].len = L; cls[ncls].dist = (m == 0)? 0 : -1; return ncls++;
}
int main(int argc, char **argv){
    if (argc < 4){ fprintf(stderr, "usage: %s N NSAMPLES SEED\n", argv[0]); return 1; }
    n = atoi(argv[1]); long ns = atol(argv[2]); rs = strtoull(argv[3], NULL, 10) * 0x9E3779B97F4A7C15ULL + 88172645463325252ULL;
    if (n < 3 || n > 62) return 1;
    MASK = (1ULL << n) - 1ULL;
    uint64_t steps = 0, tozero = 0, maxtrans = 0;
    find_or_add(0);
    size_t *hits = calloc(1, sizeof(size_t)); size_t caphits = 1;
    for (long s = 0; s < ns; s++){
        uint64_t x = rnd() & MASK, st = 0;
        uint64_t p = to_cycle(x, &st); steps += st; if (st > maxtrans) maxtrans = st;
        size_t c = find_or_add(p);
        if (ncls > caphits){ hits = realloc(hits, 2*ncls*sizeof(size_t)); for (size_t i = caphits; i < 2*ncls; i++) hits[i] = 0; caphits = 2*ncls; }
        hits[c]++; if (c == 0) tozero++;
    }
    size_t nsampled = ncls;
    printf("rule=22\nn=%d\nsamples=%ld\nsamples_ending_in_zero=%llu\nclasses_sampled=%zu\nlongest_run_to_a_cycle_steps=%llu\n", n, ns, (unsigned long long)tozero, nsampled, (unsigned long long)maxtrans);
    /* level by level: dist d+1 = some flip leads to a class of dist d; classes met on the way are added */
    uint64_t flips = 0;
    for (int d = 0; d < 6; d++){
        int progress = 0;
        for (size_t c = 0; c < ncls; c++){
            if (cls[c].dist >= 0) continue;
            uint64_t s = cls[c].rep; int found = 0;
            for (uint64_t i = 0; i < cls[c].len && !found; i++){
                for (int j = 0; j < n && !found; j++){
                    uint64_t w = s ^ (1ULL << j), st = 0; flips++;
                    uint64_t p = to_cycle(w, &st); steps += st;
                    if (d == 0){ if (p == 0) found = 1; }
                    else { size_t e = find_or_add(p); if (cls[e].dist == d) found = 1; }
                }
                s = step(s);
            }
            if (found){ cls[c].dist = d + 1; progress = 1; }
        }
        if (!progress && d > 0) break;
    }
    size_t cnt[8] = {0}, none = 0; for (size_t c = 0; c < ncls; c++){ if (cls[c].dist < 0) none++; else cnt[cls[c].dist]++; }
    size_t none_s = 0; for (size_t c = 0; c < nsampled; c++) if (cls[c].dist < 0) none_s++;
    printf("classes_met_in_all=%zu\nflips_tried=%llu\n", ncls, (unsigned long long)flips);
    for (int d = 0; d < 7; d++) if (cnt[d]) printf("classes_at_distance_%d=%zu\n", d, cnt[d]);
    printf("classes_without_path_found=%zu\nsampled_classes_without_path_found=%zu\n", none, none_s);
    for (size_t c = 0; c < ncls; c++) printf("class %llx %llu %d %s %zu\n", (unsigned long long)cls[c].rep, (unsigned long long)cls[c].len, cls[c].dist, c < nsampled? "sampled" : "met", c < nsampled? hits[c] : 0);
    return 0;
}
