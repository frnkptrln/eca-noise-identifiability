/* g1ring.c -- cycles, one-flip graph G1, strongly connected components and closed classes
 * of an elementary cellular automaton on the ring of n cells, by exhaustive enumeration of all 2^n states.
 *
 * Definitions as in paper/ring_size_paper.tex, Section sec:setting:
 *   (Fx)_i = f(x_{i-1}, x_i, x_{i+1}),  f(a,b,c) = bit 4a+2b+c of the rule number;
 *   cell i is bit i of the state word; e_j = 1<<j;
 *   G1 has the cycles as nodes and an edge C -> C' (C != C') iff some state y of C and some cell j
 *   have an orbit of y + e_j that ends on C' (Lemma lem:edge).
 *   A closed class is a strongly connected component of G1 that no edge leaves.
 *
 * Usage:  g1ring RULE N [CYCLEFILE] [EDGEFILE [CODE]]
 *   prints a summary (key=value lines) to stdout;
 *   CYCLEFILE (optional): one line per cycle: id rep length codes scc closed outdeg
 *   EDGEFILE  (optional): one line per edge: from to y j  (a witness: y is a state of the cycle 'from' and the
 *             orbit of y + e_j ends on the cycle 'to')
 * codes = bitmask over the 8 codes v = 4a+2b+c that occur in some state of the cycle.
 * Memory: 4 * 2^N bytes (labels) + 2^N / 8 (periodic bits) + the cycle and edge lists.
 * Self-contained; nothing is read from the repository.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int n; static uint32_t MASK; static int RULE;
static uint32_t *label;      /* cycle id of the cycle on which the orbit of x ends */
static uint64_t *perbits;    /* periodic states */
#define UNV 0xFFFFFFFFu
#define INP 0xFFFFFFFEu

static inline uint32_t rotl1(uint32_t x){ return ((x<<1)|(x>>(n-1))) & MASK; } /* bit i <- x_{i-1} */
static inline uint32_t rotr1(uint32_t x){ return ((x>>1)|(x<<(n-1))) & MASK; } /* bit i <- x_{i+1} */

static inline uint32_t step(uint32_t x){
    uint32_t l = rotl1(x), r = rotr1(x), y = 0;
    for (int v = 0; v < 8; v++) if ((RULE >> v) & 1) {
        uint32_t t = ((v&4)? l : ~l) & ((v&2)? x : ~x) & ((v&1)? r : ~r);
        y |= t;
    }
    return y & MASK;
}
static inline int codes_of(uint32_t x){
    uint32_t l = rotl1(x), r = rotr1(x); int c = 0;
    for (int v = 0; v < 8; v++) {
        uint32_t t = ((v&4)? l : ~l) & ((v&2)? x : ~x) & ((v&1)? r : ~r) & MASK;
        if (t) c |= 1<<v;
    }
    return c;
}

typedef struct { uint32_t rep, len; int codes; } cyc_t;
static cyc_t *cyc; static uint32_t ncyc = 0, capcyc = 0;

static void addcyc(uint32_t rep, uint32_t len, int codes){
    if (ncyc == capcyc){ capcyc = capcyc? 2*capcyc : 1024; cyc = realloc(cyc, capcyc*sizeof(cyc_t)); }
    cyc[ncyc].rep = rep; cyc[ncyc].len = len; cyc[ncyc].codes = codes; ncyc++;
}

