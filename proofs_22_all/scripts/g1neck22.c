/* g1neck22.c -- rule 22 on the ring of n cells, 3 <= n <= 62: all cycles up to rotation, the one-flip graph G1 on
 * rotation classes of cycles, the statement R(n) (every cycle has a directed path of G1 to {0}), the set K of the
 * cycles that can be reached from {0}, and the codes on K.  No table over all 2^n states is kept: memory is
 * proportional to the number of periodic states.  Time grows like 2^n / n.
 *
 * Definitions as in paper/ring_size_paper.tex, Section sec:setting: (Fx)_i = f(x_{i-1}, x_i, x_{i+1}), f = 1 iff
 * exactly one of the three cells is 1; cell i is bit i of the state word; sigma is the rotation; G1 has the cycles
 * as nodes and an edge C -> C' (C != C') iff some state y of C and some cell j have an orbit of y + e_j that ends
 * on C' (Lemma lem:edge).
 *
 * Method.
 *  canon(y) = the least of the n rotations of y, as an n-bit number.  A necklace is a state x = canon(x).
 *  Phase 1.  Every necklace x is generated (algorithm of Fredricksen, Kessler and Maiorana).  Its orbit y_1 = Fx,
 *    y_2, ... is followed until (a) canon(y_k) < x: stop, nothing is recorded; (b) canon(y_k) = x: x is periodic,
 *    F^k x = sigma^r x, and x is the least necklace among the states of its cycle and of the rotations of its cycle;
 *    record (x, k, r); (c) the orbit closes without (a) or (b) (Brent's test): x is not periodic, stop.
 *    Every cycle C has a least necklace m among the rotations of its states; started at m, case (a) cannot occur
 *    and case (b) occurs at the first k with F^k m in the rotation class of m.  So the records are exactly one per
 *    rotation class of cycles.
 *  Phase 2.  For a recorded class (x, t, r), the states of the cycle and of its rotations are the rotations of
 *    F^i x, 0 <= i < t.  For every such i and every cell j the orbit of F^i x + e_j is followed to a periodic state
 *    (Brent), whose necklace is looked up in the table of the necklaces of all periodic states.  This gives every
 *    edge of G1 up to rotation (Lemma lem:sym).  A path of classes to the class of {0} lifts to a path of G1 to {0},
 *    because {0} is invariant under rotation; so R(n) holds iff every class has a path of classes to the class of
 *    {0}, and K is the union of the classes that can be reached from the class of {0}.
 *
 * Usage: g1neck22 N [CLASSFILE [EDGEFILE]]
 *   stdout: key=value lines.
 *   CLASSFILE: one line per class: id rep t r P g L codes dist inK   (rep in hex; F^t rep = sigma^r rep; P = number
 *      of different rotations of rep; g = number of cycles in the class; L = length of each cycle; codes = bitmask
 *      over v = 4a+2b+c; dist = G1 distance to {0}, -1 if none; inK = 1 if reachable from {0})
 *   EDGEFILE: one line per edge of classes: from to y j  (y in hex is a state of a cycle of the class 'from', and the
 *      orbit of y + e_j ends on a cycle of the class 'to'); the first witness found is kept.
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
/* -1 if some rotation of y is < x; 0 if the least rotation of y is x; 1 otherwise */
static inline int cmpcanon(uint64_t y, uint64_t x){ uint64_t r = y; int c = 1; for (int i = 0; i < n; i++){ if (r < x) return -1; if (r == x) c = 0; r = rotl1(r); } return c; }
static int codes_of(uint64_t x){
    uint64_t l = rotl1(x), r = rotr1(x); int c = 0;
    for (int v = 0; v < 8; v++){ uint64_t t = ((v&4)? l : ~l) & ((v&2)? x : ~x) & ((v&1)? r : ~r) & MASK; if (t) c |= 1<<v; }
    return c;
}

typedef struct { uint64_t rep; uint64_t t; int r, P, g, codes, dist, inK; uint64_t L; } cls_t;
static cls_t *cls; static size_t ncls = 0, capcls = 0;
static uint64_t nneck = 0, nsteps1 = 0;

