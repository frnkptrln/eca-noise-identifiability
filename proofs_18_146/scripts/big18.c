/* big18.c -- cycles of rules 18 and 146 on the ring of n cells (4 <= n <= 32) and their one-flip graphs G1 up to
 * rotation, without a label for every state.
 *
 * Conventions of paper/ring_size_paper.tex, Section sec:setting: cell i is bit i of the state word,
 * (Fx)_i = f(x_{i-1}, x_i, x_{i+1}), code v = 4a+2b+c, e_j = 1<<j.
 *   rule 18 :  (Fx)_i = 1 iff x_i = 0 and x_{i-1} != x_{i+1};
 *   rule 146:  the same, and also (Fx)_i = 1 if x_{i-1} x_i x_{i+1} = 111.
 *
 * What the program uses from PROOF_18_146.md (Lemma 1): an image of rule 18 contains no 111, so a periodic state
 * of rule 18 contains no 111; the periodic states of rule 146 are those of rule 18 and the state 1.  The program
 * walks the orbits of all states without 111 and finds every cycle of rule 18 that way.  It does not use any
 * other statement of the document.  For n <= 29 its counts are compared with proofs_open_c/scripts/g1ring.c,
 * which labels all 2^n states (make_table.py), and for n = 30, 31, 32 its list of cycles with the cycles that
 * sample64.c finds from random states (cover.py).
 *
 * Phase 1: all cycles of rule 18.  Two bitmaps of 2^n bits (visited, on the current walk): 2^n / 4 bytes.
 * Phase 2, for rule R in {18, 146}: for one cycle C of every rotation class, every state y of C and every cell j,
 *          the cycle on which the orbit of y + e_j under rule R ends.  This gives the graph G1/rotation on the
 *          rotation classes: an edge [C] -> [C'] iff G1 has an edge from C to some rotation of C' (G1 is invariant
 *          under rotation, lem:sym).  {0} is invariant under rotation, so
 *            - a cycle has a directed path of G1 to {0} iff its class has a path to the class of {0} in G1/rotation;
 *            - the cycles that can be reached from {0} are the cycles of the classes that can be reached from [{0}].
 *          For rule 146 the cycle {1} is one more node; its edge is the end of the orbit of 1 + e_0.
 * Phase 3 (only if no edge leaves {0}): the cycles D with V({0}, D) = 2, that is the ends of the orbits of
 *          e_0 + e_d (d = 1..n-1) and of F^t(e_0) + e_j (t >= 1 while F^t(e_0) != 0, all j) that are not {0};
 *          and the union of the codes of all cycles that can be reached from such a D in G1.
 *
 * Usage: big18 N [CLASSFILE [EDGEFILE]]
 * Output: key=value lines.  CLASSFILE (optional): one line per rotation class of cycles of rule 18:
 *          class rep length cycles_in_class codes reach0_18 from0_18 reach0_146 from0_146 kinks key
 *          (rep = least state of one cycle of the class; kinks = number of kinks of rep, see the document, Section 6;
 *          key = the least state of all cycles of the class, which is the same for all rotations of a cycle)
 *        EDGEFILE (optional): the edges of G1/rotation, one per line: rule from_class to_class  (class = number of
 *          classes stands for {1})
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int n; static uint32_t MASK;
static inline uint32_t rotl1(uint32_t x){ return ((x<<1)|(x>>(n-1))) & MASK; } /* bit i <- x_{i-1} */
static inline uint32_t rotr1(uint32_t x){ return ((x>>1)|(x<<(n-1))) & MASK; } /* bit i <- x_{i+1} */
static inline uint32_t step18(uint32_t x){ return (~x) & (rotl1(x) ^ rotr1(x)) & MASK; }
static inline uint32_t step146(uint32_t x){ uint32_t l = rotl1(x), r = rotr1(x); return (((~x) & (l ^ r)) | (x & l & r)) & MASK; }
static inline uint32_t stepR(int rule, uint32_t x){ return rule == 18 ? step18(x) : step146(x); }
static inline int codes_of(uint32_t x){
    uint32_t l = rotl1(x), r = rotr1(x); int c = 0;
    for (int v = 0; v < 8; v++) {
        uint32_t t = ((v&4)? l : ~l) & ((v&2)? x : ~x) & ((v&1)? r : ~r) & MASK;
        if (t) c |= 1<<v;
    }
    return c;
}
/* number of kinks of x != 0: pairs of cyclically consecutive ones with an even number of zeros between them */
static int kinks(uint32_t x){ if (!x) return 0; int k = 0, first = -1, last = -1;
    for (int i = 0; i < n; i++) if ((x >> i) & 1){ if (first < 0) first = i; else if (((i - last - 1) & 1) == 0) k++; last = i; }
    if (((first + n - last - 1) & 1) == 0) k++;
    return k; }
