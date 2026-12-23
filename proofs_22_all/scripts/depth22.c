/* depth22.c -- rule 22: a bound on the number of steps that a state needs to reach a cycle of a given type.
 *
 * Let q be a word of length p whose repetition t (t(i) = q[i mod p], i in Z) is periodic under rule 22, and let t'
 * be the state of its cycle with F(t') = t.  For a number D the program decides whether
 *      every configuration w in {0,1}^Z that is periodic in space and satisfies F^(D+1)(w) = t satisfies F^D(w) = t'.
 * Method.  F^(D+1)(w)(i) is determined by the window w(i-D-1), ..., w(i+D+1), a word u of length L = 2D + 3, as the
 * top of the pyramid over u.  The graph has the nodes (i mod p, v), v a word of length L - 1 (the cells i-D-1, ...,
 * i+D), and an edge (i, u) from (i, first L - 1 letters of u) to (i+1, last L - 1 letters of u) for every word u of
 * length L whose pyramid has t(i) on top.  The configurations w with F^(D+1)(w) = t are the two-sided infinite
 * walks.  Nodes without an edge into them or out of them are removed, repeatedly; every two-sided infinite walk,
 * in particular every walk that belongs to a w that is periodic in space, uses only the remaining edges.  For every
 * remaining edge (i, u), row D of the pyramid over u gives F^D(w) at the cells i-1, i, i+1; the program counts the
 * edges at which this differs from t'.  If the count is 0, the statement above holds.
 *
 * Usage: depth22 WORD D        (L = 2D + 3 <= 27)
 * Output: key=value lines; violations=0 means that the statement holds for this D.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int p, D, L;
static int t[64], tp[64];

/* row r (0 <= r <= D+1) of the pyramid over u (length L, first letter = highest bit); row r has L - 2r cells */
static inline uint64_t row_of(uint64_t u, int r){
    uint64_t row = u; int length = L;
    for (int k = 0; k < r; k++){
        uint64_t left = row >> 2, mid = row >> 1, right = row, full = (1ULL << (length - 2)) - 1ULL;
        row = (left ^ mid ^ right) & ~(left & mid & right) & full; length -= 2;
    }
    return row;
}

int main(int argc, char **argv){
    if (argc < 3){ fprintf(stderr, "usage: %s WORD D\n", argv[0]); return 1; }
    const char *q = argv[1]; p = (int)strlen(q); D = atoi(argv[2]); L = 2*D + 3;
    if (p < 3 || p > 60 || L > 27){ fprintf(stderr, "out of range\n"); return 1; }
    /* t on the ring of p cells, and its predecessor on its cycle */
    int x[64], y[64], steps = 0, found = 0;
    for (int i = 0; i < p; i++){ t[i] = q[i] - '0'; x[i] = t[i]; }
    for (;;){
        for (int i = 0; i < p; i++){ int s = x[(i+p-1)%p] + x[i] + x[(i+1)%p]; y[i] = (s == 1); }
        steps++;
        int same = 1; for (int i = 0; i < p; i++) if (y[i] != t[i]) same = 0;
        if (same){ memcpy(tp, x, sizeof(int)*p); found = 1; break; }
        memcpy(x, y, sizeof(int)*p);
        if (steps > 100000) break;
    }
    if (!found){ fprintf(stderr, "the repetition of the word is not periodic\n"); return 1; }
    uint64_t NW = 1ULL << L, NV = 1ULL << (L - 1), VM = NV - 1;
    uint8_t *allowed = malloc((size_t)p * NW), *alive = malloc((size_t)p * NV), *outd = calloc((size_t)p * NV, 1), *ind = calloc((size_t)p * NV, 1);
    uint32_t *queue = malloc((size_t)p * NV * sizeof(uint32_t));
    if (!allowed || !alive || !outd || !ind || !queue){ fprintf(stderr, "out of memory\n"); return 1; }
    uint64_t nallowed = 0;
    for (uint64_t u = 0; u < NW; u++){
        int top = (int)(row_of(u, D + 1) & 1ULL);            /* row D+1 has one cell */
        for (int i = 0; i < p; i++){
            int a = (top == t[i]); allowed[(size_t)i * NW + u] = (uint8_t)a;
            if (a){ nallowed++; outd[(size_t)i * NV + (u >> 1)]++; ind[(size_t)((i+1)%p) * NV + (u & VM)]++; }
        }
    }
    memset(alive, 1, (size_t)p * NV);
    size_t qh = 0, qt = 0;
    for (size_t k = 0; k < (size_t)p * NV; k++) if (outd[k] == 0 || ind[k] == 0){ alive[k] = 0; queue[qt++] = (uint32_t)k; }
    while (qh < qt){
        size_t k = queue[qh++]; int i = (int)(k / NV); uint64_t v = k % NV;
        for (int b = 0; b < 2; b++){
            uint64_t u = (v << 1) | (uint64_t)b;                           /* edges out of (i, v) */
            if (allowed[(size_t)i * NW + u]){
                size_t to = (size_t)((i+1)%p) * NV + (u & VM);
                if (alive[to] && --ind[to] == 0){ alive[to] = 0; queue[qt++] = (uint32_t)to; }
            }
            int im = (i + p - 1) % p; u = ((uint64_t)b << (L - 1)) | v;      /* edges into (i, v) */
            if (allowed[(size_t)im * NW + u]){
                size_t from = (size_t)im * NV + (u >> 1);
                if (alive[from] && --outd[from] == 0){ alive[from] = 0; queue[qt++] = (uint32_t)from; }
            }
        }
    }
    uint64_t nodes = 0, edges = 0, viol = 0;
    for (size_t k = 0; k < (size_t)p * NV; k++) nodes += alive[k];
    for (int i = 0; i < p; i++) for (uint64_t u = 0; u < NW; u++){
        if (!allowed[(size_t)i * NW + u]) continue;
        if (!alive[(size_t)i * NV + (u >> 1)] || !alive[(size_t)((i+1)%p) * NV + (u & VM)]) continue;
        edges++;
        uint64_t r = row_of(u, D);                                         /* three cells: i-1, i, i+1 */
        int a = (int)((r >> 2) & 1), b = (int)((r >> 1) & 1), c = (int)(r & 1);
        if (a != tp[(i + p - 1) % p] || b != tp[i] || c != tp[(i + 1) % p]) viol++;
    }
    printf("word=%s p=%d D=%d L=%d allowed_edges=%llu remaining_nodes=%llu remaining_edges=%llu violations=%llu\n",
           q, p, D, L, (unsigned long long)nallowed, (unsigned long long)nodes, (unsigned long long)edges, (unsigned long long)viol);
    return 0;
}
