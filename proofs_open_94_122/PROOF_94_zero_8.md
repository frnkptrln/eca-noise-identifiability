# Rule 94: the zero cycle and the cycles without 101 in the closed class K, for every n >= 8

Folder: `proofs_open_94_122/`. Written 8 December 2026. Target: the open case named in
`paper/ring_size_paper.tex`, Subsection `sec:open`, paragraph "Rule 94" (lines 1682-1690): whether {0} lies in the closed
class K when 8 | n, n >= 16; and, as a by-product, which cycles of doubled words lie in K.

**Independent verification:** `VERIFICATION_open_94_122.md` in the repository root (8 December 2026; own code in
`verify_open_94_122/`). It confirms Theorems Z(a), Z(b), Z(c) and D, found no error, closed one small gap (V2, the
distinctness of the 4n pairs, now in Lemma 4) and listed the wording and labelling points V1, V3 to V5, which are applied
in this file. Not independently recomputed: n = 64 (the verifier's backward search at n = 64 was killed for memory); "no
edge into {0} at n = 64" rests on the proof. The sentence "no reader other than the author has checked the proofs" in
Section 6 describes the state before that verification.

Note of 23 December 2026, added by Claude: three places in this file describe the state of 8 December 2026 and have since
been overtaken. (1) The number of rotations of C_Z ("COMPUTED ONLY" in Sections 0 and 6) is proved: it is n/2 for every
n = 6k + 2 >= 8 that is not a power of two (`proofs_open_c/PROOF_94.md` of 15 December 2026, Theorem R). (2) The rings
n = 3 and n = 4 ("OPEN / not attempted") are treated in the same file (Propositions S3, S4). (3) The paragraph "Rule 94"
of Subsection `sec:open`, lines 1682-1690, to which the first lines and Section 0 point, is that of the paper as it stood
on 8 December 2026 (commit b458abc, which added this file). The present paper has no such paragraph; it states the
results of this file as Theorems `94:thm:zero` and `94:thm:emptyK`(a), (b), and those of (1) and (2) as
`94:thm:emptyK`(c), (d) and Propositions `94:prop:three`, `94:prop:four`.

Status tags used below: **PROVED** (the argument covers every n in the stated range and uses no computation; it may use
results of the paper, which are named), **PROVED FOR n IN ...**, **COMPUTED ONLY** (range stated), **OPEN**.
All numbers are taken from files written by the scripts of this folder; Section 8 is a verbatim copy of
`out/tables_94.md`, which `scripts/08_make_tables.py` builds from the output files.

## 0. Result in brief

| item | statement | status |
|---|---|---|
| Theorem Z(a) | for n >= 8: a G1 edge enters {0} iff n = 2^m with m odd (n = 8, 32, 128, 512, ...) | **PROVED** |
| Theorem Z(b) | for n >= 8 with 3 not dividing n: {0} lies in K iff n = 2^m with m odd. So among the n >= 16 with 8 \| n and 3 not dividing n: {0} is in K for n = 32, 128, 512, 2048, ... and not in K for all others (16, 40, 56, 64, 80, 88, ...) | **PROVED**, given Theorem `94:thm:main`(ii) of the paper |
| Theorem Z(c) | for 3 \| n, n >= 9: no G1 edge enters {0}; {0} lies in no closed class (the latter is Theorem `94:thm:main`(i) of the paper, n >= 6) | **PROVED** |
| Theorem D(a) | even n >= 10 with n = 4 (mod 6): K is exactly the set of cycles that contain 101; no cycle of doubled words lies in K | **PROVED**, given `94:thm:main`(ii) |
| Theorem D(b) | n = 6k + 2 >= 8: the cycles without 101 that lie in K are exactly the rotations of the cycle C_Z on which the orbit of Z = 1^6 00 (1111 00)^(k-1) ends; C_Z = {0} iff n is a power of two | **PROVED**, given `94:thm:main`(ii) |
| number of rotations of C_Z | equals n/2 for n = 14, 20, 26, 38, 44, 56, 62, 68 | **COMPUTED ONLY** (these eight n; Table 6) |
| n = 5, 6, 7 | {0} in K for n = 5, 7 (Proposition 3(i) of `proofs_94_26/PROOF_94_converse.md`); no edge into {0} at n = 6 | n = 5, 7: proved there; n = 6: **COMPUTED ONLY** (Table 2) |
| n = 3, 4 | not treated (outside the paper's theorem) | **OPEN** / not attempted |

Together with Proposition 3 of `PROOF_94_converse.md` (n = 5, 7) this closes the paragraph "Rule 94" of `sec:open`:
for every n >= 5 with 3 not dividing n,

> {0} lies in K  iff  n is 5, 7, or 2^m with m odd (m >= 3);
> a cycle of doubled words lies in K  iff  n = 2 (mod 6), n is not a power of two, and it is a rotation of C_Z.

(The second line in the form of Theorem D, for n >= 8: a cycle with empty frozen set, that is {0} or a cycle of doubled
words, lies in K iff n = 2 (mod 6) and it is a rotation of C_Z. For n = 2^m with m odd, C_Z is {0}, which is not a cycle
of doubled words, and there are no cycles of doubled words at all; an earlier version of the second line omitted "n is
not a power of two" and was false, read literally, at these n. Verification report, point V1.)

The existing Proposition 3(ii) (n >= 10, 8 not dividing n: no edge enters {0}) is the special case "n is not a power of
two with odd exponent" of Theorem Z(a) restricted to 8 not dividing n; it is re-proved here by a different route. Which n
were covered before: Proposition 3 covers n = 5, 7, 8 and all n >= 10 with 8 not dividing n ("no edge", whether or not
3 | n; "{0} not in K" needs in addition 3 not dividing n, because K is defined for 3 not dividing n only). Not covered
before: n = 9 (3 | n; no edge, now proved), and all n >= 16 with 8 | n. For 8 | n and 3 | n (n = 24, 48, ...) the question
"is {0} in K" does not arise (three closed classes, the crystal phases; {0} is in none), and Theorem Z(a) adds that no edge
enters {0}.

**Why the old proof needed 8 not dividing n, and what is different here.** Lemma 16 of `PROOF_94_converse.md` describes the
basin of 0 by going backwards from 0: 0 <- 1^n <- words over 001, 0011 <- (only if 8 | n) further levels. For 8 | n the
backward tree does not stop (at n = 32 it has 18 levels, counting level 0 = {0}, and 409846 states, Table 3), so that route gives no description.
The present proof goes forwards from the periodic states instead: a flip that leads to 0 must remove every occurrence of
101, which leaves at most six candidates per centre (Lemmas 3, 4), all explicit words; the survivors are doubled words, on
which the rule is the linear map 1 + tau (paper, proof of `94:lem:empty`), and a doubled word dies iff its half word is
invariant under the shift by the 2-part of n/2 (Lemma 5). The power of two enters only there.

## 1. Setting and what is taken from the paper

Ring of n cells, indices mod n; words list the named first cell first. Rule 94: f = 0 on 000, 101, 111 and f = 1 on 001,
010, 011, 100, 110. Noise model, resistances, cycles, gamma, S, k_v, k*: paper, Section `sec:setting`. Only the following
is used:

* (one-flip graph, `sec:g1`, Lemma `lem:edge`) G1 has the cycles as nodes; C -> C' (C != C') is an edge iff there are a
  state x of C and a cell j such that the orbit of x + e_j ends on C'. A closed class is a strongly connected component of
  G1 that no edge leaves.
* (`94:lem:freeze`) Occ(x) = set of the centres of the occurrences of 101, Fz(x) = union of the occurrences. An
  occurrence never changes, so if some state of an orbit contains 101, every later state does, and Fz is constant on a
  cycle. Consequence used throughout: **the orbit of a state ends on a cycle with empty frozen set iff no state of the
  orbit contains 101.**
* (`94:lem:windows`, `94:lem:live`, `94:prop:periodic`) a state y with Fz(y) neither empty nor the whole ring is periodic
  iff the content of every window (maximal run of cells outside Fz(y)) is live: width l = 2 (mod 3) with content alpha_l or
  beta_l, or width 4 with content 0000, 1001, 1111. Here alpha = (111100)^infinity, beta = (100111)^infinity, indexed from
  0, alpha_l = alpha(1)...alpha(l), beta_l = beta(1)...beta(l), and the two neighbours of a window carry 1.
* (`94:lem:empty`) the periodic states with empty frozen set are 0 and, for even n, the doubled words Delta_p(v) with v a
  non-zero periodic point of v -> v + tau v on {0,1}^h, h = n/2, (tau v)_k = v_(k+1); Delta_p(v) has the cells 2k + p and
  2k + p + 1 equal to v_k. Such a v is not constant (the constant word 1^h is mapped to 0).
* (`94:lem:growth`) for n >= 5, F^2(e_j) contains a 101.
* (`94:thm:main`(ii)) for n >= 5 with 3 not dividing n, G1 has exactly one closed class K; it contains every cycle with a
  non-empty frozen set (in particular the block words). Used in Theorems Z(b) and D only. Theorem A of the paper is not
  used here (it enters only if one wants to read "in K" as "noise-selected").

A *run* of a non-constant state is a maximal cyclic interval of equal cells. sigma is the rotation, (sigma x)_i = x_(i-1).

Definitions of this note. An **entry pair** is a pair (y, j) of a periodic state y with Fz(y) non-empty and a cell j such
that no state of the orbit of y + e_j contains 101. For n = 6k + 2:

    Z  = 1^6 00 (1111 00)^(k-1)        = Delta_0(v1),  v1 = 1110 (110)^(k-1)
    Z' = 0000 1111 (00 1111)^(k-1)     = Delta_0(v2),  v2 = 0011 (011)^(k-1)

and for a centre c, y_alpha^c (resp. y_beta^c) is the state with y_c = 0 and y_(c+1+i) = alpha(i) (resp. beta(i)) for
i = 0, ..., n - 2. With c = 0 and n = 6k + 2: y_alpha = 0 (111100)^k 1, y_beta = 0 (100111)^k 1.

## 2. The statement as written down before the checks

The following text is the file `CONJECTURE_94_dated.md`, verbatim (8 December 2026, 13:31 CET by the machine's clock;
written before any script of this folder existed and before any computation of this session):

> # Rule 94, the zero cycle and the cycles without 101: statement written down before any check was run
>
> Written: 2026-12-08, 13:31 CET (output of `date` at the time of writing: see the last line). At this time no script of
> this folder existed and nothing had been computed in this session; the statement below comes from a pencil analysis of
> which single flips of periodic states can remove every occurrence of 101, and of the rule on states whose runs are all
> even ("doubled words", paper `94:lem:empty`).
>
> Setting: `paper/ring_size_paper.tex`, Section `sec:setting` and Subsection `sec:94`; K is the closed class of
> Theorem `94:thm:main`(ii) (3 not dividing n, n >= 5).
>
> **Conjecture Z (zero cycle).** Let n >= 10.
> (a) A G1 edge enters {0} if and only if n = 2^m with m odd (n = 32, 128, 512, ...).
> (b) Hence for n >= 10 with 3 not dividing n: {0} lies in K iff n = 2^m with m odd. In particular, among the n >= 16
>     with 8 | n and 3 not dividing n: {0} is in K for n = 32, 128, 512, 2048, ... and not in K for all the others
>     (n = 16, 40, 56, 64, 80, 88, 104, 112, 136, ...).
> (c) For 3 | n (n >= 6) the closed classes are the three crystal phases (paper, Theorem `94:thm:main`(i)), so {0} is in
>     no closed class; in addition, by (a), no G1 edge enters {0} at all for 3 | n, n >= 12.
>
> Prediction that can fail: at n = 32 the state y = (111100)^5 10 is periodic with period 2 and has a single 101; the
> flip of the centre of that 101 gives the doubled word (111100)^5 11, whose orbit ends in 0. At n = 16 and n = 64 no
> edge enters {0}.
>
> **Conjecture D (cycles of doubled words; by-product).** Let n >= 10 be even with 3 not dividing n.
> (a) If n = 4 (mod 6): K is exactly the set of cycles that contain 101. No cycle of doubled words and not {0} lies in K.
> (b) If n = 2 (mod 6), n = 6k + 2, k >= 2: a cycle without 101 lies in K iff the orbit of some rotation of the doubled
>     word Z = 1^6 00 (1111 00)^(k-1) ends on it. (For n a power of two this cycle is {0}.)
>
> Tue Dec  8 13:31:25 CET 2026

Differences between these conjectures and the theorems below. No conjectured statement was changed or withdrawn; the
theorems go beyond the dated text in the following points (verification report, point V3):
* the range is n >= 8 instead of n >= 10 (extended after test L4 passed at n = 8 and 9; the proof needs only n >= 8),
  and Conjecture D(b) was stated for k >= 2 while Theorem D(b) includes k = 1 (n = 8);
* Theorem Z(c) covers 3 | n from n = 9 on (the conjecture said n >= 12);
* the precise form of Theorem Z (exactly the 4n pairs) is not in the conjecture;
* Theorem D(a) includes odd n (the conjecture was stated for even n only);
* Theorem D(b) states "C_Z = {0} iff n is a power of two"; the conjecture has only the direction "for n a power of two
  this cycle is {0}".
No lemma of this file had to be corrected after a failed test.
(One implementation error occurred: the first version of `02_check_lemmas.py` followed the orbits of doubled words until
they closed and ran out of memory at large n; the bounded test `fate_bounded` replaced it. This changed what L4w and L6
test at large n, as stated in Table 1, not any statement.) The conjecture was not a guess from data: it came from the
hand analysis that became Lemmas 3 to 6, so "statement before proof" means here "statement and proof sketch before any
check".

## 3. Statements

**Theorem Z (the zero cycle).** Consider rule 94 on the ring of n >= 8 cells.

(a) There is a G1 edge into {0} iff n = 2^m with m odd. **PROVED.**
(b) If 3 does not divide n: {0} lies in K iff n = 2^m with m odd. **PROVED** (given `94:thm:main`(ii)).
(c) If 3 | n: no G1 edge enters {0}. **PROVED.**

More precisely, for every n >= 8 the pairs (y, j) of a periodic state y != 0 and a cell j such that the orbit of y + e_j
ends in 0 are: none, if n is not of the form 2^m with m odd; and for n = 2^m, m odd, exactly the 4n pairs
(y_alpha^c, c), (y_beta^c, c), (y_beta^c, c+1), (y_alpha^c, c-1), c in Z_n. **PROVED.**

**Theorem D (cycles without 101 in K).** Let n >= 8 with 3 not dividing n, and let E be the set of cycles with empty
frozen set ({0} and, for even n, the cycles of doubled words).

(a) If n = 4 (mod 6), or n is odd: no cycle of E lies in K; K is the set of cycles that contain 101. **PROVED.**
(b) If n = 2 (mod 6), n = 6k + 2: a cycle of E lies in K iff it is sigma^i C_Z for some i, where C_Z is the cycle on which
    the orbit of Z ends. C_Z = {0} iff n is a power of two. **PROVED.**

(n = 4 (mod 6) and n >= 8 means n >= 10; odd n >= 8 with 3 not dividing n means n >= 11.)

## 4. Lemmas

**Lemma 1 (odd runs). PROVED, n >= 3.** Let x be a non-constant state.
(a) If x has a run of zeros of odd length L, then F^((L-1)/2) x has a 101 centred at the middle cell of the run.
(b) If x has a run of ones of odd length L >= 3, the same holds.
Hence in both cases the orbit of x ends on a cycle with non-empty frozen set; it does not end in 0.

*Proof.* Let the run occupy the cells a, ..., b (b = a + L - 1); the cells a - 1 and b + 1 carry the other symbol (they
are the same cell if L = n - 1). (a) For L = 1 the run is a 101. For L >= 3: (F x)_a = f(1,0,0) = 1, (F x)_b = f(0,0,1) = 1
and (F x)_i = f(0,0,0) = 0 for a < i < b. So F x has the run of zeros a + 1, ..., b - 1, of odd length L - 2 and with the
same middle cell; induction on L. (b) (F x)_a = f(0,1,1) = 1, (F x)_b = f(1,1,0) = 1, (F x)_i = f(1,1,1) = 0 for a < i < b:
F x has the run of zeros a + 1, ..., b - 1 of odd length L - 2 >= 1, and (a) applies; the number of steps is
1 + (L - 3)/2 = (L - 1)/2. The last sentence is `94:lem:freeze`. []

**Lemma 2 (flips of even-run states). PROVED, even n >= 4.** Let x be a non-constant state all of whose runs have even
length, and j a cell. Then x + e_j has a run of zeros of odd length. Hence (Lemma 1) the orbit of x + e_j contains a 101.

*Proof.* Let R be the run of x that contains j, of length 2m, with p cells of R before j and q cells after it,
p + q = 2m - 1; so exactly one of p, q is odd. If x_j = 0: in x + e_j the zeros of R before j form a run (bounded by the
one before R and by the cell j) of length p, and those after j one of length q; the odd one of the two is not empty. If
x_j = 1: if p >= 1 and q >= 1, the cell j alone is a run of zeros of x + e_j, of length 1. If p = 0 (then q >= 1), the
cell j joins the run of zeros of x that ends at j - 1, which has even length 2m' >= 2; the new run has length 2m' + 1 and
ends at j because x_(j+1) = 1. The case q = 0 is the mirror image. p = q = 0 is impossible. []

**Lemma 3 (flips that remove every 101). PROVED, n >= 5.** If y + e_j contains no 101, then Occ(y) is one of the sets
{}, {j}, {j-1}, {j+1}, {j-1, j+1}.

*Proof.* An occurrence of y that does not contain the cell j is an occurrence of y + e_j. So every centre of y is
j - 1, j or j + 1. The centre j needs y_j = 0, the centres j - 1 and j + 1 need y_j = 1. []

**Lemma 4 (entry pairs). PROVED, n >= 8.**
(i) If n is not 2 (mod 6), there is no entry pair.
(ii) If n = 6k + 2 (k >= 1), the entry pairs are exactly the 4n pairs

    (y_alpha^c, c),   (y_beta^c, c),   (y_beta^c, c+1),   (y_alpha^c, c-1),      c in Z_n,

and the states y + e_j are: for the first two a rotation of Z, for the last two a rotation of Z'. With c = 0 (cell 0
first): y_alpha + e_0 = 1 (111100)^k 1, y_beta + e_0 = 1 (100111)^k 1, y_beta + e_1 = Z' = 0000 1111 (00 1111)^(k-1),
y_alpha + e_(n-1) = 0 (111100)^k 0.

*Proof.* Let (y, j) be an entry pair. In particular y + e_j contains no 101, and Occ(y) is not empty; by Lemma 3,
Occ(y) is {j-1, j+1} or a single centre c in {j-1, j, j+1}.

*Two centres.* Occ(y) = {j-1, j+1} means y = 1 0 1 0 1 on the cells j-2, ..., j+2, so y + e_j has 1 0 0 0 1 there: a run
of zeros of length 3. By Lemma 1 the next state contains 101. So this case gives no entry pair.

*One centre c.* By rotation let c = 0. Fz(y) = {n-1, 0, 1}, and y has the single window {2, ..., n-2} of width
l = n - 3 >= 5. As y is periodic, the window content is live (`94:lem:windows`(c), `94:lem:live`): l = 2 (mod 3) and the
content is alpha_l or beta_l (the width 4 would need n = 7). So n = 2 (mod 3), and, the neighbours of the window being
the cells 1 and n - 1 with value 1 = alpha(0) = beta(0) = alpha(l+1) = beta(l+1), y is y_alpha or y_beta: y_0 = 0 and
y_(1+i) = P(i) for i = 0, ..., n - 2, with P = alpha or P = beta. Recall alpha(i) = 1 iff i mod 6 is in {0,1,2,3} and
beta(i) = 1 iff i mod 6 is in {0,3,4,5}. n - 2 = l + 1 is divisible by 3. The cell j is 0, 1 or n - 1.

*Case n - 2 = 3 (mod 6)*, n = 6k + 5, k >= 1 (n >= 8): y_alpha = 0 (111100)^k 1111, y_beta = 0 (100111)^k 1001. All six
flips lead to a 101:

| pair | z = y + e_j (cell 0 first) | witness |
|---|---|---|
| (alpha, 0) | 1 (111100)^k 1111 | run of ones of length 9 on the cells n-4, ..., 4 |
| (beta, 0) | 1 (100111)^k 1001 | run of ones of length 3 on the cells n-1, 0, 1 |
| (alpha, 1) | 00 11100 (111100)^(k-1) 1111 | run of ones of length 3 on the cells 2, 3, 4 |
| (alpha, n-1) | 0 (111100)^k 1110 | run of ones of length 3 on the cells n-4, n-3, n-2 |
| (beta, 1) | 00 (001111)^k 001 | F z has a run of ones of length 5 on the cells n-4, ..., 0 |
| (beta, n-1) | 0 (100111)^k 1000 | F z has a run of ones of length 5 on the cells 0, ..., 4 |

For (beta, 1): z carries 1111 | 00 | 1 | 0000 | 1111 on the cells n-7..n-4 | n-3, n-2 | n-1 | 0..3 | 4..7 (for k = 1 the
two blocks 1111 are the same cells). By the rule table (F z)_(n-5) = f(1,1,1) = 0, (F z)_(n-4) = f(1,1,0) = 1,
(F z)_(n-3) = f(1,0,0) = 1, (F z)_(n-2) = f(0,0,1) = 1, (F z)_(n-1) = f(0,1,0) = 1, (F z)_0 = f(1,0,0) = 1,
(F z)_1 = f(0,0,0) = 0. (beta, n-1) is its mirror image: z carries 1111 | 0000 | 1 | 00 | 1111 on the cells
n-7..n-4 | n-3..0 | 1 | 2, 3 | 4..7, and (F z)_(n-1) = 0, (F z)_0 = ... = (F z)_4 = 1, (F z)_5 = 0. In every row Lemma 1
gives a 101 in the orbit. So there is no entry pair when n = 5 (mod 6); with the first paragraph (n = 2 (mod 3) is
necessary) this proves (i).

*Case n - 2 = 0 (mod 6)*, n = 6k + 2, k >= 1: y_alpha = 0 (111100)^k 1, y_beta = 0 (100111)^k 1.

| pair | z = y + e_j (cell 0 first) | runs of z |
|---|---|---|
| (alpha, 0) | 1 (111100)^k 1 | ones on n-1, 0, ..., 4 (length 6), then 00, then (1111 00)^(k-1): a rotation of Z |
| (beta, 0) | 1 (100111)^k 1 | ones on n-4, ..., 1 (length 6), then 00, then (1111 00)^(k-1): a rotation of Z |
| (beta, 1) | 0000 1111 (00 1111)^(k-1) | Z' |
| (alpha, n-1) | 0 (111100)^k 0 | zeros on n-3, ..., 0 (length 4), then 1111, then (00 1111)^(k-1): a rotation of Z' |
| (alpha, 1) | 00 11100 (111100)^(k-1) 1 | run of ones of length 3 on the cells 2, 3, 4: a 101 follows (Lemma 1) |
| (beta, n-1) | 0 (100111)^k 0 | run of ones of length 3 on the cells n-4, n-3, n-2: a 101 follows (Lemma 1) |

In the first four rows all runs of z are even, so z is a doubled word; doubled words are mapped to doubled words
(Lemma 5(a)) and contain no 101 (a 101 has a run of length 1). So no state of the orbit of z contains 101.
Conversely y_alpha and y_beta are periodic (`94:prop:periodic`, case 3: one window, of width 6k - 1 = 2 (mod 3), with
content alpha_l resp. beta_l) and have a non-empty frozen set, so the first four rows are entry pairs, for every centre
c by rotation.
*The 4n pairs are pairwise distinct.* (This step was missing in the first version; it was supplied by the independent
verification, `VERIFICATION_open_94_122.md`, point V2.) Occ(y_alpha^c) = Occ(y_beta^c) = {c}, so the state determines
the centre c. y_alpha^c and y_beta^c differ at the cell c + 2, which carries alpha(1) = 1 resp. beta(1) = 0. So the 2n
states y_alpha^c, y_beta^c (c in Z_n) are distinct. For each of them the two listed cells are different: c and c - 1 for
y_alpha^c, c and c + 1 for y_beta^c. Hence the list consists of 4n different pairs on 2n different states. This proves
(ii). []

**Lemma 5 (doubled words). PROVED, even n >= 4.** Let h = n/2 = 2^e q with q odd.
(a) F(Delta_0(v)) = Delta_1((1 + tau) v) and F(Delta_1(v)) = Delta_0(tau^(-1) (1 + tau) v) for every v in {0,1}^h.
(b) The orbit of Delta_p(v) ends in 0 iff tau^(2^e) v = v. In particular every doubled word ends in 0 when n is a power
    of two.

*Proof.* (a) is in the proof of `94:lem:empty`; it follows from f(a,b,b) = a + b and f(a,a,b) = a + b (mod 2): in
Delta_0(v) the cell 2k has the code (v_(k-1), v_k, v_k) and the cell 2k + 1 the code (v_k, v_k, v_(k+1)), so the cells
2k + 1 and 2k + 2 of the image both carry v_k + v_(k+1); similarly for Delta_1. (b) By (a), F^t(Delta_p(v)) is a doubled
word with half word tau^s (1 + tau)^t v for some s, so it is 0 iff (1 + tau)^t v = 0. Over GF(2), (1 + tau)^(2^N) =
1 + tau^(2^N). If tau^(2^e) v = v then (1 + tau)^(2^e) v = 0. Conversely let (1 + tau)^t v = 0 and take N >= e with
2^N >= t; then tau^(2^N) v = v, and tau^h v = v, hence tau^g v = v for g = gcd(2^N, h) = 2^e. []

**Lemma 6 (the words Z and Z'). PROVED, n = 6k + 2, k >= 1.**
(a) Z = Delta_0(v1) and Z' = Delta_0(v2); (1 + tau) v1 = v2; F(Z) = sigma Z'.
(b) The orbit of a rotation of Z, or of Z', ends in 0 iff n is a power of two.
(c) n = 6k + 2 is a power of two iff n = 2^m with m odd, m >= 3.

*Proof.* (a) Delta_0(v) has the cells 2i, 2i + 1 equal to v_i; reading v1 = 1110 (110)^(k-1) and v2 = 0011 (011)^(k-1)
gives Z and Z'. (1 + tau) v has the entries v_i + v_(i+1): for v1 these are 1+1, 1+1, 1+0, 0+1 on the first four places
(the place after the 0 carries 1: the next block 110 or, cyclically, the first letter) and 1+1, 1+0, 0+1 on every block
110; that is 0011 (011)^(k-1) = v2. Then F(Z) = Delta_1(v2) = sigma Delta_0(v2) by Lemma 5(a).
(b) v1 has exactly one cyclic occurrence of 111 (at the places 0, 1, 2; the blocks 110 and the junctions 0|1 1 contain
none), and v2 exactly one cyclic occurrence of 00. So tau^s v = v forces h | s, for v = v1 and v = v2, and the same
holds for every rotation of v. A rotation of Delta_0(v) is Delta_p(tau^s v) for some p, s. By Lemma 5(b) the orbit ends in
0 iff h divides 2^e, i.e. iff h = 2^e, i.e. iff n is a power of two.
(c) 2^m = 2 (mod 6) iff 2^m = 2 (mod 3) iff m is odd; 6k + 2 >= 8. []

## 5. Proofs of the theorems

*Theorem Z, the precise form and (a).* Let n >= 8, y a periodic state, y != 0, and j a cell such that the orbit of
z = y + e_j ends in 0. No state of this orbit contains 101 (`94:lem:freeze`).
If Fz(y) is empty, then y = Delta_p(v) with v non-zero, periodic under 1 + tau, and not constant (`94:lem:empty`); so y is
non-constant with all runs even, and by Lemma 2 the orbit of z contains a 101. Contradiction.
So Fz(y) is not empty and (y, j) is an entry pair. By Lemma 4, n = 6k + 2 and z is a rotation of Z or of Z'; by Lemma 6
its orbit ends in 0 iff n is a power of two, i.e. iff n = 2^m with m odd. Conversely, if n = 2^m with m odd (m >= 3),
all 4n entry pairs of Lemma 4 (pairwise distinct, see the end of its proof) have this property. This is the precise form. By `lem:edge`, an edge C -> {0} with
C != {0} exists iff such a pair (y, j) exists (y on C, so y != 0); this is (a).

*(b).* Let 3 not divide n. If n = 2^m with m odd, the cycle C of y_alpha has a non-empty frozen set, so C is in K
(`94:thm:main`(ii)); C -> {0} is an edge and no edge leaves K; so {0} is in K. Otherwise no edge enters {0}. K contains the
block words and is strongly connected; if {0} were in K, a directed path of G1 from a block word to {0} would end with an
edge into {0}. So {0} is not in K.

*(c).* 3 | n and n = 2^m exclude each other; apply (a). []

*Theorem D.* Let n >= 8, 3 not dividing n, and let C0 be a cycle of E that lies in K. K is strongly connected and
contains a block word, so there is an edge C -> C0 of G1 with C != C0: a state y of C and a cell j such that the orbit of
y + e_j ends on C0. As Fz(C0) is empty, no state of this orbit contains 101.
C is not in E: if y = 0, the orbit of e_j contains a 101 (`94:lem:growth`); if y is a doubled word as in `94:lem:empty`,
Lemma 2 gives a 101. So Fz(y) is not empty, (y, j) is an entry pair, and by Lemma 4: n = 6k + 2, and y + e_j is a
rotation of Z or of Z'. By Lemma 6(a) a rotation of Z' is the image under F of a rotation of Z. So C0 = sigma^i C_Z for
some i. In particular there is no such C0 if n is not 2 (mod 6): this is (a) (for odd n the only cycle of E is {0}).
Conversely let n = 6k + 2. Every sigma^i Z is y + e_j for an entry pair (a rotation of (y_alpha^c, c)); the cycle of y
has a non-empty frozen set, so it lies in K and differs from sigma^i C_Z, whose frozen set is empty; the edge leads to
sigma^i C_Z, and no edge leaves K. So sigma^i C_Z is in K. C_Z = {0} iff n is a power of two (Lemma 6(b)). The cycles
of K with non-empty frozen set are all such cycles (`94:thm:main`(ii)). []

**Remark (reading in terms of the noise).** With Theorem A and Proposition `prop:order` of the paper (S = K for 3 not
dividing n): the zero state has stationary probability of exact order eps^0 iff n is 5, 7 or 2^m with m odd, and of order
eps^1 or smaller otherwise; k* and all k_v are unchanged (they were already determined). This remark uses Theorem A as
given and is not needed for the theorems above.

## 6. Status of every claim, and the weakest step

| claim | status | depends on |
|---|---|---|
| Lemma 1 | PROVED (n >= 3) | rule table, `94:lem:freeze` for the last sentence |
| Lemma 2 | PROVED (even n >= 4) | Lemma 1 |
| Lemma 3 | PROVED (n >= 5) | - |
| Lemma 4 | PROVED (n >= 8) | Lemmas 1, 3, 5(a); `94:lem:windows`(c), `94:lem:live`, `94:prop:periodic` of the paper |
| Lemma 5 | PROVED (even n >= 4) | rule table |
| Lemma 6 | PROVED (n = 6k + 2, k >= 1) | Lemma 5 |
| Theorem Z(a), (c), precise form | PROVED (n >= 8) | Lemmas 2, 4, 6; `lem:edge`, `94:lem:freeze`, `94:lem:empty` |
| Theorem Z(b) | PROVED (n >= 8, 3 not dividing n) | (a) and `94:thm:main`(ii) |
| Theorem D | PROVED (n >= 8, 3 not dividing n) | Lemmas 2, 4, 6; `lem:edge`, `94:lem:freeze`, `94:lem:growth`, `94:lem:empty`, `94:thm:main`(ii) |
| number of rotations of C_Z equals n/2 | COMPUTED ONLY (n = 14, 20, 26, 38, 44, 56, 62, 68) | - |
| no edge into {0} at n = 6 | COMPUTED ONLY | Table 2 |
| n = 3, 4 | OPEN (not attempted) | - |

**The weakest step** is Lemma 4, in two respects.
(1) It rests on the paper's classification of the live windows (`94:lem:live`, through `94:lem:windows`(c)): that a periodic
state with a single 101 has window content alpha_l or beta_l. I did not re-prove that lemma; I used it as stated in the
paper (it is Lemma 8 of `PROOF_94_converse.md`). If it were incomplete, entry pairs could be missing. Tests that do not use
it: L4 (brute force over all 2^n states, n = 8..24: the entry pairs found are exactly those of Lemma 4) and Table 3 (the
whole basin of 0 by backward search and all its single flips, every n = 5..40 and n = 44, 48, 56: an edge into {0} exists
exactly at n = 5, 7, 8, 32; at n = 32 exactly the 128 pairs and 64 states y of the theorem).
(2) The twelve explicit words are index bookkeeping modulo 6, the kind of step where a hand proof slips. Test L4w
(k = 1..200) checks, for each of the twelve rows: that y has its single 101 at the cell 0 and F^2 y = y; that y + e_j
equals the stated word z and contains no 101; in the eight rows that lead to a 101, that an odd run exists (a run of
zeros of odd length or a run of ones of odd length >= 3 in z; in the two rows (beta, 1), (beta, n-1) of n = 6k + 5,
that z has no such run and F z has a run of ones of length 5; in the rows (alpha, 1), (beta, n-1) of n = 6k + 2, a run
of ones of length exactly 3) and that a 101 appears within 4n steps; in the four entry rows, that all runs are even and
no 101 appears within 4n steps. The script does **not** check the cell positions of the witnesses named in the tables
of Lemma 4; these positions were checked by hand by the verifier (`VERIFICATION_open_94_122.md`, Section 2.2 and point
V4), not by the script.
A smaller point: "the orbit of Z never reaches 0 when n is not a power of two" (Lemma 5(b), an algebraic argument) is
tested directly only where the orbit can be followed to its cycle (L5: all doubled words, even n <= 24; Table 6: eight
n up to 68); for larger n the test is "not 0 within 4n steps" (L6, n <= 4100).
What is not done: no reader other than the author has checked the proofs (the state before the independent
verification of 8 December 2026, `VERIFICATION_open_94_122.md`; see the header); nothing is formalised; Theorem
`94:thm:main`(ii) of the paper is used as given.

## 7. Scripts and how the tests relate to the lemmas

| script | what it does | output |
|---|---|---|
| `scripts/r94.py` | own helpers (step, occurrences, runs, orbit following, tables for small n); nothing imported from the repository | - |
| `scripts/01_reproduce_repo.py` | G1 from all states with the repository's `proofs_94_26/ring.py`, n = 5..24; compared with Theorems Z, D | `out/01_reproduce_repo.json`, `.log` |
| `scripts/02_check_lemmas.py` | exhaustive tests L0..L6 of Lemmas 1 to 6 | `out/02_check_lemmas.json`, `.log` |
| `scripts/03_basin_backward.py` | basin of 0 by backward search, all single flips; independent of the lemmas | `out/03_basin_backward.jsonl`, `.log` |
| `scripts/04_structured_large_n.py` | all candidates of Lemma 3 at n = 8..300, 512, 1024, 2048, every cell flipped; flips of periodic doubled words | `out/04_structured_large_n.json`, `.log` |
| `scripts/05_chain_pow2.py` | the edge into {0} executed for n = 8, 32, 128, 512, 2048, 8192 and its absence at other n = 6k + 2; chain of flips between periodic states from y_alpha to a block word | `out/05_chain_pow2.json`, `.log` |
| `scripts/07_doubled_cycles_in_K.py` | number of rotations of C_Z | `out/07_doubled_cycles_in_K.json` |
| `scripts/08_make_tables.py` | builds `out/tables_94.md` (Section 8) | `out/tables_94.md` |

## 8. Computations (verbatim copy of `out/tables_94.md`)

### Table 1. Exhaustive tests of the lemmas (`scripts/02_check_lemmas.py` -> `out/02_check_lemmas.json`)

| test | statement tested | range | cases | violations |
|---|---|---|---|---|
| L1 | Lemma 1: odd run -> 101 at the middle after (L-1)/2 steps | n = 3..20, all states | 8301231 | 0 |
| L2 | Lemma 2: flip of a non-constant even-run state has an odd run of zeros | even n = 4..24 | 359832 | 0 |
| L3 | Lemma 3: x + e_j without 101 => Occ(x) in {}, {j}, {j-1}, {j+1}, {j-1,j+1} | n = 4..20, all (x, j) | 3330979 | 0 |
| L4 | Lemma 4 (brute force): entry pairs (y periodic with 101, orbit of y + e_j never shows 101) = the list of Lemma 4 | n = 8..24, brute force over all states | 17 | 0 |
| L4w | Lemma 4 (the twelve words): y has its single 101 at the cell 0 and F^2 y = y; y + e_j equals the stated word z and has no 101; rows that lead to a 101: an odd run exists (in z; in the rows (beta, 1), (beta, n-1) of n = 6k+5 none in z and a run of five ones in F z; in the rows (alpha, 1), (beta, n-1) of n = 6k+2 a run of exactly three ones) and a 101 appears within 4n steps; entry rows: all runs even and no 101 within 4n steps. NOT checked by the script: the cell positions of the witnesses (checked by hand by the verifier, VERIFICATION_open_94_122.md, Section 2.2) | k = 1..200 (n = 6k+5 and n = 6k+2) | 2400 | 0 |
| L0 | Lemma 2 and the flips of 0 (brute force): every flip of a periodic state without 101 leads to a 101 | n = 8..24, brute force | 79328 | 0 |
| L5 | Lemma 5: F on doubled words; orbit ends in 0 iff v is invariant under the shift by 2^e | even n = 4..24, all v, p = 0, 1 | 8188 | 0 |
| L6 | Lemma 6: v1, v2, Z, Z' and: F^t Z = 0 for some t <= 4n iff n = 6k+2 is a power of two; no 101 within 4n steps | k = 2..683 (n = 14..4100); identities for k <= 400 | 682 | 0 |

L4, per ring size (pairs (y, j): y periodic with a 101, the orbit of y + e_j never shows a 101):

| n | periodic states | periodic states without 101 | entry pairs found | entry pairs of Lemma 4 |
|---|---|---|---|---|
| 8 | 43 | 1 | 32 | 32 |
| 9 | 58 | 1 | 0 | 0 |
| 10 | 158 | 31 | 0 | 0 |
| 11 | 144 | 1 | 0 | 0 |
| 12 | 348 | 31 | 0 | 0 |
| 13 | 404 | 1 | 0 | 0 |
| 14 | 871 | 127 | 56 | 56 |
| 15 | 1189 | 1 | 0 | 0 |
| 16 | 1723 | 1 | 0 | 0 |
| 17 | 3112 | 1 | 0 | 0 |
| 18 | 4998 | 511 | 0 | 0 |
| 19 | 7677 | 1 | 0 | 0 |
| 20 | 12498 | 511 | 80 | 80 |
| 21 | 18988 | 1 | 0 | 0 |
| 22 | 33388 | 2047 | 0 | 0 |
| 23 | 48301 | 1 | 0 | 0 |
| 24 | 80116 | 511 | 0 | 0 |

L6: ring sizes n = 6k + 2 <= 4100 at which F^t Z = 0 for some t <= 4n, with t: n = 32 (t = 16), n = 128 (t = 64), n = 512 (t = 256), n = 2048 (t = 1024).

### Table 2. The one-flip graph computed from all states with the repository code (`scripts/01_reproduce_repo.py`, uses `proofs_94_26/ring.py` -> `out/01_reproduce_repo.json`)

| n | cycles | closed classes | in-degree of {0} | {0} in a closed class | edge into {0} predicted (Theorem Z; n = 5, 7: known) | cycles without 101 | of these in K | predicted by Theorem D | agreement |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 11 | 1 | 5 | yes | yes | 1 | 1 | - | yes |
| 6 | 9 | 3 | 0 | no | no | 4 | - | - | yes |
| 7 | 22 | 1 | 7 | yes | yes | 1 | 1 | - | yes |
| 8 | 27 | 1 | 8 | yes | yes | 1 | 1 | - | yes |
| 9 | 31 | 3 | 0 | no | no | 1 | - | - | yes |
| 10 | 73 | 1 | 0 | no | no | 6 | 0 | 0 | yes |
| 11 | 78 | 1 | 0 | no | no | 1 | 0 | - | yes |
| 12 | 147 | 3 | 0 | no | no | 10 | - | - | yes |
| 13 | 209 | 1 | 0 | no | no | 1 | 0 | - | yes |
| 14 | 320 | 1 | 0 | no | no | 10 | 7 | 7 | yes |
| 15 | 509 | 3 | 0 | no | no | 1 | - | - | yes |
| 16 | 747 | 1 | 0 | no | no | 1 | 0 | 0 | yes |
| 17 | 1191 | 1 | 0 | no | no | 1 | 0 | - | yes |
| 18 | 1881 | 3 | 0 | no | no | 40 | - | - | yes |
| 19 | 2832 | 1 | 0 | no | no | 1 | 0 | - | yes |
| 20 | 4513 | 1 | 0 | no | no | 46 | 10 | 10 | yes |
| 21 | 6927 | 3 | 0 | no | no | 1 | - | - | yes |
| 22 | 10827 | 1 | 0 | no | no | 34 | 0 | 0 | yes |
| 23 | 16952 | 1 | 0 | no | no | 1 | 0 | - | yes |
| 24 | 26475 | 3 | 0 | no | no | 70 | - | - | yes |

("of these in K" is given for 3 not dividing n only; "predicted by Theorem D" for even n >= 10 with 3 not dividing n only; the count of cycles without 101 includes {0}.)

### Table 3. The basin of 0 by backward search and all its single flips (`scripts/03_basin_backward.py` -> `out/03_basin_backward.jsonl`)

| n | states in the basin of 0 | levels of the backward search, including level 0 = {0} | pairs (y, j): y periodic, y != 0, orbit of y + e_j ends in 0 | distinct y | number of 101 in these y | Theorem Z predicts an edge | agreement |
|---|---|---|---|---|---|---|---|
| 5 | 2 | 2 | 5 | 5 | 1 | yes | yes |
| 6 | 5 | 3 | 0 | 0 | - | no | yes |
| 7 | 9 | 3 | 21 | 14 | 1 | yes | yes |
| 8 | 38 | 6 | 32 | 16 | 1 | yes | yes |
| 9 | 5 | 3 | 0 | 0 | - | no | yes |
| 10 | 12 | 3 | 0 | 0 | - | no | yes |
| 11 | 13 | 3 | 0 | 0 | - | no | yes |
| 12 | 9 | 3 | 0 | 0 | - | no | yes |
| 13 | 15 | 3 | 0 | 0 | - | no | yes |
| 14 | 23 | 3 | 0 | 0 | - | no | yes |
| 15 | 20 | 3 | 0 | 0 | - | no | yes |
| 16 | 886 | 10 | 0 | 0 | - | no | yes |
| 17 | 36 | 3 | 0 | 0 | - | no | yes |
| 18 | 41 | 3 | 0 | 0 | - | no | yes |
| 19 | 40 | 3 | 0 | 0 | - | no | yes |
| 20 | 56 | 3 | 0 | 0 | - | no | yes |
| 21 | 75 | 3 | 0 | 0 | - | no | yes |
| 22 | 79 | 3 | 0 | 0 | - | no | yes |
| 23 | 94 | 3 | 0 | 0 | - | no | yes |
| 24 | 185 | 6 | 0 | 0 | - | no | yes |
| 25 | 152 | 3 | 0 | 0 | - | no | yes |
| 26 | 171 | 3 | 0 | 0 | - | no | yes |
| 27 | 221 | 3 | 0 | 0 | - | no | yes |
| 28 | 279 | 3 | 0 | 0 | - | no | yes |
| 29 | 321 | 3 | 0 | 0 | - | no | yes |
| 30 | 390 | 3 | 0 | 0 | - | no | yes |
| 31 | 498 | 3 | 0 | 0 | - | no | yes |
| 32 | 409846 | 18 | 128 | 64 | 1 | yes | yes |
| 33 | 709 | 3 | 0 | 0 | - | no | yes |
| 34 | 886 | 3 | 0 | 0 | - | no | yes |
| 35 | 1094 | 3 | 0 | 0 | - | no | yes |
| 36 | 1305 | 3 | 0 | 0 | - | no | yes |
| 37 | 1593 | 3 | 0 | 0 | - | no | yes |
| 38 | 1978 | 3 | 0 | 0 | - | no | yes |
| 39 | 2397 | 3 | 0 | 0 | - | no | yes |
| 40 | 3008 | 6 | 0 | 0 | - | no | yes |
| 44 | 6463 | 3 | 0 | 0 | - | no | yes |
| 48 | 23689 | 10 | 0 | 0 | - | no | yes |
| 56 | 71263 | 6 | 0 | 0 | - | no | yes |

### Table 4. Structured test beyond brute force (`scripts/04_structured_large_n.py` -> `out/04_structured_large_n.json`)

Part A: 296 ring sizes (n = 8..300 and 512, 1024, 2048); all periodic states with one 101, or with two 101 at distance 2, every cell flipped. Ring sizes where the set of flips that do not lead to a 101 differs from Lemma 4: none. Ring sizes with a flip that ends in 0: [8, 32, 128, 512, 2048]. Ring sizes with flips that end on doubled words other than 0: 46 (all n = 2 mod 6 of the range that are not powers of two: True).

Part B (flips of periodic doubled words; cells 0 and 1, both phases):

| n | half words | mode | cases | violations |
|---|---|---|---|---|
| 8 | 0 | none (n is a power of two) | 0 | 0 |
| 10 | 15 | all | 60 | 0 |
| 12 | 15 | all | 60 | 0 |
| 14 | 63 | all | 252 | 0 |
| 16 | 0 | none (n is a power of two) | 0 | 0 |
| 18 | 255 | all | 1020 | 0 |
| 20 | 255 | all | 1020 | 0 |
| 22 | 1023 | all | 4092 | 0 |
| 24 | 255 | all | 1020 | 0 |
| 26 | 4095 | all | 16380 | 0 |
| 28 | 4095 | all | 16380 | 0 |
| 30 | 16383 | all | 65532 | 0 |
| 32 | 0 | none (n is a power of two) | 0 | 0 |
| 34 | 65535 | all | 262140 | 0 |
| 36 | 65535 | all | 262140 | 0 |
| 38 | 20000 | sample of 20000 | 80000 | 0 |
| 40 | 65535 | all | 262140 | 0 |
| 42 | 20000 | sample of 20000 | 80000 | 0 |
| 44 | 20000 | sample of 20000 | 80000 | 0 |
| 46 | 20000 | sample of 20000 | 80000 | 0 |
| 48 | 65535 | all | 262140 | 0 |
| 56 | 20000 | sample of 20000 | 80000 | 0 |
| 80 | 20000 | sample of 20000 | 80000 | 0 |
| 96 | 20000 | sample of 20000 | 80000 | 0 |
| 120 | 20000 | sample of 20000 | 80000 | 0 |
| 200 | 20000 | sample of 20000 | 80000 | 0 |

### Table 5. The chain of Theorem Z executed (`scripts/05_chain_pow2.py` -> `out/05_chain_pow2.json`)

| n | power of two | y_alpha: one 101, period 2 | z = y_alpha + e_c: all runs even | fate of z within 4n steps | steps to 0 | the other three pairs of Lemma 4 | flips between periodic states from y_alpha to a block word | block word (short, long) |
|---|---|---|---|---|---|---|---|---|
| 8 | yes | yes | yes | zero | 4 | zero (4), zero (3), zero (3) | 2 | (1, 2) |
| 14 | no | yes | yes | open | - | open, open, open | 4 | (1, 4) |
| 20 | no | yes | yes | open | - | open, open, open | 6 | (1, 6) |
| 26 | no | yes | yes | open | - | open, open, open | 8 | (1, 8) |
| 32 | yes | yes | yes | zero | 16 | zero (16), zero (15), zero (15) | 10 | (1, 10) |
| 38 | no | yes | yes | open | - | open, open, open | 12 | (1, 12) |
| 56 | no | yes | yes | open | - | open, open, open | 18 | (1, 18) |
| 104 | no | yes | yes | open | - | open, open, open | 34 | (1, 34) |
| 128 | yes | yes | yes | zero | 64 | zero (64), zero (63), zero (63) | 42 | (1, 42) |
| 512 | yes | yes | yes | zero | 256 | zero (256), zero (255), zero (255) | 170 | (1, 170) |
| 2048 | yes | yes | yes | zero | 1024 | zero (1024), zero (1023), zero (1023) | 682 | (1, 682) |
| 8192 | yes | yes | yes | zero | 4096 | zero (4096), zero (4095), zero (4095) | 2730 | (1, 2730) |

("open" = no 101 and not 0 within 4n steps; z is a doubled word, so no 101 ever appears, and by Lemma 5 it never reaches 0 when n is not a power of two.)

### Table 6. Number of cycles without 101 in K for n = 6k + 2 (`scripts/07_doubled_cycles_in_K.py` -> `out/07_doubled_cycles_in_K.json`); COMPUTED ONLY

| n | n/2 | periodic doubled words | cycles on which the rotations of Z end (= cycles without 101 in K, Theorem D) | transient of Z | period of the cycle of Z |
|---|---|---|---|---|---|
| 14 | 7 | 126 | 7 | 1 | 14 |
| 20 | 10 | 510 | 10 | 2 | 12 |
| 26 | 13 | 8190 | 13 | 1 | 126 |
| 38 | 19 | 524286 | 19 | 1 | 1022 |
| 44 | 22 | 2097150 | 22 | 2 | 124 |
| 56 | 28 | 33554430 | 28 | 4 | 56 |
| 62 | 31 | 2147483646 | 31 | 1 | 62 |
| 68 | 34 | 8589934590 | 34 | 2 | 60 |

## 9. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, statement by statement and with programs of its own,
before it opened `VERIFICATION_open_94_122.md`: `SECOND_READING_94_zero_8.md` in the repository root, with its programs
and outputs in `second_reading_94_zero_8/`. It found no wrong statement, no gap in a proof and no computed fact used
inside a proof. Its five findings, and one of the second reading of `proofs_open_c/PROOF_94.md`
(`SECOND_READING_open_c_94.md`, O3), concern entries that later work has overtaken, a pointer, one sentence of the
first verification, a script comment and the table of dependencies:

| finding | place | change |
|---|---|---|
| O1, and O3 of the other reading (entries that were overtaken) | header; Sections 0 and 6; `README.md` of this folder | the number of rotations of C_Z ("COMPUTED ONLY") and n = 3, 4 ("OPEN") are proved in `proofs_open_c/PROOF_94.md`. The entries are unchanged; a dated note is added in the header and in the README |
| O2 (a pointer) | header; Section 0 | "`sec:open`, paragraph "Rule 94" (lines 1682-1690)" is a place in the paper of 8 December 2026; the present paper has no such paragraph. The lines are unchanged; the same note says so and names the present statements |
| O3 (n = 6) | Sections 0 and 6; `VERIFICATION_open_94_122.md` | "no edge into {0} at n = 6" stays COMPUTED ONLY. The report gives an argument that would make it PROVED; no other session has read that argument, and it is not taken over. The reason that the first verification gives for this entry ("it also follows from `94:thm:main`(i)") does not hold; a dated note under the title of that report says so, and its text is unchanged |
| O4 (a false comment) | `scripts/07_doubled_cycles_in_K.py`, docstring | "n = 50 and 74 have cycles of length > 200000 and are skipped by the step cap": the cycle of Z has period 2046 at n = 50 and 174762 at n = 74, below the cap. The comment now says that the two ring sizes are not in the default list. No number of this file is affected |
| O5 (table of dependencies) | Section 6, row "Theorem D" | `lem:edge` and `94:lem:freeze`, which the proof uses, added |

The changes were made by Claude in the conversation that started the readings, not by the reading sessions. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root); what was changed after that was not read again.
