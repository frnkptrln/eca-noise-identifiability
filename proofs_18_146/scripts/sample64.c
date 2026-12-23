/* sample64.c -- a sample of cycles of rule 18 or 146 on a ring of n <= 64 cells, and for each sampled cycle a
 * search for a directed path of the one-flip graph G1 to {0} (statement Z(n) of PROOF_18_146.md, Section 6).
 * The search can only confirm a path; a cycle for which it finds none within its limits is reported as such.
 *
 * Conventions as in big18.c (cell i = bit i; rule 18: (Fx)_i = 1 iff x_i = 0 and x_{i-1} != x_{i+1}; rule 146 also
 * maps 111 to 1).
 *
 * Usage: sample64 N RULE MODE COUNT SEED [FILE]
 *   MODE 0: COUNT random states; bit i is 1 with probability d, d = 1/2, 1/4, 1/8, 3/4 in turn; the cycle on which
 *           the orbit ends is the sampled cycle (found by Brent's algorithm).
 *   MODE 1: COUNT random states of period 2 of the following kind: the numbers of zeros between consecutive ones
 *           are alternately in {2, 3} and in {0, 1}, each chosen with probability 1/2, the total length being N
 *           (a draw that does not fit is repeated).  The program checks F(F(x)) = x for each of them.
 *   MODE 2: no random states: the states are read from FILE, a class file of big18.c (second column: a state
 *           of one cycle of each rotation class); under rule 146 the state 1 is added.  COUNT is ignored.
 *   Random numbers: xorshift64* started from SEED.
 * For each sampled cycle C other than {0} that was not seen before (cycles are compared by the least rotation of
 * their least state, so each rotation class is searched once): breadth-first search over cycles.  A cycle is
 * expanded by following the orbits of all flips y + e_j of all its states y: an orbit that reaches the zero state
 * within STEPCAP steps ends the search with the depth; otherwise the cycle on which the orbit ends is found by
 * Brent's algorithm and joins the queue if it is new.  At most EXPANDCAP cycles are expanded per sampled cycle,
 * and cycles longer than LENCAP are not expanded.
 * FILE in MODE 0 and 1 (optional): the program writes one line per sampled class, the least state of all cycles
 *   of the class (the key of big18.c); the classes are then only listed, not searched.
 * Under rule 146 a random state can be the state 1 itself (only then does an orbit end on {1}); its cycle {1} is
 * searched like any other.
 * Output: key=value lines; depth_d = number of sampled classes whose shortest path found has d edges.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define STEPCAP 20000
#define BRENTCAP 20000000ull
#define EXPANDCAP 40
#define LENCAP 20000
#define MAXDEPTH 16

static int n, RULE; static uint64_t MASK;
static inline uint64_t rotl1(uint64_t x){ return ((x<<1)|(x>>(n-1))) & MASK; }
static inline uint64_t rotr1(uint64_t x){ return ((x>>1)|(x<<(n-1))) & MASK; }
static inline uint64_t step(uint64_t x){ uint64_t l = rotl1(x), r = rotr1(x);
    uint64_t y = (~x) & (l ^ r); if (RULE == 146) y |= x & l & r; return y & MASK; }
static uint64_t canon(uint64_t x){ uint64_t m = x, y = x; for (int k = 1; k < n; k++){ y = rotl1(y); if (y < m) m = y; } return m; }

static uint64_t rs;
static uint64_t rnd(void){ rs ^= rs >> 12; rs ^= rs << 25; rs ^= rs >> 27; return rs * 0x2545F4914F6CDD1Dull; }

/* Brent: a periodic state of the orbit of x and the period; returns 0 if the step limit is hit */
static int cycle_of(uint64_t x, uint64_t *py, uint64_t *plen){
    uint64_t power = 1, lam = 1, t = x, h = step(x), steps = 1;
    while (t != h){
        if (power == lam){ t = h; power <<= 1; lam = 0; }
        h = step(h); lam++;
        if (++steps > BRENTCAP) return 0;
    }
    *py = h; *plen = lam; return 1;
}
static int reaches_zero(uint64_t z){ for (int s = 0; s < STEPCAP; s++){ if (!z) return 1; z = step(z); } return 0; }
/* key of a cycle: least rotation of any of its states, minimised over the cycle */
static uint64_t key_of(uint64_t y, uint64_t len){ uint64_t m = ~0ull; for (uint64_t k = 0; k < len; k++){ uint64_t c = canon(y); if (c < m) m = c; y = step(y); } return m; }

