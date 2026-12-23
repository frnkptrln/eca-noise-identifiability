# Rule 22 on rings: the seed, the cycles that lack a code, and k*

Written in the night of 22 to 23 December 2026 by Claude, on top of commit 7d4f635, which was then the head of the branch `rules-73-37-45-30` (`night-base` in the reports). Folder `proofs_22_all/`; nothing outside it was changed.
Checked on 23 December 2026 by a session that had written neither the document nor its scripts (`VERIFICATION_22_all.md`, with its programs in `verify_22_all/`), and read by a second session, of Claude Opus 5.6 (`SECOND_READING_22_all.md`, with its programs in `second_reading_22_all/`).
The verification found no error and no gap in a proof; the second reading found no gap and no wrong step in a proof. Both found one wrong line in the summary table (the row of Corollary 8.1, at n = 4), and both did the two searches by programs (Theorem 5, Lemma II) again with programs of their own, with the same results.
How their findings were handled is in Sections 14 and 15.
A separate session read the changes of Sections 14 and 15, without verifying the unchanged proofs again (`second_reading_22_all/check_of_changes/REPORT.md`, with its programs beside it). It was a session of Claude Opus 5.6, as the second reading was, and is not independent of the second reading as to the model.
Its verdict: all thirteen findings are handled, the two touched proofs are right, and no numbered statement and no row of the table is wrong; it has eight findings of its own, handled in Section 16. What was changed after that reading, the changes of Section 16, was read by no separate session.

Starting point: `paper/ring_size_paper.tex`, Subsection `sec:open` [6.2], item "Class 22", with Propositions `22:prop:seed` [6.3] and
`22:prop:cond` [6.4]; `proofs_open_35_22/PROOF_22.md` (statements 22.1 to 22.10; cited below as "P22"); `proofs_open_c/COMPUTED_22_37_45_73.md`.
There the value of k* for rule 22 is reduced in part to the statement R(n) ("every cycle has a directed path of the one-flip graph G1 to {0}"),
which is computed for n <= 30, and the set of ring sizes at which the orbit of a single one reaches the zero state is left open.

This document does three things. It decides, for every n that is not 1 (mod 4), whether the orbit of a single one reaches the zero state
(Theorem 1). It determines all cycles of rule 22, on every ring, whose states do not jointly contain all eight codes (Theorem 5), and derives
from this, without R(n), that k* <= 1 for every n >= 7 (Theorem 6) and that k* = 0 at every ring size that is divisible by neither 8 nor 10 and at which the orbit of a single one
does not reach the zero state (Theorem 8, Corollary 8.1; at n = 11, 22, 33 by computation). And it
extends the computations: R(n) to n = 39, and k* = 0 to every ring size from 9 to 207 at which the orbit of a single one does not reach
the zero state. R(n) itself is **not** proved for any n >= 40, and the ring sizes n = 1 (mod 4) at which the orbit of a single one
reaches the zero state are **not** determined. Steps of the proofs of Theorem 5 and of Lemma II are finite computations done by programs (the search of Theorem 5 for three codes; in Lemma II the search for the bound of 10 steps and, for its consequence, eleven flips); the status of every statement that rests on them says so.

Status words: **PROVED** (complete proof written out here; "given" names what it rests on), **COMPUTED** (range stated), **SAMPLED** (sample stated),
**CONJECTURED**, **OPEN**. "PROVED, with a program" means that a step of the proof is a finite search or computation carried out by a named program of this
folder whose output is stored. Lemma 0 and the lemmas of the paper listed in Section 1 are used without being named in every status.

## 0. Result in brief

Rule 22: (Fx)_i = 1 iff exactly one of x_(i-1), x_i, x_(i+1) is 1. *The seed returns* means that the orbit of e_0 reaches the zero state;
C_seed is the cycle on which that orbit ends. A cycle is *rich* if its states jointly contain all eight codes. The *family* is the set of
the ring sizes 2^k - 2 (k >= 3), 2^k - 1 (k >= 2) and 2^k (k >= 2).

| # | statement | status |
|---|---|---|
| Theorem 1 | Let n >= 3, n not 1 (mod 4). The seed returns iff n is in the family, and then at time exactly 2^(k-1). The seed orbit on 4q - 1 cells is the seed orbit on 4q cells without the cell 2q; on 4q - 2 cells (q >= 2) it is that orbit without the cells 2q - 1 and 2q + 1 | **PROVED**, given Proposition 22.5 of P22 (its statement for the return on 4q cells, its proof for (R1) to (R3)) and Proposition 22.4 of P22 (for the time on 2^k cells) |
| Lemma 3 | n not 1 (mod 4), n not in the family: C_seed is rich | **PROVED**, given Theorem 1 and, through (R1), Proposition 22.5 of P22 |
| Theorem 5 | On every ring, the cycles other than {0} that are not rich are exactly the cycles of the repetitions of 01, 0011, 0001011, 0001101, 00000011, 00000101, 0000001001, 00001001111, 00001111001 (seven types of word length 2, 4, 7, 8, 8, 10, 11, two of them with a mirror image) | **PROVED, with a program** for the codes 000, 101, 111 (`scripts/poor_sft.py`); by hand for the five other codes |
| Lemma 4 | For every n >= 3, C_seed is {0} or rich | **PROVED**, given Theorem 1 and Lemma 3 where n is not 1 (mod 4), and given Lemma 0 and Theorem 5 (with a program) where n = 1 (mod 4) |
| Theorem 6 | k* <= 1 for every n >= 7 | **PROVED**, given Theorem 5 (with a program), the paper's Lemma `lem:kzero` [2.2] and the path in the proof of 22.8 of P22 |
| Proposition 7 | n even, c a checkerboard state: the orbit of c with one of its ones removed ends on C_seed if n = 2 (mod 4), and in the zero state or on a rich cycle if 4 divides n; for n = 2^k it passes through a state with a single one | **PROVED**, given Lemmas 22.2, 22.3 and Propositions 22.4, 22.5 of P22 and, in (a), Theorem 1(b); the words "or on a rich cycle" in (b) given Theorem 5 (with a program); (c) given Lemma 4, Theorem 1(c) (for the edge to {0} at n = 2^k - 2) and, where 4 divides n, these words of (b) |
| Lemma I | A state of a cycle of type 01, 0011, 0001011 or 0001101 has no preimage other than its predecessor on the cycle | **PROVED** |
| Lemma II | On every ring, a state whose orbit ends on a cycle of type 00001001111 or 00001111001 lies on that cycle after at most 10 steps; consequently, for n >= 44 divisible by 11 and s the repetition of 00001001111, the orbit of s with one cell flipped does not end on a cycle of these types | **PROVED, with a program** (`scripts/depth22.c`; the consequence for n >= 44 also with `scripts/check_flip_u11.py`, eleven flips on 88 cells) |
| Theorem 8 | Let n >= 9 and let the seed not return. Then k* = 0 if the zero state, a checkerboard state or a state of a rich cycle is selected; and k* = 0 if neither 8 nor 10 divides n and n is not 11, 22 or 33 | **PROVED**, given Theorems 5 (with a program) and 6, Lemma 4, Proposition 7(c), Lemma I, Theorem 1 (for n = 14), Lemma 0 and the paper's Lemmas `lem:kzero` [2.2], `lem:edge` [2.3], `lem:sym` [2.4], `lem:closure` [2.6]; the parts of (b) and, for n >= 44, of (c) for multiples of 11 also given Lemma II (with two programs); no use of R(n) |
| Corollary 8.1 | For n >= 9: k* = 0 for every n = 3 (mod 4) with n + 1 not a power of two; for every n = 2 (mod 4) with n + 2 not a power of two and 5 not dividing n; for every n = 4 (mod 8) with 5 not dividing n; and for every n = 1 (mod 4) at which the seed does not return | **PROVED**, given Theorems 1 and 8 (hence with the program of Theorem 5 and, for multiples of 11, the two programs of Lemma II), for n other than 11, 22, 33 (these three: computed, 9.1); the last part needs the seed orbit of the n in question, computed for n <= 320 except n = 305 (Section 9) |
| Theorem 9 | If R(n) holds and n >= 7: k* = 1 if the seed returns, and k* = 0 otherwise | **PROVED conditional on R(n)**, given 22.8 and 22.9 of P22, the paper's Lemmas `lem:kzero` [2.2] and `lem:edge` [2.3], Theorem 1 and Lemma 4 (hence, for n = 1 (mod 4), Theorem 5 with a program) |
| R(n) | holds for 3 <= n <= 39, every cycle within two edges of {0} | **COMPUTED**, n = 3..39 (n = 31..39 new) |
| k*, n <= 39 | k* = 1 at n = 7, 8, 14, 15, 16, 30, 31, 32 and k* = 0 at the other n of 9..39 | **COMPUTED** (R(n) computed; the rest by Theorem 9, with its status) |
| k*, 40 <= n <= 207 | k* = 0 at every n of this range at which the seed does not return | **PROVED** by Corollary 8.1, with its status, where neither 8 nor 10 divides n; otherwise **COMPUTED** (the orbits of at most three flipped states per n), then Theorem 8(c), with its status (at multiples of 11 with Lemma II); for n = 1 (mod 4) the seed orbit is computed. For 208 <= n <= 256 see 9.3 |
| return sizes | at the ring sizes n >= 40 at which the seed returns (62, 63, 64, 126, ... and 61, 121, 125, 241, 253, ...), k* = 1 iff all selected cycles lack a common code; this holds if the zero state is selected alone | the criterion **PROVED** (Theorem 6, with its status); the value **OPEN**; n = 61 and n = 62 **SAMPLED** |
| seed, n = 1 (mod 4) | returns at n = 5, 61, 121, 125, 241, 253 among n <= 320 (n = 305 undecided); at n = 2^k - 3 for k = 6..12 at time 2^k + 14 | **COMPUTED**; for all n **OPEN** |
| R(n), n >= 40 | | **OPEN** |

The pattern "for n >= 6, k* >= 1 exactly at 2^k - 2, 2^k - 1, 2^k" is tested in Section 10. In short: it holds at n = 31..39; for n not 1 (mod 4) the
part "k* = 0 at the other n" is now proved, with the status of Corollary 8.1, for the n of that corollary (all n that neither 8 nor 10 divides, other than 11 and 22, where it is computed) and computed up to n = 207; the description "k* >= 1 iff the seed
returns" fits all stored data equally well, is what R(n) implies (Theorem 9), and differs from the pattern first at n = 61, where the seed returns.
So the pattern and R(61) cannot both hold.

## 1. Setting, and what is used

Section 2 of the paper as it stands: ring Z_n, n >= 3, states x in {0,1}^n, e_j, the rotation sigma, the reflection rho ((rho x)_i = x_(-i)),
codes, cycles, the resistances, gamma, Sel, the indices k_v and k* (`eq:kv`), the one-flip graph G1, closed classes. Used from the paper:

* Lemma `lem:kzero` [2.2]: k_v = 0 iff a state of a selected cycle contains v; k_v <= 1 if some flip of some state of a selected cycle contains v.
* Lemma `lem:edge` [2.3]: for cycles C != C', C -> C' is an edge of G1 iff there are a state x of C and a cell j such that the orbit of x + e_j ends on C'.
* Lemma `lem:sym` [2.4]: Sel and G1 are invariant under rotation.
* Lemma `lem:closure` [2.6]: if C is selected and C -> C' is an edge of G1, then C' is selected.
* Theorem `thm:A` [2.8]: Sel is a union of closed classes of G1; if G1 has exactly one closed class K, then Sel = K.

Used from P22 (all tagged PROVED there, Theorem 22.9 conditional on R(n), and confirmed in `VERIFICATION_open_35_22.md`): Lemma 22.1 ({0} is a closed class iff the seed returns), Lemmas 22.2 and 22.3 (the seed orbit on the line, and on a ring before it wraps), Proposition 22.4 (the
family; used for the return time on 2^k cells), Proposition 22.5 with its proof (restated in Section 2), Lemma 22.6, Proposition 22.8 and Theorem 22.9(i), (ii).