static void record(uint64_t x, uint64_t t, uint64_t y){
    if (ncls == capcls){ capcls = capcls? 2*capcls : 1024; cls = realloc(cls, capcls*sizeof(cls_t)); if (!cls){ fprintf(stderr, "out of memory\n"); exit(1);} }
    int r = 0; uint64_t z = x; while (z != y){ z = rotl1(z); r++; if (r > n){ fprintf(stderr, "internal error: rotation\n"); exit(1);} }
    cls[ncls].rep = x; cls[ncls].t = t; cls[ncls].r = r; ncls++;
}

static void visit(uint64_t x){
    nneck++;
    uint64_t y = x, saved = x, power = 1, lam = 0, k = 0;
    for (;;){
        y = step(y); k++; nsteps1++;
        int c = cmpcanon(y, x);
        if (c < 0) return;
        if (c == 0){ record(x, k, y); return; }
        if (y == saved) return;
        lam++; if (lam == power){ saved = y; power <<= 1; lam = 0; }
    }
}

static int a[80];
static void gen(int t, int p, uint64_t w){
    if (t > n){ if (n % p == 0) visit(w); return; }
    a[t] = a[t-p]; gen(t+1, p, (w<<1) | (uint64_t)a[t]);
    if (a[t-p] == 0){ a[t] = 1; gen(t+1, t, (w<<1) | 1u); }
}

