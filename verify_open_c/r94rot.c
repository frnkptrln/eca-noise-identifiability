/* r94rot.c -- Theorem R of proofs_open_c/PROOF_94.md checked by the dynamics alone (own code).
 * Rule 94 on the ring of n <= 256 cells, n = 6k+2.  Z = 1^6 00 (111100)^(k-1), cell 0 first.
 * C_Z = cycle on which the orbit of Z ends (Brent).  Stab = { i : sigma^i y0 in C_Z } for a state y0 of C_Z,
 * obtained by walking once around C_Z and looking every state up in a hash table of the n rotations of y0.
 * Also: no state of C_Z contains 101; every state of C_Z is a doubled word.
 * usage: r94rot NMIN NMAX MAXSTEPS
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define NW 4
typedef struct { uint64_t w[NW]; } st;
static int n;
static st MASKS;

static inline int getb(const st *x, int i) { return (x->w[i >> 6] >> (i & 63)) & 1; }
static inline void setb(st *x, int i) { x->w[i >> 6] |= 1ull << (i & 63); }
static inline int eq(const st *a, const st *b) { return !memcmp(a, b, sizeof(st)); }
static inline st rotl1(st x) { /* bit i <- bit i-1 */
    st y; uint64_t carry = 0;
    for (int k = 0; k < NW; k++) { y.w[k] = (x.w[k] << 1) | carry; carry = x.w[k] >> 63; }
    int top = getb(&y, n); /* old bit n-1 */
    if (n < 64 * NW) y.w[n >> 6] &= ~(1ull << (n & 63));
    for (int k = 0; k < NW; k++) y.w[k] &= MASKS.w[k];
    if (top) y.w[0] |= 1;
    return y;
}
static inline st rotr1(st x) { /* bit i <- bit i+1 */
    st y; int low = x.w[0] & 1;
    for (int k = 0; k < NW; k++) { y.w[k] = (x.w[k] >> 1) | (k + 1 < NW ? (x.w[k + 1] << 63) : 0); }
    for (int k = 0; k < NW; k++) y.w[k] &= MASKS.w[k];
    if (low) setb(&y, n - 1);
    return y;
}
static inline st step94(st x) {
    st L = rotl1(x), R = rotr1(x), y;
    for (int k = 0; k < NW; k++) {
        uint64_t a = L.w[k], b = x.w[k], c = R.w[k];
        y.w[k] = ((b & ~(a & c)) | (~b & (a ^ c))) & MASKS.w[k];
    }
    return y;
}
static inline int has101(st x) {
    st L = rotl1(x), R = rotr1(x);
    for (int k = 0; k < NW; k++) if (L.w[k] & ~x.w[k] & R.w[k] & MASKS.w[k]) return 1;
    return 0;
}
static int is_doubled(const st *x) {
    int d0 = 1, d1 = 1;
    for (int i = 0; i < n / 2; i++) {
        if (getb(x, 2 * i) != getb(x, 2 * i + 1)) d0 = 0;
        if (getb(x, 2 * i + 1) != getb(x, (2 * i + 2) % n)) d1 = 0;
    }
    return d0 || d1;
}
static inline uint64_t hsh(const st *x) {
    uint64_t h = 0x9E3779B97F4A7C15ull;
    for (int k = 0; k < NW; k++) { h ^= x->w[k]; h *= 0xBF58476D1CE4E5B9ull; h ^= h >> 31; }
    return h;
}

static st naive94(st x) { /* cell by cell, from the rule table: f = 0 exactly on 000, 101, 111 */
    st y; memset(&y, 0, sizeof y);
    for (int i = 0; i < n; i++) {
        int a = getb(&x, (i + n - 1) % n), b = getb(&x, i), c = getb(&x, (i + 1) % n);
        int code = 4 * a + 2 * b + c;
        if ((94 >> code) & 1) setb(&y, i);
    }
    return y;
}
static int selftest(void) {
    uint64_t s = 88172645463325252ull; int bad = 0, cases = 0;
    for (n = 3; n <= 254; n++) {
        memset(&MASKS, 0, sizeof MASKS);
        for (int i = 0; i < n; i++) setb(&MASKS, i);
        for (int t = 0; t < 200; t++) {
            st x;
            for (int k = 0; k < NW; k++) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; x.w[k] = s & MASKS.w[k]; }
            st a = step94(x), b = naive94(x);
            cases++; if (!eq(&a, &b)) bad++;
            st r = rotl1(x); st q; memset(&q, 0, sizeof q);
            for (int i = 0; i < n; i++) if (getb(&x, (i + n - 1) % n)) setb(&q, i);
            if (!eq(&r, &q)) bad++;
        }
    }
    printf("selftest: step94 and rotl1 against cell-by-cell code, n = 3..254, %d random states: %d mismatches\n", cases, bad);
    return bad;
}