**Lemma 0 (reflection).** Rule 22 commutes with rho. Hence rho maps cycles to cycles, gamma(rho C) = gamma(C), and Sel and G1 are invariant under rho.
*Proof.* f(a,b,c) = f(c,b,a), so F rho = rho F, and r(rho x, rho y) = H(F rho x, rho y) = H(rho F x, rho y) = r(x, y). The rest is the proof of `lem:sym` with rho in place of sigma. ∎

*Words.* A word such as 0011 is read from left to right along the ring. A state is a *repetition* of a word u if n is a multiple of the length of u
and the state is u u ... u, starting at some cell (so the rotations of a repetition are repetitions). A *run* is a maximal set of consecutive cells with the same symbol, in a state that is not constant.
The all-ones state is not periodic (its image is the zero state), so every state of a cycle other than {0} is not constant.

*Window sums.* A cell becomes 1 iff its window sum x_(i-1) + x_i + x_(i+1) is 1. So a one survives iff both its neighbours are 0, and a zero becomes 1 iff exactly one of its neighbours is 1.

## 2. The seed on rings with n not 1 (mod 4)

**What is used from P22, Proposition 22.5.** Let N = 4q, q >= 1. States of Z_N are identified with elements of GF(2)[X]/(X^N - 1), L = X + X^(-1), R_t = L^t. Then:

* (R1) the seed orbit on Z_N is y_t = R_t for even t and y_t = R_t + R_(t-1) for odd t;
* (R2) R_t has its ones on cells of the parity of t;
* (R3) for even t, R_t has no two ones at distance 2.

(R2): L moves a one to the two neighbouring cells, and N is even. (R3) is the statement (*) in the proof of 22.5: R_(2s) = R'_s(X^2), where R'_s is the same
power on the ring of 2q cells (the map Y -> X^2 is a ring homomorphism that sends the cell p to the cell 2p); R'_s lies on one parity class of Z_(2q), and two ones of R_(2s) at
distance 2 would be two adjacent ones of R'_s. (R1) is 22.5.

The cells of Z_(4q) are written as the integers -(2q-1), ..., 2q.

**Lemma 2 (four facts about the seed orbit on 4q cells).** For all t >= 0:

* (F1) y_t(-i) = y_t(i) for every cell i.
* (F2) y_t(2q) = 0.
* (F3) If t is even, y_t(i) = 0 for every odd i. If t is odd, y_t(2q-1) = y_t(2q-2).
* (F4) If t is odd and y_t(2q-2) = 1, then y_t(2q-3) = 1.

*Proof.* (F1) L and hence R_t are invariant under X -> X^(-1), which sends the cell i to the cell -i.
(F2) R_0(2q) = 0. For t >= 1, R_t(2q) = R_(t-1)(2q-1) + R_(t-1)(2q+1), and 2q + 1 = -(2q-1) in Z_(4q), so the two terms are equal by (F1): R_t(2q) = 0 for every t. By (R1), y_t(2q) = 0.
(F3) Even t: (R1), (R2). Odd t: 2q - 1 is odd and 2q - 2 is even, so by (R1), (R2): y_t(2q-1) = R_t(2q-1) = R_(t-1)(2q-2) + R_(t-1)(2q) = R_(t-1)(2q-2) = y_t(2q-2), using (F2) for R_(t-1)(2q) = 0.
(F4) y_t(2q-3) = R_t(2q-3) = R_(t-1)(2q-4) + R_(t-1)(2q-2), and y_t(2q-2) = R_(t-1)(2q-2) = 1. The cells 2q - 4 and 2q - 2 are different and at distance 2, and t - 1 is even, so R_(t-1)(2q-4) = 0 by (R3). ∎

**Theorem 1.** Let q >= 1, let y_t be the seed orbit on Z_(4q).

(a) The seed orbit x_t on Z_(4q-1), with the cells written as the integers -(2q-1), ..., 2q-1, is x_t(i) = y_t(i) for all these i and all t.

(b) If q >= 2, the seed orbit x_t on Z_(4q-2), with the cells written as the integers -(2q-2), ..., 2q-1, is x_t(i) = y_t(i) for |i| <= 2q - 2, and x_t(2q-1) = 0, for all t.

(c) In both cases x_t is the zero state iff y_t is. Hence, for n >= 3 with n not 1 (mod 4): the seed returns iff n is in the family, and then the first zero state occurs at time 2^(k-1) (n = 2^k - 2, 2^k - 1 or 2^k).

*Status.* **PROVED**, given Proposition 22.5 of P22 (its statement for the return on 4q cells, its proof for (R1) to (R3)) and Proposition 22.4 of P22 (for the time on 2^k cells).

*Proof.* (a) On Z_(4q-1) consecutive integers of the range are neighbours, and 2q - 1 and -(2q-1) are neighbours (2q = -(2q-1) mod 4q - 1). Induction on t; x_0 = y_0 = e_0.
A cell i with |i| <= 2q - 2 has the neighbours i - 1, i + 1 on both rings, inside the range, so its new value is the same.
The cell 2q - 1 sees (a, b, b) on Z_(4q-1), with a = y_t(2q-2), b = y_t(2q-1) = y_t(-(2q-1)) (F1), and (a, b, 0) on Z_(4q) (F2). If b = 0 these are equal. If b = 1, then t is odd and a = 1 by (F3), and f(1,1,1) = 0 = f(1,1,0).
The cell -(2q-1) sees (b, b, a) and (0, b, a); f is symmetric in its outer arguments, so this is the same comparison.

(b) On Z_(4q-2) consecutive integers of the range are neighbours, and 2q - 1 and -(2q-2) are neighbours (2q = -(2q-2) mod 4q - 2). Induction on t; at t = 0 both are e_0, and 2q - 1 != 0.
A cell i with |i| <= 2q - 3 has both neighbours among the cells -(2q-2), ..., 2q-2 on both rings: same new value.
The cell 2q - 1 of Z_(4q-2) sees (y_t(2q-2), 0, y_t(-(2q-2))) = (a, 0, a) by (F1); f(a,0,a) = 0.
The cell 2q - 2 sees (c, a, 0) on Z_(4q-2), with c = y_t(2q-3), a = y_t(2q-2), and (c, a, b) on Z_(4q), b = y_t(2q-1). If b = 0 these are equal. If b = 1, then t is odd, a = 1 by (F3) and c = 1 by (F4), and f(1,1,1) = 0 = f(1,1,0).
The cell -(2q-2) sees (0, a, c) and (b, a, c) by (F1): the same comparison.

(c) In (a), the only cell of Z_(4q) that is not a cell of Z_(4q-1) is 2q, where y_t vanishes (F2). In (b): if y_t = 0 then x_t = 0. If x_T = 0, then y_T vanishes at |i| <= 2q - 2 and at 2q (F2).
If T is even, it vanishes at the odd cells +-(2q-1) (F3). If T is odd, y_T(2q-1) = y_T(2q-2) = 0 (F3) and y_T(-(2q-1)) = 0 (F1). So y_T = 0.
By 22.5 the seed returns on Z_(4q) iff 4q is a power of two, and by 22.4 it then does so at time exactly 2q. Every n >= 3 that is not 1 (mod 4) is 4q (q >= 1), 4q - 1 (q >= 1) or 4q - 2 (q >= 2). ∎

For the three kinds of n in the family this is Proposition 22.4 again (proved there in another way). New: for n = 2 or 3 (mod 4) outside the family the seed does not return.
The return time 2q for n = 4q - 2, 4q - 1 and the equality of the transient and of the period with those at 4q are seen in the stored table `data/ring_size/seed_orbits.csv`
(the rows of n = 58, 59, 60 and of n = 66, 67, 68; ...). Theorem 1 gives a part of this: the state on the smaller ring is a function of the state on 4q cells, so its period divides the period there and its transient is not longer.
That they are equal is not shown by this. The second reading of this document gives an argument for the equality (its finding O4: the map from the state on 4q cells to the state on the smaller ring is injective on the seed orbit); it is named in Section 15 and is not a statement of this document. Nothing here uses the equality.
In `out/seed22_3_320.txt` the three ring sizes have the same transient and the same period for each of the 72 values of q <= 80 at which all three are decided (`out/summary22.md`, Part A).

## 3. The codes on the cycle of the seed

**Lemma 3.** Let N = 4q = 2^a m with m >= 3 odd and a >= 2, and let n be N - 2, N - 1 or N. Then the states of C_seed on Z_n jointly contain all eight codes.

*Status.* **PROVED**, given Theorem 1 and, through (R1), Proposition 22.5 of P22.

*Proof.* Let u = 2q - 2^(a-1) = 2^(a-1)(m - 1). Then u is a multiple of 2^a, 4 <= u <= 2q - 2, 8 <= 2u = N - 2^a <= N - 4, and 2u = 0 (mod 4).

*The state z.* By (R1) the seed state on Z_N at time 2^j is X^(2^j) + X^(-2^j). Choose j >= a with 2^(j+1-a) = 1 (mod m), and so large that the seed orbits on Z_N and on Z_n
are periodic from time 2^j on (2 is a unit mod m, so such j exist). Then 2 * 2^j = 2^a (mod N), so 2^j is 2^(a-1) or 2^(a-1) + 2q mod N; it is a multiple of 2^a, and 2^(a-1) is not, so
2^j = 2q + 2^(a-1) = -u (mod N). So the seed state on Z_N at the time T = 2^j is z = e_u + e_(-u). By (R1) the following states are

    y_(T+s) = L^s z  (s even),      y_(T+s) = L^s z + L^(s-1) z  (s odd),

and L^s z lies on the cells of the parity of s (u is even).

*Passing to Z_n.* By Theorem 1 the seed state on Z_n at time T + s is y_(T+s) without one or two cells near 2q, and it lies on C_seed. A code of y_(T+s) at a cell i with |i| <= 2q - 3
reads the cells i - 1, i, i + 1, which lie in -(2q-2), ..., 2q-2 and are consecutive cells on all three rings. So it suffices to find the eight codes in states y_(T+s) of Z_N at cells i with |i| <= 2q - 3.
Below, "no" after a congruence means that it does not hold mod N; all of them follow from 8 <= 2u <= N - 4 and 2u = 0 (mod 4), N >= 12.

*s = 0*: z has ones at u and -u only. At the cell u - 1 it reads (0, 0, 1) (u - 2 = -u: 2u = 2, no): code 001. At -(u-1) it reads (1, 0, 0): code 100. At u - 2 it reads (0, 0, 0) (u - 3 = -u: 2u = 3, no): code 000.

*s = 1*: Lz = e_(u+1) + e_(u-1) + e_(-u+1) + e_(-u-1), four different cells (2u is none of 0, 2, -2 mod N). At the cell u - 1 the state Lz + z reads (z(u-2), 1, z(u)) = (0, 1, 1): code 011. At -(u-1) it reads (1, 1, 0): code 110.

*s = 2*: L^2 z = e_(u+2) + e_(u-2) + e_(-u+2) + e_(-u-2). The cell u - 2 is none of the three others (4 = 0, no; 2u = 4, no; 2u = 0, no), so it carries 1; its neighbours are odd and carry 0: code 010 at u - 2.

*s = 3*: L^3 = X^3 + X + X^(-1) + X^(-3), so L^3 z is the sum of the eight cells u + d and -u + d, d in {3, 1, -1, -3}. The cell u - 1 equals none of the seven others
(4 = 0, 2 = 0, -2 = 0: no; 2u = 4, 2, 0, -2: no; note 2u = 4 would mean 2^a + 4 = 0 mod N, impossible as 2^a + 4 < N). The cell u - 3 equals none of the seven others (6 = 0, 4 = 0, 2 = 0: no, as N >= 12; 2u = 6, 4, 2, 0: no).
So L^3 z carries 1 at u - 3 and u - 1, and L^2 z carries 1 at u - 2 (s = 2): code 111 at u - 2.