/* a small set of keys */
typedef struct { uint64_t *k; size_t cnt, cap; } set_t;
static int set_has(set_t *s, uint64_t key){ for (size_t i = 0; i < s->cnt; i++) if (s->k[i] == key) return 1; return 0; }
static void set_add(set_t *s, uint64_t key){ if (s->cnt == s->cap){ s->cap = s->cap? 2*s->cap : 256; s->k = realloc(s->k, s->cap*8); } s->k[s->cnt++] = key; }

/* hash set for the sampled classes */
static uint64_t *seen; static size_t seen_mask, seen_cnt;
static int seen_test_and_set(uint64_t key){
    if (key == ~0ull){ static int seen_all_ones = 0; if (seen_all_ones) return 1; seen_all_ones = 1; seen_cnt++; return 0; }  /* ~0 marks an empty slot */
    size_t h = (size_t)((key * 0x9E3779B97F4A7C15ull) >> 20) & seen_mask;
    while (seen[h] != ~0ull){ if (seen[h] == key) return 1; h = (h+1) & seen_mask; } seen[h] = key; seen_cnt++; return 0; }

typedef struct { uint64_t y, len; int depth; } node_t;

/* breadth-first search from the cycle (y, len); returns the number of edges of the path found, 0 if none */
static int search(uint64_t y0, uint64_t len0, uint64_t key0){
    static node_t *q = NULL; static size_t qcap = 0; size_t qh = 0, qt = 0;
    set_t vis = {0}; set_add(&vis, key0);
    if (!q){ qcap = 1024; q = malloc(qcap * sizeof(node_t)); }
    q[qt++] = (node_t){y0, len0, 0};
    int expanded = 0, found = 0;
    while (qh < qt && !found && expanded < EXPANDCAP){
        node_t c = q[qh++];
        if (c.len > LENCAP || c.depth >= MAXDEPTH) continue;
        expanded++;
        /* first pass: a flip whose orbit reaches zero */
        uint64_t y = c.y;
        for (uint64_t k = 0; k < c.len && !found; k++){
            for (int j = 0; j < n; j++) if (reaches_zero(y ^ (1ull<<j))){ found = c.depth + 1; break; }
            y = step(y);
        }
        if (found) break;
        /* second pass: the other cycles one flip away */
        y = c.y;
        for (uint64_t k = 0; k < c.len; k++){
            for (int j = 0; j < n; j++){
                uint64_t py, pl; if (!cycle_of(y ^ (1ull<<j), &py, &pl)) continue;
                uint64_t key = key_of(py, pl);
                if (set_has(&vis, key)) continue;
                set_add(&vis, key);
                if (qt == qcap){ qcap *= 2; q = realloc(q, qcap * sizeof(node_t)); }
                q[qt++] = (node_t){py, pl, c.depth + 1};
            }
            y = step(y);
        }
    }
    free(vis.k);
    return found;
}

