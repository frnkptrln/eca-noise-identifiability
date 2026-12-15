/* g1v.c -- verification code for proofs_open_c (written independently of proofs_open_c/scripts).
 *
 * Exhaustive one-flip graph G1 of an elementary rule on the ring of n cells (n <= 30).
 *   cells 0..n-1, bit i of a state = cell i; (Fx)_i = f(x_{i-1}, x_i, x_{i+1}); code index 4a+2b+c.
 *   G1: nodes = cycles; C -> C' (C != C') iff the orbit of x + e_j ends on C' for some x in C, cell j
 *   (paper, Lemma lem:edge).  Closed class = strongly connected component without leaving edge.
 *
 * Usage: g1v RULE N OUTPREFIX
 *   writes OUTPREFIX.txt (summary, "key value" lines) and OUTPREFIX.cyc (binary per-cycle records)
 *
 * Memory: 3 bytes per state (24-bit labels) + per-cycle arrays + edges.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

static int n, RULE;
static uint32_t MASK;
static uint32_t rm[8];

static inline uint32_t rotl1(uint32_t x) { return ((x << 1) | (x >> (n - 1))) & MASK; } /* bit i = x_{i-1}: sigma */
static inline uint32_t rotr1(uint32_t x) { return ((x >> 1) | (x << (n - 1))) & MASK; } /* bit i = x_{i+1} */

static inline uint32_t step(uint32_t x) {
    uint32_t L = rotl1(x), R = rotr1(x), nL = ~L, nx = ~x, nR = ~R;
    uint32_t y = (rm[0] & nL & nx & nR) | (rm[1] & nL & nx & R) | (rm[2] & nL & x & nR) | (rm[3] & nL & x & R) |
                 (rm[4] & L & nx & nR) | (rm[5] & L & nx & R) | (rm[6] & L & x & nR) | (rm[7] & L & x & R);
    return y & MASK;
}
static inline int codes(uint32_t x) {
    uint32_t L = rotl1(x), R = rotr1(x), nL = ~L & MASK, nx = ~x & MASK, nR = ~R & MASK;
    int m = 0;
    if (nL & nx & nR) m |= 1;
    if (nL & nx & R) m |= 2;
    if (nL & x & nR) m |= 4;
    if (nL & x & R) m |= 8;
    if (L & nx & nR) m |= 16;
    if (L & nx & R) m |= 32;
    if (L & x & nR) m |= 64;
    if (L & x & R) m |= 128;
    return m;
}

/* chi: number of cyclically consecutive pairs of ones with different parity (even n) */
static int chi_of(uint32_t x) {
    int first = -1, prev = -1, c = 0, k = 0;
    for (int i = 0; i < n; i++)
        if ((x >> i) & 1) {
            if (first < 0) first = i;
            else if ((prev & 1) != (i & 1)) c++;
            prev = i; k++;
        }
    if (k >= 2 && ((prev & 1) != (first & 1))) c++;
    return c;
}
/* domain state by the definition (paper 26:def): chi >= 2 and consecutive sources at distance >= 3;
   a source is a one whose predecessor among the ones (cyclic order) has the other parity. */
static int is_domain(uint32_t x) {
    int pos[32], k = 0;
    for (int i = 0; i < n; i++) if ((x >> i) & 1) pos[k++] = i;
    if (k < 2) return 0;
    int src[32], s = 0;
    for (int i = 0; i < k; i++) {
        int p = pos[(i + k - 1) % k];
        if ((p & 1) != (pos[i] & 1)) src[s++] = pos[i];
    }
    if (s < 2) return 0; /* chi = 0 */
    for (int i = 0; i < s; i++) {
        int d = (src[(i + 1) % s] - src[i] + n) % n;
        if (d < 3) return 0;
    }
    return 1;
}
static int is_doubled(uint32_t x) { /* x = Delta_0(v) or Delta_1(v) */
    int d0 = 1, d1 = 1;
    for (int i = 0; i < n / 2; i++) {
        if (((x >> (2 * i)) & 1) != ((x >> (2 * i + 1)) & 1)) d0 = 0;
        if (((x >> (2 * i + 1)) & 1) != ((x >> ((2 * i + 2) % n)) & 1)) d1 = 0;
    }
    return d0 || d1;
}