*Code 101.* If a >= 3: in y_(T+3), the cell u carries L^2 z(u) = 0 (2 = 0, -2 = 0: no; 2u = 2, -2: no); the cell u - 1 carries 1 (above); the cell u + 1 equals none of the seven other cells of L^3 z
(2 = 0, -2 = 0, -4 = 0: no; 2u = 2, 0, -2: no; 2u = -4 would mean 2^a = 4), so it carries 1. Code 101 at the cell u, and u <= 2q - 4.
If a = 2 and m = 3 (N = 12, u = 4): in y_(T+3) the cells 1 = u - 3 and -1 carry 1 (above, and (F1) for the orbit of z), and the cell 0 carries L^2 z(0) = 0 (the four cells of L^2 z are 2, -2 and 6 twice). Code 101 at the cell 0.
If a = 2 and m >= 5 (N >= 20, u = 2q - 2 >= 8, -u = u + 4): L^4 = X^4 + X^(-4) and L^5 = X^5 + X^3 + X^(-3) + X^(-5), so L^4 z is the sum of the cells u + d, d in {-4, 0, 4, 8}, and L^5 z the sum of the cells u + d, d in {-5, -3, -1, 1, 3, 5, 7, 9};
these are different cells because N >= 20. So y_(T+5) carries 1 at u - 3 and u - 1 and 0 at u - 2: code 101 at u - 2.

All cells named as the place of a code are u - 2, u - 1, -(u-1), u (for a >= 3) or 0, of absolute value at most 2q - 3. ∎

For n = 4q this is Lemma 22.6 of P22 again; the cases n = 4q - 1 and n = 4q - 2 are new.

## 4. The cycles that lack a code

A cycle *lacks* the code v if none of its states contains v. The following words define seven *types*; a cycle is of a type if its states are repetitions of the words of the type.

| type | words (the states of one cycle, up to rotation) | n | length of the cycle | codes that it lacks |
|---|---|---|---|---|
| U2 | 01 | even | 1 (two cycles) | all but 010, 101 |
| U4 | 0011 | 4 divides n | 2 | 000, 010, 101, 111 |
| U7, U7' | 0001011; mirror image 0001101 | 7 divides n | 7 | 111 |
| U8a | 00000011, 00001001, 00111111 | 8 divides n | 6 | 101 |
| U8b | 00000101, 00011011 | 8 divides n | 4 | 111 |
| U10 | 0000001001, 0000111111 | 10 divides n | 4 | 101 |
| U11, U11' | 00001001111; mirror image 00001111001 | 11 divides n | 11 | 101 |

(`out/check_units.txt`: for each word, on the least ring of at least 12 cells, the cycle, its length and the codes that it lacks. U2 are the checkerboard states.)

**Theorem 5.** Let n >= 3 and let C != {0} be a cycle of rule 22 on Z_n. Then C is rich, or C is of one of the seven types. More precisely:

(a) If C lacks 001, 100, 011 or 110, it is of type U2.
(b) If C lacks 010, it is of type U4.
(c) If C lacks 000, it is of type U2 or U4.
(d) If C lacks 111, it is of type U2, U4, U7, U7' or U8b.
(e) If C lacks 101, it is of type U4, U8a, U10, U11 or U11'.

Conversely every repetition of a word of the table is periodic and its cycle lacks the codes named there.

*Status.* **PROVED, with a program** for the codes 000, 101, 111 (`scripts/poor_sft.py`); by hand for the five other codes.

*Proof of (a).* Every state of C is not constant. Let C lack 001. If a state y of C had two adjacent zeros, the last cell of their run would read (0, 0, 1). So in every state of C the zeros are single.
A single zero has window sum 2 and stays 0; two adjacent ones both have window sum at least 2 and become 0, which gives two adjacent zeros in Fy. So no state of C has two adjacent equal cells: n is even and C consists of a checkerboard state, which is fixed.
The code 100 is the mirror image (Lemma 0). Let C lack 011. If a state had two adjacent ones, the first cell of their run would read (0, 1, 1). So in every state of C the ones are single; a single one stays 1; a zero with exactly one neighbouring one
becomes 1 next to that one, which is excluded. So every zero has zero or two neighbouring ones; starting from a one at a cell i, the cell i + 1 is 0 and has the neighbour i, so i + 2 carries 1, and so on: a checkerboard state. The code 110 is the mirror image.

*Proof of (b).* Let C lack 010: in every state every one has a neighbouring one. Let y be a state of C. All ones of y have window sum at least 2, so the ones of Fy are the zeros of y with exactly one neighbouring one.
Consider a run of zeros of y of length l. If l = 1 it stays 0. If l = 2 both cells become 1. If l >= 3 its two end cells become 1 and the cells between stay 0; the first cell then has a zero on both sides in Fy
(on the left a one of y, which becomes 0), an isolated one: excluded. So the runs of zeros of every state of C have length 1 or 2, and the ones of Fy are exactly the cells of the runs of zeros of length 2 of y;
there is at least one such run, because Fy != 0. The cells between two cyclically consecutive runs of zeros of length 2 of y (or, if there is only one, all other cells) form a run of zeros of Fy; they consist of runs of ones of y, of length at least 2 each,
separated by single zeros. This run of zeros of Fy has length at most 2, so it is one run of two ones. Hence y is a repetition of 0011, 4 divides n, and Fy is y rotated by 2.

*Proof of (c), (d), (e), with a program.* Let v be 000, 111 or 101 and d >= 1. Let X(v, d) be the set of configurations w in {0,1}^Z such that none of w, Fw, ..., F^d w contains v.
Call a word u of length m = 2d + 3 *allowed* if the pyramid over u (row 0 is u; row t + 1 is the rule applied to row t, two cells shorter) has no occurrence of v in the rows 0 to d. A triple of consecutive cells of F^t w is determined by a
window of w of length 2t + 3, so w is in X(v, d) iff every window of w of length m is allowed. Let G(v, d) be the directed graph whose nodes are the words of length m - 1 and whose edges are the allowed words of length m, from the first m - 1 letters to the last m - 1 letters.
A configuration of X(v, d) that is periodic in space is a closed walk of G(v, d); a closed walk stays in one strongly connected component that has an edge. If such a component has as many edges as nodes, every node has exactly one edge of the component leaving it,
the component is a single directed circuit, and the walk reads the word of that circuit again and again.

`scripts/poor_sft.py` computes the allowed words, the strongly connected components with an edge, and tests whether each is a circuit. Result (`out/poor_sft_000.txt`, `out/poor_sft_111.txt`, `out/poor_sft_101.txt`):

| v | least d at which all components are circuits | m | allowed words | circuits | words read along the circuits |
|---|---|---|---|---|---|
| 000 | 2 | 7 | 19 | 2 | 01, 0011 |
| 111 | 7 | 17 | 337 | 11 | 0, 01, 011, 0011, 000101, 0001011, 0001101, 00000101, 00011011, 000001010101, 000110101011 |
| 101 | 14 | 31 | 12285 | 28 | 0, 1, 001, 0011, 000011, 001111, 00000011, 00001001, 00001111, 00111111, seven words of length 10, four of length 11, three of length 12, one of length 16, three of length 32 |

Now let C lack v and let y be a state of C. Its periodic lift w to Z (w_i = y_(i mod n)) satisfies F^t w = lift of F^t y, and F^t y is a state of C, so w is in X(v, d) for every d (a triple of consecutive cells of the lift is the neighbourhood of a cell of the ring, since n >= 3).
So w is the repetition of one of the words of the table, and y is a repetition of that word. The program then applies the rule to the repetition of each word on a ring: the repetitions of
011, 000101, 000001010101, 000110101011 (v = 111) and of 1, 001, 000011, 001111, 00001111, the words of length 10 other than 0000001001 and 0000111111, the words 00000010011 and 00000011001, and all words of length 12, 16 and 32 (v = 101) are not periodic,
so they are not states of a cycle. The remaining words are 0 and the words of the types named in (c), (d), (e); the same output shows that they are periodic and that their cycles lack v. ∎