static uint32_t canon(uint32_t x){ uint32_t m = x, y = x; for (int k = 1; k < n; k++){ y = rotl1(y); if (y < m) m = y; } return m; }

/* periodic states, cycle by cycle */
static uint32_t *per = NULL; static uint64_t nper = 0, capper = 0;
static uint64_t *coff = NULL; static uint32_t ncyc = 0, capcyc = 0;
static void push_per(uint32_t y){ if (nper == capper){ capper = capper? 2*capper : 4096; per = realloc(per, capper*sizeof(uint32_t)); } per[nper++] = y; }
static void begin_cyc(void){ if (ncyc + 2 > capcyc){ capcyc = capcyc? 2*capcyc : 1024; coff = realloc(coff, capcyc*sizeof(uint64_t)); } coff[ncyc] = nper; }
static void end_cyc(void){ ncyc++; coff[ncyc] = nper; }

/* hash: periodic state -> cycle id */
static uint32_t *hk, *hv; static uint64_t hmask;
static inline uint64_t hfun(uint32_t x){ return ((uint64_t)x * 0x9E3779B97F4A7C15ull) >> 20; }
static void hput(uint32_t x, uint32_t c){ uint64_t h = hfun(x) & hmask; while (hv[h]) h = (h+1) & hmask; hk[h] = x; hv[h] = c + 1; }
static inline int64_t hget(uint32_t x){ uint64_t h = hfun(x) & hmask; while (hv[h]){ if (hk[h] == x) return (int64_t)hv[h] - 1; h = (h+1) & hmask; } return -1; }

typedef struct { uint32_t key, id; } kc_t;
static int cmp_kc(const void *a, const void *b){ const kc_t *p = a, *q = b; if (p->key != q->key) return p->key < q->key ? -1 : 1; return p->id < q->id ? -1 : (p->id > q->id); }

static uint32_t ncls; static uint32_t *cls_of, *cls_rep, *cls_size, *cls_key; static int *cls_codes;
static uint64_t maxsteps;
#define STEP_LIMIT 100000000ull

/* class of the cycle on which the orbit of z under the rule ends; ncls stands for {1} (rule 146) */
static uint32_t end_class(int rule, uint32_t z){
    uint64_t steps = 0; int64_t t;
    for (;;){
        if (rule == 146 && z == MASK) return ncls;
        t = hget(z); if (t >= 0) break;
        z = stepR(rule, z);
        if (++steps > STEP_LIMIT){ fprintf(stderr, "step limit\n"); exit(2); }
    }
    if (steps > maxsteps) maxsteps = steps;
    return cls_of[t];
}

