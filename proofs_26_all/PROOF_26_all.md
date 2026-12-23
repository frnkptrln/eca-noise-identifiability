# Rule 26 on every ring: the cycles that contain 111, and the value of k*

Written on 21 and 22 December 2026 by Claude. Branch `rule-26-all`. Checked line by line by a separate session that had not written it:
`VERIFICATION_26_all.md`. Its findings R1 to R17 are worked in; Section 12 lists them. The version that it read first is commit 4ecb8ea.

Starting point: Section 5 and Section 6.2 of `paper/ring_size_paper.tex` as it was at commit 51bddf2 (Section 5.2 of the paper now contains the results of
this document). For rule 26 two questions are open there: the value of k*, 1 or 2, for n = 2^k with even k >= 6; and whether a cycle that contains 111 lies in the closed class K for
the even n that are neither powers of two nor 2 mod 6. The gap is named there: "the cycles that contain 111 are not described". Odd n
is not treated there. This document describes these cycles, for even and odd n, as far as this is needed, and with that determines k* for every n >= 3.

Status words: **PROVED** (by hand, no computation is used), **COMPUTED** (range stated).

## 0. Result in brief

(chi, p and domains are defined in Section 2 below; G1, closed class and k_v in Section 2 of the paper.)

| # | statement | status |
|---|---|---|
| Lemma 1 | one step of rule 26, read off a cutting of the ring into domains of odd length | **PROVED** |
| Lemma 2 | the number chi of domains and the number p of domains of length 1 do not increase | **PROVED** |
| Lemma 3 | one flip of a state with p = 0 gives, one step later, a state with p <= 2 | **PROVED** |
| Theorem 4 | the cycles that contain 111 are those with p >= 1. On such a cycle all domains that are longer than 1 have the same length 2^(a+1) + 1; their number M satisfies n = p + M (2^(a+1) + 1), and a divisibility condition ties M, p and a; F^(2^a + 1) is the rotation by 2^a cells | **PROVED** |
| Proposition 5 | whenever the conditions of Theorem 4 allow a cycle with p = 1 or p = 2, there is one, and one flip leads from a domain state to it | **PROVED** |
| Theorem 6 | k* for every n >= 3 | **PROVED**, given the results of the paper named in Section 1 |

**Theorem 6.** Let W be the set of all n >= 3 with one of the following properties:

* (W1) n = 2 (mod 3) and n >= 5;
* (W2) n = 2 (mod B) and n > 2, for some B = 2^b (2^b + 1) with b >= 2;
* (W3) n = 1 + B/2 (mod B), for some B = 2^b (2^b + 1) with b >= 2.

Then for rule 26 on a ring of n >= 3 cells

    k* = 2  if n is a power of 4,
    k* = 0  if n lies in W and is not a power of two,
    k* = 1  otherwise.

If n is not a power of two, the noise-selected cycles are exactly the cycles of the unique closed class of G1, k_v = 0 for every
code v other than 111, and k* = k_111. If n = 2^k >= 8, then k* = k_111 = 1 for odd k and 2 for even k.

The first moduli: b = 2 gives n = 2 and n = 11 (mod 20); b = 3 gives n = 2 and n = 37 (mod 72); b = 4 gives n = 2 and n = 137
(mod 272). The n <= 130 in W that are not 2 mod 3 are 22, 31, 37, 42, 51, 82, 91, 102, 109, 111. For even n there is a shorter
form (Section 8): n lies in W iff n - 2 is a positive multiple of f (f - 1) for some Fermat number f = 3, 5, 17, 257, ...

What this settles: Conjecture 26.10 of `proofs_open_c/PROOF_26.md` (k* = 2 at n = 4^j, j >= 2) holds; the exception n = 22 noted
there is the first member of the class 2 mod 20; at n = 42, where the search of that document found nothing in 8.4 million
random flips, there is such an edge (Section 9). For odd n the pattern "k* = 0 iff n = 2 (mod 3)", seen there for
n <= 29, ends at n = 31.

## 1. Setting and what is used

Ring Z/nZ with n >= 3, states x in {0,1}^n, e_j the state with a single one at the cell j, sums mod 2. Rule 26 has f = 1 exactly
on the codes 001, 011, 100; (F x)_i = f(x_(i-1), x_i, x_(i+1)); sigma is the rotation, (sigma x)_i = x_(i-1). As in the paper we
work in the moving frame U = sigma F. U commutes with sigma and F, so a state is periodic under U iff it is periodic under F; the
states U^t x and F^t x differ by a rotation. Everything counted below (codes, gaps, sources, domains) is invariant under
rotation, so it can be read in either frame.

By Lemma `26:lem:frame` [5.2] of the paper (its proof holds for every n >= 3)

    (U u)_j = u_j + u_(j-2) [1 + u_(j-1) (1 + u_j)].                                                                    (1)

In words: a one at j - 2 *attacks* the cell j. An attack on a one always turns it into a zero. An attack on a zero turns it into a
one, except when the cell j - 1 in between carries a one; then it has no effect. A cell that is not attacked keeps its value.

Used from the paper, with its labels and numbers: Lemma `lem:kzero` [2.2] (k_v = 0 iff a selected cycle contains v; k_v <= 1 if a
flip of a state of a selected cycle contains v), Lemma `lem:edge` [2.3] (edges of the one-flip graph G1), Theorem `thm:A` [2.8]
(a unique closed class is the set of selected cycles). For even n that is not a power of two: Proposition `26:prop:even` [5.9]. For
n = 2^k: Theorem `26:thm:main` [5.7], Proposition `26:prop:indices` [5.8](a), (b), Lemma `26:lem:domaingamma` [B.5].
For n = 4: Lemma `26:lem:parity` [5.6]. Nothing from the paper is used for odd n except the three results of its Section 2 and formula (1).