*How the program was checked.* (1) The allowed words are built up from depth d - 1 to depth d (a word of length m is allowed iff its three windows of length m - 2 are allowed at depth d - 1 and the top row of its pyramid is not v; every triple of the rows 0 to d - 1 lies in the pyramid of one of the three windows).
`scripts/sft_brute.c` tests every word of length m by itself: for v = 101, d = 14 it finds the same 12285 words among all 2^31 (`out/sft_brute.txt`, compared in `test_22_all.py`), and likewise for 111, d = 7 and 000, d = 2.
(2) The test file recomputes the strongly connected components by a second algorithm (two depth-first passes, the second on the reversed graph; the program uses Tarjan's algorithm) and compares. (3) The result agrees with the exhaustive computation for n = 3..39 (Section 9; `out/summary22.md`, Part C): there every class of cycles that lacks a code is of one of the types, and each type occurs at every n that its word length divides.
(4) Parts (a), (b) and (c) do not depend on the search for 101 and 111; (c) is the search with only 19 allowed words.

**Lemma 4.** For every n >= 3, C_seed is {0} or rich.

*Status.* **PROVED**, given Theorem 1 and Lemma 3 where n is not 1 (mod 4), and given Lemma 0 and Theorem 5 (with a program) where n = 1 (mod 4).

*Proof.* If n is not 1 (mod 4): Theorem 1 and Lemma 3. Let n be odd and let the seed not return. Every state of the seed orbit is invariant under rho, because e_0 is and F rho = rho F. If C_seed were not rich, it would be of a type whose word length divides the odd number n:
U7, U7', U11 or U11'. A state of such a cycle is a rotation of a repetition of 0001011, 0001101, 00001001111 or 00001111001. If it were invariant under rho, the word read backwards would be a rotation of the word; but 0001011 read backwards is a rotation of 0001101, which is not a rotation of 0001011
(the rotation of either word that begins with 000 is unique), and 00001001111 read backwards is a rotation of 00001111001, not of itself (the same with 0000). ∎

## 5. k* is at most 1

**Theorem 6.** For every n >= 7 and every code v, k_v <= 1. Hence k* is 0 or 1, and k* = 1 iff there is a code that every selected cycle lacks.

*Status.* **PROVED**, given Theorem 5 (with a program), the paper's Lemma `lem:kzero` [2.2] and the path in the proof of 22.8 of P22.

*Proof.* Sel is not empty; let C be a selected cycle. If C = {0}: by the proof of Proposition 22.8 of P22 the path 0^n, e_0, Fe_0, F^2 e_0, F^3 e_0 has resistance 1 and its states contain the seven codes other than 000 (n >= 7), so by `eq:kv` with this C,
k_v <= R({0} -> D_v) <= 1 for every v. If C is rich: k_v = 0 for every v (`lem:kzero`). Otherwise C is of one of the seven types (Theorem 5). For a code v that C contains, k_v = 0. For a code v that C lacks there are a state y of C and a cell j such that y + e_j contains v:
a code of y + e_j that y does not contain is read at one of the cells j - 1, j, j + 1, inside the five cells j - 2, ..., j + 2, which are different cells (n >= 7) and carry letters of a word of the type. Below, a -> b means: the word a occurs in a state of the cycle, and one flip turns it into b.
U2 (lacks 000, 001, 100, 011, 110, 111): 01010 -> 01110, which contains 011, 111, 110; and 10101 -> 10001, which contains 100, 000, 001.
U4 (lacks 000, 010, 101, 111): 0011 -> 0010, which contains 010; 1001 -> 0001, which contains 000; 1001 -> 1101, which contains 101; 0011 -> 0111, which contains 111.
U7, U7', U8b (lack 111): the words 0001011, 0001101, 00000101 contain 101, and 101 -> 111.
U8a, U10, U11, U11' (lack 101): the words 00001001, 0000001001, 00001001111, 00001111001 contain 1001, and 1001 -> 1011, which contains 101.
So k_v <= 1 by `lem:kzero`. (This list is the one of the second reading of this document, its finding O3 (Section 15); I checked each line. `out/check_units.txt`, column (i), tests the same for every type on a ring of at least 12 cells.)
The last sentence is `lem:kzero`. ∎

The bound k* <= 1 *under the hypothesis R(n)* is stated, with the first case of this proof, in the report of tonight's second reading of P22, `SECOND_READING_22.md` (the second reading of P22, on the branch `rules-73-37-45-30`), in its finding O1 (a supplement of its author, in its words "my own; short proof, not needed for the correction"; the coordinator of the night told me that nobody had checked it). The proof above does not use that report and needs no hypothesis.
For n = 3 the stored computation gives k* = 2 (P22, 22.8), so n >= 7 cannot be replaced by n >= 3; n = 4, 5, 6 have k* = 1 (computed there).

## 6. One flip of a checkerboard state

Let n be even, h = n/2, and let c be the checkerboard state with ones at the even cells. Let y^line_t be the seed orbit on the line Z (P22, Lemma 22.2: R_t for even t, R_t + R_(t-1) for odd t, with R_t = (X + X^(-1))^t in GF(2)[X, X^(-1)]).
From 22.2: y^line_s(i) = 0 for |i| > s; y^line_s(s) = 1; and for odd s also y^line_s(s-1) = 1 and y^line_s(s-2) = 1 (the coefficient of X^(s-2) in R_s is s mod 2).

**Proposition 7.** Let n >= 6 be even and x_t = F^t(c + e_0), the orbit of the checkerboard state with the one at the cell 0 removed. Write the cells as the integers -(h-1), ..., h.

(H) For 0 <= t <= h - 2: x_t(i) = y^line_(t+2)(i) for |i| <= t + 1, and x_t(i) = c(i) for the other cells.

(a) If n = 2 (mod 4): x_(h-2) = F^h(e_0). So the orbit of c + e_0 ends on C_seed.

(b) If 4 divides n: x_(h-2+s) = F^(h+s)(e_0) + F^s(e_h) (sum mod 2) for every s >= 0, and the orbit of c + e_0 ends in the zero state or on a rich cycle. If n is a power of two, x_(h-2) = e_h, and the orbit ends in the zero state.

(c) Hence, for every even n >= 6, G1 has an edge from each of the two checkerboard cycles to {0} or to a rich cycle; to {0} if n = 2^k or n = 2^k - 2.

*Status.* **PROVED**, given Lemmas 22.2, 22.3 and Propositions 22.4, 22.5 of P22 and, in (a), Theorem 1(b); the words "or on a rich cycle" in (b) given Theorem 5 (with a program); (c) given Lemma 4, Theorem 1(c) (for the edge to {0} at n = 2^k - 2) and, where 4 divides n, these words of (b).

*Proof.* (H), induction on t. t = 0: x_0 vanishes at -1, 0, 1, as does y^line_2 = e_2 + e_(-2), and x_0 = c elsewhere. Step from t to t + 1, for t <= h - 3, so that the cells with |i| <= t + 2 are different cells and t + 3 <= h.
Cells |i| <= t: the neighbourhood lies in |i| <= t + 1, where x_t = y^line_(t+2); so x_(t+1)(i) = y^line_(t+3)(i).
Cell t + 1: it sees (y^line_(t+2)(t), y^line_(t+2)(t+1), c(t+2)); the line state has 1 = y^line_(t+2)(t+2) in the third place. If t is even, c(t+2) = 1: the same. If t is odd, s = t + 2 is odd, the first two entries are y^line_s(s-2) = 1 and y^line_s(s-1) = 1, and f(1,1,0) = 0 = f(1,1,1).
Cell t + 2: it sees (b, c(t+2), c(t+3)) with b = y^line_(t+2)(t+1); the line state has (b, 1, 0). If t is even, (c(t+2), c(t+3)) = (1, 0): the same. If t is odd it is (0, 1), and f(b,0,1) = f(b,1,0).
Cells |i| >= t + 3: the neighbourhood lies in the part where x_t = c, and c is a fixed point. (If t + 3 = h, the cells h and -h are the same cell, with the value c(h) on both sides.) The cells with negative i are the mirror image.

(a) h = 2q - 1 is odd, n = 4q - 2, q >= 2. By (H) at t = h - 2, x_(h-2) equals y^line_h at |i| <= h - 1 = 2q - 2 and c(h) = 0 at the cell h = 2q - 1. On Z_(4q) the seed state at time h = 2q - 1 is y^line_h on the cells -h, ..., h (P22, Lemma 22.3, as 2h + 1 <= 4q).
By Theorem 1(b) the seed state on Z_(4q-2) at time h is that state at |i| <= 2q - 2 and 0 at the cell 2q - 1. So x_(h-2) = F^h(e_0).

(b) h is even. By (H), x_(h-2) equals y^line_h = R^line_h at |i| <= h - 1 and c(h) = 1 at the cell h. Reduced mod X^n - 1, R^line_h keeps its coefficients at |i| <= h - 1 and its two ones at h and -h cancel. So x_(h-2) = S, where S = R_h + X^h in GF(2)[X]/(X^n - 1).
S = S'(X^2) with S' = R'_(h/2) + Y^(h/2) in GF(2)[Y]/(Y^h - 1), and S' lies on the parity class of h/2 in Z_h (h is even). Therefore the orbit of S is L^s S for even s and L^s S + L^(s-1) S for odd s: this is the induction of P22, Lemma 22.2 and Proposition 22.5, word for word;
it uses only that the state at even times lies on the even cells and has no two ones at distance 2, and L^(2s) S = (R'_s S')(X^2), where R'_s S' lies on one parity class of Z_h. With L^s S = R_(h+s) + X^h R_s and (R1) this is the formula of (b).
At even s the state L^s S has all its ones in one residue class mod 4 (the cells 2p with p in one parity class of Z_h). The cycle on which the orbit ends contains such a state. If it is not the zero state, the cycle is none of the seven types: no state of a cycle of these types has all its ones in one residue class mod 4
(in every state of these cycles two ones are at distance 1, 2 or 3, as the thirteen words of the table of Section 4 show; `out/check_units.txt`, column (ii), lists the values that the least distance of two ones takes on the states of the cycle and tests the statement itself on a ring whose number of cells is a multiple of 4 and of the word length). So the cycle is rich (Theorem 5). If n = 2^k, then R_h = X^h + X^(-h) = 0, S = e_h, and the seed returns (22.4).

(c) The orbit of c + e_0 ends on C_seed (n = 2 mod 4), which is {0} or rich by Lemma 4 and is {0} iff n = 2^k - 2; or it ends in {0} or on a rich cycle (4 divides n). In each case the end is a cycle other than {c}, so `lem:edge` gives the edge.
The other checkerboard cycle is the rotation by one cell (`lem:sym`). ∎

(n = 4: c + e_0 = e_2, whose orbit reaches the zero state.) Checked by simulation for every even n <= 200 (`out/check_checkerboard.txt`).

## 7. k* = 0 without R(n)

**Lemma I (three types without transient states).** Let q be a state of a cycle of type U2, U4, U7 or U7' on Z_n. Then q has exactly one preimage, the state of its own cycle that F maps to q.
Hence the orbit of a state that is not on such a cycle never meets such a cycle.

*Status.* **PROVED**.

*Proof.* Write s_i = y_(i-1) + y_i + y_(i+1) for a state y with Fy = q; then s_i = 1 iff q_i = 1.

*U2.* q_i = 1 iff i is even. y has no two adjacent ones (both cells would have s >= 2, and one of them is even). So s_i is 0 or 2 at every odd i. If s_i = 0 at an odd i, then y_(i-1) = y_i = y_(i+1) = 0, s_(i+1) = y_(i+2) = 1, and at the odd cell i + 2,
s_(i+2) = 1 + y_(i+3) must be 2, which gives two adjacent ones. So s_i = 2 at every odd i: y_i = 0 and y_(i-1) = y_(i+1) = 1, that is, y = q.

*U4.* Let q_i = 1 iff i = 2 or 3 (mod 4), and write (a, b, c, d) for the values of y on the cells 4k, ..., 4k + 3 of a block, a' for the first value of the next block and d- for the last value of the previous one. The conditions are
b + c + d = 1, c + d + a' = 1 (hence a' = b), d- + a + b != 1, a + b + c != 1. If b = 1 in a block: c = d = 0, a' = 1, then a = 1 (from a + b + c != 1), and in the next block d + a' + b' = 1 + b' != 1 gives b' = 1; so b = 1 in every block and y is the repetition of 1100.
If b = 0 in every block: a = 0 in every block, c = 0 (from a + b + c != 1), d = 1, and d- + a + b = 1, a contradiction. So the only preimage is the repetition of 1100, which is the other state of the cycle of q.

*U7.* Let q be the repetition of 0001011, (y_0, ..., y_6) the values of y on a block and y_7 the first value of the next block. The conditions are s_3 = s_5 = s_6 = 1 and s_0, s_1, s_2, s_4 != 1. From s_5 = s_6: y_7 = y_4.
From s_5 = 1, (y_4, y_5, y_6) is 100, 010 or 001. 100: s_4 = y_3 + 1 != 1 gives y_3 = 1, and then s_3 = y_2 + 2 is not 1; impossible. 010: s_4 = y_3 + 1 != 1 gives y_3 = 1, s_3 = 1 gives y_2 = 0, s_2 != 1 gives y_1 = 1, s_1 != 1 gives y_0 = 1.
001: s_4 != 1 gives y_3 = 0, s_3 = 1 gives y_2 = 1, s_2 != 1 gives y_1 = 1. In both possible cases y_4 = 0, so the next block begins with 0; hence every block begins with 0, the case 010 (which needs y_0 = 1) does not occur, and every block is 0110001.
So the only preimage is the repetition of 0110001, a rotation of q by three cells, which is a state of the cycle of q. U7' is the mirror image (Lemma 0).

The last sentence: if F^t z is a state of such a cycle and t >= 1 is least, then F^(t-1) z is a preimage of that state and is not on the cycle. ∎

(`out/check_preimages.txt`: the same for every ring at once by a search over the 4p possible pairs of neighbouring cells per position, and by brute force on rings of at most 20 cells. The four other types do have further preimages: 00000011 has three on 8 cells.)

**Lemma II (the type U11, with a program).** On every ring, if the orbit of a state z ends on a cycle C of type U11 or U11', then F^10(z) is a state of C.
Consequently, for n >= 44 divisible by 11, s the repetition of 00001001111 and any cell j, the orbit of s + e_j does not end on a cycle of type U11 or U11'.

*Status.* **PROVED, with a program** (`scripts/depth22.c`; the consequence for n >= 44 also with `scripts/check_flip_u11.py`, eleven flips on 88 cells).

*Proof.* Let t be the repetition of 00001001111 on Z and t' the state of its cycle with F(t') = t. `scripts/depth22.c` shows for D = 10: every configuration w on Z that is periodic in space and satisfies F^(D+1)(w) = t satisfies F^D(w) = t'.
Method: F^(D+1)(w)(i) is the top of the pyramid over the window w(i-D-1), ..., w(i+D+1), of length 2D + 3. The configurations w with F^(D+1)(w) = t are the two-sided infinite walks of the graph with the nodes (i mod 11, v), v a word of length 2D + 2,
and one edge for every pair of a position i mod 11 and a word u of length 2D + 3 whose pyramid has t(i) on top (from the first 2D + 2 letters at i to the last 2D + 2 letters at i + 1). Nodes without an edge into them or out of them are removed, repeatedly; every two-sided infinite walk uses only the remaining edges.
For every remaining edge, row D of its pyramid gives F^D(w) at three cells; the program counts the remaining edges at which this differs from t'. Result (`out/depth22.txt`): for D = 10, 47357267 edges, 2403 remaining, none differs. (For D = 9, 299 of the 2041 remaining edges differ; indeed on 33 cells some states need 10 steps, `out/basin_depth.txt`.)
The states of the cycle of t are the rotations of t, so the same holds for each of them, and for U11' by reflection (Lemma 0). Now let the orbit of z end on C and let T be the least time with F^T(z) in C. If T >= 11, apply the statement to the lift of w = F^(T-11)(z): F^11(w) is in C, so F^10(w) = F^(T-1)(z) is in C, against the choice of T. So T <= 10.