int main(int argc, char **argv){
    if (argc < 6){ fprintf(stderr, "usage: %s N RULE MODE COUNT SEED [FILE]\n", argv[0]); return 1; }
    int mode2 = atoi(argv[3]) == 2;
    FILE *kf = (argc >= 7 && !mode2)? fopen(argv[6], "w") : NULL;
    FILE *in = (argc >= 7 && mode2)? fopen(argv[6], "r") : NULL;
    if (mode2 && !in){ fprintf(stderr, "MODE 2 needs a class file\n"); return 1; }
    n = atoi(argv[1]); RULE = atoi(argv[2]); int mode = atoi(argv[3]); long count = atol(argv[4]); rs = strtoull(argv[5], NULL, 10);
    if (n < 4 || n > 64 || (RULE != 18 && RULE != 146) || !rs){ fprintf(stderr, "bad arguments\n"); return 1; }
    MASK = (n == 64)? ~0ull : ((1ull<<n) - 1ull);
    seen_mask = (1u << 20) - 1; seen = malloc((seen_mask + 1) * 8); memset(seen, 0xFF, (seen_mask + 1) * 8);
    long to_zero = 0, toolong = 0, repeats = 0, classes = 0, nopath = 0, depth[MAXDEPTH + 2]; memset(depth, 0, sizeof depth);
    uint64_t maxlen = 0; long lens2 = 0, lensshort = 0, lenslong = 0;
    int added_ones = 0;
    for (long s = 0; mode2 || s < count; s++){
        uint64_t x = 0;
        if (mode2){
            char buf[512]; unsigned long long v;
            if (fgets(buf, sizeof buf, in)){ if (sscanf(buf, "%*u %llu", &v) != 1){ fprintf(stderr, "bad class file\n"); return 2; } x = v; }
            else if (RULE == 146 && !added_ones){ added_ones = 1; x = MASK; }
            else { count = s; break; }
        } else if (mode == 0){
            int d = s & 3;
            for (int i = 0; i < n; i++){ uint64_t r = rnd() >> 32; int bit;
                if (d == 0) bit = r & 1; else if (d == 1) bit = (r & 3) == 0; else if (d == 2) bit = (r & 7) == 0; else bit = (r & 3) != 0;
                x |= (uint64_t)bit << i; }
        } else {
            for (;;){                                   /* gaps alternately in {2,3} and {0,1}; a one, then the gap */
                int pos = 0; x = 0; int ok = 0;
                for (;;){
                    int p = 2 + (int)((rnd() >> 40) & 1), q = (int)((rnd() >> 40) & 1);
                    if (pos + p + q + 2 > n) break;
                    x |= 1ull << pos; pos += p + 1; x |= 1ull << pos; pos += q + 1;
                    if (pos == n){ ok = 1; break; }
                }
                if (ok) break;
            }
            if (step(step(x)) != x){ fprintf(stderr, "not of period 2\n"); return 2; }
        }
        uint64_t y, len;
        if (!cycle_of(x, &y, &len)){ toolong++; continue; }
        if (y == 0){ to_zero++; continue; }
        uint64_t key = key_of(y, len);
        if (seen_test_and_set(key)){ repeats++; continue; }
        classes++; if (len > maxlen) maxlen = len;
        if (len == 2) lens2++; else if (len <= (uint64_t)n) lensshort++; else lenslong++;
        if (kf){ fprintf(kf, "%llu\n", (unsigned long long)key); continue; }
        int f = search(y, len, key);
        if (f) depth[f]++; else nopath++;
    }
    printf("n=%d rule=%d mode=%d count=%ld seed=%s\n", n, RULE, mode, count, argv[5]);
    printf("  samples_ending_on_zero=%ld\n  samples_over_the_step_limit=%ld\n  samples_on_a_class_seen_before=%ld\n", to_zero, toolong, repeats);
    printf("  classes_searched=%ld\n  of_length_2=%ld\n  of_other_length_up_to_n=%ld\n  longer=%ld\n  longest=%llu\n", classes, lens2, lensshort, lenslong,
           (unsigned long long)maxlen);
    for (int d = 1; d <= MAXDEPTH; d++) if (depth[d]) printf("  depth_%d=%ld\n", d, depth[d]);
    if (kf){ fclose(kf); printf("  classes_listed=%ld\n", classes); return 0; }
    printf("  no_path_found=%ld\n", nopath);
    return 0;
}
