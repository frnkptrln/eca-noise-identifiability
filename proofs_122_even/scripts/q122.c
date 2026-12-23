/* q122.c -- cycles, one-flip graph G1, strongly connected components and closed classes of rule 122 on the ring of
 * n cells (3 <= n <= 62), WITHOUT an array over all 2^n states.
 *
 * Method.
 *   (1) By Theorem 122:thm:checker of the paper, a periodic state of rule 122 that contains the code 010 is a
 *       checkerboard state. So every cycle other than CB consists of states without 010. The program enumerates one
 *       representative x (the numerically smallest rotation) of every rotation class of states without the code 010,
 *       follows the orbit of x to its cycle (Brent's cycle search), and records the cycle together with all its
 *       rotations. The checkerboard cycle is added by hand for even n. Every periodic state is then in the hash
 *       table H (state -> cycle id): a periodic state y without 010 has a smallest rotation x = sigma^a y, which is
 *       enumerated and periodic, so its cycle and all rotations of it, among them the cycle of y, are recorded.
 *   (2) G1: for one cycle C of every rotation class, every state y of C and every cell j, the cycle on which the
 *       orbit of y + e_j ends is looked up in H. The edges out of sigma^a C are the rotations by a of the edges out
 *       of C (F commutes with sigma). If the orbit of some y + e_j ends on a periodic state that is not in H, the
 *       program stops with an error: this is an internal test of (1).
 *   (3) Tarjan's algorithm, closed classes, codes, as in proofs_open_c/scripts/g1ring.c; the output has the same
 *       keys, so that for n <= 30 it can be compared line by line with proofs_open_c/out/g1/g1_122_N.txt.
 *
 * Conventions as in g1ring.c: cell i is bit i; (Fx)_i = f(x_{i-1}, x_i, x_{i+1}); code v = 4a+2b+c.
 * Usage: q122 N [CLASSFILE [WITNESSFILE [D]]]      (a file name "-" means: no such file)
 *   D (optional, default 0): if D > 0, step (1) is shortened: for every enumerated representative x the state
 *       c = smallest rotation of F^D(x) is computed, and the cycle search starts from c, and only if c was not met
 *       before (a second hash table holds the states c met so far). This finds the same cycles: if x is periodic,
 *       c lies on a rotation of the cycle of x, and either this c is searched now or it was searched when it was
 *       met first. For D = 0 and for D > 0 the output must be identical except for the lines start_states,
 *       distinct_images and max_brent_length.
 *   CLASSFILE (optional): one line per rotation class of cycles:
 *       class rep(hex, a state of the cycle) period orbit_size codes scc_of_first closed outdeg_of_first
 *   WITNESSFILE (optional): for every rotation class of cycles that has an edge of G1 into {0} or into CB (the
 *       classes of {0} and CB themselves included), one line per target:  class target(zero|cb) y(hex) j count
 *       (y a state of the representative cycle; the orbit of y + e_j ends on the target; count = the number of pairs
 *       (y, j) of the representative cycle with that end).
 * Memory: the hash table of the periodic states (12 bytes per slot, at most half full), the edge list.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; typedef uint32_t u32;

static int n; static u64 MASK;
static inline u64 rotl1(u64 x){ return ((x<<1)|(x>>(n-1))) & MASK; }   /* bit i <- x_{i-1} */
static inline u64 rotr1(u64 x){ return ((x>>1)|(x<<(n-1))) & MASK; }   /* bit i <- x_{i+1} */
static inline u64 rotl(u64 x, int a){ a %= n; if (!a) return x; return ((x<<a)|(x>>(n-a))) & MASK; }
static inline u64 step(u64 x){ u64 l = rotl1(x), r = rotr1(x); return (l|r) & ~(l&x&r) & MASK; }
static u64 step_table(u64 x){   /* rule 122 from its number, for the self-test */
    u64 l = rotl1(x), r = rotr1(x), y = 0;
    for (int v = 0; v < 8; v++) if ((122 >> v) & 1) y |= ((v&4)? l : ~l) & ((v&2)? x : ~x) & ((v&1)? r : ~r);
    return y & MASK;
}
static inline int codes_of(u64 x){
    u64 l = rotl1(x), r = rotr1(x); int c = 0;
    for (int v = 0; v < 8; v++){
        u64 t = ((v&4)? l : ~l) & ((v&2)? x : ~x) & ((v&1)? r : ~r) & MASK;
        if (t) c |= 1<<v;
    }
    return c;
}
static u64 maxbrent = 0;
static inline u64 find_periodic(u64 x0){      /* a state of the cycle on which the orbit of x0 ends */
    u64 power = 1, lam = 1, tort = x0, hare = step(x0);
    while (tort != hare){
        if (power == lam){ tort = hare; power <<= 1; lam = 0; }
        hare = step(hare); lam++;
    }
    if (power + lam > maxbrent) maxbrent = power + lam;
    return hare;
}