int main(int argc, char **argv) {
    if (argc == 2 && !strcmp(argv[1], "selftest")) return selftest();
    int nmin = atoi(argv[1]), nmax = atoi(argv[2]);
    long long maxsteps = atoll(argv[3]);
    for (n = nmin; n <= nmax; n++) {
        if (n % 6 != 2 || n < 8) continue;
        memset(&MASKS, 0, sizeof MASKS);
        for (int i = 0; i < n; i++) setb(&MASKS, i);
        int k = (n - 2) / 6;
        st Z; memset(&Z, 0, sizeof Z);
        /* 1^6 00 (111100)^(k-1) */
        for (int i = 0; i < 6; i++) setb(&Z, i);
        for (int b = 0; b < k - 1; b++) for (int i = 0; i < 4; i++) setb(&Z, 8 + 6 * b + i);
        /* Brent */
        long long power = 1, lam = 1, steps = 0;
        st tort = Z, hare = step94(Z);
        int gaveup = 0;
        while (!eq(&tort, &hare)) {
            if (power == lam) { tort = hare; power *= 2; lam = 0; }
            hare = step94(hare); lam++; steps++;
            if (steps > maxsteps) { gaveup = 1; break; }
        }
        if (gaveup) { printf("n %d k %d: period not found within %lld steps (not followed)\n", n, k, maxsteps); fflush(stdout); continue; }
        st a = Z, b = Z;
        for (long long i = 0; i < lam; i++) b = step94(b);
        long long mu = 0;
        while (!eq(&a, &b)) { a = step94(a); b = step94(b); mu++; }
        st y0 = a;
        /* hash table of rotations of y0 */
        int HS = 1; while (HS < 4 * n) HS <<= 1;
        st *ht = calloc(HS, sizeof(st)); int *hi = malloc(HS * sizeof(int)); for (int i = 0; i < HS; i++) hi[i] = -1;
        int *multi = calloc(n, sizeof(int)); /* rotations equal to an earlier one */
        st r = y0;
        int distinct_rot_states = 0;
        int *rotidx_of = malloc(n * sizeof(int));
        for (int i = 0; i < n; i++) {
            uint64_t h = hsh(&r) & (HS - 1);
            while (hi[h] >= 0 && !eq(&ht[h], &r)) h = (h + 1) & (HS - 1);
            if (hi[h] < 0) { hi[h] = i; ht[h] = r; distinct_rot_states++; rotidx_of[i] = i; }
            else { multi[i] = 1; rotidx_of[i] = hi[h]; }
            r = rotl1(r);
        }
        /* walk the cycle */
        char *inStab = calloc(n, 1);
        st z = y0; long long bad101 = 0, notdbl = 0, nzero = 0;
        for (long long s = 0; s < lam; s++) {
            uint64_t h = hsh(&z) & (HS - 1);
            while (hi[h] >= 0 && !eq(&ht[h], &z)) h = (h + 1) & (HS - 1);
            if (hi[h] >= 0) { int i0 = hi[h]; for (int i = 0; i < n; i++) if (rotidx_of[i] == i0) inStab[i] = 1; }
            if (has101(z)) bad101++;
            if (!is_doubled(&z)) notdbl++;
            int zero = 1; for (int kk = 0; kk < NW; kk++) if (z.w[kk]) zero = 0;
            nzero += zero;
            z = step94(z);
        }
        int ns = 0; for (int i = 0; i < n; i++) ns += inStab[i];
        int pow2 = (n & (n - 1)) == 0;
        int ok;
        if (pow2) ok = (lam == 1 && nzero == 1);
        else ok = (ns == 2 && inStab[0] && inStab[n / 2] && nzero == 0);
        printf("n %d k %d pow2 %d transient %lld period %lld |Stab| %d Stab=", n, k, pow2, mu, lam, ns);
        int first = 1;
        for (int i = 0; i < n; i++) if (inStab[i]) { if (ns <= 6 || i < 3) printf("%s%d", first ? "" : ",", i); first = 0; }
        if (ns > 6) printf(",...");
        printf(" rotations_of_CZ %d states_with_101 %lld not_doubled %lld zero_states %lld distinct_rotations_of_y0 %d %s\n",
               n / ns, bad101, notdbl, nzero, distinct_rot_states, ok ? "OK" : "MISMATCH");
        fflush(stdout);
        free(ht); free(hi); free(multi); free(inStab); free(rotidx_of);
    }
    return 0;
}