The consequence. `out/check_flip_u11.txt`: for each of the eleven cells j of a period, F^10(s + e_j) differs from F^10(s) at 5 to 10 cells, all among j - 10, ..., j + 10 (computed on 88 cells; these values depend on the cells j - 20, ..., j + 20 only, so they are the same on every ring of at least 41 cells).
F^10(s) is a state of type U11. On Z_n, n >= 44, F^10(s + e_j) agrees with it on the n - 21 >= 23 consecutive cells outside j - 10, ..., j + 10 and differs from it. A state of type U11 that agrees with F^10(s) on 11 consecutive cells is equal to it (the word 00001001111 has eleven different rotations),
and a state of type U11' agrees with no state of type U11 on 11 consecutive cells (00001111001 is not a rotation of 00001001111). So F^10(s + e_j) is not a state of a cycle of type U11 or U11', and by the first part the orbit of s + e_j does not end on such a cycle. ∎

*Checks of the program.* For the word 0001011 and D = 0 it finds 7 remaining edges and no difference, which is Lemma I for U7. For the type U8b it finds differences at D = 1 and none at D = 2 (both words), and the enumeration of `out/basin_depth.txt` finds the depth 2 on rings of 8 to 40 cells.
For U11 that enumeration finds the depths 9, 9, 10, 9, 9 on rings of 11, 22, 33, 44, 55 cells, and on 44 and on 55 cells the orbits of all eleven flips were followed to their cycles: none ends on a cycle of type U11 or U11' (`out/check_flip_u11.txt`). For the types U8a and U10 no such bound was found (at least 30 steps on 24 cells for U8a, where the enumeration was cut off at 300000 states, and 45 steps on 20 cells for U10; the verification gives 77 steps for U8a on 24 cells, from all 2^24 states, `verify_22_all/out/cycles_24.txt`).

**Theorem 8.** Let n >= 9 and suppose that the seed does not return.

(a) If Sel contains {0}, a checkerboard cycle, or a rich cycle, then k* = 0.

(b) If neither 8 nor 10 divides n, and n is not 11, 22 or 33, then k* = 0.

(c) Suppose that for every type T among U8a, U8b, U10 and, if n < 44, U11, whose word length divides n, there are a state s of a cycle of type T and a cell j such that the orbit of s + e_j ends in the zero state or on a rich cycle. Then k* = 0.

(d) In every case k* is 0 or 1. If k* = 1, then every selected cycle is of one of the types U4, U7, U7', U8a, U8b, U10, U11, U11', at least one of them is of type U8a, U8b, U10, U11 or U11', and all of them lack 101 or all of them lack 111.

*Status.* **PROVED**, given Theorems 5 (with a program) and 6, Lemma 4, Proposition 7(c), Lemma I, Theorem 1 (for n = 14), Lemma 0 and the paper's Lemmas `lem:kzero` [2.2], `lem:edge` [2.3], `lem:sym` [2.4], `lem:closure` [2.6]; the parts of (b) and, for n >= 44, of (c) for multiples of 11 also given Lemma II (with two programs); no use of R(n).

*Proof.* (a) A rich selected cycle gives k_v = 0 for all v (`lem:kzero`). If {0} is selected: the orbit of e_0 ends on C_seed != {0}, so {0} -> C_seed is an edge of G1 (`lem:edge`), C_seed is selected (`lem:closure`), and C_seed is rich (Lemma 4).
If a checkerboard cycle is selected: by Proposition 7(c) and `lem:closure`, {0} or a rich cycle is selected, and the first two cases apply.

Now suppose that Sel contains none of the cycles of (a). By Theorem 5 every selected cycle is of one of the types U4, U7, U7', U8a, U8b, U10, U11, U11'.

*Claim 1: some selected cycle is of type U8a, U8b, U10, U11 or U11'.* Otherwise let C be a selected cycle, of type U4, U7 or U7', x a state of C and j a cell, y = x + e_j. The states of the types U2 and U4 have n/2 ones, those of U7 and U7' have 3n/7 ones, and y has one more or one less than x.
So y is not a state of a cycle of type U2, U4, U7, U7', unless n/2 and 3n/7 differ by one, that is n = 14, which is in the family. By Lemma I the orbit of y does not end on a cycle of these four types. Let E be the cycle on which it ends; E != C, C -> E is an edge (`lem:edge`), and E is selected (`lem:closure`).
E is of none of the types U2, U4, U7, U7', and by assumption it is neither {0} nor rich; by Theorem 5 it is of type U8a, U8b, U10, U11 or U11'.

*Claim 2: if n >= 44, some selected cycle is of type U8a, U8b or U10.* Otherwise, by Claim 1, a cycle of type U11 or U11' is selected. The cycles of type U11 are the rotations of the cycle C_s of s, the repetition of 00001001111, and those of type U11' are their mirror images;
Sel is invariant under rotation and reflection (`lem:sym`, Lemma 0), so C_s is selected. Let j be a cell and E the cycle on which the orbit of z = s + e_j ends. E is not of type U11 or U11' (Lemma II). z has 5n/11 + 1 or 5n/11 - 1 ones, which is neither n/2 nor 3n/7 (n >= 44),
so z is not a state of a cycle of type U2, U4, U7, U7', and E is of none of these types (Lemma I). So E != C_s, C_s -> E is an edge, E is selected, and E is neither {0} nor rich by assumption; by Theorem 5 it is of type U8a, U8b or U10.

(b) If neither 8 nor 10 divides n, there are no cycles of the types U8a, U8b, U10. If 11 does not divide n, there are none of the types U11, U11' either, and Claim 1 is contradicted. If 11 divides n, then n >= 44 by hypothesis, and Claim 2 is contradicted. So Sel contains a cycle of (a).

(c) By Claims 1 and 2 a cycle C' is selected whose type, or the mirror image of whose type, is a type T named in (c). The cycles of one type are the rotations of one cycle (the states of a cycle of the type run through all words of the type, up to rotation), and those of U11' are the mirror images of those of U11.
So the cycle C_T of the hypothesis is selected. The end E of the orbit of s + e_j is {0} or rich, so E != C_T, C_T -> E is an edge, and E is selected: a cycle of (a), contrary to the assumption.