/* hash table: periodic state -> cycle id */
#define NONE 0xFFFFFFFFu
static u64 *hk; static u32 *hv; static u64 hcap = 0, hcnt = 0;
static inline u64 hmix(u64 k){ k ^= k >> 31; k *= 0x9E3779B97F4A7C15ULL; k ^= k >> 29; k *= 0xBF58476D1CE4E5B9ULL; k ^= k >> 32; return k; }
static inline u32 lookup(u64 x){
    u64 i = hmix(x) & (hcap-1);
    while (hk[i]){ if (hk[i] == x+1) return hv[i]; i = (i+1) & (hcap-1); }
    return NONE;
}
static void rawinsert(u64 key, u32 v){
    u64 i = hmix(key-1) & (hcap-1);
    while (hk[i]) i = (i+1) & (hcap-1);
    hk[i] = key; hv[i] = v;
}
static void insert(u64 x, u32 v){
    if (2*(hcnt+1) > hcap){
        u64 oc = hcap; u64 *ok = hk; u32 *ov = hv;
        hcap = 2*hcap;
        hk = calloc(hcap, sizeof(u64)); hv = malloc(hcap*sizeof(u32));
        if (!hk || !hv){ fprintf(stderr, "out of memory\n"); exit(1); }
        for (u64 i = 0; i < oc; i++) if (ok[i]) rawinsert(ok[i], ov[i]);
        free(ok); free(ov);
    }
    rawinsert(x+1, v); hcnt++;
}

/* the cycle on which the orbit of x ends, when every periodic state is already in the table: the table is probed
   at the steps 0, 1, 2, 4, 8, ... of the orbit (a state of the orbit is in the table iff it is periodic, and once
   the orbit is periodic it stays so). With a limit: after 2^limitlog steps without a hit it returns NONE. */
static inline u32 label_by_probe(u64 x, int limitlog){
    u32 id = lookup(x); if (id != NONE) return id;
    u64 t = 0, next = 1, lim = 1ull << limitlog;
    for (;;){
        x = step(x); t++;
        if (t == next){ id = lookup(x); if (id != NONE) return id; if (next >= lim) return NONE; next <<= 1; }
    }
}
/* rotation classes of cycles, and cycles */
typedef struct { u64 z0; u32 per, orb, first; int codes; } cls_t;
static cls_t *cls; static u32 ncls = 0, capcls = 0;
static u32 *ccls, *coff; static u32 ncyc = 0, capcyc = 0;
static u64 nper = 0, nstarts = 0, nimages = 0;
static int DEPTH = 0;
/* second hash table: the states c = smallest rotation of F^D(x) met so far */
static u64 *sk; static u64 scap = 0, scnt = 0;
static int seen_insert(u64 x){      /* 1 if x is new */
    if (2*(scnt+1) > scap){
        u64 oc = scap; u64 *ok = sk;
        scap = scap? 2*scap : (1u<<16);
        sk = calloc(scap, sizeof(u64));
        if (!sk){ fprintf(stderr, "out of memory\n"); exit(1); }
        for (u64 i = 0; i < oc; i++) if (ok[i]){ u64 q = hmix(ok[i]-1) & (scap-1); while (sk[q]) q = (q+1) & (scap-1); sk[q] = ok[i]; }
        free(ok);
    }
    u64 i = hmix(x) & (scap-1);
    while (sk[i]){ if (sk[i] == x+1) return 0; i = (i+1) & (scap-1); }
    sk[i] = x+1; scnt++; return 1;
}