static uint8_t *lab;
#define UNV 0xFFFFFFu
#define INPROG 0xFFFFFEu
static inline uint32_t getl(uint32_t x) { const uint8_t *p = lab + 3 * (size_t)x; return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16); }
static inline void setl(uint32_t x, uint32_t v) { uint8_t *p = lab + 3 * (size_t)x; p[0] = (uint8_t)v; p[1] = (uint8_t)(v >> 8); p[2] = (uint8_t)(v >> 16); }

/* growable arrays */
typedef struct { uint32_t *a; size_t len, cap; } vec;
static void vpush(vec *v, uint32_t x) {
    if (v->len == v->cap) { v->cap = v->cap ? 2 * v->cap : 1024; v->a = realloc(v->a, v->cap * sizeof(uint32_t)); if (!v->a) { fprintf(stderr, "oom\n"); exit(2); } }
    v->a[v->len++] = x;
}

/* per-cycle flags */
#define F_ZERO 1u
#define F_ONE 2u
#define F_CB 4u
#define F_W 8u
#define F_SOME111 16u
#define F_ALL101 32u
#define F_SOME101 64u
#define F_DOM_ALL 128u
#define F_DOM_SOME 256u
#define F_EO_ALL 512u
#define F_EO_SOME 1024u
#define F_011_100 2048u
#define F_CHI_CONST 4096u
#define F_DOUBLED_ALL 8192u
#define F_CLOSED 16384u