(d) Theorem 6 gives k* <= 1. If k* = 1, Sel contains no cycle of (a), so the selected cycles are of the eight types, one of them of a type of Claim 1, and they lack a common code (`lem:kzero`). The types of Claim 1 lack only 101 (U8a, U10, U11, U11') or only 111 (U8b). ∎

**Corollary 8.1.** k* = 0 for every n >= 9 at which the seed does not return and which is divisible by neither 8 nor 10, with the possible exception of n = 11, 22, 33 (where k* = 0 is computed, 9.1). By Theorem 1 these are:

* every n = 3 (mod 4) such that n + 1 is not a power of two (n = 19, 23, 27, 35, 39, 43, 47, 51, 55, 59, ...);
* every n = 2 (mod 4) such that n + 2 is not a power of two and 5 does not divide n (n = 18, 26, 34, 38, 42, 46, 54, 58, 66, ...);
* every n = 4 (mod 8) such that 5 does not divide n (n = 12, 28, 36, 44, 52, 68, 76, 84, 92, ...);
* every n = 1 (mod 4), n >= 9, at which the seed does not return.

*Status.* **PROVED**, given Theorems 1 and 8 (hence with the program of Theorem 5 and, for multiples of 11, the two programs of Lemma II), for n other than 11, 22, 33 (these three: computed, 9.1); the last part needs the seed orbit of the n in question, computed for n <= 320 except n = 305 (Section 9).

In the last case the hypothesis on the seed has to be computed for the n in question; Section 9 does this for n <= 320 except n = 305. Theorem 8(c) is used in Section 9 for the n that 8 or 10 divides.

*What this replaces.* For these n the paper and P22 had k* = 0 only under R(n), and only for multiples of 4. Theorem 8 does not prove R(n) and does not say which cycles are selected; it shows that whatever is selected contains all codes.
For n divisible by 8 or 10 the statement k* = 0 is reduced to a statement about one flip of at most three explicit periodic states (Theorem 8(c), types U8a, U8b, U10; for U11 see Lemma II); this is computed for n <= 207 and open in general (Section 11).

## 8. What R(n) gives

**Theorem 9 (conditional).** Let n >= 7 and suppose that R(n) holds. Then G1 has exactly one closed class K, Sel = K, and:

(i) if the seed returns, Sel = {{0}}, k_000 = 0, k_v = 1 for the seven other codes, and k* = 1;

(ii) if the seed does not return, C_seed is selected and k* = 0.

In particular, for n not 1 (mod 4): k* = 1 if n is in the family and k* = 0 otherwise.

*Status.* **PROVED conditional on R(n)**, given 22.8 and 22.9 of P22, the paper's Lemmas `lem:kzero` [2.2] and `lem:edge` [2.3], Theorem 1 and Lemma 4 (hence, for n = 1 (mod 4), Theorem 5 with a program).

*Proof.* 22.9(i) of P22 gives the first sentence, with K the set of cycles that can be reached from {0}. (i) is 22.9(ii) with 22.8. (ii): the orbit of the flipped state e_0 of the cycle {0} ends on C_seed, which is not {0}, so {0} -> C_seed is an edge (`lem:edge`); so C_seed is in K = Sel, it is rich by Lemma 4, and k_v = 0 for every v (`lem:kzero`). The last sentence is Theorem 1. ∎

Compared with `22:prop:cond` [6.4] of the paper: (iii) there is the case "4 divides n" of the last sentence (read with n >= 8, as in `sec:open`; at n = 4 the value is k* = 1 although 4 is covered by the word "otherwise" in one reading, a point made in the second reading of P22 named in Section 5);
the cases n = 2, 3 (mod 4) and, given the return set, n = 1 (mod 4) are new. So under R(n), for every n >= 7: k* >= 1 iff the seed returns.
Without R(n), at a ring size at which the seed returns: {{0}} is a closed class (22.1), k* <= 1 (Theorem 6), and k* = 1 iff all selected cycles lack a common code (Theorem 6), for instance if Sel = {{0}}.

## 9. Computations

All numbers of this section are in the files of `out/`; `out/summary22.md` (made by `scripts/summary22.py`) collects them and compares them with the theorems and with the stored data of the repository.

**9.1 The one-flip graph up to rotation, n = 3..39** (`scripts/g1neck22.c`; `out/g1neck22_N.txt`, `out/classes22_N.txt`, `out/edges22_N.txt`).
The program keeps no table over all 2^n states. It generates every necklace x (the least rotation of a state) and follows its orbit until a state with a smaller necklace appears (stop), a rotation of x appears (then x is periodic and is the least necklace of its cycle and of the rotations of its cycle; recorded), or the orbit closes without either (stop).
Every cycle has a least necklace among the rotations of its states, and started there the second case occurs; so exactly one state per rotation class of cycles is recorded. Then, for every recorded class, every state of the cycle up to rotation and every cell, the orbit of the flipped state is followed to its cycle.
This gives G1 up to rotation (`lem:sym`); R(n) holds iff every class has a path of classes to the class of {0}, because {0} is invariant under rotation, and K, the set of cycles that can be reached from {0}, is a union of classes. Time about 2^n / n: 2 s at n = 30, 8 minutes at n = 38 and 18 minutes at n = 39 on the shared machine (`out/batch_*.log`); memory a few megabytes.

*Agreement.* For N = 8..30 the number of cycles, the number of periodic states and the size and the codes of the closed class agree with `proofs_open_c/out/g1/g1_22_N.txt`; for n = 3..30 the number of cycles, R(n), the largest distance and the size of K agree with `proofs_open_c/out/r22/dist22.txt` (no deviation).
For n = 4..20 the number of cycles, the number of selected cycles (the size of K) and k* agree with `data/fw_sweep.csv` (the sweep over all 256 rules that the repository holds, with gamma_min, the eight k_v and k* for every ring size; how it was computed was not looked up here); in that file every k_v of rule 22 is 0 or 1 (compare Theorem 6).
For n = 3..14 the test file compares the program with a plain enumeration of all states.

*Result.* R(n) holds for every n = 3..39, and every cycle is within two edges of {0}. K = {{0}} exactly at n = 3, 4, 5, 6, 7, 8, 14, 15, 16, 30, 31, 32, the ring sizes of this range at which the seed returns; at every other n the cycles of K contain all eight codes.
With `thm:A`, 22.8 and Theorem 9: k* = 1 at n = 7, 8, 14, 15, 16, 30, 31, 32 and k* = 0 at the other n of 9..39. (n = 3..6: k* = 2, 1, 1, 1 by the stored computation of P22.) The ring sizes 31 to 39 are new:

| n | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 |
|---|---|---|---|---|---|---|---|---|---|
| classes of cycles up to rotation | 28 | 36 | 21 | 30 | 32 | 74 | 84 | 121 | 137 |
| cycles | 658 | 765 | 553 | 738 | 958 | 1830 | 2928 | 4225 | 5279 |
| periodic states | 3659 | 11167 | 10418 | 20505 | 21435 | 63865 | 32672 | 50087 | 35400 |
| largest G1 distance to {0} | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| cycles in K | 1 | 1 | 474 | 515 | 431 | 1779 | 2739 | 4143 | 5240 |
| codes missing on K | all but 000 | all but 000 | none | none | none | none | none | none | none |
| k* | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

For n = 33..39 the value k* = 0 does not need this computation: it follows from Corollary 8.1 at n = 34, 35, 36, 38, 39 and, with the computed seed orbit, at n = 37; at n = 33 (divisible by 11 and smaller than 44) from Theorem 8(c) with the stored flip, or from R(33).
For n = 31, 32 the value k* = 1 rests on R(n).

**9.2 The seed** (`scripts/seed22.c`; `out/seed22_3_320.txt`, `out/seed22_quick_321_4093.txt`, `out/seed22_209.txt`, `out/seed22_293_317.txt`).
For n = 3..320, with at most 200000000 steps per n (Brent's algorithm on the orbit of e_0): the orbit reaches the zero state at
n = 3, 4, 5, 6, 7, 8, 14, 15, 16, 30, 31, 32, 61, 62, 63, 64, 121, 125, 126, 127, 128, 241, 253, 254, 255, 256, and closes without reaching it at all other n except the 27 ring sizes at which the budget was exhausted.
Of these 27, 21 are not 1 (mod 4) and are decided by Theorem 1 (no return); the six others are n = 209, 293, 301, 305, 313, 317.
With larger budgets (`out/seed22_209.txt`, 30000000000 steps; `out/seed22_293_317.txt`, 4000000000 steps) the orbit closes without reaching the zero state at n = 209 (transient 238153, period 268435452), 293, 301, 313 and 317, and its cycle contains all eight codes; n = 305 stays undecided.
At the 218 decided ring sizes that are not 1 (mod 4) the table agrees with Theorem 1, including the return time 2q at n = 4q - 2, 4q - 1, 4q. Wherever the orbit does not return, its cycle contains all eight codes (Lemma 4).
The table agrees with `data/ring_size/seed_orbits.csv` (n = 4..256) in "returns", transient and period wherever both are decided.

*The ring sizes n = 1 (mod 4).* Returns at n = 5 (time 5), 61 (78), 121 (4437), 125 (142), 241 (1303564), 253 (270) among n <= 320. These are not explained. One regularity: at n = 2^k - 3 the orbit returns at time 2^k + 14 for k = 6, 7, ..., 12
(n = 61, 125, 253, 509, 1021, 2045, 4093; the last four from the second file, which has n = 1 (mod 4), 321 <= n <= 4093, with at most 200000 steps), but not for k = 4, 5 (n = 13, 29).
At n = 2^k - 3 the state at time 2^(k-1) consists of four adjacent ones (seen in the simulation at n = 29 and n = 61, not proved here; the second reading of this document has an argument for it, R2 in Section 15; by Lemma 22.3 of P22 the state at time 2^(k-1) - 2 is the line state, with ones at the cells = 2 (mod 4), two of which are adjacent on the ring); what follows was not analysed.
**CONJECTURED**: the seed returns at n = 2^k - 3 for every k >= 6, at time 2^k + 14. The second file found no other return within its budget.

**9.3 One flip of the cycles of the types U8a, U8b, U10, U11** (`scripts/poor22.c`; `out/poor22.txt`, `out/poor22_165_256.txt`, `out/poor22_more.txt`).
For every n and every type whose word length divides n (U4 and U7 are included, although Theorem 8 does not need them, and U11 also for n >= 44, where Lemma II replaces the search), the program looks for a state s of the cycle and a cell j such that the orbit of s + e_j ends in the zero state or on a cycle whose states have more than 11 rotations; such a cycle is of none of the seven types, hence rich.
n = 12..164, at most 200000000 steps per flip: a flip was found for each of the 127 pairs (n, type): 18 end in the zero state, 109 on a rich cycle; the longest orbit used has 134547133 steps (n = 161, U7).
n = 165..256, at most 50000000 steps per flip: found for 54 of 78 pairs; not found for U11 at n = 165, 176, 187, 198, 209, 220, 231, 242, 253, for U8a at n = 192, 208, and for U4 or U7 (not needed) at 13 ring sizes.
Third file, at most 2000000000 steps per flip and 150 s per pair, for the pairs 165, 176, 187, 198 (U11) and 192, 208 (U8a): found for U8a at n = 192 (440389723 steps, a rich cycle); not found for the five others. (The run was stopped after these six pairs; the U11 pairs are no longer needed since Lemma II.)
"Not found" means that the orbits of all flips tried were longer than the budget, not that they end on a cycle of the seven types.

*Result, with Theorem 8.* Among the 217 ring sizes 40..256 the seed returns at 14 (61, 62, 63, 64, 121, 125, 126, 127, 128, 241, 253, 254, 255, 256) and does not return at 203.
Of these 203, k* = 0 follows from Theorem 8(b) at 162 and from Theorem 8(c) with the stored flips for the types U8a, U8b, U10 at 40; one is not settled: n = 208 (no flip found for U8a).
(Theorem 8 with its status: given Theorem 5, which contains a search by a program, and, for multiples of 11, Lemma II, which contains another.)
So **k* = 0 at every n with 40 <= n <= 207 at which the seed does not return**, that is, at every n of this range except 61, 62, 63, 64, 121, 125, 126, 127, 128; and at every n from 209 to 256 other than 241, 253, 254, 255, 256.
For n = 12..39 the criterion of Theorem 8 agrees with the exhaustive computation of 9.1.

**9.4 A sample at n = 61 and at n = 62** (`scripts/sample22.c`; `out/sample22_61.txt`, `out/sample22_62.txt`). At both ring sizes the seed returns, so {{0}} is a closed class, and k* = 1 if the zero state is selected alone (for which R(n) suffices).
200000 pseudo-random states were followed to their cycles. n = 61: 184710 orbits end in the zero state; the others end on 255 different classes of cycles, and each of these has a state and a cell whose flip leads to the zero state (found after 266 flips in all).
n = 62: 163712 end in the zero state, the others on 637 classes, each with a flip to the zero state (794 flips in all). This is a sample of the cycles with large basins; it says nothing about cycles that no sampled orbit reaches. **SAMPLED**; R(61) and R(62) are open.

**9.5 The proofs again, by simulation.** `out/check_restriction.txt`: Theorem 1(a), (b), (c) and (F1) to (F4) for q = 1..64 and all t <= 1200; Lemma 3 for every n = 4q - 2, 4q - 1, 4q <= 256 with 4q not a power of two (the cycle of the seed contains the state e_u + e_(-u) and all eight codes).
`out/check_checkerboard.txt`: Proposition 7 (H), (a), (b) for every even n from 4 to 200 (in (b), s <= 300). `out/check_units.txt`: the table of Section 4 and the three facts used in Theorem 6, Proposition 7 and Lemma 4.
`out/check_preimages.txt`: Lemma I. `out/depth22.txt`, `out/check_flip_u11.txt`, `out/basin_depth.txt`: Lemma II. `out/poor_sft_*.txt`, `out/sft_brute.txt`: Theorem 5 (c), (d), (e). No deviation.

## 10. The pattern 2^k - 2, 2^k - 1, 2^k

The pattern to be tested: "for n >= 6, k* >= 1 exactly at the ring sizes 2^k - 2, 2^k - 1, 2^k".

1. *Against the stored data and the new computations.* It holds for 6 <= n <= 39: k* >= 1 exactly at 6, 7, 8, 14, 15, 16, 30, 31, 32. The ring sizes 31, 32 and 34, the first that test it outside the range in which it was found, agree (k* = 1, 1, 0).
For 40 <= n <= 207 its second half holds wherever it can be tested without R(n): k* = 0 at every n other than 61, 62, 63, 64, 121, 125, 126, 127, 128.
2. *Another description fits equally well:* "k* >= 1 iff the seed returns". It agrees with the pattern at every n from 6 to 60 (by Theorem 1 for n not 1 (mod 4), by the computed seed orbits for n = 1 (mod 4)), it also covers n = 3, 4, 5, where k* >= 1 and the seed returns
(n = 5 is not of the three forms, which is why the pattern starts at 6), and it is what R(n) implies for every n >= 7 (Theorem 9).
3. *Where the two differ.* For n not 1 (mod 4) they are the same statement (Theorem 1). For n = 1 (mod 4), n >= 9, they differ exactly where the seed returns: first at n = 61, then, among the decided n <= 320, at 121, 125, 241, 253 (and at 509, 1021, 2045, 4093).
At these n the pattern says k* = 0; R(n) would give k* = 1. So **the pattern and R(61) cannot both hold.** Which of them fails is not decided here.
At n = 61 no cycle is of one of the seven types (none of 2, 4, 7, 8, 10, 11 divides 61), so by Theorems 5 and 6 the question is exactly whether a cycle other than {0} is selected: k* = 1 iff the zero state is selected alone. The sample of 9.4 found no cycle at n = 61 without a flip to the zero state, and at n = 5, the only smaller ring size of this kind, k* = 1.
On this evidence the pattern is expected to be false at n = 61 (**CONJECTURED**: k* = 1 at n = 61).
4. *What is proved of the pattern.* (i) k* <= 1 always (n >= 7), so "k* >= 1" means "k* = 1". (ii) For n not 1 (mod 4) and not in the family, k* = 0 is proved if neither 8 nor 10 divides n (Corollary 8.1; computed at n = 11, 22) and computed for the other n <= 207.
(iii) For n in the family, k* = 1 is proved under R(n) only; R(n) is computed for n <= 39, so k* = 1 is known at 7, 8, 14, 15, 16, 30, 31, 32 and open at 62, 63, 64, 126, ... (iv) For n = 1 (mod 4) where the seed does not return, k* = 0 is proved (computed at n = 33).
"Proved" in (i), (ii) and (iv) is with the status of Theorems 6 and 8: given Theorem 5, which contains a search by a program, and, for multiples of 11, Lemma II, which contains another.

## 11. What stays open

1. **R(n) for n >= 40.** No proof was found, for no residue class of n. The note of 22 December on n = 4 (mod 8) could not be reconstructed. What is new towards R(n): the range n <= 39; the edge from the checkerboard cycles to {0} for n = 2^k and n = 2^k - 2 (Proposition 7);
and the list of cycle types of Theorem 5 with Lemma I, which says that the cycles of the types U2, U4, U7, U7' are entered by no orbit from outside. `out/edges22_N.txt` (n = 3..39) records, for every edge between classes of cycles, one state and one cell whose flip gives the edge; I found no function on the cycles that these flips lower, and no single mechanism: the orbits of the flips of 9.3 close after a few steps at some ring sizes and after more than 10^8 steps at others.
2. **Whether the zero state is selected alone at the ring sizes n >= 40 at which the seed returns** (62, 63, 64, 126, ...; 61, 121, 125, ...). This is all that is missing for k* there: k* = 1 iff all selected cycles lack a common code (Theorem 6). R(n) would give it.
3. **The seed at n = 1 (mod 4).** Not determined; n = 305 is undecided even numerically; the family 2^k - 3 is conjectured (9.2).
4. **k* = 0 for the n divisible by 8 or 10 at which the seed does not return.** Reduced by Theorem 8(c) to: for each of the types U8a, U8b, U10 present, some flip of some state of the cycle has an orbit that ends in the zero state or on a rich cycle.
Computed for n <= 207 (and for all n <= 256 but 208). A proof would need to know where the orbit of one flipped periodic state ends, for all n. For the checkerboard this is Proposition 7; for U4 and U7 it is enough that their cycles have no other preimages (Lemma I); for U11 it is enough that every state reaches the cycle within 10 steps (Lemma II).
For U8b the same holds with 2 steps (`out/depth22.txt`), but U8b never occurs without U8a. For U8a and U10 the number of steps is not bounded in this way (`out/basin_depth.txt`: at least 30 steps on 24 cells, where the enumeration was cut off, and 45 steps on 20 cells), and no description of the orbits of their flips was found.
The verification followed nine further flips of states of type U8a at n = 208 (its Section 9, outside the verification proper): eight orbits did not close within 1.2 * 10^9 steps, and one (the word 00111111, cell 4) falls back on a cycle of type U8a after 13 steps. So n = 208 stays unsettled.
**CONJECTURED**: k* = 0 at every n >= 9 at which the seed does not return.
5. The transfer to rule 151 (complement) is by the general conjugation argument of P22 only; nothing was computed for rule 151 here.

## 12. Files

| file | content |
|---|---|
| `PROOF_22_all.md` | this document |
| `scripts/g1neck22.c` | cycles and one-flip graph up to rotation, R(n), K, codes (9.1) |
| `scripts/seed22.c` | the orbit of a single one (9.2) |
| `scripts/poor_sft.py`, `scripts/sft_brute.c` | the search of Theorem 5 and the plain enumeration of the allowed words |
| `scripts/check_units.py`, `scripts/check_preimages.py` | the table of types; Lemma I |
| `scripts/depth22.c`, `scripts/check_flip_u11.py`, `scripts/basin_depth.py` | Lemma II: the bound of 10 steps; the eleven flips; the same by enumeration on small rings |
| `scripts/check_restriction.py`, `scripts/check_checkerboard.py` | Theorem 1, Lemma 3, Proposition 7 by simulation |
| `scripts/poor22.c` | one flip of the cycles that lack a code (9.3) |
| `scripts/sample22.c` | the samples of 9.4 |
| `scripts/summary22.py` | `out/summary22.md`: all tables, and the comparisons with the theorems and with the repository |
| `out/` | the outputs named above (the seed tables are `seed22_3_320.txt`, `seed22_quick_321_4093.txt`, `seed22_209.txt`, `seed22_293_317.txt`); `out/batch_*.log` are the timing logs of the runs of `g1neck22` |
| `test_22_all.py` | 16 tests (about 10 s); what they read and what they do not is said below the table |
| `run_all.sh` | writes `out/` again (about 50 minutes) |

*What the tests read.* The 16 tests

1. test statements on small rings with a plain implementation of the definitions that is written in the test file: Theorem 1(a), (b) and (F2) for q <= 12 and t < 150; the return of the seed against the family, and Lemma 4, for n < 60; the table of types with the facts (i), (ii), (iii) of `check_units.py`;
Theorem 5, Lemma I, R(n), Theorem 9 and Proposition 7(c) on the complete one-flip graph for n = 3..14; Proposition 7(a), (b) for even n <= 40 (the state at time h - 2 and, where 4 divides n, the next 40 states); the eleven flips of Lemma II on 44 cells;
2. run programs of `scripts/` on small inputs and compare them with that implementation: `g1neck22.c` for n = 3..14; `depth22.c` on five small inputs, four of them compared with a plain search on rings of at most 16 cells; `poor_sft.py` for the three codes (the allowed words again, the components by a second algorithm, the words of the circuits, the pyramid against the rule on 13 cells); `check_preimages.py` for the four words of Lemma I, with all preimages on rings of at most 14 cells; two functions of `check_restriction.py` on one input each (one step of the rule on 5 cells; the first two values that `seed_cycle` returns on 12 cells), against constants of the test file;
3. read stored outputs: `out/seed22_3_320.txt` (all 318 lines: where n is not 1 (mod 4) and the line is decided, whether the seed returns and the time of its return, against Theorem 1; in every line without return, that the cycle has all eight codes (Lemma 4); and the list of the n = 1 (mod 4) at which the seed returns); `out/g1neck22_N.txt` for N = 3..39 (R, the largest distance (only that it is at most 2), "zero alone", "all codes on K") and for N = 8..30 also the numbers of cycles and of periodic states and the size of K, against `proofs_open_c/out/g1/g1_22_N.txt`;
`out/sft_brute.txt` (number, sum and exclusive-or of the allowed words); `out/depth22.txt` (whether the number of differing edges is 0 at the six stored inputs, and that a fresh run on four small inputs gives the stored number of differing edges); `out/basin_depth.txt` (the five lines of U11: their ring sizes, that the enumeration is complete, that the number of steps is at most 10, and that it is 10 on 33 cells); `out/poor22.txt` and `out/poor22_165_256.txt` (which pairs (n, type) are present, that the first file has no pair without a flip, and the flips with n <= 44, which are followed again).

*Where the numbers come from that the tests compare.* From constants written in the test file: the words and the lacked codes of the seven types; the depths 2, 7, 14 and the numbers 19, 337, 12285 of allowed words; the lists of circuit words for 000 and 111; the return sizes 5, 61, 121, 125, 241, 253 and that 5 is the only n = 1 (mod 4) below 40 at which the seed returns; the bound 10 and the ring sizes 11 to 55 of Lemma II; the ranges 12..164 and 165..256 of the two files of flips.
From values that the test computes with the plain implementation. And from the stored outputs and the files of the repository named in item 3.

*What no test reads.* No test opens this document; the tests compare programs, stored outputs and constants of the test file, so a wrong copy of a number in the text is not noticed by any of them. Beyond that, the following is read from no stored output and computed by no test (the list of the verification, its Section 7, whose program `check_numbers.py` compared these numbers with the stored outputs and found no deviation; with the additions of the check of the changes, its D4): the table of 9.1 for n = 31..39 apart from R(n), the bound 2 on the largest distance, "zero alone" and "all codes on K" (nothing is read from `classes22_N.txt` and `edges22_N.txt`);
the counts of 9.2 (27, 21, 6, 218, 72) and the files `seed22_209.txt`, `seed22_293_317.txt`, `seed22_quick_321_4093.txt`, hence the sentences on n = 209, 293, 301, 313, 317 and on n = 2^k - 3 for k >= 9; the counts of 9.3 (127, 18, 109, 134547133, 54 of 78, 440389723; 217, 14, 203, 162, 40) and `poor22_more.txt`; everything in 9.4;
in Lemma II the numbers 47357267, 2403, 2041, 299 and the run at D = 10 itself; in Theorem 5 the number 28 of circuits for 101 and the list of its words that are not periodic, and the files `out/poor_sft_*.txt`; (F1), (F3), (F4) of Lemma 2, the single congruences of Lemma 3, and (H) of Proposition 7 before the time h - 2; the times of the returns at n = 1 (mod 4) (9.2), and the transients and periods in `seed22_3_320.txt` in general; the numbers of steps in `out/basin_depth.txt` other than what item 3 names (the values 9 for U11 on 11, 22, 44 and 55 cells, and every value for U8a, U8b and U10), and the numbers of states in that file; the cycle lengths in the table of Section 4; the files `out/check_*.txt`, `out/summary22.md` and the timing logs.
`scripts/summary22.py` makes most of these comparisons and ends with "all comparisons passed: True"; it is not a test, and no test reads its output.

## 13. Weakest steps, and what was not checked

1. **Theorem 5 (d), (e) rest on a program.** The argument around it is short, but the two searches (337 and 12285 allowed words) were not done by hand. Checks: the allowed words by a second program that tests every word by itself, the components by a second algorithm, and the agreement with the exhaustive list of cycles for n <= 39.
The following statements depend on Theorem 5: Lemma 4 for n = 1 (mod 4), Theorem 6, Proposition 7(b) (the words "or on a rich cycle") and, where 4 divides n, (c), Theorem 8, Corollary 8.1, Theorem 9(ii) for n = 1 (mod 4). The statuses in Section 0 and at the statements name this.
**Lemma II rests on a program as well** (47357267 edges, of which 2403 remain), and its consequence for n >= 44 on a second one (`scripts/check_flip_u11.py`, the eleven flips); it was written in the last hour of the night. Checks: it fails at 9 steps, as it must because of the ring of 33 cells; the enumeration on rings of 11 to 55 cells; the same program gives Lemma I for U7 and the depth 2 for U8b; the test file compares it with a plain search on rings of at most 16 cells; the stored flips of U11 for n = 44, ..., 154 all end in the zero state or on a rich cycle.
Only Theorem 8(b) and, for n >= 44, Theorem 8(c) depend on it, and only for multiples of 11; without Lemma II, (b) reads "if none of 8, 10, 11 divides n", and (c) needs a flip for U11 at every n that 11 divides.
Theorem 1, Lemma 3, Lemma I, Proposition 7 (H), (a) and the formula of (b) do not depend on it.
2. **Theorem 1 rests on Proposition 22.5 of P22** (with (R3) taken from its proof). I re-derived the induction of 22.2 on the ring while writing Section 2 and found it complete; the statement was confirmed by tonight's second reading of P22 (the report named in Section 5).
3. The step most exposed to an index slip is **Lemma 3** (the congruences mod N in the cases s = 3 and s = 5) and, in **Proposition 7**, the step at the cells t + 1, t + 2 and the passage from the line to the ring at t = h - 2. Both are checked by simulation (9.5), Lemma 3 for n <= 256 and Proposition 7 for n <= 200.
4. In Theorem 8 the case n = 14 is excluded only because 14 is in the family; the weight argument in Claim 1 would fail there. The ring sizes 11, 22, 33 are outside Theorem 8(b) because Lemma II is used for n >= 44 only; there k* = 0 is computed.
5. **Not checked when this was written:** no second session had read the proofs; since then they have been checked and read (Sections 14 and 15). A separate session then read the changes of Sections 14 and 15 without verifying the unchanged proofs again (Section 16); what was changed after that reading, the changes of Section 16, was read by no separate session. `run_all.sh` was not run as a whole, by me or by the verification (which ran a part of its lines in a private copy and found the files that they write identical to the stored ones, its Section 7); its lines were run one by one in the course of the night, `poor22` twice with the same result for n <= 164. The orbits of 9.3 were not recomputed by a second program of this folder, except those with n <= 44, which the test file follows with a plain implementation; the verification followed all 182 stored flips again with a program of its own (`verify_22_all/flip.c`), with the stored kinds and numbers of steps.
The sample of 9.4 uses one seed of the generator. The seed orbit at n = 305 is undecided after 4 * 10^9 steps. For n = 208 no flip of a state of type U8a was found whose orbit ends in the zero state or on a rich cycle (a further attempt of mine with all 24 flips, 10^9 steps each, stopped after 200 s, gave nothing and is not stored; the nine flips that the verification followed are in Section 11, item 4).
Scratch files: all of them were in a directory of my own (`/tmp/w22`) or in directories made by `mktemp -d` and by Python's `tempfile`; the names `/tmp/cls_N.txt` and `/tmp/edg_N.txt`, which other sessions of the night used, were never read or written here. The class and edge files of 9.1 were written directly into `out/`; the summary of n = 39 and the two files of the seed with larger budgets were written in `/tmp/w22` and copied. Nothing was computed for rule 151. The paper was not changed; Propositions `22:prop:seed` and `22:prop:cond` and the item "Class 22" of `sec:open` could be replaced by the statements of Section 0.

## 14. After the verification (23 December 2026)

A session that had written neither this document nor its scripts checked it: `VERIFICATION_22_all.md` in the repository root, with its programs and outputs in `verify_22_all/`. Its verdict: no theorem falls; it found no error and no gap in a proof.
It did the two searches by programs (Theorem 5, Lemma II) again with programs of its own and got the same words and the same numbers, and it recomputed the computed statements: the table of the seed for n = 3..320 (no disagreement at the 296 ring sizes that are decided in both tables), R(n), the classes, the edges of classes, K and its codes for n = 3..39 (no deviation), and all 182 stored flips of 9.3 (the kinds and the numbers of steps are those stored).
It has eight findings, none of which touches a proof: one wrong statement as worded, in the summary table only (V1); one on the status column (V2); one on wording (V3); five minor (V4 to V8).

| finding | place | change |
|---|---|---|
| V1 (wrong statement as worded, in the summary table only: the row includes n = 4, where k* = 1) | Section 0, row of Corollary 8.1 | the row begins "For n >= 9:" (the second of the two corrections proposed); "n >= 9" inside its last clause is dropped. One wording for V1 and for O1 of the second reading, which proposes the same |
| V2 (a status that names less than the statement rests on) | Section 0, rows of Theorem 1, Lemma 3, Lemma 4, Theorem 6, Proposition 7, Theorem 8, Corollary 8.1, Theorem 9 and the rows "k*, n <= 39", "k*, 40 <= n <= 207", "return sizes"; a new line "Status" at each of the eleven statements of the table; the last sentence of the paragraph "This document does three things" before Section 0; the paragraph after the table of Section 0; 9.3; Section 10, item 4; Section 13, item 1; Section 8, proof of Theorem 9(ii) | "given" names what each proof uses, and "(with a program)" stands wherever Theorem 5 or Lemma II is among it (for Theorem 8(c) and for the second program of Lemma II only since the corrections D1 and D2 of Section 16). As proposed, with these differences: Proposition 7 also names 22.4 of P22 (used for n = 2^k) and says that (c) needs the words of (b) only where 4 divides n; Theorem 8 also names the four lemmas of the paper; Lemma 4 and Theorem 9 say that Theorem 5 enters for n = 1 (mod 4) only, and Lemma 4 names Lemma 0 there; Theorem 9 also names the paper's Lemmas `lem:kzero` [2.2] and `lem:edge` [2.3], which its part (ii) uses, and the proof of (ii) now cites them at the two steps where they are used; Theorem 1 says which of 22.4 and 22.5 is used for what. The rows of Theorem 1, Lemma 4 and Theorem 6, which the finding does not name, were made exact in the same way. One wording for V2 and for O2 |
| V3 (wording) | Section 0, the paragraph after the table | "(all n that neither 8 nor 10 divides, other than 11 and 22, where it is computed)", as proposed; for V2 the sentence also says "with the status of Corollary 8.1" |
| V4 (minor) | Section 2, after Theorem 1 | "the rows of n = 58, 59, 60 and of n = 66, 67, 68", as proposed |
| V5 (minor: a number that is not in the stored output in this form) | Section 7, checks of the program of Lemma II; Section 11, item 4 | "at least 30 steps on 24 cells for U8a, where the enumeration was cut off"; in Section 7 the exact value 77 is added as a result of the verification, with the path of its output. One wording for V5 and for O5 |
| V6 (minor) | Section 1 | "all tagged PROVED there, Theorem 22.9 conditional on R(n)", as proposed. Seen while this was done: the list named 22.9(i) only, and the proof of Theorem 9(i) uses 22.9(ii) as well; the list now has "Theorem 22.9(i), (ii)" |
| V7 (minor) | Section 5, after Theorem 6 | "a supplement that its author marks as unchecked" is replaced: the supplement is described in its author's words, and "nobody had checked it" is given as what the coordinator told me. Not the proposed words "outside the checked part of that report": I cannot tell from that report which part of it was checked |
| V8 (minor: a cited check that does not test the claim for four types) | `scripts/check_units.py`; `out/check_units.txt`, made again; `test_22_all.py`, `test_types_table`; Section 6, proof of Proposition 7(b) | both corrections proposed: column (ii) lists the values that the least distance between two ones takes on the states of the cycle (worded so after the check of the changes, D6), and it tests "no state has all its ones in one residue class mod 4" on the least ring of at least 12 cells whose number of cells is a multiple of 4 and of the word length (28 cells for U7, U7', 44 for U11, U11'); the test does the same; the bracket in the proof names the thirteen words and says what the column holds |
| its Section 7 (what no test reads; not a numbered finding) | Section 12 | the row of the tests no longer says "the stored outputs against the theorems"; three paragraphs say what the tests read, where the numbers come from that they compare, and, with the list of the verification, what no test reads. No test was added for these numbers |
| its Section 9 (nine further flips at n = 208; not a finding) | Section 11, item 4 | named there; n = 208 stays unsettled |
| not a finding: what the document said was not checked | Section 13, items 2 and 5 | item 5 says what has been checked since: the two readings, the part of `run_all.sh` that the verification ran, and the 182 stored flips of 9.3 that it followed again; item 2 says "second reading of P22", because there are now two second readings |

Apart from the row of Corollary 8.1 in the table of Section 0, no statement was changed. No step of a proof was changed for these eight findings; in the proof of Theorem 9(ii) two lemmas of the paper are now cited where they are used (V2). The proof of Theorem 6 was changed for O3 of the second reading (Section 15). The only stored output that changed is `out/check_units.txt`: `scripts/check_units.py` was changed and run again; no other script was changed. `test_22_all.py`: 16 passed after the changes. A separate session read the changes of this section and of Section 15 without verifying the unchanged proofs again; its findings and what was changed after its reading are in Section 16, and those later changes were read by no separate session.

## 15. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document: `SECOND_READING_22_all.md` in the repository root, with its programs and outputs in `second_reading_22_all/`. Its verdict: no gap and no wrong step in a proof; one line of the summary table is false as written at one ring size, n = 4, while the numbered statement behind it is correct.
It did the two searches by programs again with programs of its own, built differently, with the same result. It has five findings and two remarks.

| finding | place | change |
|---|---|---|
| O1 (wrong line in the summary table, false at n = 4) | Section 0, row of Corollary 8.1 | as V1: the row begins "For n >= 9:" |
| O2 (status that does not name Theorem 5, and so not the program) | Section 0 and the eleven statements | as V2. "(with a program)" is repeated in the rows of Lemma 4 and Theorem 6 as well, and Theorem 6 is named for Theorem 8, as suggested |
| O3 (minor: one step of the proof of Theorem 6 was only a reference to an output file) | Section 5, proof of Theorem 6 | the list of flips that the report gives is now the proof of the step; I checked each of its lines. `out/check_units.txt`, column (i), is named as a check only |
| O4 (minor: "The theorem explains them" claimed the equality of transient and period, the reason gave only "divides" and "not longer") | Section 2, after Theorem 1 | the sentence claims only what Theorem 1 gives, and says that the equality is not shown here. The argument of the report for the equality is named as a lead below; it is not taken into a statement |
| O5 (wording: "more than 30 steps") | as V5 | as V5 |

*Leads that were not taken over.* The report offers three arguments that would strengthen statements of this document. They are not taken into a statement here: a proof added now would be read by no separate session.

* R1 would remove the exceptions n = 22 and n = 33 from Theorem 8(b) and Corollary 8.1, and give n = 11 through Theorem 8(c). The argument: at n = 22 and n = 33, after 10 steps none of the eleven flips of the state of type U11 is a state of type U11 or U11' (the reader's `compare.txt`), so by the first part of Lemma II none of them ends on such a cycle, and the rest of Claim 2 applies
(at n = 22 the flipped state has 9 or 11 ones but is not a checkerboard state; at n = 33 there are no other types); at n = 11 three of the eleven flips fall back on the cycle and eight do not, so one flip and Theorem 8(c) suffice. At these three ring sizes k* = 0 is computed (9.1).
* R2 would turn the words "seen in the simulation at n = 29 and n = 61, not proved here" of 9.2 into a proved remark for every k >= 4: on 2^k - 3 cells the state at time 2^(k-1) consists of four adjacent ones, by two steps from the state at time 2^(k-1) - 2 (the reader's `peel.txt`: k = 4..12). The return time 2^k + 14 would stay a conjecture.
* The argument in O4 would give that the seed orbits on 4q - 2, 4q - 1 and 4q cells have the same transient and the same period (the map from the state on 4q cells to the state on the smaller ring is injective on the orbit). Here this is computed for the 72 values of q <= 80 at which all three are decided.

The changes of Sections 14 and 15 were made by Claude in the session that wrote the proof. A separate session, of Claude Opus 5.6 as the second reading was, read them without verifying the unchanged proofs again (Section 16). What was changed after that reading, the changes of Section 16, was read by no separate session.

## 16. After the check of the changes (23 December 2026)

A separate session read the changes of Sections 14 and 15: `second_reading_22_all/check_of_changes/REPORT.md`, with its programs beside it. It was a session of Claude Opus 5.6, as the second reading was; it says of itself that it is not independent of the second reading as to the model, and that it did not verify the unchanged proofs again.
Its verdict: all thirteen findings are handled, and the two touched proofs (Theorem 6, Theorem 9) are right; no numbered statement and no row of the table is wrong; nothing that depends on R(n) is called PROVED without the condition.
It has eight findings: two statuses that claim more than is shown (D1, D2), three on wording (D3, D4, D5), three minor (D6, D7, D8).

| finding | place | change |
|---|---|---|
| D1 (status that claims more than is shown, brought in by the changes of Section 14: Lemma II was tied to part (b) of Theorem 8 only, but part (c) uses it too, through Claim 2, for multiples of 11 from 44 on) | Section 0, row of Theorem 8, and its status line in Section 7; Section 0, row "k*, 40 <= n <= 207"; Section 13, item 1; the sentence of the introduction on the programs | "the parts of (b) and, for n >= 44, of (c) for multiples of 11 also given Lemma II", as proposed, with "(with two programs)" because of D2; the row has "then Theorem 8(c), with its status (at multiples of 11 with Lemma II)", as proposed; Section 13 has the proposed sentence; the sentence of the introduction is true with these corrections |
| D2 (status that claims more than is shown: the consequence in Lemma II rests on a second program) | Section 0, row of Lemma II, and its status line in Section 7; the introduction; the paragraph on the status words; statuses of Theorem 8 and Corollary 8.1; Section 13, item 1 | the status names `scripts/check_flip_u11.py` for the consequence, as proposed ("the consequence for n >= 44" in place of "the last sentence"); the row of Section 0 now states the consequence too, so that row and status line stay the same; the introduction no longer counts "two steps" and names the three computations; "with a program" is explained as "a finite search or computation"; Theorem 8 and Corollary 8.1 say "two programs" of Lemma II |
| D3 (wording: lists after "given" that are not complete) | the paragraph on the status words; statuses of Theorem 1, Proposition 7 and Theorem 8 (rows and status lines) | both ways proposed: the paragraph says once that Lemma 0 and the lemmas of the paper listed in Section 1 are used without being named in every status; Theorem 1 names the statement of 22.5 (the return on 4q cells) beside its proof; Proposition 7(c) names Theorem 1(c); Theorem 8 names Theorem 1 (for n = 14) and Lemma 0 |
| D4 (wording: the account of the tests) | Section 12 | the paragraph "What no test reads" begins with the proposed sentence: no test opens this document. Items 2 and 3 say what is read of `seed22_3_320.txt`, of the largest distance (only that it is at most 2) and of `basin_depth.txt`, and name the test of two functions of `check_restriction.py`. The list of what no test reads has in addition the times of the returns at n = 1 (mod 4), the transients and periods, the other numbers of `basin_depth.txt` and the cycle lengths of the table of Section 4. No test was added |
| D5 (wording: two places that disagreed on n = 208) | Section 13, item 5 | "no flip of a state of type U8a was found whose orbit ends in the zero state or on a rich cycle", as proposed, with a pointer to Section 11, item 4 |
| D6 (minor) | Section 6, proof of Proposition 7(b); Section 14, row V8; the docstring of `scripts/check_units.py` | "lists the values that the least distance of two ones takes on the states of the cycle", as proposed. In the script only the docstring was changed; it was run again, and `out/check_units.txt` is the same file byte for byte |
| D7 (minor: a cited file that is not in the working tree) | Section 5, after Theorem 6 | "`SECOND_READING_22.md` (the second reading of P22, on the branch `rules-73-37-45-30`)". The coordinator of the night told me that the file is part of the commit on that branch that will precede this folder; I have not seen it under that name and read the report in the folder of the night |
| D8 (minor; older than the changes) | Section 13, item 1 | "The following statements depend on Theorem 5:", as proposed |

The changes of this section were made by Claude in the session that wrote the proof, after the check. They were read by no separate session. `test_22_all.py`: 16 passed after them.

Claude