static void process(u64 x){
    nstarts++;
    if (DEPTH > 0){
        for (int d = 0; d < DEPTH; d++) x = step(x);
        u64 c = x, y = x;
        for (int a = 1; a < n; a++){ y = rotl1(y); if (y < c) c = y; }
        if (!seen_insert(c)) return;
        nimages++; x = c;
        if (label_by_probe(x, 12) != NONE) return;      /* ends on a cycle that is already recorded */
    }
    u64 z = find_periodic(x);
    if (lookup(z) != NONE) return;
    if (ncls == capcls){ capcls = capcls? 2*capcls : 1024; cls = realloc(cls, capcls*sizeof(cls_t)); }
    cls_t *c = &cls[ncls];
    c->z0 = z; c->first = ncyc; c->codes = 0; c->per = 0;
    u64 y = z; do { c->codes |= codes_of(y); c->per++; y = step(y); } while (y != z);
    int a;
    for (a = 0; a < n; a++){
        u64 za = rotl(z, a);
        if (a > 0 && lookup(za) != NONE) break;
        if (ncyc == capcyc){ capcyc = capcyc? 2*capcyc : 4096; ccls = realloc(ccls, capcyc*sizeof(u32)); coff = realloc(coff, capcyc*sizeof(u32)); }
        ccls[ncyc] = ncls; coff[ncyc] = (u32)a;
        y = za; do { insert(y, ncyc); y = step(y); } while (y != za);
        ncyc++;
    }
    c->orb = (u32)a; nper += (u64)c->per * c->orb;
    ncls++;
}

static void rec(int pos, u64 x, int b1, int b2){   /* bits n-1..pos+1 are set; b1 = bit pos+1, b2 = bit pos+2 */
    if (pos < 0){
        if (~rotl1(x) & x & ~rotr1(x) & MASK) return;          /* contains 010 on the ring */
        u64 y = x;
        for (int a = 1; a < n; a++){ y = rotl1(y); if (y < x) return; }   /* not the smallest rotation */
        process(x);
        return;
    }
    if (pos == n-1){ rec(pos-1, x, 0, 1); return; }             /* top bit 0 (x is not 0 and not all ones) */
    if (!(b2 == 0 && b1 == 1)) { if (pos > 0) rec(pos-1, x, 0, b1); } /* bit 0 must be 1 */
    rec(pos-1, x | (1ull<<pos), 1, b1);
}