typedef struct { uint32_t rep, period, scc, flags; uint8_t codes, codesflip, chi, pad; int32_t dist0; } cycrec;

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: g1v RULE N OUTPREFIX\n"); return 1; }
    RULE = atoi(argv[1]); n = atoi(argv[2]);
    if (n < 3 || n > 30) { fprintf(stderr, "n out of range\n"); return 1; }
    MASK = (n == 32) ? 0xFFFFFFFFu : ((1u << n) - 1);
    for (int c = 0; c < 8; c++) rm[c] = ((RULE >> c) & 1) ? 0xFFFFFFFFu : 0;
    const uint32_t N = 1u << n;
    double t0 = now();
    lab = malloc(3 * (size_t)N + 8);
    if (!lab) { fprintf(stderr, "oom lab\n"); return 2; }
    memset(lab, 0xFF, 3 * (size_t)N + 8);
    vec path = {0}, rep = {0}, per = {0};
    uint64_t nper = 0;
    for (uint64_t xx = 0; xx < N; xx++) {
        uint32_t x = (uint32_t)xx;
        if (getl(x) != UNV) continue;
        path.len = 0;
        uint32_t y = x;
        while (getl(y) == UNV) { setl(y, INPROG); vpush(&path, y); y = step(y); }
        uint32_t v = getl(y), lv;
        if (v == INPROG) {
            lv = (uint32_t)rep.len;
            if (lv >= INPROG) { fprintf(stderr, "too many cycles\n"); return 3; }
            uint32_t z = y, p = 0;
            do { setl(z, lv); z = step(z); p++; } while (z != y);
            vpush(&rep, y); vpush(&per, p); nper += p;
        } else lv = v;
        for (size_t i = 0; i < path.len; i++) if (getl(path.a[i]) == INPROG) setl(path.a[i], lv);
    }
    const uint32_t m = (uint32_t)rep.len;
    double t1 = now();
    fprintf(stderr, "rule %d n %d: labels done, %u cycles, %llu periodic states, %.1f s\n", RULE, n, m, (unsigned long long)nper, t1 - t0);

    cycrec *cy = calloc(m, sizeof(cycrec));
    uint32_t cb0 = 0, cb1 = 0, W[4] = {0, 0, 0, 0};
    if (n % 2 == 0) { for (int i = 0; i < n; i += 2) cb0 |= 1u << i; cb1 = cb0 << 1; }
    if (n % 4 == 0) { for (int i = 0; i < n; i++) if (i % 4 != 3) W[0] |= 1u << i; for (int r = 1; r < 4; r++) W[r] = rotl1(W[r - 1]); }
    const int do26 = (RULE == 26 && n % 2 == 0);
    const int do94 = (RULE == 94);
    const int do122 = (RULE == 122);
    uint64_t mixed101 = 0, mixedDom = 0, chi_nonconst = 0;
    for (uint32_t c = 0; c < m; c++) {
        cycrec *r = &cy[c];
        r->rep = rep.a[c]; r->period = per.a[c]; r->dist0 = -1;
        uint32_t z = r->rep, fl = 0; int cm = 0, cf = 0; int n101 = 0, ndom = 0, neo = 0, ndbl = 0;
        int chi0 = do26 ? chi_of(z) : 0, chiconst = 1;
        for (uint32_t s = 0; s < r->period; s++) {
            int cz = codes(z);
            cm |= cz;
            if (z == 0) fl |= F_ZERO;
            if (z == MASK) fl |= F_ONE;
            if (n % 2 == 0 && (z == cb0 || z == cb1)) fl |= F_CB;
            if (n % 4 == 0 && (z == W[0] || z == W[1] || z == W[2] || z == W[3])) fl |= F_W;
            if (cz & 128) fl |= F_SOME111;
            if (cz & 32) n101++;
            if ((cz & 8) && (cz & 16)) fl |= F_011_100;
            if (do26) {
                int ch = chi_of(z);
                if (ch != chi0) chiconst = 0;
                if (ch == 0) neo++;
                else if (is_domain(z)) ndom++;
            }
            if (do94 && n % 2 == 0 && is_doubled(z)) ndbl++;
            if (do122) {
                cf |= cz;
                for (int j = 0; j < n; j++) cf |= codes(z ^ (1u << j));
            }
            z = step(z);
        }
        if (z != r->rep) { fprintf(stderr, "cycle walk error\n"); return 4; }
        if (n101 == (int)r->period) fl |= F_ALL101;
        if (n101 > 0) fl |= F_SOME101;
        if (n101 > 0 && n101 < (int)r->period) mixed101++;
        if (do26) {
            if (ndom == (int)r->period) fl |= F_DOM_ALL;
            if (ndom > 0) fl |= F_DOM_SOME;
            if (ndom > 0 && ndom < (int)r->period) mixedDom++;
            if (neo == (int)r->period) fl |= F_EO_ALL;
            if (neo > 0) fl |= F_EO_SOME;
            if (chiconst) fl |= F_CHI_CONST; else chi_nonconst++;
        }
        if (do94 && n % 2 == 0 && ndbl == (int)r->period) fl |= F_DOUBLED_ALL;
        r->flags = fl; r->codes = (uint8_t)cm; r->codesflip = (uint8_t)cf; r->chi = (uint8_t)chi0;
    }
    double t2 = now();
    fprintf(stderr, "flags done %.1f s\n", t2 - t1);

    /* edges (CSR) */
    uint32_t *stamp = malloc((size_t)m * sizeof(uint32_t));
    for (uint32_t c = 0; c < m; c++) stamp[c] = UINT32_MAX;
    uint64_t *rowp = malloc(((size_t)m + 1) * sizeof(uint64_t));
    vec col = {0};
    /* rule 26: flips from cycles without 111 into cycles with 111 */
    uint64_t f26 = 0, f26_now = 0, e26 = 0, e26_dom = 0, e26_eo = 0, e26_oth = 0;
    uint64_t chi_viol = 0; int maxchirise = -100;
    char ex26[256] = "";
    rowp[0] = 0;
    for (uint32_t c = 0; c < m; c++) {
        uint32_t z = cy[c].rep;
        for (uint32_t s = 0; s < cy[c].period; s++) {
            for (int j = 0; j < n; j++) {
                uint32_t w = z ^ (1u << j);
                uint32_t t = getl(w);
                if (t == c) continue;
                if (do26 && !(cy[c].flags & F_SOME111) && (cy[t].flags & F_SOME111)) {
                    f26++;
                    if (codes(w) & 128) f26_now++;
                    if (!ex26[0]) snprintf(ex26, sizeof ex26, "y=%u j=%d target_rep=%u", z, j, cy[t].rep);
                }
                if (stamp[t] != c) {
                    stamp[t] = c; vpush(&col, t);
                    if (do26) {
                        int rise = (int)cy[t].chi - (int)cy[c].chi;
                        if (rise > maxchirise) maxchirise = rise;
                        if (rise > 2) chi_viol++;
                        if (!(cy[c].flags & F_SOME111) && (cy[t].flags & F_SOME111)) {
                            e26++;
                            if (cy[c].flags & F_DOM_ALL) e26_dom++;
                            else if (cy[c].flags & F_EO_ALL) e26_eo++;
                            else e26_oth++;
                        }
                    }
                }
            }
            z = step(z);
        }
        rowp[c + 1] = col.len;
    }
    const uint64_t ne = col.len;
    free(lab); lab = NULL;
    double t3 = now();
    fprintf(stderr, "edges done: %llu edges, %.1f s\n", (unsigned long long)ne, t3 - t2);

    /* Tarjan SCC, iterative */
    int64_t *idx = malloc((size_t)m * sizeof(int64_t)), *low = malloc((size_t)m * sizeof(int64_t));
    uint8_t *onst = calloc(m, 1);
    uint32_t *stk = malloc((size_t)m * sizeof(uint32_t)), *csn = malloc((size_t)m * sizeof(uint32_t));
    uint64_t *cse = malloc((size_t)m * sizeof(uint64_t));
    for (uint32_t c = 0; c < m; c++) idx[c] = -1;
    int64_t counter = 0; uint32_t nscc = 0; size_t sp = 0, csp = 0;
    for (uint32_t v0 = 0; v0 < m; v0++) {
        if (idx[v0] >= 0) continue;
        idx[v0] = low[v0] = counter++; stk[sp++] = v0; onst[v0] = 1; csn[csp] = v0; cse[csp] = rowp[v0]; csp++;
        while (csp) {
            uint32_t u = csn[csp - 1];
            if (cse[csp - 1] < rowp[u + 1]) {
                uint32_t w = col.a[cse[csp - 1]++];
                if (idx[w] < 0) { idx[w] = low[w] = counter++; stk[sp++] = w; onst[w] = 1; csn[csp] = w; cse[csp] = rowp[w]; csp++; }
                else if (onst[w] && idx[w] < low[u]) low[u] = idx[w];
            } else {
                csp--;
                if (low[u] == idx[u]) {
                    uint32_t w;
                    do { w = stk[--sp]; onst[w] = 0; cy[w].scc = nscc; } while (w != u);
                    nscc++;
                }
                if (csp) { uint32_t p = csn[csp - 1]; if (low[u] < low[p]) low[p] = low[u]; }
            }
        }
    }
    uint8_t *closed = malloc(nscc); memset(closed, 1, nscc);
    for (uint32_t c = 0; c < m; c++) for (uint64_t e = rowp[c]; e < rowp[c + 1]; e++) if (cy[col.a[e]].scc != cy[c].scc) closed[cy[c].scc] = 0;
    uint32_t nclosed = 0; for (uint32_t s = 0; s < nscc; s++) nclosed += closed[s];
    for (uint32_t c = 0; c < m; c++) if (closed[cy[c].scc]) cy[c].flags |= F_CLOSED;

    /* BFS distance (number of G1 edges) from every cycle to the cycle of the zero state, if 0 is periodic */
    int zc = -1;
    for (uint32_t c = 0; c < m; c++) if (cy[c].flags & F_ZERO) zc = (int)c;
    int maxdist = -1; uint32_t unreach = 0;
    if (zc >= 0) {
        uint64_t *rrow = calloc((size_t)m + 1, sizeof(uint64_t));
        for (uint64_t e = 0; e < ne; e++) rrow[col.a[e] + 1]++;
        for (uint32_t c = 0; c < m; c++) rrow[c + 1] += rrow[c];
        uint32_t *rcol = malloc((ne ? ne : 1) * sizeof(uint32_t));
        uint64_t *fill = malloc(((size_t)m + 1) * sizeof(uint64_t)); memcpy(fill, rrow, ((size_t)m + 1) * sizeof(uint64_t));
        for (uint32_t c = 0; c < m; c++) for (uint64_t e = rowp[c]; e < rowp[c + 1]; e++) rcol[fill[col.a[e]]++] = c;
        uint32_t *q = malloc((size_t)m * sizeof(uint32_t)); size_t qh = 0, qt = 0;
        cy[zc].dist0 = 0; q[qt++] = (uint32_t)zc;
        while (qh < qt) {
            uint32_t u = q[qh++];
            for (uint64_t e = rrow[u]; e < rrow[u + 1]; e++) { uint32_t w = rcol[e]; if (cy[w].dist0 < 0) { cy[w].dist0 = cy[u].dist0 + 1; q[qt++] = w; } }
        }
        for (uint32_t c = 0; c < m; c++) { if (cy[c].dist0 < 0) unreach++; else if (cy[c].dist0 > maxdist) maxdist = cy[c].dist0; }
        free(rrow); free(rcol); free(fill); free(q);
    }
    double t4 = now();

    char fn[1024];
    snprintf(fn, sizeof fn, "%s.cyc", argv[3]);
    FILE *fc = fopen(fn, "wb"); fwrite(cy, sizeof(cycrec), m, fc); fclose(fc);
    snprintf(fn, sizeof fn, "%s.txt", argv[3]);
    FILE *f = fopen(fn, "w");
    fprintf(f, "rule %d\nn %d\nstates %u\nperiodic %llu\ncycles %u\nedges %llu\nsccs %u\nclosed %u\n", RULE, n, N,
            (unsigned long long)nper, m, (unsigned long long)ne, nscc, nclosed);
    /* closed classes: size, union of codes, special cycles */
    uint32_t listed = 0;
    for (uint32_t s = 0; s < nscc && listed < 50; s++) {
        if (!closed[s]) continue;
        uint32_t size = 0; int cu = 0; uint32_t fl = 0;
        for (uint32_t c = 0; c < m; c++) if (cy[c].scc == s) { size++; cu |= cy[c].codes; fl |= cy[c].flags; }
        fprintf(f, "closedclass %u size %u codes %d zero %d one %d cb %d w %d some111 %d\n", listed, size, cu,
                !!(fl & F_ZERO), !!(fl & F_ONE), !!(fl & F_CB), !!(fl & F_W), !!(fl & F_SOME111));
        listed++;
    }
    fprintf(f, "zero_cycle %d\nmaxdist0 %d\nunreach0 %u\n", zc, maxdist, unreach);
    fprintf(f, "mixed101 %llu\n", (unsigned long long)mixed101);
    if (do26) fprintf(f, "mixedDom %llu\nchi_nonconst %llu\nchi_viol %llu\nmaxchirise %d\nflips_no111_to_111 %llu\nflips_no111_to_111_create111_at_once %llu\nedges_no111_to_111 %llu\nedges_no111_to_111_from_domain %llu\nedges_no111_to_111_from_EO %llu\nedges_no111_to_111_from_other %llu\nexample26 %s\n",
                      (unsigned long long)mixedDom, (unsigned long long)chi_nonconst, (unsigned long long)chi_viol, maxchirise,
                      (unsigned long long)f26, (unsigned long long)f26_now, (unsigned long long)e26, (unsigned long long)e26_dom,
                      (unsigned long long)e26_eo, (unsigned long long)e26_oth, ex26);
    fprintf(f, "time_labels %.1f\ntime_flags %.1f\ntime_edges %.1f\ntime_rest %.1f\n", t1 - t0, t2 - t1, t3 - t2, t4 - t3);
    fclose(f);
    fprintf(stderr, "done %.1f s total\n", now() - t0);
    return 0;
}
