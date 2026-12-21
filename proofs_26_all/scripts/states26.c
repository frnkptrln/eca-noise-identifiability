/* Rule 26 on a ring of n cells, 3 <= n <= 30, all 2^n states. Moving frame U = sigma F.
 *
 * A one is a source if its distance from the preceding one is odd (cyclic order; a single one has distance n).
 * The sources cut the ring into domains of odd length; p = number of domains of length 1, chi = number of sources.
 *
 * Modes (first argument):
 *   lemmas n  every state: Lemma 1 (one step, recomputed from the domains), Lemma 2 (chi and p do not increase,
 *             chi = n mod 2 unless chi = 0), Lemma 3 (every flip of every state with p = 0)
 *   cycles n  every cycle: contains 111 iff p >= 1; for p >= 1 all of Theorem 4 (a), (b), (c)
 *   edges n   every flip of every state with p = 0: does an orbit end on a cycle with p >= 1, and with which p, chi
 *
 * The rule is taken from its number (26 >> code & 1); no formula of the proof is used in U.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint32_t u32; typedef uint64_t u64;
static int n; static u32 V;
static u32 rot(u32 x, int k) { k %= n; return k ? ((x << k) | (x >> (n - k))) & V : x; }      /* cell j -> j + k */
static u32 F_slow(u32 x) { u32 y = 0; for (int i = 0; i < n; i++) {
    int c = (x >> ((i + n - 1) % n) & 1) << 2 | (x >> i & 1) << 1 | (x >> ((i + 1) % n) & 1); y |= (u32)(26 >> c & 1) << i; } return y; }
static u32 F(u32 x) { u32 l = rot(x, 1), r = rot(x, n - 1); return ((~l & r) | (l & ~x & ~r)) & V; }  /* tested against F_slow */
static u32 U(u32 x) { return rot(F(x), 1); }
static int sources(u32 x, int *s) { int q[32], m = 0, c = 0; for (int i = 0; i < n; i++) if (x >> i & 1) q[m++] = i;
    for (int i = 0; i < m; i++) { int g = q[i] - q[(i + m - 1) % m]; if (g <= 0) g += n; if (g & 1) s[c++] = q[i]; } return c; }
static int domains(u32 x, int *s, int *d, int *chi) { int c = sources(x, s), p = 0;
    for (int i = 0; i < c; i++) { d[i] = s[(i + 1) % c] - s[i]; if (d[i] <= 0) d[i] += n; if (d[i] == 1) p++; } *chi = c; return p; }
static int p_of(u32 x, int *chi) { int s[32], d[32]; return domains(x, s, d, chi); }
static int has111(u32 x) { return (x & rot(x, 1) & rot(x, 2)) != 0; }
/* Lemma 1: the image under U, computed from the domains only */
static u32 step_by_domains(u32 x, int *odd_ok) { int s[32], d[32], c; domains(x, s, d, &c); u32 y = 0; *odd_ok = 1;
    for (int i = 0; i < c; i++) { int h = (i + c - 1) % c;
        int killed = d[h] == 1 && (x >> ((s[h] - 1 + n) % n) & 1); if (!killed) y |= 1u << s[i];
        for (int o = 1; o < d[i]; o += 2) if (x >> ((s[i] + o) % n) & 1) *odd_ok = 0;
        for (int k = 1; 2 * k < d[i]; k++) if ((x >> ((s[i] + 2 * k) % n) ^ x >> ((s[i] + 2 * k - 2) % n)) & 1) y |= 1u << ((s[i] + 2 * k) % n); }
    return y; }
static void lemmas(void) { u64 N = 1ull << n, e0 = 0, e1 = 0, e2 = 0, e3 = 0, flips = 0; int most = 0, most1 = 0, mostpar = 0;
    for (u64 x = 0; x < N; x++) { int c, c2, ok; int p = p_of(x, &c); u32 y = U(x); if (n <= 16 && F(x) != F_slow(x)) e0++;
        if (c) { if (step_by_domains(x, &ok) != y || !ok) e1++; if ((c - n) & 1) e2++; }
        int p2 = p_of(y, &c2); if (p2 > p || c2 > c) e2++;
        if (p == 0 && n <= 24) for (int j = 0; j < n; j++) { u32 w = x ^ 1u << j; int cw, a = p_of(w, &cw), b = p_of(U(w), &cw); flips++;
            if (a > most) most = a; if (b > most1) most1 = b; if (c == 0 && a > mostpar) mostpar = a; if (b > 2 || a > 3 || (c == 0 && a > 1)) e3++; } }
    printf("lemmas n=%d states=%llu violations: rule %llu, Lemma 1 %llu, Lemma 2 %llu, Lemma 3 %llu (flips %llu, largest p after the flip %d, one step later %d, from chi = 0 %d)\n",
        n, (unsigned long long)N, (unsigned long long)e0, (unsigned long long)e1, (unsigned long long)e2, (unsigned long long)e3, (unsigned long long)flips, most, most1, mostpar); }
