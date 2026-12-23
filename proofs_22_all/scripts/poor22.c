/* poor22.c -- rule 22 on the ring of n cells: one flip of a state of a cycle that lacks a code.
 *
 * By Theorem 5 of PROOF_22_all.md the cycles other than {0} that lack a code consist of the rotations of the
 * repetitions of the following words (one line per cycle, up to rotation and reflection):
 *     U2   01                                  (n even; treated by Proposition 7, not here)
 *     U4   0011
 *     U7   0001011                             (and its mirror image)
 *     U8a  00000011  00001001  00111111
 *     U8b  00000101  00011011
 *     U10  0000001001  0000111111
 *     U11  00001001111                         (and its mirror image)
 * For every n of the range and every type whose word length p divides n (U2 excepted), the program looks for a
 * state s of the cycle (a repetition of one of the words) and a cell j < p such that the orbit of s + e_j ends
 *   Z: in the zero state, or
 *   R: on a cycle whose states have more than 11 different rotations (such a cycle is none of the cycles above,
 *      so it contains all eight codes).
 * The first such flip, in the order of the words and of j, is printed with the kind of its end.  A flip whose
 * orbit does not close within BUDGET steps (Brent) is skipped and counted.
 *
 * Usage: poor22 NMIN NMAX BUDGET [TYPE]      (with TYPE, e.g. U11, only that type is treated)
 * Output: one line per (n, type):  n type word j kind steps skipped      (kind = Z, R or NONE)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define MAXW 64
static int n, W; static uint64_t TOP;
typedef struct { uint64_t w[MAXW]; } st;
static inline void step(const st *x, st *y){
    uint64_t hi = (x->w[W-1] >> ((n-1) & 63)) & 1ULL, lo = x->w[0] & 1ULL;
    for (int k = 0; k < W; k++){
        uint64_t l = (x->w[k] << 1) | (k? (x->w[k-1] >> 63) : hi);
        uint64_t r = (x->w[k] >> 1) | ((k+1 < W)? (x->w[k+1] << 63) : 0);
        if (k == W-1) r |= lo << ((n-1) & 63);
        uint64_t v = x->w[k];
        y->w[k] = (l ^ v ^ r) & ~(l & v & r);
    }
    y->w[W-1] &= TOP;
}
static inline void rot1(const st *x, st *y){          /* bit i <- x_(i-1) */
    uint64_t hi = (x->w[W-1] >> ((n-1) & 63)) & 1ULL;
    for (int k = 0; k < W; k++) y->w[k] = (x->w[k] << 1) | (k? (x->w[k-1] >> 63) : hi);
    y->w[W-1] &= TOP;
}
static inline int eq(const st *a, const st *b){ for (int k = 0; k < W; k++) if (a->w[k] != b->w[k]) return 0; return 1; }
static inline int iszero(const st *a){ for (int k = 0; k < W; k++) if (a->w[k]) return 0; return 1; }
static inline void flip(st *x, int j){ x->w[j >> 6] ^= 1ULL << (j & 63); }
/* does x have at most 11 different rotations */
static int small_period(const st *x){ st a = *x, b; for (int P = 1; P <= 11; P++){ rot1(&a, &b); a = b; if (eq(&a, x)) return 1; } return 0; }

static const char *TYPES[] = {"U4", "U7", "U8a", "U8b", "U10", "U11"};
static const char *WORDS[6][3] = {
    {"0011", NULL, NULL}, {"0001011", NULL, NULL}, {"00000011", "00001001", "00111111"},
    {"00000101", "00011011", NULL}, {"0000001001", "0000111111", NULL}, {"00001001111", NULL, NULL} };

int main(int argc, char **argv){
    if (argc < 4){ fprintf(stderr, "usage: %s NMIN NMAX BUDGET [TYPE]\n", argv[0]); return 1; }
    const char *only = (argc > 4)? argv[4] : NULL;
    int nmin = atoi(argv[1]), nmax = atoi(argv[2]); unsigned long long budget = strtoull(argv[3], NULL, 10);
    printf("# n type word j kind steps skipped\n");
    for (n = nmin; n <= nmax; n++){
        if (n < 3 || n > 64*MAXW) return 1;
        W = (n + 63) / 64; TOP = (n & 63)? ((1ULL << (n & 63)) - 1ULL) : ~0ULL;
        for (int ty = 0; ty < 6; ty++){
            int p = (int)strlen(WORDS[ty][0]);
            if (n % p) continue;
            if (only && strcmp(only, TYPES[ty])) continue;
            int found = 0, skipped = 0;
            for (int wi = 0; wi < 3 && !found; wi++){
                const char *wd = WORDS[ty][wi]; if (!wd) break;
                st s; memset(&s, 0, sizeof s);
                for (int i = 0; i < n; i++) if (wd[i % p] == '1') s.w[i >> 6] |= 1ULL << (i & 63);
                for (int j = 0; j < p && !found; j++){
                    st x = s; flip(&x, j);
                    st tort = x, hare, tmp; step(&x, &hare);
                    unsigned long long power = 1, lam = 1, steps = 1; int closed = 1;
                    while (!eq(&tort, &hare)){
                        if (power == lam){ tort = hare; power <<= 1; lam = 0; }
                        step(&hare, &tmp); hare = tmp; lam++; steps++;
                        if (steps > budget){ closed = 0; break; }
                    }
                    if (!closed){ skipped++; continue; }
                    if (iszero(&hare)){ printf("%d %s %s %d Z %llu %d\n", n, TYPES[ty], wd, j, steps, skipped); found = 1; }
                    else if (!small_period(&hare)){ printf("%d %s %s %d R %llu %d\n", n, TYPES[ty], wd, j, steps, skipped); found = 1; }
                }
            }
            if (!found) printf("%d %s - -1 NONE 0 %d\n", n, TYPES[ty], skipped);
            fflush(stdout);
        }
    }
    return 0;
}
