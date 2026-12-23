# Rule 122: k* <= 1 on every ring, and k* = 1 on every odd ring

Date: 2026-12-15. Branch `open-cases-c`. Nothing outside `proofs_open_c/` was changed.

Starting point: `paper/ring_size_paper.tex`, Subsection `sec:later` [6.3], paragraph "Rule 122: partial results", part
"Open": "For odd n the value k* = 1, that is, k_v <= 1 for the codes other than 010, is not proved; it is computed for
the odd n of the range". This is proved here, together with k* <= 1 for even n. The question of the paper for even n
(at which n the checkerboard cycle is selected) stays open; its computed range is extended to n = 30.

Status words: **PROVED**, **COMPUTED** (range stated), **OPEN**.

Citations: results of the paper are named by their LaTeX labels, with the number in brackets that they carry in the paper update of the open pull request (branch `paper-open-cases-update`, commit a2a248e, `paper/ring_size_paper.pdf` built 14 December 2026 from its `ring_size_paper.tex`), e.g. Lemma `lem:edge` [2.3]. The labels of Subsection `sec:later` [6.3] (`22:prop:*`, `94:thm:zero`, `94:thm:emptyK`, `122:*`) exist only in that version, not yet on `main`.

## 0. Result in brief

| # | statement | status |
|---|---|---|
| Lemma 122.1 | Every cycle of rule 122 other than {0}, the checkerboard cycle CB and (if 4 \| n) the two cycles formed by the rotations of W = (1110)^(n/4) has a state that contains both codes 011 and 100. The states of the two W-cycles contain exactly the codes 011, 111, 110, 101. | **PROVED**, n >= 3 (uses Theorem `122:thm:checker` [6.7]) |
| Lemma 122.2 | If a state contains two complementary codes u and u + 111, every code occurs in the state or in one of its single flips. | **PROVED**, n >= 3 |
| Theorem 122.3 | (a) For every n >= 3 and every code v: k_v <= 1; so k* <= 1. (b) For every odd n >= 3: **k* = 1** (k_010 = 1). (c) For even n >= 4: k* is 0 or 1, and k* = 0 iff the states of the selected cycles contain all eight codes. | **PROVED** (uses Lemmas `lem:kzero` [2.2], `lem:closure` [2.6], Theorem `122:thm:checker` [6.7], Corollary `122:cor:k` [6.8], and Lemmas S, R1 of the repository, see Section 1) |
| C122.4 | Even n = 24, 26, 28: CB lies in the (unique) closed class, and its states with those of the other cycles of K contain all eight codes: k* = 0. n = 30: G1 has exactly one closed class, {{0}, CB}; so Sel = {{0}, CB}, the codes on Sel are 000, 010, 101, and **k* = 1** (by Theorem 122.3(a)). | **COMPUTED** (all 2^n states; Theorem `thm:A` [2.8]) |
| C122.5 | Over all even n = 4..30, CB is selected except at n = 10 and 18, and k* = 0 exactly at n = 8, 12, 16, 20, 22, 24, 26, 28 (k* = 1 at n = 4, 6, 10, 14, 18, 30). | **COMPUTED** (even n <= 22 from the repository's data, recomputed; n = 24, 26 recomputed, in agreement with `PROOF_154.md`, Section 7.1; n = 28, 30 new, as in Section 4) (corrected after verification, VERIFICATION_open_c.md, finding V13) |
| - | even n: at which n is CB selected? | **OPEN** |

At n = 30 = 2^5 - 2 the computation settles a case that `verify_ring_size/part2_154/PROOF_154.md`, Section 7.1, left
open: there the pair {{0}, CB} is proved to be a closed class (Lemma R4), and, in the words of `report_ring_size.md`,
Section 5.8, "that this closed class is the only one ... is computed (n = 6, 14) and open from n = 30". At n = 30 it is
the only one (computed).

## 1. Setting and what is used

Rule 122: f(a,b,c) = 0 exactly for abc in {000, 010, 111}. Definitions of Section `sec:setting` [Section 2] of the paper. A
checkerboard state has x_i != x_(i+1) for all i (n even); CB is the 2-cycle of the two checkerboard states. Used:

* Lemma `lem:kzero` [2.2] (k_v = 0 iff v occurs in a state of a selected cycle; k_v <= 1 if v occurs in a single flip of a
  state of a selected cycle), Lemma `lem:closure` [2.6] (if C is selected and V(C, C') = 1, C' is selected), and the
  definition `eq:kv` [(1)] of k_v;
* Theorem `122:thm:checker` [6.7]: a periodic state that contains 010 is a checkerboard state;
* Corollary `122:cor:k` [6.8](i): for odd n, k_010 = 1;
* Lemma S of `proofs_open_94_122/PROOF_122.md` (verified in `VERIFICATION_open_94_122.md`): for odd n and
  t0 = (n-1)/2, F^t(e_0) has ones exactly at the cells -t, -t+2, ..., t for t <= t0, and F^(t0+1)(e_0) carries the
  values B_1(0) = B_1(1) = 1 on the four block cells p-1, p, p+1, p+2 (p = t0), the neighbouring cells p-2 and p+3
  carrying 0 when n >= 5;
* Lemma R1 of `verify_ring_size/part2_154/PROOF_154.md` (also used in the paper's Section `sec:later` [6.3] through
  `PROOF_122.md`): for even n, the orbit of e_0 reaches a checkerboard state at time n/2; hence {0} -> CB is an edge of
  G1.

F(1^n) = 0 because f(111) = 0, so 1^n is not periodic, and {0} is the only cycle that contains 0.

## 2. Two lemmas on codes

**Lemma 122.1. PROVED, n >= 3.** Let C be a cycle of rule 122 that is not {0}, not CB, and, when 4 | n, not one of the
two cycles that consist of rotations of W = (1110)^(n/4). Then some state of C contains both 011 and 100. The two
W-cycles are {W, sigma^2 W} and {sigma W, sigma^3 W}, and their states contain exactly the codes 011, 111, 110, 101.

*Proof.* Let z be a state of C. z != 0 (C != {0}), z != 1^n (not periodic), and z is not a checkerboard state (C !=
CB), so z contains no 010 (Theorem `122:thm:checker` [6.7]): every maximal run of ones of z is bounded by zeros and has
length at least 2. Its first cell has the code 011. If z has a maximal run of zeros of length at least 2, its first
cell has the code 100 (its left neighbour is a one), and z is the state we want.

Suppose that no state of C has a run of zeros of length >= 2. Let z be a state of C. Then F z is computed cell by cell:
a zero of z has two ones as neighbours (code 101) and becomes 1; the first and the last cell of a run of ones (codes
011, 110; the run has length >= 2, so they are different cells) stay 1; an interior cell of a run (code 111) becomes 0.
So the runs of zeros of F z are exactly the interiors of the runs of ones of z of length L >= 3, of length L - 2.
F z is a state of C, so these have length 1: every run of ones of z has length 2 or 3. If all had length 2, F z would
be 1^n, which is not periodic; so z has runs of length 3. Write z cyclically as runs of ones, each followed by one
zero, and let a_j >= 0 be the number of runs of length 2 between the j-th and the next run of length 3 (if there is
only one run of length 3, the next one is itself, after going once around the ring). In F z the cells from the middle
of a run of length 3 to the middle of the next one are: a zero, then the last cell of that run, the zero after it,
a_j times (the two cells of a run of length 2 and the zero after it), the first cell of the next run of length 3, all
carrying 1, then a zero. So the runs of ones of F z have the lengths 3 a_j + 3. Applying the previous step to the
state F z of C: these lengths are 2 or 3, so every a_j = 0, and z is a rotation of W; in particular 4 | n.

W: the cells 4k, 4k+1, 4k+2, 4k+3 carry 1, 1, 1, 0 and have the codes 011, 111, 110, 101, which F maps to 1, 0, 1, 1;
so F W = (1011)^(n/4) = sigma^2 W, F^2 W = W. Hence the cycles {W, sigma^2 W} and {sigma W, sigma^3 W}, whose states
contain exactly those four codes. []

**Lemma 122.2. PROVED, n >= 3.** Let a state z contain the codes u and u + 111 (componentwise complement). Then every
code v occurs in z or in z + e_j for some cell j.

*Proof.* The Hamming distances from v to u and to u + 111 add up to 3, so v differs in at most one position from
some w in {u, u + 111}, which occurs at some cell i of z. If v = w we are done. Otherwise flip the one of the three
different cells i - 1, i, i + 1 that carries the differing position; the code at the cell i becomes v. []

The pairs used below are {011, 100} (Lemma 122.1) and {010, 101} (the checkerboard states).

## 3. Theorem 122.3

**Theorem 122.3. PROVED.** Rule 122 on the ring of n >= 3 cells.
(a) k_v <= 1 for every code v; hence k* <= 1.
(b) If n is odd, k_010 = 1 and k* = 1.
(c) If n is even, k* is 0 or 1, and k* = 0 iff the states of the selected cycles jointly contain all eight codes.

*Proof.* (a) Sel is not empty.

*Case 1: some selected cycle C is neither {0} nor a W-cycle.* If C = CB, its states contain 010 and 101; otherwise
Lemma 122.1 gives a state of C that contains 011 and 100. In both cases Lemma 122.2 shows that every code occurs in a
state of C or in a single flip of it, and Lemma `lem:kzero` [2.2] gives k_v <= 1 for every v.

*Case 2: every selected cycle is {0} or a W-cycle.* If n is even and {0} is selected, then CB is selected by Lemma
`lem:closure` [2.6] ({0} -> CB is an edge of G1, Lemma R1), which is Case 1. So in Case 2 either n is odd and Sel = {{0}}
(no W-cycle exists for odd n), or 4 | n and Sel consists of W-cycles.

*Case 2a: n odd, Sel = {{0}}.* gamma({0}) = gamma_min, so by `eq:kv` [(1)], k_v <= R({0} -> D_v). The path 0, e_0, F e_0,
F^2 e_0, ... has resistance 1 (one flip of the state 0 of {0}), so k_v <= 1 for every code v that occurs in the orbit of
e_0, and k_000 = 0. By Lemma S: n >= 5: e_0 contains 000, 001, 010, 100; F e_0 = e_(-1) + e_1 contains 101 (cell 0);
F^(t0+1) e_0 carries 0 1 1 1 1 0 on the cells p-2, ..., p+3 and so contains 011, 111, 110. n = 3: e_0 = 100 contains 010,
100, 001; F e_0 = 011 contains 101, 011, 110 (cells 0, 1, 2); F^2 e_0 = 111. So all eight codes occur, and k_v <= 1.

*Case 2b: 4 | n, a W-cycle C is selected.* Its states contain 011, 111, 110, 101 (Lemma 122.1); every code other than 000
is at Hamming distance at most 1 from one of these (001 from 011, 010 and 100 from 110, and the four themselves), so as
in Lemma 122.2 it occurs in a single flip of a state of C, and k_v <= 1 by Lemma `lem:kzero` [2.2]. For 000: suppose W lies
on C (if C is the other W-cycle, which contains sigma W, rotate the following construction by one cell). W = F y for
the state y of C before it, so the step from y to W + e_3 has resistance 1. Flip the zero
at the cell 3 of W. For n = 4 this gives 1111, whose image is 0000. For n >= 8 the cells 0, ..., 6 of W + e_3 carry
1111111 (the cells 4, 5, 6 belong to the next block 111), so the image has zeros at the cells 1, ..., 5 and contains
000. Hence R(C -> D_000) <= 1 and k_000 <= gamma(C) + 1 - gamma_min = 1 by `eq:kv` [(1)].

(b) Corollary `122:cor:k` [6.8](i) gives k_010 = 1 for odd n; with (a), k* = 1.

(c) By (a) every k_v is 0 or 1, and k_v = 0 iff v occurs in a state of a selected cycle (Lemma `lem:kzero` [2.2]). []

In the paper's Corollary `122:cor:k` [6.8](ii), "k* = 0 implies that CB is noise-selected" remains the only link between
k* and CB; (c) adds that k* <= 1 always.

## 4. Computations

Own code: `scripts/g1ring.c` (all 2^n states, G1, closed classes, codes per cycle), `scripts/check122.py` (per state
and per single flip), `scripts/direct.py` (k_v from the definitions, without Theorem A). Outputs in `out/r122/` and
`out/g1/g1_122_*.txt`.

| statement | check | range | output |
|---|---|---|---|
| Lemma 122.1 | every cycle other than {0}, CB and the W-cycles has a state with 011 and 100; the W-cycles have exactly the four codes | every cycle, n = 3..30 | `out/r122/check122.txt` |
| Lemma 122.2 / Theorem 122.3(a), cycle by cycle | the codes in the states of a cycle and in their single flips: all eight for every cycle other than {0} and the W-cycles; {000, 001, 010, 100} for {0}; all but 000 for the W-cycles | every cycle, n = 3..30 | `out/r122/check122.txt` |
| Lemma S as used in Case 2a | the orbit of e_0 contains all eight codes | every odd n = 3..401 | `out/r122/check122.txt` (S1) |
| Theorem 122.3 without Theorem A | k_v from the definitions | n = 3..10: k* = 1, 1, 1, 1, 1, 0, 1, 1; k_v <= 1 for all v at every n | `out/r122/direct122_n3_10.txt` |
| C122.4, C122.5 | closed classes and codes of G1 | n = 3..30 | `out/g1/g1_122_*.txt`, table below |

| n | cycles | closed classes | size of K | {0} in K | CB in K | codes missing on K | k* (Theorem A, 122.3) |
|---|---|---|---|---|---|---|---|
| 23 | 509 | 1 | 230 | no | - | 010 | 1 |
| 24 | 641 | 1 | 132 | yes | yes | none | 0 |
| 25 | 899 | 1 | 244 | yes | - | 010 | 1 |
| 26 | 1506 | 1 | 1363 | yes | yes | none | 0 |
| 27 | 2332 | 1 | 1837 | yes | - | 010 | 1 |
| 28 | 3682 | 1 | 2371 | yes | yes | none | 0 |
| 29 | 4564 | 1 | 2418 | yes | - | 010 | 1 |
| 30 | 5198 | 1 | 2 ({0} and CB) | yes | yes | 001, 011, 100, 110, 111 | 1 |

The numbers of cycles and the closed-class sizes at n = 23..26 agree with `verify_ring_size/part2_154/PROOF_154.md`,
Section 7.1 (n = 24, 26: 641 and 1506 cycles, closed classes of 132 and 1363; odd n = 23, 25: 509 and 899 cycles, 230
and 244). n = 27..30 are new. For n <= 22 the same code reproduces `data/ring_size/mechanisms.csv`.

## 5. Status table, and what is open

| claim | status | depends on |
|---|---|---|
| Lemma 122.1 | PROVED (n >= 3) | Theorem `122:thm:checker` [6.7] |
| Lemma 122.2 | PROVED (n >= 3) | - |
| Theorem 122.3(a), (c) | PROVED (n >= 3) | Lemmas 122.1, 122.2, `lem:kzero` [2.2], `lem:closure` [2.6], `eq:kv` [(1)]; Lemma S (`proofs_open_94_122/PROOF_122.md`) (corrected after verification, VERIFICATION_open_c.md, finding V12), Lemma R1 (`PROOF_154.md`) |
| Theorem 122.3(b): k* = 1 for odd n | PROVED (odd n >= 3) | (a), Corollary `122:cor:k` [6.8](i) |
| C122.4, C122.5 | COMPUTED (n <= 30) | g1ring; Theorem `thm:A` [2.8] for "Sel = K" |
| even n: is CB selected; k* = 0 or 1 | OPEN; computed for even n <= 30 | - |
| n = 2^k - 1, k >= 5: is {{0}} the only closed class (corrected on 21 December 2026: the text had k >= 6, but n = 31 was not computed either) | OPEN (n = 7, 15 computed in `PROOF_122.md`; k* = 1 there holds either way by Theorem 122.3(b)) | - |

## 6. Weakest steps (named by the author)

1. **Lemma 122.1, the second paragraph** (all zero runs of length 1 on the whole cycle). The argument applies one
   step of F twice and counts run lengths; an off-by-one in "3 a_j + 3" would break it. Checked on every cycle for
   n = 3..30 (`out/r122/check122.txt`), where the only cycles without a state containing 011 and 100 are {0}, CB and the
   W-cycles.
2. **Case 2a** uses Lemma S of `proofs_open_94_122/PROOF_122.md` (corrected after verification, VERIFICATION_open_c.md, finding V12) for the states F e_0 and F^(t0+1) e_0. Lemma S is verified there and
   tested for every odd n = 3..601; here the conclusion used (all eight codes in the orbit of e_0) is tested for every
   odd n = 3..401.
3. The theorem does not decide the selection of CB for even n; it only bounds k*.

## 7. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, together with `proofs_open_94_122/PROOF_122.md` and
Section 7.1 of `verify_ring_size/part2_154/PROOF_154.md`, before it opened the reports of
the two verifications, and tested them with programs of its own: `SECOND_READING_122.md` in the repository root, with its programs and outputs in
`second_reading_122/`. In this document it found no wrong statement and no gap in a proof. One finding concerns it:

| finding | place | change |
|---|---|---|
| O4 (a quotation with the wrong source) | Section 0, last paragraph | the words in quotation marks were attributed to `PROOF_154.md`, Section 7.1; they are in `report_ring_size.md`, Section 5.8. The report is now named |

The same reading found that one direction in the last sentence of Corollary R5 of `PROOF_154.md` is not proved (O1); it
is corrected there, see the note at the head of its Section 7.1. This document cites Lemma R1 of that file and does not
use R5.

The changes were made by Claude in the conversation that started the reading, not by the reading session. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root); what was changed after that was not read again.

Claude