#define GET(a, x) (a[(x) >> 3] >> ((x) & 7) & 1)
#define SET(a, x) (a[(x) >> 3] |= (uint8_t)(1 << ((x) & 7)))
#define CLR(a, x) (a[(x) >> 3] &= (uint8_t)~(1 << ((x) & 7)))
static void cycles(void) { u64 N = 1ull << n, nc = 0, n111 = 0, bad = 0; static u64 cnt[33][33]; uint8_t *seen = calloc(N / 8 + 1, 1), *path = calloc(N / 8 + 1, 1);
    for (u64 x0 = 0; x0 < N; x0++) { if (GET(seen, x0)) continue; u32 x = x0; while (!GET(seen, x) && !GET(path, x)) { SET(path, x); x = F(x); }
        int is_new = GET(path, x); u32 y = x0; while (GET(path, y)) { CLR(path, y); SET(seen, y); y = F(y); }
        if (!is_new) continue; nc++; int with = 0, c, c1; u64 T = 0; int p = p_of(x, &c); u32 w = x;
        do { if (has111(w)) with = 1; if (p_of(w, &c1) != p || c1 != c) bad++; w = F(w); T++; } while (w != x);
        if ((p > 0) != with) bad++;
        if (p == 0) continue; n111++; cnt[p][c]++; int M = c - p, s[32], d[32], a = -1; w = x;
        do { domains(w, s, d, &c1); int L = 0; for (int i = 0; i < c1; i++) if (d[i] > 1) { if (!L) L = d[i]; else if (d[i] != L) L = -1; }
             int b = -1; for (int k = 0; k < 6; k++) if ((2 << k) + 1 == L) b = k; if (b < 0 || (a >= 0 && b != a)) { bad++; break; } a = b; w = F(w); } while (w != x);
        if (a < 0) continue; int ok = M >= 1 && n == p + M * ((2 << a) + 1) && (a == 0 ? p % 2 == 0 : M % (1 << a) == 0 && ((M >> a) - p) % 2 == 0);
        if (n % 2 == 0) ok = ok && p % 2 == 0 && M % (2 << a) == 0; else ok = ok && (a == 0 ? M % 2 == 1 : p % 2 == 1 && (M >> a) % 2 == 1);
        u32 q = x; for (int i = 0; i <= 1 << a; i++) q = F(q); if (q != rot(x, 1 << a)) ok = 0; if (!ok) bad++; }
    printf("cycles n=%d cycles=%llu with 111: %llu violations of Theorem 4: %llu; (p,chi):number", n, (unsigned long long)nc, (unsigned long long)n111, (unsigned long long)bad);
    for (int p = 1; p < 33; p++) for (int c = 0; c < 33; c++) if (cnt[p][c]) printf(" (%d,%d):%llu", p, c, (unsigned long long)cnt[p][c]); puts(""); }
static int in_W(int m) { if (m >= 5 && m % 3 == 2) return 1; for (int b = 2; b < 12; b++) { int B = (1 << b) * ((1 << b) + 1); if (m > 2 && m % B == 2) return 1; if (m % B == 1 + B / 2) return 1; } return 0; }
static void edges(void) { u64 N = 1ull << n, fl = 0, hit = 0; static u64 cnt[33][33];
    for (u64 x = 0; x < N; x++) { int c; if (p_of(x, &c)) continue; if (c && !(x & 1)) continue; /* up to rotation: a one at cell 0 */
        for (int j = 0; j < n; j++) { u32 w = U(x ^ 1u << j); int cw, p = p_of(w, &cw); fl++; if (!p) continue;  /* p cannot grow */
            u32 t = w, h = w; do { t = U(t); h = U(U(h)); } while (t != h); p = p_of(t, &cw); if (p) { hit++; cnt[p][cw]++; } } }
    printf("edges n=%d flips followed %llu, ending on a cycle with 111: %llu, n in W: %s, agreement: %s; (p,chi):flips", n, (unsigned long long)fl, (unsigned long long)hit, in_W(n) ? "yes" : "no", in_W(n) == (hit > 0) ? "yes" : "NO");
    for (int p = 1; p < 33; p++) for (int c = 0; c < 33; c++) if (cnt[p][c]) printf(" (%d,%d):%llu", p, c, (unsigned long long)cnt[p][c]); puts(""); }
int main(int ac, char **av) { if (ac < 3) return 1; n = atoi(av[2]); if (n < 3 || n > 30) return 1; V = (1u << n) - 1;
    if (!strcmp(av[1], "lemmas")) lemmas(); else if (!strcmp(av[1], "cycles")) cycles(); else if (!strcmp(av[1], "edges")) edges(); else return 1; return 0; }