Binomial coefficients mod 2 (Lucas): binom(N, k) is odd iff every binary digit 1 of k is also a digit 1 of N. Consequence:

    if 2^a is the largest power of two that divides N >= 1, then the smallest k >= 1 with binom(N, k) odd is k = 2^a.    (2)

(For 1 <= k < 2^a, k has a digit 1 at a place below a, where N has the digit 0; and N has the digit 1 at the place a.)

## 2. Gaps, sources, domains

Let x be a state other than 0. The *gap* of a one of x is the distance, a number from 1 to n, from the preceding one in cyclic
order to it; if x has a single one, its gap is n. The gaps sum to n. A one with an odd gap is a *source*. chi(x) is the number of
sources, and chi(0) = 0. Since the gaps sum to n,

    chi(x) = n (mod 2) for every x other than 0.                                                                         (3)

For even n this is the paper's chi: consecutive ones lie on cells of different parity iff the gap is odd, a source is the first
one of a group, and chi(x) = 0 iff all ones of x lie on cells of one parity (x in E or O). For odd n, chi(x) >= 1 for every x
other than 0.

Let c = chi(x) >= 1 and let s_1, ..., s_c be the sources in cyclic order, indices mod c. The *domain* D_i consists of the cells
from s_i up to the cell before s_(i+1) (of all n cells if c = 1); d_i is its length. All ones of D_i other than s_i have even gaps
and the gap of s_(i+1) is odd. Hence the ones of D_i lie on cells s_i + 2k, and d_i is odd. Put r_i = (d_i - 1)/2. The cells
s_i + 2k with 1 <= k <= r_i are the *free cells* of D_i. The cells s_i + 1, s_i + 3, ..., s_i + d_i - 2 (the *odd offsets*) carry 0.
The *last cell* of D_i is s_(i+1) - 1 = s_i + 2 r_i; it is a free cell if d_i >= 3 and the source itself if d_i = 1. Conversely, odd
lengths that sum to n and arbitrary values on the free cells define a state with these sources and domains.

D_i is *short* if d_i = 1 and *long* if d_i >= 3. p(x) is the number of short domains, and p(x) = 0 if chi(x) = 0. A state with
chi(x) >= 1 and p(x) = 0 is a *domain state*; for even n this is the paper's definition.

## 3. One step

**Lemma 1. PROVED.** Let chi(u) = c >= 1 and u' = U u.
(a) For 1 <= k <= r_i: u'(s_i + 2k) = u(s_i + 2k) + u(s_i + 2k - 2). At the odd offsets of D_i, u' = 0.
(b) u'(s_(i+1)) = 0 iff D_i is short and the cell s_i - 1 carries a one in u. In this case we say that the source s_(i+1) is
*killed*. Otherwise u'(s_(i+1)) = 1.

*Proof.* (a) The cell s_i + 2k is attacked iff s_i + 2k - 2 carries a one; the cell in between is an odd offset and carries 0; so the
attack is effective. An odd offset s_i + 2k + 1 with k >= 1 is attacked only from the odd offset s_i + 2k - 1, which carries 0. The
odd offset s_i + 1 carries 0, and the cell between it and its attacker is s_i, which carries a one; an attack has no effect.
(b) The source s_(i+1) carries a one, so it becomes 0 iff s_(i+1) - 2 carries a one. If D_i is long, s_(i+1) - 2 is an odd offset of
D_i and carries 0. If D_i is short, s_(i+1) - 2 = s_i - 1. []

The cell s_i - 1 in (b) is the last cell of D_(i-1). So s_(i+1) is killed iff D_i is short and D_(i-1) either is short or carries a one
on its last free cell. If s_(i+1) is killed, the cells s_i - 1, s_i, s_i + 1 = s_(i+1) carry 111 in u.

**Corollary (domain states). PROVED.** U maps domain states to domain states with the same sources, bijectively; so every domain
state is periodic. A domain state does not contain 111.

*Proof.* In a domain state no source is killed, so by Lemma 1 the ones of u' are the same sources and ones on free cells; u' is a
domain state with the same sources. The values z_k on the free cells of a domain change by z_k -> z_k + z_(k-1) with z_0 = 1; this
can be solved for z_1, z_2, ... in this order, so U is injective on the finite set of domain states with given sources. Two adjacent
ones of a domain state are the last cell of some D_i and s_(i+1), because odd offsets carry 0; the cell before them and the cell
after them are odd offsets. []

## 4. chi and p do not increase

**Lemma 2. PROVED.** For every state x: chi(F x) <= chi(x) and p(F x) <= p(x). So both are constant on every cycle.
If chi(U u) = chi(u) = c >= 1, then every domain D_i of u contains exactly one source of U u, namely the first one of U u in D_i.
(4) If moreover p(U u) = p(u), then for every short domain D_i of u: if s_(i+1) is killed, then D_(i+1) is long and the only one of
U u in D_(i+1) is its last cell.

*Proof.* chi and p are invariant under rotation, so we may take U instead of F; let u' = U u. If chi(u) = 0, then u = 0 or n is even
and all ones of u lie on cells of one parity; then no two ones are adjacent, every attack is effective, and by (1) the ones of u'
lie on cells of the same parity; so chi(u') = p(u') = 0. Let chi(u) = c >= 1.