/* hash table: necklace of a periodic state -> class id */
static uint64_t *hkey; static int32_t *hval; static uint64_t hmask;
static inline uint64_t hmix(uint64_t x){ x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
static void hput(uint64_t k, int32_t v){ uint64_t h = hmix(k) & hmask; while (hval[h] >= 0){ if (hkey[h] == k){ fprintf(stderr, "internal error: periodic state in two classes\n"); exit(1);} h = (h+1) & hmask; } hkey[h] = k; hval[h] = v; }
static int32_t hget(uint64_t k){ uint64_t h = hmix(k) & hmask; while (hval[h] >= 0){ if (hkey[h] == k) return hval[h]; h = (h+1) & hmask; } return -1; }

static int gcdi(int a_, int b_){ while (b_){ int t = a_ % b_; a_ = b_; b_ = t; } return a_; }

int main(int argc, char **argv){
    if (argc < 2){ fprintf(stderr, "usage: %s N [CLASSFILE [EDGEFILE]]\n", argv[0]); return 1; }
    n = atoi(argv[1]);
    if (n < 3 || n > 62){ fprintf(stderr, "n out of range\n"); return 1; }
    MASK = (1ULL << n) - 1ULL;
    a[0] = 0;
    gen(1, 1, 0);
    /* per class: P, g, L, codes; table of periodic states */
    uint64_t sumt = 0, ncyc = 0, nper = 0;
    for (size_t c = 0; c < ncls; c++) sumt += cls[c].t;
    uint64_t hsize = 1024; while (hsize < 2*sumt + 16) hsize <<= 1;
    hmask = hsize - 1; hkey = malloc(hsize*sizeof(uint64_t)); hval = malloc(hsize*sizeof(int32_t));
    if (!hkey || !hval){ fprintf(stderr, "out of memory\n"); return 1; }
    for (uint64_t i = 0; i < hsize; i++) hval[i] = -1;
    int zero = -1;
    for (size_t c = 0; c < ncls; c++){
        uint64_t x = cls[c].rep; int P = 1; uint64_t z = rotl1(x); while (z != x){ z = rotl1(z); P++; }
        int rm = cls[c].r % P; int g = rm? gcdi(rm, P) : P;
        cls[c].P = P; cls[c].g = g; cls[c].L = cls[c].t * (uint64_t)(P / g);
        int cm = 0; uint64_t y = x;
        for (uint64_t i = 0; i < cls[c].t; i++){ cm |= codes_of(y); hput(canon(y), (int32_t)c); y = step(y); }
        cls[c].codes = cm; cls[c].dist = -1; cls[c].inK = 0;
        ncyc += (uint64_t)g; nper += (uint64_t)P * cls[c].t;
        if (x == 0) zero = (int)c;
    }
    if (zero < 0){ fprintf(stderr, "internal error: zero class missing\n"); return 1; }
    /* phase 2: edges of classes */
    size_t W = (ncls + 63) / 64;
    uint64_t *adj = calloc(ncls * W, sizeof(uint64_t));
    if (!adj){ fprintf(stderr, "out of memory (adjacency)\n"); return 1; }
    FILE *fe = (argc > 3)? fopen(argv[3], "w") : NULL;
    uint64_t nedges = 0, nflips = 0, nsteps2 = 0;
    for (size_t c = 0; c < ncls; c++){
        uint64_t s = cls[c].rep;
        for (uint64_t i = 0; i < cls[c].t; i++){
            for (int j = 0; j < n; j++){
                uint64_t w = s ^ (1ULL << j); nflips++;
                uint64_t tort = w, hare = step(w), power = 1, lam = 1;
                while (tort != hare){ if (power == lam){ tort = hare; power <<= 1; lam = 0; } hare = step(hare); lam++; nsteps2++; }
                int32_t d = hget(canon(hare));
                if (d < 0){ fprintf(stderr, "internal error: periodic state %llx not in the table\n", (unsigned long long)hare); return 1; }
                if ((size_t)d != c && !((adj[c*W + d/64] >> (d%64)) & 1)){
                    adj[c*W + d/64] |= 1ULL << (d%64); nedges++;
                    if (fe) fprintf(fe, "%zu %d %llx %d\n", c, d, (unsigned long long)s, j);
                }
            }
            s = step(s);
        }
    }
    if (fe) fclose(fe);
    /* distance to zero (backward breadth-first search) and K (forward) */
    int *queue = malloc(ncls*sizeof(int)); size_t qh = 0, qt = 0;
    cls[zero].dist = 0; queue[qt++] = zero;
    while (qh < qt){ int v = queue[qh++]; for (size_t u = 0; u < ncls; u++) if (cls[u].dist < 0 && ((adj[u*W + v/64] >> (v%64)) & 1)){ cls[u].dist = cls[v].dist + 1; queue[qt++] = (int)u; } }
    int Rn = (qt == ncls), maxd = 0; for (size_t c = 0; c < ncls; c++) if (cls[c].dist > maxd) maxd = cls[c].dist;
    qh = qt = 0; cls[zero].inK = 1; queue[qt++] = zero;
    while (qh < qt){ int v = queue[qh++]; for (size_t u = 0; u < ncls; u++) if (!cls[u].inK && ((adj[v*W + u/64] >> (u%64)) & 1)){ cls[u].inK = 1; queue[qt++] = (int)u; } }
    uint64_t Kcyc = 0, Kcls = 0; int Kcodes = 0, allcodes = 0; uint64_t maxL = 0;
    for (size_t c = 0; c < ncls; c++){ allcodes |= cls[c].codes; if (cls[c].L > maxL) maxL = cls[c].L; if (cls[c].inK){ Kcyc += (uint64_t)cls[c].g; Kcls++; Kcodes |= cls[c].codes; } }
    uint64_t nodist = 0; for (size_t c = 0; c < ncls; c++) if (cls[c].dist < 0) nodist++;
    printf("rule=22\nn=%d\nnecklaces=%llu\nclasses=%zu\ncycles=%llu\nperiodic_states=%llu\nlongest_cycle=%llu\nclass_edges=%llu\n",
           n, (unsigned long long)nneck, ncls, (unsigned long long)ncyc, (unsigned long long)nper, (unsigned long long)maxL, (unsigned long long)nedges);
    printf("R=%d\nclasses_without_path_to_zero=%llu\nmax_distance_to_zero=%d\n", Rn, (unsigned long long)nodist, maxd);
    printf("K_classes=%llu\nK_cycles=%llu\nzero_alone=%d\ncodes_on_K=", (unsigned long long)Kcls, (unsigned long long)Kcyc, Kcyc == 1);
    for (int v = 0; v < 8; v++) if ((Kcodes >> v) & 1) printf("%d", v);
    printf("\ncodes_on_K_all=%d\n", Kcodes == 0xFF);
    printf("steps_phase1=%llu\nflips_phase2=%llu\nsteps_phase2=%llu\n", (unsigned long long)nsteps1, (unsigned long long)nflips, (unsigned long long)nsteps2);
    if (argc > 2){
        FILE *fc = fopen(argv[2], "w");
        for (size_t c = 0; c < ncls; c++) fprintf(fc, "%zu %llx %llu %d %d %d %llu %d %d %d\n", c, (unsigned long long)cls[c].rep, (unsigned long long)cls[c].t, cls[c].r, cls[c].P, cls[c].g, (unsigned long long)cls[c].L, cls[c].codes, cls[c].dist, cls[c].inK);
        fclose(fc);
    }
    return 0;
}