int main(int argc, char **argv){
    if (argc < 2){ fprintf(stderr, "usage: %s N [CLASSFILE]\n", argv[0]); return 1; }
    n = atoi(argv[1]); if (argc >= 5) DEPTH = atoi(argv[4]);
    if (n < 3 || n > 62){ fprintf(stderr, "n out of range\n"); return 1; }
    MASK = (1ull<<n) - 1ull;
    /* self-test of the bit formula for rule 122 */
    { u64 s = 0x9E3779B97F4A7C15ULL;
      for (int q = 0; q < 2000; q++){ s = s*6364136223846793005ULL + 1442695040888963407ULL; u64 x = (s >> 1) & MASK;
          if (step(x) != step_table(x)){ fprintf(stderr, "self-test failed\n"); return 1; } } }
    hcap = 1u<<16; hk = calloc(hcap, sizeof(u64)); hv = malloc(hcap*sizeof(u32));
    u64 cbodd = 0; for (int i = 1; i < n; i += 2) cbodd |= 1ull<<i;
    process(0); process(MASK);
    if (!(n & 1)) process(cbodd);
    rec(n-1, 0, 1, 1);
    /* one-flip graph */
    u32 *stamp = malloc((size_t)ncyc*sizeof(u32)); for (u32 c = 0; c < ncyc; c++) stamp[c] = NONE;
    u64 *off = malloc(((size_t)ncyc+1)*sizeof(u64));
    u32 *adj = NULL; u64 nadj = 0, capadj = 0;
    u32 *tmp = NULL; u64 ntmp, captmp = 0;
    FILE *wf = (argc >= 4 && strcmp(argv[3], "-"))? fopen(argv[3], "w") : NULL;
    free(sk); sk = NULL;
    u32 idzero0 = lookup(0), idcb0 = (n & 1)? NONE : lookup(cbodd);
    for (u32 k = 0; k < ncls; k++){
        u32 id0 = cls[k].first; ntmp = 0; stamp[id0] = id0;
        u64 y = cls[k].z0;
        u64 wy[2] = {0, 0}, wn[2] = {0, 0}; int wj[2] = {0, 0};
        for (u32 s = 0; s < cls[k].per; s++){
            for (int j = 0; j < n; j++){
                u32 t = label_by_probe(y ^ (1ull<<j), 24);
                if (t == NONE) t = lookup(find_periodic(y ^ (1ull<<j)));
                if (t == NONE){ fprintf(stderr, "error: a periodic state outside the enumeration\n"); return 2; }
                if (t != id0 && (t == idzero0 || t == idcb0)){ int w = (t == idcb0); if (!wn[w]){ wy[w] = y; wj[w] = j; } wn[w]++; }
                if (stamp[t] != id0){
                    stamp[t] = id0;
                    if (ntmp == captmp){ captmp = captmp? 2*captmp : 4096; tmp = realloc(tmp, captmp*sizeof(u32)); }
                    tmp[ntmp++] = t;
                }
            }
            y = step(y);
        }
        if (wf) for (int w = 0; w < 2; w++) if (wn[w])
            fprintf(wf, "%u %s %llx %d %llu\n", k, w? "cb" : "zero", (unsigned long long)wy[w], wj[w], (unsigned long long)wn[w]);
        for (u32 a = 0; a < cls[k].orb; a++){
            off[id0 + a] = nadj;
            if (nadj + ntmp > capadj){ capadj = 2*(nadj + ntmp) + 1024; adj = realloc(adj, capadj*sizeof(u32)); if (!adj){ fprintf(stderr, "out of memory\n"); return 1; } }
            for (u64 q = 0; q < ntmp; q++){
                u32 t = tmp[q]; cls_t *ct = &cls[ccls[t]];
                adj[nadj++] = ct->first + (coff[t] + a) % ct->orb;
            }
        }
    }
    off[ncyc] = nadj;
    if (wf) fclose(wf);
    /* Tarjan SCC, iterative (as in g1ring.c) */
    int32_t *idx = malloc((size_t)ncyc*sizeof(int32_t)), *low = malloc((size_t)ncyc*sizeof(int32_t));
    u32 *scc = malloc((size_t)ncyc*sizeof(u32)); char *onst = calloc(ncyc,1);
    u32 *st = malloc((size_t)ncyc*sizeof(u32)); u32 sp = 0;
    u32 *cs = malloc((size_t)ncyc*sizeof(u32)); u64 *ce = malloc((size_t)ncyc*sizeof(u64));
    for (u32 c = 0; c < ncyc; c++) idx[c] = -1;
    int32_t counter = 0; u32 nscc = 0;
    for (u32 r = 0; r < ncyc; r++){
        if (idx[r] >= 0) continue;
        u32 csp = 0; cs[csp] = r; ce[csp] = off[r]; csp++;
        idx[r] = low[r] = counter++; st[sp++] = r; onst[r] = 1;
        while (csp){
            u32 v = cs[csp-1];
            if (ce[csp-1] < off[v+1]){
                u32 w = adj[ce[csp-1]++];
                if (idx[w] < 0){ idx[w] = low[w] = counter++; st[sp++] = w; onst[w] = 1; cs[csp] = w; ce[csp] = off[w]; csp++; }
                else if (onst[w] && idx[w] < low[v]) low[v] = idx[w];
            } else {
                if (low[v] == idx[v]){ u32 w; do { w = st[--sp]; onst[w] = 0; scc[w] = nscc; } while (w != v); nscc++; }
                csp--;
                if (csp){ u32 u = cs[csp-1]; if (low[v] < low[u]) low[u] = low[v]; }
            }
        }
    }
    char *leaves = calloc(nscc, 1); u32 *sccsize = calloc(nscc, sizeof(u32)); int *scccodes = calloc(nscc, sizeof(int));
    for (u32 c = 0; c < ncyc; c++){
        sccsize[scc[c]]++; scccodes[scc[c]] |= cls[ccls[c]].codes;
        for (u64 e = off[c]; e < off[c+1]; e++) if (scc[adj[e]] != scc[c]) leaves[scc[c]] = 1;
    }
    u32 nclosed = 0; for (u32 s = 0; s < nscc; s++) if (!leaves[s]) nclosed++;
    printf("rule=122\nn=%d\ncycles=%u\nperiodic_states=%llu\nedges=%llu\nsccs=%u\nclosed_classes=%u\n",
           n, ncyc, (unsigned long long)nper, (unsigned long long)nadj, nscc, nclosed);
    int k = 0;
    for (u32 s = 0; s < nscc; s++) if (!leaves[s]){
        printf("closed_class_%d: size=%u codes=", k, sccsize[s]);
        for (int v = 0; v < 8; v++) if (scccodes[s] & (1<<v)) printf("%d", v);
        printf("\n"); k++;
    }
    u32 idzero = lookup(0);
    printf("special_zero: periodic=1 len=%u closed=%d\n", cls[ccls[idzero]].per, (int)!leaves[scc[idzero]]);
    u32 idcb = NONE;
    if (!(n & 1)){
        idcb = lookup(cbodd);
        printf("special_cb: periodic=1 len=%u closed=%d\n", cls[ccls[idcb]].per, (int)!leaves[scc[idcb]]);
    }
    /* cycles with a directed path of G1 to {0} or to CB (backward search) */
    u64 *roff = calloc((size_t)ncyc+2, sizeof(u64)); u32 *radj = malloc((nadj? nadj : 1)*sizeof(u32));
    for (u64 e = 0; e < nadj; e++) roff[adj[e]+2]++;
    for (u32 c = 0; c < ncyc; c++) roff[c+2] += roff[c+1];
    for (u32 c = 0; c < ncyc; c++) for (u64 e = off[c]; e < off[c+1]; e++) radj[roff[adj[e]+1]++] = c;
    for (int which = 0; which < 2; which++){
        u32 root = which? idcb : idzero; if (root == NONE) continue;
        char *seen = calloc(ncyc, 1); u32 *q = malloc((size_t)ncyc*sizeof(u32)); u32 qh = 0, qt = 0, cnt = 0;
        seen[root] = 1; q[qt++] = root;
        while (qh < qt){ u32 v = q[qh++]; cnt++;
            for (u64 e = roff[v]; e < roff[v+1]; e++){ u32 w = radj[e]; if (!seen[w]){ seen[w] = 1; q[qt++] = w; } } }
        printf("cycles_with_path_to_%s=%u\n", which? "cb" : "zero", cnt);
        printf("in_degree_of_%s=%llu\n", which? "cb" : "zero", (unsigned long long)(roff[root+1]-roff[root]));
        free(seen); free(q);
    }
    printf("out_degree_of_zero=%llu\n", (unsigned long long)(off[idzero+1]-off[idzero]));
    if (idcb != NONE){
        printf("out_degree_of_cb=%llu\n", (unsigned long long)(off[idcb+1]-off[idcb]));
        if (off[idcb+1] > off[idcb]){ u32 t = adj[off[idcb]]; cls_t *ct = &cls[ccls[t]];
            printf("out_neighbour_of_cb: class=%u period=%u orbit=%u codes=", ccls[t], ct->per, ct->orb);
            for (int v = 0; v < 8; v++) if (ct->codes & (1<<v)) printf("%d", v);
            printf(" closed=%d\n", (int)!leaves[scc[t]]); }
    }
    printf("rotation_classes_of_cycles=%u\nstart_states=%llu\ndistinct_images=%llu\nmax_brent_length=%llu\n", ncls,
           (unsigned long long)nstarts, (unsigned long long)nimages, (unsigned long long)maxbrent);
    if (argc >= 3 && strcmp(argv[2], "-")){
        FILE *f = fopen(argv[2], "w");
        for (u32 c = 0; c < ncls; c++){ u32 id = cls[c].first;
            fprintf(f, "%u %llx %u %u %d %u %d %llu\n", c, (unsigned long long)cls[c].z0, cls[c].per, cls[c].orb, cls[c].codes,
                    scc[id], (int)!leaves[scc[id]], (unsigned long long)(off[id+1]-off[id])); }
        fclose(f);
    }
    return 0;
}