*chi.* By Lemma 1 every one of u' lies in some D_i at an even distance from s_i. Let A_i be the set of the ones of u' in D_i. The
distance from a one in A_i forward to a one in A_j is, mod 2, the sum of the odd lengths d_i, ..., d_(j-1), that is, the number of
steps from i to j. Hence a one that is not the first of its A_i has an even gap, and the first one of A_j has an odd gap iff the
number of steps from the last index i before j with A_i not empty is odd. So at most one one of each non-empty A_i is a source of
u', and chi(u') is at most the number of non-empty A_i. In particular chi(u') <= c, and if chi(u') = c, then no A_i is empty and the
first one of every A_i is a source.

*p.* Let a short domain of u' be given: two adjacent sources q and q + 1 of u'. Let q lie in D_i. As D_i contains at most one source of
u', q + 1 does not lie in D_i; hence q is the last cell of D_i, and q + 1 = s_(i+1) is not killed. As q is a source of u', it is the
first one of A_i; as it is the last cell of D_i, it is the only one of u' in D_i. We assign to the given domain a short domain of u. If
D_i is short, we take D_i. If D_i is long, then s_i is not in A_i, so s_i is killed, and D_(i-1) is short by Lemma 1(b); we take D_(i-1).
A short domain D_i of u is assigned at most once: it can come only from the short domain of u' that begins in D_i, and then s_(i+1) is
not killed, or from the one that begins in D_(i+1), where D_(i+1) is long, and then s_(i+1) is killed. So p(u') <= p(u). If
p(u') = p(u), every short domain D_i of u is assigned; if s_(i+1) is killed, it is assigned in the second way, and this is (4). []

## 5. Flips

**Lemma 3. PROVED.** Let p(x) = 0, let j be a cell and y = x + e_j.
(a) p(U y) <= 2; so p <= 2 on the cycle on which the orbit of y ends.
(b) If n is even, n >= 4, and chi(x) = 0, then p(y) <= 1.

*Proof.* (b) and the case chi(x) = 0 of (a). If x = 0, y = e_j has at most one source, and p(y) = 0, as n >= 3. Otherwise n is even
and all gaps of x are even. If x_j = 1, deleting this one leaves all gaps even, and p(y) = 0. If x_j = 0, the new one at j splits an even
gap into two parts. If both are even, chi(y) = 0. If both are odd, y has exactly two sources, and its two domains have lengths that
sum to n >= 4; so at most one is short. With Lemma 2, p(U y) <= p(y) <= 1.

(a) for a domain state x, with sources s_i and lengths d_i >= 3.

*j is a free cell.* y is a domain state, p(y) = 0.

*j = s_i is a source.* If D_i has further ones, let s_i + 2k be the first of them. Its gap in y is the odd gap of s_i in x plus 2k,
so it is a source of y; the other gaps do not change. So s_i is replaced by s_i + 2k as a source; the only domain that can have
become short is the one that begins there, and p(y) <= 1. If D_i has no further one, the gap of s_(i+1) in y is the sum of two odd
numbers, so s_(i+1) is no source of y; the domains D_(i-1), D_i, D_(i+1) form one domain of length at least 9 (if c <= 2, chi(y) = 0
or y = 0), and p(y) = 0.

*j = s_i + o with o odd, 1 <= o <= d_i - 2.* The gap of j in y is odd, as the one before it lies in D_i at an even distance from s_i;
so j is a source of y. If D_i has no one after j, the next one is s_(i+1); its gap becomes d_i - o, an even number, so it is no
source of y. Then s_(i+1) is replaced by j as a source; the domain that begins at j has length at least 5, and only the one that
begins at s_i can be short: p(y) <= 1 (if c = 1, j is the only source and p(y) = 0). If D_i has a one after j, let s_i + 2k be the
first of them. Its gap becomes 2k - o, an odd number, so it is a source of y. The other gaps do not change. So D_i is cut into three
domains of the lengths o, 2k - o, d_i - 2k, and the other domains stay. If not all three are short, p(y) <= 2, and we are done by Lemma 2.
If all three are short, the four consecutive cells t_1 = s_i, t_2 = s_i + 1, t_3 = s_i + 2 and t_4 = s_i + 3 = s_(i+1) are sources of y
(for n = 3, t_4 = t_1), and p(y) = 3. The domain {t_2} is short and t_2 - 1 = t_1 carries a one, so t_3 is killed. In the assignment
in the proof of Lemma 2, the short domain {t_2} of y is not assigned: not from a short domain of U y that begins in {t_2}, because
t_3 is killed, and not from one that begins in {t_3}, because {t_3} is not long. So p(U y) <= 2.

In all cases p(U y) <= 2, and p does not increase along the orbit (Lemma 2). []

## 6. The cycles that contain 111

**Theorem 4. PROVED.** Let n >= 3 and let C be a cycle. C contains 111 iff p >= 1 on C. Let p >= 1 and let M = chi - p be the number of
long domains (p, chi and M are constant on C by Lemma 2; M is a number here, not the set M of the paper). Then M >= 1 and there is a number a >= 0 with the following properties.
(a) In every state of C every long domain has length 2^(a+1) + 1. So n = p + M (2^(a+1) + 1).
(b) If a = 0, p is even. If a >= 1, 2^a divides M, and M/2^a = p (mod 2).
(c) F^(2^a + 1) x = sigma^(2^a) x for every state x of C.
Consequently: if n is even, p is even and 2^(a+1) divides M. If n is odd, then either a = 0, p is even and M is odd, or a >= 1, p is
odd and M/2^a is odd.

*Proof.* If p = 0 on C, every state of C is 0, or has all ones on cells of one parity (n even), or is a domain state; none of these
contains 111. Let p >= 1 on C. Take a state u(0) of C and put u(t) = U^t u(0) for t >= 0. These states are rotations of states of C,
u(t) is periodic in t, and chi(u(t)) = c, p(u(t)) = p for all t. We extend u(t) periodically to all integers t; then u(t + 1) = U u(t) for all t.
"At time t" refers to u(t). "To the right" means towards larger cell numbers.

*Step 1: how the domains move.* By Lemma 2 we can number the domains of all u(t) by the same indices i mod c: D_i(t + 1) is the
domain of u(t + 1) that begins in D_i(t). Let D_i(t) be short, D_i(t) = {s}. The source s is not killed in the step from t to t + 1:
otherwise D_(i-1)(t) would be short with its next source killed, and D_i(t) would be long by (4). So D_i(t + 1) begins at s.

If s_(i+1)(t) = s + 1 is not killed, then D_i(t + 1) = {s}: the domain stays where it is.

If s + 1 is killed, then by (4) D_(i+1)(t) is long; let d = 2r + 1 be its length, so that it consists of the cells s + 1, ..., s + d. By
(4) its only one at time t + 1 is the last cell s + d. So D_(i+1)(t + 1) begins at s + d, and it is short, because s_(i+2)(t) = s + d + 1 is
not killed (D_(i+1)(t) is long). D_i(t + 1) consists of the cells s, ..., s + d - 1; its free cells s + 2, s + 4, ..., s + 2r are odd
offsets of D_(i+1)(t), so they carry 0 at time t + 1. We say that the short domain *jumps* over the long domain next to it on the right: the
lengths (1, d) of the neighbours D_i, D_(i+1) become (d, 1), the long domain has moved one cell to the left, and the short one d cells
to the right.

If D_i(t) is long and s_i(t) is not killed, D_i(t + 1) consists of the same cells, because s_(i+1)(t) is not killed either (Lemma 1(b)).

So in every step some (or no) short domains jump, each over the long domain next to it on the right, and nothing else changes in the
sequence of the lengths. Two jumps in the same step concern disjoint pairs of neighbours, because the first member
of a pair is short and the second long. Therefore we can follow each of the p short domains and each of the M long domains through
time. The cyclic order of the short domains among themselves does not change, nor does that of the long ones; a long domain keeps its
length, and it keeps its cells between two jumps over it. M >= 1, because otherwise all cells carry ones, and F(1^n) = 0.

*Step 2: every short domain jumps again and again.* Suppose that a short domain {s} does not jump at any time from t_0 on. Then s - 1
carries 0 at every time t >= t_0 (Lemma 1(b)). So the domain before {s}, whose last cell is s - 1, is never short from t_0 on, and
hence no short domain jumps over it from t_0 on. So it keeps its cells and its source, and by Lemma 1(a) the values z_1, ..., z_r on its
free cells satisfy z_k(t + 1) = z_k(t) + z_(k-1)(t) with z_0 = 1. As z_r(t) = 0 for all t >= t_0, the same follows for z_(r-1), then for
z_(r-2), and finally for z_0 = 1, a contradiction. In particular some source is killed at some time, and then the state contains 111
(remark after Lemma 1). So C contains 111. As u(t) is periodic, the time until the next jump is bounded; so every short domain
has also jumped before any given time.

*Step 3: the time between two jumps of the same short domain.* We say that a jump happens at time T if it is made in the step from T - 1
to T. Let the short domain S jump at time T over the long domain X of length 2r + 1. **Then its next jump happens at time T + r + 1.**
At time T the free cells of X carry 0 (Step 1). By Lemma 1(a) and Pascal's rule, as long as X keeps its cells,

    z_k(T + t) = binom(t, k) mod 2    for 0 <= k <= r.                                                                  (5)

Let T' > T be the time of the next jump over X, if there is one. Formula (5) gives the values on the old free cells of X also at time
T' (Lemma 1(a) holds for a domain whose source is killed), and by (4) these values are 0, ..., 0, 1. In particular binom(T' - T, r) is odd,
so T' - T >= r. Let S = {s} at time T, and consider the cell s - 1, as long as S has not jumped again. It is the last free cell of X up to time
T' - 1, and at time T' its value is still given by (5). So for t = 0, ..., r - 1 it carries binom(t, r) mod 2 = 0 at time T + t, and at time T + r it
carries binom(r, r) = 1. By Lemma 1(b) the source s + 1 after S is killed in the step from T + r to T + r + 1, and not earlier.

*Step 4: the time between two jumps over the same long domain.* Let S jump over X at time T, and let S' be the short domain that comes next
behind S, that is, to the left of it, in the cyclic order of the short domains; S' = S if p = 1. The next jump over X is made by
S', at some time T' > T (Step 2 and the constant order). Put L = T' - T. By (5) and (4), binom(L, k) is even for 1 <= k < r and binom(L, r) is
odd. By (2), r is the largest power of two that divides L.

Let X^+ be the next long domain to the right of X (X^+ = X if M = 1). The jump of S after T is made over X^+, at time T + r + 1, and the jump of S' after T' is made over X^+,
at time T' + r + 1 (Step 3). Between these two times nobody jumps over X^+: the jump of the same short domain before that one would be over X and r + 1 steps
earlier (Step 3), hence between T and T', and T' is the time of the next jump over X after T. So the time between these two consecutive jumps over X^+ is again L,
and by the last paragraph, applied to X^+, the number r of X^+ is also the largest power of two that divides L. Going on around the ring we reach every long domain. So all long domains
have the same length 2r + 1, and r = 2^a. This proves (a). Every S has its own number L = L_S, and for each of them 2^a is the largest power
of two that divides L_S.

*Step 5: one lap.* Let S jump over X at time T. The next jumps over X are made by the short domains to the left of S, one after the other, and the p-th of
them is again made by S. So S jumps over X again at time T + (sum of the p numbers L). On the other hand S jumps every r + 1 steps, over the M long
domains in turn. So it jumps over X again at time T + M (r + 1). Hence

    M (2^a + 1) = sum of p numbers, each of the form 2^a * (odd number).                                                 (6)

(As each of the p numbers is at least 2^a, (6) also gives p 2^a <= M (2^a + 1). So (a) and (b) alone are not sufficient: (a, M, p) = (0, 2, 6)
satisfies them at n = 12, where no cycle contains 111.)

For a = 0 this says 2M = p (mod 2), so p is even. For a >= 1, 2^a + 1 is odd, so 2^a divides M, and dividing (6) by 2^a gives M/2^a = p (mod 2).
This is (b). The last sentence of the theorem follows with M + p = chi = n (mod 2), which is (3): for even n, if a = 0, p is even and so is M;
if a >= 1, M is even, so p is even, so M/2^a is even. For odd n, if a = 0, p is even and M is odd; if a >= 1, M is even, so p is odd, so M/2^a is
odd.

*Step 6: (c).* Put r = 2^a and d = 2r + 1. By Step 3 every short domain jumps exactly once in the steps from t to t + r + 1, and it is
then d cells further to the right (Step 1). The number of long domains between a short domain and the next one does not change, as both have
jumped once. As all long domains have the length d, the domains of u(t + r + 1) are those of u(t), rotated by d cells. Consider the m-th
long domain to the left of a short domain S, with no other short domain in between. S has jumped over it with its m-th last jump, and nobody has done so
since. If T_S is the time of the last jump of S up to time t, its free cells carry binom(t - T_S + (m - 1)(r + 1), k) mod 2 at time t, by (5). At time t + r + 1 the last
jump of S was at T_S + r + 1, so the m-th long domain to the left of S carries the same values. Hence u(t + r + 1) = sigma^d u(t), that is,
U^(r+1) = sigma^d on the states u(t). As U = sigma F, F^(r+1) = sigma^(d - r - 1) = sigma^r on these states and on their rotations, the
states of C. []

For a = 0 the long domains have length 3 and (c) reads F^2 = sigma. The cycles of the carrier words of the paper (Lemma `26:lem:carrier` [B.3]) are of
this kind, but not every cycle of this kind passes through a carrier word (n = 11: one of two; n = 16: two of three). The three
cycles with chi = 6 at n = 22 have a = 1, M = 4, p = 2: four domains of length 5, and F^3 = sigma^2.

## 7. Cycles with one or two short domains

(The files call these cycles *waves*: the short domains run through the long ones.)

**Proposition 5. PROVED.** Let a >= 0, r = 2^a, d = 2r + 1, let p be 1 or 2, M >= 1 and n = p + M d. Suppose that
a = 0 and p = 2, or a >= 1 and 2^a divides M with M/2^a = p (mod 2).
Let y = y(n, a, p) be the state with the short domains {0} (and {1} if p = 2), followed by the long domains X_1, ..., X_M of length d, X_i
beginning at the cell p + (i - 1) d, where the free cells of X_i carry the values binom((M - i)(r + 1), k) mod 2, k = 1, ..., r. Then
(a) U^(r+1) y = sigma^d y; so y is periodic;
(b) x = y + e_(p-1) is a domain state;
(c) the cycle of y contains 111, and G1 has an edge from the cycle of x, which does not contain 111, to the cycle of y.

*Proof.* Let v be the largest exponent with 2^v dividing M (r + 1). If p = 1, then a >= 1, r + 1 is odd and M/2^a is odd, so v = a. If p = 2,
then v >= a + 1: for a = 0, r + 1 = 2; for a >= 1, M/2^a is even. Write u(t) = U^t y.

(a), *p = 1.* Here M >= 2. The cell -1 is the last cell of X_M, whose free cells carry 0 at time 0. As long as no source is killed, all domains
keep their cells, and by Lemma 1(a) and Pascal's rule the free cells of X_i carry binom((M - i)(r + 1) + t, k) at time t. The only source that can be
killed is the cell 1, the source of X_1, and it is killed in the step from t to t + 1 iff the cell -1 carries 1 at time t, i.e. iff binom(t, r) is odd. This happens
for the first time at t = r. So in the step from r to r + 1 the cell 1 becomes 0. The old free cells of X_1 carry binom(M (r + 1), k),
k = 1, ..., r, at time r + 1; by (2) and v = a these values are 0, ..., 0, 1. So at time r + 1 there is a one at 0; the cells 1, ..., d - 1
carry 0 (odd offsets of X_1, its source, and its free cells but the last); there is a one at d, the last cell of X_1; and X_2, ..., X_M have the
same cells as before and carry binom((M - i)(r + 1) + (r + 1), k) = binom((M - (i - 1))(r + 1), k) on their free cells. This is sigma^d y: the short domain {0} of y has
become {d}; X_i, for i < M, has become the domain that begins at 1 + i d, with the values of X_i; and X_M has become the domain that
begins at 1 + M d = 0 (mod n), with zeros on its free cells.

(a), *p = 2.* In the step from 0 to 1 the source 2 of X_1 is killed, since {1} is short and the cell 0 carries a one. The source 1 is not killed,
since the cell -1, the last cell of X_M, carries 0; the other sources follow long domains and are not killed. At time 1 the old free cells of X_1 carry binom((M - 1)(r + 1) + 1, k) = binom(M (r + 1) - r, k); as v >= a + 1 and
r = 2^a, the largest power of two that divides M (r + 1) - r is 2^a, and by (2) these values are 0, ..., 0, 1. So at time 1 the domains are {0}, then X_1 on the
cells 1, ..., d with zeros on its free cells, then the short domain {d + 1}, then X_2, ..., X_M as before.
In the steps from t to t + 1 with 1 <= t <= r two sources can be killed: the cell 1, iff the cell -1 carries a one, and the cell d + 2 after the
short domain {d + 1}, iff the cell d, the last cell of X_1, carries a one. The cell -1 carries binom(t, r) at time t (if M = 1, then a = 0 and n = 5, and the cell
-1 = d + 1 carries a one at time 1 = r, as this formula says). The cell d carries binom(t - 1, r), which is 0 for t <= r. So the cell d + 2 is
not killed, and the cell 1 is killed in the step from r to r + 1 and not earlier. At time r + 1 the old free cells of X_1 carry binom(r, k),
k = 1, ..., r, which is 0, ..., 0, 1 by (2). So at time r + 1 there is a one at 0; the cells 1, ..., d - 1 carry 0; there are ones at d and d + 1; and
X_2, ..., X_M have the same cells as at time 0 and carry binom((M - (i - 1))(r + 1), k). As before this is sigma^d y.

sigma^d has finite order and commutes with U, so y is periodic.

(b) x arises from y by deleting the one at the cell p - 1. The next one of y is the source p of X_1, with gap 1. In x its gap is 1 plus the
gap of p - 1 in y, which is odd; so it is even, and p is no source of x. The other gaps do not change. *p = 2:* the sources of x are 0 and the
sources of X_2, ..., X_M, and the domain of 0 has length 2 + d. *p = 1:* the sources of x are those of X_2, ..., X_M (M >= 2), and the domain that begins with X_M
has length d + 1 + d (all n cells if M = 2). All lengths are at least 3, and there is at least one source. So x is a domain state.

(c) p(y) >= 1, so p >= 1 on the cycle of y, and it contains 111 (Theorem 4). x is periodic (Corollary in Section 3), and its cycle consists of rotations of
domain states and does not contain 111. So x and y = x + e_(p-1) are periodic and lie on different cycles, and Lemma `lem:edge` [2.3] gives the
edge. []

## 8. The value of k*

**Lemma 7 (the arithmetic). PROVED.** Let n >= 3. There are a, M, p as in Proposition 5 with n = p + M (2^(a+1) + 1) iff n lies in W. For n = 2^k, k >= 2, this holds iff k is odd.
For even n it holds iff n - 2 is a positive multiple of f (f - 1) for some Fermat number f = 2^(2^e) + 1, e >= 0.

*Proof.* a = 0, p = 2: n = 2 + 3M with M >= 1; this is (W1). Let a >= 1 and b = a + 1 >= 2, B = 2^b (2^b + 1). p = 2: M is a positive multiple of 2^(a+1), n = 2 + M (2^b + 1);
this is (W2). p = 1: M = 2^a q with q odd, n = 1 + q B/2; this is (W3).
Let n be even. The numbers in (W3) are odd. So n lies in W iff 2^b (2^b + 1) divides n - 2 > 0 for some b >= 1 (b = 1 is (W1) for even n). Write b = 2^e o with o odd. As
o is odd, 2^(2^e) + 1 divides 2^b + 1; and 2^(2^e) divides 2^b. So f (f - 1) with f = 2^(2^e) + 1 divides 2^b (2^b + 1); and conversely f (f - 1) is itself the number 2^b (2^b + 1) with b = 2^e. This gives the last sentence.
Let n = 2^k, k >= 2. For k = 2, n - 2 = 2 is smaller than 6, the least of the numbers 2^b (2^b + 1). For k >= 3, n - 2 = 2 (2^(k-1) - 1) is not divisible by 4, so only b = 1 is possible, and 6
divides n - 2 iff 3 divides 2^(k-1) - 1 iff k - 1 is even. []

**Lemma 8 (edges into cycles with 111). PROVED.** Let n >= 3. If n lies in W, then G1 has an edge from the cycle of a domain state to a
cycle that contains 111. If n does not lie in W, then G1 has no edge from a cycle without 111 to a cycle with 111.

*Proof.* The first part is Lemma 7 with Proposition 5. Let C -> C' be an edge from a cycle without 111 to one with 111. By Lemma `lem:edge` [2.3] there are a
state x of C and a cell j such that the orbit of x + e_j ends on C'. By Theorem 4, p = 0 on C and p >= 1 on C'. By Lemma 3(a), p is 1 or 2 on C'. By Theorem 4(a),
(b), n = p + M (2^(a+1) + 1) with the conditions of Proposition 5 (for a = 0, p is even, so p = 2). By Lemma 7, n lies in W. []

**Lemma 9 (odd n). PROVED.** Let n >= 3 be odd. G1 has exactly one closed class K. It contains {0} and the cycles of all domain states,
and every cycle outside K contains 111. Every code other than 111 occurs in a state of a cycle of K.

*Proof.* Let x be a domain state. Delete its ones on free cells one after the other; then delete one source s_i: if x has three or more domains (their number is
odd by (3)), three of them become one, as in the proof of Lemma 3; repeat this until a single one is left; delete it. All
states on the way are domain states, and the last one is 0. So all are periodic, and consecutive ones differ in one cell; by Lemma `lem:edge` [2.3] their cycles are equal
or joined by edges in both directions. So {0} and the cycles of all domain states lie in one strongly connected component K of G1.
Let C be a cycle that is not one of these. As n is odd, chi >= 1 on C, and p >= 1. Take a state u of C with a short domain D_i = {s_i}. chi(u) is odd and larger than 1 (a single
domain has the length n). In u + e_(s_i) the gap of s_(i+1) is 1 plus the odd gap of s_i, so s_(i+1) is no source, and chi(u + e_(s_i)) = chi(u) - 2.
By Lemma 2 the cycle on which the orbit of u + e_(s_i) ends has a smaller chi than C, so it is another cycle, and G1 has an edge to it. Going on, we reach after finitely many edges a
cycle with p = 0, which lies in K, because for odd n the states with p = 0 are 0 and the domain states. So every cycle has a path into K. Hence no edge leaves K: if it ended on C', there would be a path from C' into K, and C' would belong to
the component K. And every closed class contains a cycle of K, hence is K. A cycle outside K has p >= 1 and contains 111 (Theorem 4).
The codes: 0 contains 000. The state e_0 is a domain state (one source, gap n) and contains 010, 100, 001. For n >= 5, e_0 + e_2 is a domain state (the gap of the cell 2 is even, that of 0 is n - 2) and contains
101. The state e_0 + e_(n-1) is a domain state (gaps 1 and n - 1) and contains 011 and 110, and for n = 3 it contains 101. []

*Proof of Theorem 6.*

*n is not a power of two.* Then G1 has exactly one closed class K; it contains every cycle without 111 and {0}, and every code other than 111 occurs on it: for odd n
this is Lemma 9, for even n Proposition `26:prop:even` [5.9]. By Theorem `thm:A` [2.8] the selected cycles are those of K. So k_v = 0 for v other than 111 (Lemma `lem:kzero` [2.2]), and
k* = k_111. If n lies in W, Lemma 8 gives an edge from a cycle in K to a cycle with 111; no edge leaves K, so this cycle lies in K, and k_111 = 0. If k_111 = 0, a
cycle of K contains 111 (Lemma `lem:kzero`). K is strongly connected and contains {0}; on a path from {0} to that cycle some edge goes from a cycle without 111 to a cycle with 111; so n lies in W by
Lemma 8. It remains to show k_111 <= 1. For odd n take x = e_0 + e_2 (for n = 3 a domain state too: gaps 2 and 1), for even n, which is at least 6, x = e_0 + e_2 + e_3, with the sources 0 and 3 and
the lengths 3 and n - 3. x is a domain state, so its cycle lies in K, and x + e_1 contains 111. By Lemma `lem:kzero`, k_111 <= 1.

*n = 2^k >= 8.* Let m be the number of cycles. By Proposition `26:prop:indices` [5.8](a), (b), k* = k_111 is 1 or 2, and it is 1 iff some cycle that contains 111 has gamma = m. By
Theorem `26:thm:main` [5.7](d) a cycle C other than {0} has gamma = m iff it is reachable in G1 from a cycle C_1 with V({0}, C_1) = 2.
First, no such C_1 contains 111. A path of resistance 2 from {0} to C_1 makes two single flips and otherwise follows F. Let its last flip lead from w to
w + e_j (if both flips belong to the same step, w is the state after one of them). Then w = 0 or w lies on the orbit of some e_i, so chi(w) = 0 by Lemma 2, as n is even. By Lemma 3(b), p(w + e_j) <= 1, so p <= 1 on
C_1 (Lemma 2), and p is even by Theorem 4 if it is not 0. So p = 0 on C_1.
Now let C contain 111 and have gamma = m. On the path in G1 from C_1 to C some edge goes from a cycle without 111 to one with 111, and n lies in W by Lemma 8. Conversely let n lie in W. Lemma 8 gives an edge from a
domain cycle C_x to a cycle C_y that contains 111. gamma(C_x) = m by Lemma `26:lem:domaingamma` [B.5]; so C_x is reachable from some C_1 as above, hence C_y is, and gamma(C_y) = m.
So k_111 = 1 iff n lies in W, that is, iff k is odd (Lemma 7).

*n = 4.* By Lemma `26:lem:parity` [5.6], {0} is the only cycle whose states have all ones on cells of one parity; there is no domain state (two odd lengths, at least 3, would have to sum to 4) and no cycle with p >= 1
(Theorem 4: p is even and M is a positive multiple of 2, so n >= 2 + 2 * 3). So {0} is the only cycle, and k_v = R({0} -> D_v) (D_v is the paper's set of the states that contain v, not a domain). After one flip all states have their ones on
cells of one parity (Lemma 2), so 011, 110 and 111 do not occur, and k_111 >= 2. Two flips suffice for every code: e_0 + e_1 contains 011 and 110, and F(e_0) + e_0 = e_3 + e_0 + e_1 contains 111; the remaining codes need at most one
flip. So k* = 2. []

## 9. Computations

They test the statements; no proof uses them. The rule enters by its number, in `states26.c` by a formula that is compared with the number for n <= 16. Files: `scripts/states26.c`, `scripts/wave26.py`, `scripts/definitions26.py`, `test_26_all.py`; outputs in `out/`.

| test | range | result |
|---|---|---|
| Lemma 1 (the step recomputed from the domains), the two inequalities of Lemma 2, formula (3) for chi > 0: every state; Lemma 3: every flip of every state with p = 0 | n = 3..24 | `out/lemmas.txt` |
| the case of equality of Lemma 2, with (4); formula (3) for every state other than 0 | n = 3..13 | `test_26_all.py` |
| Theorem 4 with (a), (b): every state of every cycle; (c): one state of every cycle with p >= 1 (enough, as F commutes with sigma); "contains 111 iff p >= 1" | n = 3..30 | `out/cycles.txt` |
| Lemma 8: every flip of every state with p = 0, up to rotation, followed to its cycle; a cycle with 111 is reached iff n lies in W | n = 3..30 | `out/edges.txt` |
| Proposition 5: every admissible (n, a, p); Lemma 7 | n < 1200; arithmetic n < 200000 | `out/waves.txt` |
| k_v for all codes from the definitions (resistances by breadth-first search on all states, potentials by the algorithm of Chu, Liu and Edmonds) | n = 3..15 | `out/definitions.txt` |
| Theorem 6 against the values of k* that the repository had before (`data/ring_size/mechanisms.csv`) | n = 8..22 | `test_26_all.py` |

No run found a violation. In the range n <= 30 a flip of a state with p = 0 ends on a cycle with 111 exactly at n = 5, 8, 11, 14, 17, 20, 22,
23, 26, 29, the elements of W; for n <= 24 the largest p directly after such a flip is 3, one step later it is 2. The numbers of cycles and of cycles
with 111 agree with Table A of `proofs_open_c/PROOF_26.md` for the even n from 6 to 30, chi included. At n = 13 there are cycles with 111 with (p, chi) = (3, 5) and
(4, 7); they are not reached, as Lemma 8 says. All cycles with 111 at n <= 30 have a <= 1; a = 2 begins at n = 37, and (W3) decides for the first time at n = 31. For n >= 31 these files test only
Proposition 5 and the arithmetic of Lemma 7.
The verification went further, with its own programs (`VERIFICATION_26_all.md`, Section 4): Lemma 2 with the case of equality and (4) on all states for n <= 27, Theorem 4 with the steps of its proof on all cycles
for n <= 31, Lemma 8 for n <= 37, all cycles with p = 1 or 2 for n <= 42, k_v from the definitions for n <= 19. It found no violation either.

Witnesses at ring sizes where nothing was known (cell 0 first; the flip of the cell p - 1 leads to a domain state):

    n = 31, a = 1, p = 1:  1101011000010100100011010110000
    n = 37, a = 2, p = 1:  1101010101100010000101000001100000000
    n = 42, a = 1, p = 2:  111010010001101011000010100100011010110000

## 10. What this does not say

* For a cycle with p >= 1 Theorem 4 gives necessary conditions. Which numbers L_S occur, and how many cycles there are for given a, M, p, is not needed and not proved. The verification
  has a formula for the number of these states, which suggests that every sequence of p odd multiples of 2^a with the sum M (2^a + 1) occurs; it agrees with the enumeration for n <= 31
  (`VERIFICATION_26_all.md`, end of Section 4).
* Which of the cycles with 111 lie in the closed class K, for n in W, is not determined.
* It is about rule 26, and with it about rules 82, 167 and 181, its images under reflection and complement. Nothing is said about other rules.
* Literature: two web searches on 21 December 2026. The only text on rule 26 on finite rings that these two searches found is Aguiar and Severino, "Two elementary cellular
  automata with a new kind of dynamic", Complex Systems 24(2), 2015; Section 6.1 of the paper names two more, OEIS A334504 and Stricker (2023). Aguiar and Severino was read in part, in a text
  extracted from the PDF: for periodic boundary conditions it reports one simulated run, on 100 cells, with a final cycle of period 200, and no theorem. (A period 2n is what Theorem 4(c)
  allows for a = 0, where F^2 = sigma.) Nothing is claimed about novelty.

## 11. Weakest steps (named by the author)

1. Step 1 of Theorem 4, the numbering of the domains through time. It rests on the case of equality in Lemma 2, that is, on (4).
2. Step 3, where the next long domain may be jumped over before the short domain S jumps again; the argument is that this cannot happen earlier than r steps after T, and that formula (5) still gives the value at that time.
3. Lemma 3, the case p(y) = 3.
4. The case M = 1 (n = 5) in Proposition 5.

## 12. After the verification (22 December 2026)

`VERIFICATION_26_all.md` found no false statement in a lemma, theorem or proposition. No statement was changed after it. Changed places:

| finding | place | change |
|---|---|---|
| R1 (error in a remark that no proof uses) | end of Section 6 | the cycles with a = 0 are not only those of the carrier words |
| R2 (gap, one line) | Theorem 4, Step 4 | why nobody jumps over X^+ between T + r + 1 and T' + r + 1 (another line than the one that the report proposes) |
| R3 (gap, one line) | Theorem 4, before Step 1 | u(t) is extended periodically to all integers t, so that every short domain has a last jump |
| R4 | end of Section 6 | three cycles with chi = 6 at n = 22, not one |
| R5 | Section 1 | Lemma 5.6 added to the list of what is used |
| R6 | Section 9 | what the runs test and what they do not; a test of the case of equality in Lemma 2 is new in `test_26_all.py` |
| R7 | Section 10 | the literature sentence is about the two searches of that day only |
| R8 to R14 | throughout | wording: "either ... or" after Lemma 1; binom(t, k) instead of C(t, k); M and D_v against the letters of the paper; where the terms of Section 0 are defined; "as far as this is needed" and the remark after (6); k = 2 in Lemma 7; the heading of Section 7, "to the right", "the number r of X^+". R14 (the dates in the first line) needed no change |

The same session then read this changed version (Section 9 of the report) and found no error and no gap in it. Its points R15 to R17 are applied: the paper has changed
since, so that the open questions and the sentence on n = 16 are those of commit 51bddf2; the sentence on earlier jumps stands at the end of Step 2, after its reason;
three places in Section 9 say more exactly what is tested.

## 13. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, line by line, before it opened `VERIFICATION_26_all.md`, and tested it with programs of its own: `SECOND_READING_26_all.md`, with its programs and outputs in
`second_reading_26_all/`. It found no wrong statement and no gap in a proof. It has one finding, which is minor:

| finding | place | change |
|---|---|---|
| O1 (one direction not said) | Lemma 7, proof | the converse is said: f (f - 1) is itself the number 2^b (2^b + 1) with b = 2^e |

The changes were made by Claude in the conversation that started the reading, not by the reading session. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root); what was changed after that was not read again.

Claude