int main(int argc, char **argv){
    if (argc < 2){ fprintf(stderr, "usage: %s N [CLASSFILE [EDGEFILE]]\n", argv[0]); return 1; }
    FILE *ef = (argc >= 4)? fopen(argv[3], "w") : NULL;
    n = atoi(argv[1]);
    if (n < 4 || n > 32){ fprintf(stderr, "n out of range\n"); return 1; }
    MASK = (n == 32)? 0xFFFFFFFFu : ((1u<<n) - 1u);
    uint64_t N = 1ull << n;
    uint64_t words = N/64 + 1;
    uint64_t *V = calloc(words, 8), *P = calloc(words, 8);
    if (!V || !P){ fprintf(stderr, "out of memory\n"); return 1; }
    uint32_t *path = NULL; uint64_t cappath = 0;
    uint64_t walked = 0, starts = 0;
    for (uint64_t x0 = 0; x0 < N; x0++){
        uint32_t x = (uint32_t)x0;
        if (x & rotl1(x) & rotr1(x)) continue;            /* contains 111: not periodic */
        if ((V[x>>6] >> (x&63)) & 1) continue;
        starts++;
        uint64_t len = 0; uint32_t y = x;
        while (!((V[y>>6] >> (y&63)) & 1)){
            V[y>>6] |= 1ull << (y&63); P[y>>6] |= 1ull << (y&63);
            if (len == cappath){ cappath = cappath? 2*cappath : (1u<<16); path = realloc(path, cappath*sizeof(uint32_t)); }
            path[len++] = y; y = step18(y);
        }
        walked += len;
        if ((P[y>>6] >> (y&63)) & 1){                      /* a new cycle through y */
            begin_cyc(); uint32_t z = y; do { push_per(z); z = step18(z); } while (z != y); end_cyc();
        }
        for (uint64_t k = 0; k < len; k++) P[path[k]>>6] &= ~(1ull << (path[k]&63));
    }
    free(path); free(V); free(P);
    printf("n=%d\ncycles_rule18=%u\nperiodic_states_rule18=%llu\nstates_walked=%llu\n", n, ncyc,
           (unsigned long long)nper, (unsigned long long)walked);
    /* longest cycle, hash */
    uint64_t maxlen = 0; for (uint32_t c = 0; c < ncyc; c++) if (coff[c+1]-coff[c] > maxlen) maxlen = coff[c+1]-coff[c];
    printf("longest_cycle=%llu\n", (unsigned long long)maxlen);
    uint64_t hs = 1024; while (hs < 4*nper) hs <<= 1; hmask = hs - 1;
    hk = calloc(hs, 4); hv = calloc(hs, 4);
    for (uint32_t c = 0; c < ncyc; c++) for (uint64_t k = coff[c]; k < coff[c+1]; k++) hput(per[k], c);
    /* rotation classes */
    kc_t *kc = malloc(ncyc * sizeof(kc_t)); int *ccodes = malloc(ncyc * sizeof(int));
    for (uint32_t c = 0; c < ncyc; c++){
        uint32_t m = 0xFFFFFFFFu; int cm = 0;
        for (uint64_t k = coff[c]; k < coff[c+1]; k++){ uint32_t q = canon(per[k]); if (q < m) m = q; cm |= codes_of(per[k]); }
        kc[c].key = m; kc[c].id = c; ccodes[c] = cm;
    }
    qsort(kc, ncyc, sizeof(kc_t), cmp_kc);
    cls_of = malloc(ncyc * 4); cls_rep = malloc(ncyc * 4); cls_size = calloc(ncyc + 1, 4); cls_codes = calloc(ncyc + 1, sizeof(int));
    cls_key = malloc(ncyc * 4);
    ncls = 0;
    for (uint32_t i = 0; i < ncyc; i++){
        if (i == 0 || kc[i].key != kc[i-1].key){ cls_rep[ncls] = kc[i].id; cls_key[ncls] = kc[i].key; ncls++; }
        cls_of[kc[i].id] = ncls - 1; cls_size[ncls-1]++; cls_codes[ncls-1] |= ccodes[kc[i].id];
    }
    printf("rotation_classes_rule18=%u\n", ncls);
    int64_t zc = hget(0); if (zc < 0){ fprintf(stderr, "zero not periodic?\n"); return 3; }
    uint32_t zcls = cls_of[zc];
    uint32_t M = ncls + 1;                                 /* node ncls = {1}, used for rule 146 only */
    uint64_t rw = (M + 63) / 64;
    uint64_t *adj = malloc(M * rw * 8);
    char *reach = malloc(M), *from = malloc(M), *inM1 = malloc(M); uint32_t *queue = malloc(M * 4);
    char *res = calloc(4 * (size_t)ncls, 1);
    int rules[2] = {18, 146};
    for (int ri = 0; ri < 2; ri++){
        int rule = rules[ri]; uint32_t nodes = (rule == 146)? M : ncls;
        memset(adj, 0, M * rw * 8); maxsteps = 0;
        uint64_t classedges = 0;
        for (uint32_t a = 0; a < ncls; a++){
            uint32_t c = cls_rep[a];
            for (uint64_t k = coff[c]; k < coff[c+1]; k++){
                uint32_t y = per[k];
                for (int j = 0; j < n; j++){
                    uint32_t b = end_class(rule, y ^ (1u<<j));
                    adj[a*rw + (b>>6)] |= 1ull << (b&63);
                }
            }
        }
        if (rule == 146){ uint32_t b = end_class(146, MASK ^ 1u); adj[(uint64_t)ncls*rw + (b>>6)] |= 1ull << (b&63); }
        int ones_has_inedge = 0;
        for (uint32_t a = 0; a < nodes; a++) for (uint32_t b = 0; b < nodes; b++) if (a != b && ((adj[a*rw + (b>>6)] >> (b&63)) & 1)){
            classedges++; if (b == ncls) ones_has_inedge = 1; if (ef) fprintf(ef, "%d %u %u\n", rule, a, b); }
        /* backward: classes with a path to [{0}] */
        memset(reach, 0, M); uint32_t qh = 0, qt = 0; reach[zcls] = 1; queue[qt++] = zcls;
        while (qh < qt){ uint32_t b = queue[qh++];
            for (uint32_t a = 0; a < nodes; a++) if (!reach[a] && ((adj[a*rw + (b>>6)] >> (b&63)) & 1)){ reach[a] = 1; queue[qt++] = a; } }
        uint32_t nreach = qt; uint64_t cyc_reach = 0;
        for (uint32_t a = 0; a < nodes; a++) if (reach[a]) cyc_reach += (a == ncls)? 1 : cls_size[a];
        /* forward: classes that can be reached from [{0}] */
        memset(from, 0, M); qh = qt = 0; from[zcls] = 1; queue[qt++] = zcls;
        while (qh < qt){ uint32_t a = queue[qh++];
            for (uint32_t b = 0; b < nodes; b++) if (!from[b] && ((adj[a*rw + (b>>6)] >> (b&63)) & 1)){ from[b] = 1; queue[qt++] = b; } }
        uint32_t nfrom = qt; uint64_t cyc_from = 0; int codesK = 0, ones_in_K = 0;
        for (uint32_t a = 0; a < nodes; a++) if (from[a]){ if (a == ncls){ ones_in_K = 1; cyc_from++; } else { cyc_from += cls_size[a]; codesK |= cls_codes[a]; } }
        uint64_t ncyc_rule = ncyc + (rule == 146 ? 1 : 0);
        int all_reach = (cyc_reach == ncyc_rule);
        int zero_out = 0; for (uint32_t b = 0; b < nodes; b++) if (b != zcls && ((adj[zcls*rw + (b>>6)] >> (b&63)) & 1)) zero_out = 1;
        printf("rule=%d\n", rule);
        printf("  cycles=%llu\n  classes=%u\n  class_edges=%llu\n  longest_transient_after_a_flip=%llu\n", (unsigned long long)ncyc_rule, nodes,
               (unsigned long long)classedges, (unsigned long long)maxsteps);
        printf("  cycles_with_path_to_zero=%llu\n  classes_with_path_to_zero=%u\n  every_cycle_has_path_to_zero=%d\n",
               (unsigned long long)cyc_reach, nreach, all_reach);
        printf("  edge_leaves_zero=%d\n  cycles_reached_from_zero=%llu\n  classes_reached_from_zero=%u\n  codes_reached_from_zero=",
               zero_out, (unsigned long long)cyc_from, nfrom);
        for (int v = 0; v < 8; v++) if (codesK & (1<<v)) printf("%d", v);
        printf("\n  codes_reached_from_zero_mask=%d\n", codesK);
        if (rule == 146) printf("  edge_enters_ones=%d\n  ones_reached_from_zero=%d\n", ones_has_inedge, ones_in_K);
        for (uint32_t a = 0; a < ncls; a++){ res[4*a + 2*ri] = reach[a]; res[4*a + 2*ri + 1] = from[a]; }
        int codesM1 = -1; uint32_t nD = 0, nM1 = 0;
        if (!zero_out){
            memset(inM1, 0, M); qh = qt = 0;
            for (int d = 1; d < n; d++){ uint32_t b = end_class(rule, 1u | (1u<<d)); if (b != zcls && !inM1[b]){ inM1[b] = 1; queue[qt++] = b; } }
            uint32_t s = 1u;
            for (;;){ s = stepR(rule, s); if (s == 0) break;
                for (int j = 0; j < n; j++){ uint32_t b = end_class(rule, s ^ (1u<<j)); if (b != zcls && !inM1[b]){ inM1[b] = 1; queue[qt++] = b; } } }
            nD = qt;
            while (qh < qt){ uint32_t a = queue[qh++];
                for (uint32_t b = 0; b < nodes; b++) if (!inM1[b] && b != zcls && ((adj[a*rw + (b>>6)] >> (b&63)) & 1)){ inM1[b] = 1; queue[qt++] = b; } }
            nM1 = qt; codesM1 = 0;
            for (uint32_t a = 0; a < ncls; a++) if (inM1[a]) codesM1 |= cls_codes[a];
            printf("  classes_at_two_flips_from_zero=%u\n  classes_reached_from_those=%u\n  codes_of_those=", nD, nM1);
            for (int v = 0; v < 8; v++) if (codesM1 & (1<<v)) printf("%d", v);
            printf("\n  ones_among_those=%d\n", (rule == 146)? (int)inM1[ncls] : 0);
        }
        /* k_v as given by Theorem 2 of the document, valid if every cycle has a path to {0} */
        if (all_reach){
            printf("  k_by_theorem=");
            for (int v = 0; v < 8; v++){
                int k;
                if (zero_out) k = ((codesK >> v) & 1)? 0 : 1;
                else if (v == 0) k = 0;
                else if (v == 7) k = 2;
                else if (v == 3 || v == 6){ /* 1 iff the orbit of e_0 contains the code, or a cycle of M1 does */
                    int inseed = 0; uint32_t s = 1u; while (s){ if ((codes_of(s) >> v) & 1) inseed = 1; s = stepR(rule, s); }
                    k = (inseed || ((codesM1 >> v) & 1))? 1 : 2;
                } else k = 1;
                printf("%d%s", k, v < 7 ? "-" : "\n");
            }
        } else printf("  k_by_theorem=not_applicable\n");
    }
    if (argc >= 3){
        FILE *f = fopen(argv[2], "w");
        for (uint32_t a = 0; a < ncls; a++){
            uint32_t c = cls_rep[a]; uint32_t m = 0xFFFFFFFFu;
            for (uint64_t k = coff[c]; k < coff[c+1]; k++) if (per[k] < m) m = per[k];
            fprintf(f, "%u %u %llu %u %d %d %d %d %d %d %u\n", a, m, (unsigned long long)(coff[c+1]-coff[c]), cls_size[a], cls_codes[a],
                    (int)res[4*a], (int)res[4*a+1], (int)res[4*a+2], (int)res[4*a+3], kinks(m), cls_key[a]);
        }
        fclose(f);
    }
    if (ef) fclose(ef);
    return 0;
}