int main(int argc, char **argv){
    if (argc < 3){ fprintf(stderr, "usage: %s RULE N [CYCLEFILE] [EDGEFILE]\n", argv[0]); return 1; }
    RULE = atoi(argv[1]); n = atoi(argv[2]);
    if (n < 3 || n > 30){ fprintf(stderr, "n out of range\n"); return 1; }
    MASK = (n == 32)? 0xFFFFFFFFu : ((1u<<n) - 1u);
    uint64_t N = 1ull << n;
    label = malloc(N * sizeof(uint32_t));
    perbits = calloc(N/64 + 1, sizeof(uint64_t));
    if (!label || !perbits){ fprintf(stderr, "out of memory\n"); return 1; }
    memset(label, 0xFF, N * sizeof(uint32_t));
    uint32_t *path = NULL; uint64_t cappath = 0;
    uint64_t nper = 0;
    for (uint64_t x0 = 0; x0 < N; x0++){
        if (label[x0] != UNV) continue;
        uint64_t len = 0; uint32_t y = (uint32_t)x0;
        while (label[y] == UNV){
            if (len == cappath){ cappath = cappath? 2*cappath : (1u<<16); path = realloc(path, cappath*sizeof(uint32_t)); }
            path[len++] = y; label[y] = INP; y = step(y);
        }
        uint32_t cid;
        if (label[y] == INP){                 /* a new cycle through y */
            cid = ncyc; uint32_t z = y, L = 0; int cm = 0;
            do { label[z] = cid; perbits[z>>6] |= 1ull<<(z&63); cm |= codes_of(z); L++; z = step(z); } while (z != y);
            addcyc(y, L, cm); nper += L;
        } else cid = label[y];
        for (uint64_t k = 0; k < len; k++) if (label[path[k]] == INP) label[path[k]] = cid;
    }
    free(path);
    /* one-flip graph */
    uint32_t *stamp = malloc(ncyc * sizeof(uint32_t));
    for (uint32_t c = 0; c < ncyc; c++) stamp[c] = UNV;
    uint64_t *off = malloc((ncyc+1) * sizeof(uint64_t));
    uint32_t *adj = NULL, *wst = NULL; uint8_t *wcell = NULL; uint64_t nadj = 0, capadj = 0;
    for (uint32_t c = 0; c < ncyc; c++){
        off[c] = nadj; stamp[c] = c;
        uint32_t y = cyc[c].rep;
        for (uint32_t s = 0; s < cyc[c].len; s++){
            for (int j = 0; j < n; j++){
                uint32_t t = label[y ^ (1u<<j)];
                if (stamp[t] != c){
                    stamp[t] = c;
                    if (nadj == capadj){ capadj = capadj? 2*capadj : (1u<<16); adj = realloc(adj, capadj*sizeof(uint32_t));
                        wst = realloc(wst, capadj*sizeof(uint32_t)); wcell = realloc(wcell, capadj); }
                    wst[nadj] = y; wcell[nadj] = (uint8_t)j; adj[nadj++] = t;
                }
            }
            y = step(y);
        }
    }
    off[ncyc] = nadj;
    /* Tarjan SCC, iterative */
    int32_t *idx = malloc(ncyc*sizeof(int32_t)), *low = malloc(ncyc*sizeof(int32_t));
    uint32_t *scc = malloc(ncyc*sizeof(uint32_t)); char *onst = calloc(ncyc,1);
    uint32_t *st = malloc(ncyc*sizeof(uint32_t)); uint32_t sp = 0;
    uint32_t *cs = malloc(ncyc*sizeof(uint32_t)); uint64_t *ce = malloc(ncyc*sizeof(uint64_t));
    for (uint32_t c = 0; c < ncyc; c++) idx[c] = -1;
    int32_t counter = 0; uint32_t nscc = 0;
    for (uint32_t r = 0; r < ncyc; r++){
        if (idx[r] >= 0) continue;
        uint32_t csp = 0; cs[csp] = r; ce[csp] = off[r]; csp++;
        idx[r] = low[r] = counter++; st[sp++] = r; onst[r] = 1;
        while (csp){
            uint32_t v = cs[csp-1];
            if (ce[csp-1] < off[v+1]){
                uint32_t w = adj[ce[csp-1]++];
                if (idx[w] < 0){ idx[w] = low[w] = counter++; st[sp++] = w; onst[w] = 1; cs[csp] = w; ce[csp] = off[w]; csp++; }
                else if (onst[w] && idx[w] < low[v]) low[v] = idx[w];
            } else {
                if (low[v] == idx[v]){
                    uint32_t w; do { w = st[--sp]; onst[w] = 0; scc[w] = nscc; } while (w != v);
                    nscc++;
                }
                csp--;
                if (csp){ uint32_t u = cs[csp-1]; if (low[v] < low[u]) low[u] = low[v]; }
            }
        }
    }
    char *leaves = calloc(nscc, 1); uint32_t *sccsize = calloc(nscc, sizeof(uint32_t)); int *scccodes = calloc(nscc, sizeof(int));
    for (uint32_t c = 0; c < ncyc; c++){
        sccsize[scc[c]]++; scccodes[scc[c]] |= cyc[c].codes;
        for (uint64_t e = off[c]; e < off[c+1]; e++) if (scc[adj[e]] != scc[c]) leaves[scc[c]] = 1;
    }
    uint32_t nclosed = 0;
    for (uint32_t s = 0; s < nscc; s++) if (!leaves[s]) nclosed++;
    printf("rule=%d\nn=%d\ncycles=%u\nperiodic_states=%llu\nedges=%llu\nsccs=%u\nclosed_classes=%u\n",
           RULE, n, ncyc, (unsigned long long)nper, (unsigned long long)nadj, nscc, nclosed);
    int k = 0;
    for (uint32_t s = 0; s < nscc; s++) if (!leaves[s]){
        printf("closed_class_%d: scc=%u size=%u codes=", k, s, sccsize[s]);
        for (int v = 0; v < 8; v++) if (scccodes[s] & (1<<v)) printf("%d", v);
        printf("\n"); k++;
    }
    /* special states: 0, all ones, checkerboards */
    uint32_t cb = 0; for (int i = 1; i < n; i += 2) cb |= 1u<<i;
    uint32_t sp_states[4] = {0, MASK, cb, cb ^ MASK}; const char *sp_names[4] = {"zero", "ones", "cb_odd", "cb_even"};
    for (int q = 0; q < 4; q++){
        if (q >= 2 && (n & 1)) continue;
        uint32_t x = sp_states[q]; uint32_t c = label[x];
        printf("special_%s: periodic=%d cycle=%u len=%u closed=%d\n", sp_names[q],
               (int)((perbits[x>>6]>>(x&63))&1), c, cyc[c].len, (int)!leaves[scc[c]]);
    }
    if (argc >= 4){
        FILE *f = fopen(argv[3], "w");
        for (uint32_t c = 0; c < ncyc; c++)
            fprintf(f, "%u %u %u %d %u %d %llu\n", c, cyc[c].rep, cyc[c].len, cyc[c].codes, scc[c], (int)!leaves[scc[c]],
                    (unsigned long long)(off[c+1]-off[c]));
        fclose(f);
    }
    if (argc >= 5){
        /* optional 5th argument CODE (0..7): write only the edges from a cycle without the code CODE into a cycle
           with the code CODE */
        int filt = (argc >= 6)? atoi(argv[5]) : -1;
        FILE *f = fopen(argv[4], "w");
        for (uint32_t c = 0; c < ncyc; c++) for (uint64_t e = off[c]; e < off[c+1]; e++){
            if (filt >= 0 && !(!((cyc[c].codes >> filt) & 1) && ((cyc[adj[e]].codes >> filt) & 1))) continue;
            fprintf(f, "%u %u %u %d\n", c, adj[e], wst[e], (int)wcell[e]);
        }
        fclose(f);
    }
    return 0;
}
