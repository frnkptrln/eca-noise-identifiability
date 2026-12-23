# Rule 45: k* = 0 on every ring whose size is not a power of two

Written on 22 December 2026 by Claude. Branch `rule-45`. Checked line by line by a separate session that had not written it: `VERIFICATION_45.md`; how its findings were handled is in Section 9.

Starting point: Section 6.2 of `paper/ring_size_paper.tex`, "Class 45": k* >= 1 at n = 8 and k* = 0 at the other computed n from 8 to 30; k* = 0 for odd n, because rule 45 is then a bijection; the conjecture is that k* = 0 for every even n >= 10.
This document proves the conjecture for all n that are not powers of two, and shows for n = 2^k that k* = 0 if the orbit of one of two states does not end on {**0**, **1**}.

Status words: **PROVED** (by hand, no computation is used), **COMPUTED** (range stated), **OPEN**.

## 0. Result in brief

**Theorem 1. PROVED** (given Lemmas 2.2, 2.3 and Theorem 2.8 of the paper). Rule 45, n >= 4.
(a) If n is not a power of two, every closed class of the one-flip graph G1 contains a cycle whose states contain all eight codes. So k_v = 0 for every code v, and k* = 0.
(b) If n is a power of two, either k_v = 0 for every v, and k* = 0, or the cycle {**0**, **1**} is the only noise-selected cycle; then k_000 = k_111 = 0, k_v = 1 for the six other codes, and k* = 1. The second case can only occur if the orbit of e_0 and that of **1** + e_0 both end on {**0**, **1**}.

The same holds for rules 101, 75 and 89, the mirror image of rule 45, its complement, and the complement of the mirror image. (The mirror image keeps 000 and 111, the complement exchanges them; both permute the six other codes.)

| # | statement | status |
|---|---|---|
| Lemma 2 | a cycle in which some code never occurs is {**0**, **1**} or, if 3 divides n, one of four cycles of states with period 3 | **PROVED** |
| Lemma 3(a) | the least spatial period of F x is that of x or half of it | **PROVED** |
| Lemma 3(b) | no other state has an orbit that ends on one of the four cycles whose states have period 3 | **PROVED** |
| - | k* = 1 at n = 4, 8; k* = 0 at n = 16, 32, 64 | **COMPUTED** |
| - | n = 2^k, k >= 7 | **OPEN** |

Why powers of two: a single flip of a state with period 1 or 3 has the least period n. Along its orbit the period can only be halved. So the orbit can come back to **0** only if n is a power of two.

## 1. Setting

Ring Z/nZ, n >= 3, states x in {0,1}^n, written from left to right in the order of the cells. e_j is the state with a single one at the cell j, sums mod 2, **0** and **1** are the constant states. Rule 45 has f = 1 exactly on 000, 010, 011 and 101, that is,

    (1)  (F x)_i = x_(i-1) + (x_i or not x_(i+1))   (mod 2).

F **0** = **1** and F **1** = **0**.

Used from the paper: Lemma `lem:kzero` [2.2] (k_v = 0 iff a selected cycle contains v; k_v <= 1 if some flip of a state of a selected cycle contains v), Lemma `lem:edge` [2.3] (for two different cycles, G1 has an edge C -> C' iff there are a state x of C and a cell j such that the orbit of x + e_j ends on C'), Theorem `thm:A` [2.8], first
sentence (the set of selected cycles is a union of closed classes of G1; it is not empty). Section 5 uses Lemma `154:lem:collisions` [3.6] as well; Theorem 1 does not.

*Blocks.* A state that is not constant is a cyclic sequence of blocks 1^a 0^b with a, b >= 1: a maximal run of ones and the run of zeros after it. By the codes one step gives, cell by cell,

    (2)  1^a -> 1 0^(a-1),      0 -> 1,      00 -> 00,      0^b -> 0 1^(b-2) 0  (b >= 3).

So the image of a block begins with 1. A state that is not constant contains 001 iff it contains 100 iff some b >= 2; 011 iff 110 iff some a >= 2; 010 iff some a = 1; 101 iff some b = 1; 000 iff some b >= 3; 111 iff some a >= 3.

## 2. The cycles in which a code never occurs

If 3 divides n, let A be the set of the three rotations of (001)^(n/3) and B the set of the three rotations of (011)^(n/3). By (2) the block 100 becomes 100 and the block 110 becomes 101. So each state of A is a fixed point, and B is a cycle of length 3.

**Lemma 2. PROVED.** Let n >= 3, let C be a cycle of rule 45 and v a code that occurs in no state of C. Then C = {**0**, **1**}, or 3 divides n and C consists of a state of A or is B.

*Proof.* Let C be another cycle than {**0**, **1**}. Then no state of C is constant. In each case below let x be any state of C. What is shown for x holds for every state of C, in particular for F x; "not allowed" means: excluded for the states of C. We show that x is in A or in B.

*v = 001 or 100.* All b = 1. A block 10 becomes 11, a block 110 becomes 101, and a block with a >= 3 becomes 1 0^(a-1) 1 with two adjacent zeros, which is not allowed. If all blocks were 10, F x would be constant. So there is a block 110. If there were blocks 10 as well, F x would have a run of ones that begins with the last 1 of an image 101, goes on with j >= 1 images 11 and ends with the first 1 of the next image 101. It
has 2j + 2 >= 4 ones, but we have seen that a <= 2 for all states of C. So all blocks are 110, and x is in B.

*v = 011 or 110.* All a = 1. A block 10 becomes 11, and a block with b >= 4 becomes 1 0 1^(b-2) 0; two adjacent ones are not allowed (F x is not constant). So b is 2 or 3 in all blocks, for every state of C. A block 1000 becomes 1010, and here a single zero stands between two ones: a block 10, not allowed. So all blocks are 100, and x is in A.

*v = 010.* All a >= 2. The image of a block begins with 10, because a >= 2. If the block before has b >= 2, its image ends with 0, and F x contains 010. So all b = 1, for every state of C, and we are in the case v = 001: x is in B.

*v = 101.* All b >= 2. The image of a block with b >= 3 ends with 10, and the next image begins with 1: 101 is not allowed. So all b = 2. The block 1^a 00 becomes 1 0^(a-1) 00 with a + 1 zeros, so a = 1. All blocks are 100, and x is in A.

*v = 000.* All b <= 2. A block 1^a 00 becomes 1 0^(a+1), so a = 1. A block 1^a 0 becomes 1 0^(a-1) 1, so a <= 3. The blocks are

    100 -> 100,      10 -> 11,      110 -> 101,      1110 -> 1001.

We have seen: a run of ones that is followed by two zeros has length 1. This holds for F x, too. The images of 100 and of 1110 begin with 100; so the image of the block before them ends with 0, and this block is 100. If x has a block 100, then going back from block to block all blocks are 100, and x is in A. If x has a block 1110, the block before it is 100, so all blocks are 100, a contradiction. So if x is not in A, all b = 1. If one state of C is in A, C is a
fixed point. Otherwise all b = 1 for every state of C, and we are in the case v = 001: x is in B.

*v = 111.* All a <= 2. A block 10 becomes 11, and the next image begins with 1: 111 is not allowed. So

    (3) a single one is followed by at least two zeros,

in every state of C. A block with b >= 5 becomes ... 0 1^(b-2) 0 with three adjacent ones, not allowed. The remaining blocks are

    100 -> 100,   1000 -> 1010,   10000 -> 10110,   110 -> 101,   1100 -> 1000,   11000 -> 10010,   110000 -> 100110.

The images of 1000 and 11000 end with 010, and the next image begins with 1: a single one followed by a single zero, against (3). So these two blocks are not allowed. The images of 110 and of 10000 begin with 101. By (3) for F x the first of these ones is not a run of length 1. So the image of the block before ends with 1, and this block is 110. If x has a block 110, then going back from block to block all blocks are 110, and x is in B. If x has a block 10000, the
block before it is 110, so all blocks are 110, a contradiction. The image of 110000 ends with 0110 and is followed by 1, so F x has a block 110; as we have just seen, all blocks of F x are 110; but the image of 110000 contains 00, a contradiction.

So if x is not in B, all its blocks are 100 or 1100. If one state of C is in B, C = B. Otherwise this holds for every state of C. A block 1100 becomes 1000, the image before it ends with 0, and the next one begins with 1; so F x has the block 1000, not allowed. So all blocks are 100, and x is in A. []

## 3. Periods

The *period* p(x) of a state is the least p >= 1 with x_(i+p) = x_i for all i in Z/nZ. It divides n.

For y in {0, 1} and a pair of bits (a, b) let T_y(a, b) = (y + (a or not b), a) (mod 2 in the first place). By (1), if F x = z, then

    (4)  (x_(i-1), x_i) = T_(z_i) (x_i, x_(i+1)).

| | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| T_0 | 10 | 00 | 11 | 11 |
| T_1 | 00 | 10 | 01 | 01 |

**Lemma 3. PROVED.** Let n >= 3.
(a) p(F x) = p(x) or p(F x) = p(x)/2, for every state x.
(b) Let 3 divide n. A state of A or B has exactly one preimage, namely the one on its cycle. So an orbit that ends on a cycle in A or on B lies on this cycle.

*Proof.* (a) Let z = F x and p = p(z). F commutes with the rotations, so p(z) divides p(x). Let Phi = T_(z_1) T_(z_2) ... T_(z_p), where T_(z_p) is applied first, and s_k = (x_(kp), x_(kp+1)) for k in Z (indices mod n). As z has period p, (4) gives Phi(s_k) = s_(k-1) for all k. The sequence s_k is periodic in k, so its members form a cycle of the map Phi on the four pairs; let l be its length. Then s_(k+l) = s_k. By (4) all
cells to the left of a pair are determined by the pair and by z; so x_(i+lp) = x_i for all i, and p(x) divides lp. We show l <= 2; then p(x) is p or 2p.

If z is constant, p = 1 and Phi is T_0 or T_1. The cycles of T_0: only the fixed point 11. The cycles of T_1: the fixed point 00 and the pair 01, 10. So l <= 2. If z is not constant, there is a cell i with z_i = 1 and z_(i+1) = 0. We number the cells such that i and i + 1 are among 1, ..., p. Then T_1 T_0 is a factor of Phi. T_1 T_0 sends 00, 01, 10, 11 to 01, 00, 01, 01. So Phi has at most two values, and l <= 2.

(b) By (4) the preimages of a state z are given by the pairs s_0 with Phi^(n/p)(s_0) = s_0, each preimage by one pair, because the pair determines it. For z with z_1 z_2 z_3 = 001, Phi = T_0 T_0 T_1 sends 00, 01, 10, 11 to 11, 11, 10, 10. For z_1 z_2 z_3 = 011, Phi = T_0 T_1 T_1 sends them to 10, 00, 11, 11. In both cases all powers of Phi have exactly one fixed point, 10 and 11. So these states, and by symmetry their rotations, have exactly one preimage. It is
the one on the cycle. If an orbit enters the cycle from outside at a state z, z has two preimages. []

## 4. Proof of Theorem 1

*Single flips.* Let n >= 4 and let x be **0**, **1** or a state of A or B. Then p(x + e_0) = n. This is clear if x is constant. Let x be in A or B; so n >= 6. Suppose y = x + e_0 is equal to its rotation y' by p cells, 0 < p < n. Then x and the rotation x' of x by p cells differ exactly in the two cells where e_0 and its rotation differ. But two states of A, and two states of B, are equal or differ in 2n/3 >= 4 cells.

(a) Let n be no power of two and let K be a closed class of G1. Suppose that no cycle of K contains all eight codes, and let C be a cycle of K. By Lemma 2, C is {**0**, **1**}, a state of A, or B. Let x be a state of C and y = x + e_0, and let C' be the cycle on which the orbit of y ends. As p(y) = n > 3, y is not on a cycle in A or B; so by Lemma 3(b) C' is not one of these cycles. By Lemma 3(a) the states of C' have the period n/2^j for some j >= 0. As n is not a power of two, this
is not 1, so C' is not {**0**, **1**}. By Lemma 2, C' contains all eight codes. So C' is not C, and C -> C' is an edge of G1 (Lemma `lem:edge` [2.3]). As K is closed, C' is in K. Contradiction.

So every closed class contains a cycle with all eight codes. The set S of selected cycles contains a closed class (Theorem `thm:A` [2.8]), and k_v = 0 for all v by Lemma `lem:kzero` [2.2].

(b) Let n = 2^k, k >= 2. As 3 does not divide n, every cycle other than {**0**, **1**} contains all eight codes (Lemma 2). If S contains such a cycle, k_v = 0 for all v. Otherwise S consists of {**0**, **1**} alone. Then this cycle forms a closed class, and the orbits of e_0 and of **1** + e_0 end on it. The states **0** and **1** contain the codes 000 and 111 only; e_0 contains 001, 010 and 100, and **1** + e_0 contains 011, 101 and 110 (n >= 4).
So k_000 = k_111 = 0 and k_v = 1 for the six others (Lemma `lem:kzero` [2.2]).

*The other rules.* The mirror image and the complement map cycles to cycles and preserve the Hamming distance and so all resistances. []

For n = 3 rule 45 is a bijection with five cycles, {**0**, **1**}, the three states of A and B, and k* = 0 (jointly they contain all codes; see the remark on bijections in Section 6.2 of the paper).

## 5. Powers of two

For n = 2^k the first question is whether the orbits of e_0 and of **1** + e_0 both end on {**0**, **1**}. If one of them does not, k* = 0 by Theorem 1(b). If both do, {**0**, **1**} is a closed class, and the one-flip graph has to show whether it is the only selected one, as it does at n = 4 and 8.

| n | orbit of e_0 | orbit of **1** + e_0 | k* |
|---|---|---|---|
| 4 | ends on {**0**, **1**} | ends on {**0**, **1**} | 1: it is the only cycle |
| 8 | ends on {**0**, **1**} after 14 steps | ends on {**0**, **1**} after 18 steps | 1 (`data/ring_size/mechanisms.csv`) |
| 16 | reaches a cycle of length 976 after 81 steps | the same cycle after 469 steps | 0 |
| 32 | reaches a cycle of length 26 636 800 after 2 205 592 steps | reaches this cycle, moved by one cell, after 865 183 steps | 0 |
| 64 | not decided; followed for 5.7 * 10^12 steps | becomes periodic up to rotation and is never constant (see below) | 0 |

For n = 64 the whole orbits are too long to follow. They are not needed, as the verifying session remarked: if an orbit meets a rotation of an earlier state that is not constant, it never becomes constant. By the next paragraph two different
states can have the same image only if each of them vanishes on all cells of one parity, so an orbit can run into a rotation of itself, or of another orbit, only at the image of such a state or at its start. e_0 is such a state and is recorded at the step 0, the other orbits start at such states, and **1** + e_0 has no
preimage for even n: the map of the pairs once around the ring exchanges 00 and 01 and sends the two others to 01. The program `scripts/ketten64.c` follows the orbits of e_0 and
**1** + e_0 and six to eight further orbits from random states of this kind, four orbits at a time in the registers of each of two threads, and records every state of this kind with its step. Once the image of such a state is a rotation of the image of a recorded one,
the orbit continues as the recorded one does from there. The first 1.76 * 10^12 steps of the two orbits were computed before by `scripts/bahn64.c` (one orbit at a time) and taken over. Result (`out/n64/run.txt`, `out/n64/log.txt`): after 2621 such states, at the step
5 720 088 039 685, the image of the state of the orbit of **1** + e_0 is the image of its state at the step 113 385 433 744, moved by 26 cells. So F^(5 720 088 039 686)(**1** + e_0) is a rotation of F^(113 385 433 745)(**1** + e_0), and this state is not constant: the orbit of
**1** + e_0 becomes periodic up to rotation and never reaches {**0**, **1**}. By Theorem 1(b), k* = 0 at n = 64. The orbit of e_0 was not decided.

This is **COMPUTED**. `scripts/verify64.c` checks it separately: it reads the 2620 recorded states of the orbit of **1** + e_0 and the state at the link, recomputes each of the 2621 stretches between consecutive ones, from the start to the state at the link,
with plain 64-bit operations (formula (1), compared with the rule number on a million random states), and checks the rotation at the link. All 5.72 * 10^12 steps were recomputed, with no difference, in 65 minutes on two cores (`out/n64/verify.txt`). The first version of the program
took the partner of the link from the wrong place (finding Z1 of the report); the link was checked again with the corrected version, which is the one in `scripts/`, and the output file says which run gave which part. That first version is not kept. On 23 December 2026, after the second reading (Section 11), all 2621 stretches were therefore recomputed once more,
in one start of `scripts/verify64r.c`: a version of `verify64.c` that differs only in keeping a record of the finished stretches (`out/n64/record3.txt`), so that an interrupted run can be continued; the map, the steps,
the comparison with the recorded state and the check of the link are the same lines. Again no stretch differs, and the link is as before (run 3 in `out/n64/verify.txt`). All these programs and computations are Claude's;
the session that verified this document checked the link and 17 of the 2621 stretches (0.7 % of the steps, among them the first, the last and the one where `bahn64.c` ends) with a program of its own and found them right (`VERIFICATION_45.md`, Section 10). A further session read `verify64r.c` against `verify64.c`, tested it on short orbits, and recomputed the 78 shortest of the 2621 stretches with a program of its own;
their end states are the recorded ones (`second_reading_45/verify64r_check/REPORT.md`).

What would have to happen can be said exactly. Rule 45 is the mirror image of rule 154 followed by the complement. So by Lemma `154:lem:collisions` [3.6] of the paper two different states have the same image only if n is even and either both vanish on all cells of one parity and differ in all cells of the other, or they are the two alternating states; and by (1) such states do have the same image. Therefore **PROVED** (given Lemma 3.6): p(F x) = p(x)/2 holds iff p(x) is even, x vanishes on all cells of one parity
and x_(i+p(x)/2) = 1 + x_i on the cells of the other (for p(x) = 2 these are the two alternating states). For n = 2^k the orbit of e_0 ends on {**0**, **1**} iff it meets such a state k times. This document gives no reason why the two orbits should not both do so for some larger power of two; for a heuristic count see finding Q6 of the report.

## 6. Computations

They test the statements; no proof uses them, except that the table of Section 5 is computed, with the result for n = 64. The rule enters by its number, in `orbit45.c` by formula (1), which is compared with the number on 100 000 random states for each n. Files: `scripts/rule45.py`, `scripts/orbit45.c`, `test_45.py`; outputs in `out/`.

| test | range | file |
|---|---|---|
| (1) and (2), all states | n = 3..14 | `rule45.txt` |
| Lemma 2: the cycles in which a code never occurs | all cycles, n = 3..18 | `rule45.txt` |
| Lemma 2 for all n at once: the finite graphs of the words of length 7 (for 111: 9) in whose triangle of images the code does not occur have no closed paths other than simple circles, and these are the words 0, 1, 01, 001, 011, 0001 and their rotations; of the states made of them those of Lemma 2 are periodic, and the others become constant | - | `rule45.txt` |
| Lemma 3(a) and the number of preimages, all states | n = 3..16 | `rule45.txt` |
| Lemma 3(b) and p(x + e_0) = n | n = 6, 9, ..., 60 | `rule45.txt` |
| Theorem 1(a): the whole one-flip graph | n = 4..14 | `rule45.txt` |
| Theorem 1 against the one-flip graphs of 15 December 2026 | n = 8..30 without 29 | `test_45.py`, `proofs_open_c/out/g1/` |
| the orbits of Section 5, and whether the two cycles are the same | n = 4, 8, 16, 32 | `orbit45.txt` |
| the orbit of **1** + e_0 at n = 64, up to rotation (`ketten64.c`, the first part with `bahn64.c`), and its recomputation (`verify64.c`; on 23 December 2026 once more with `verify64r.c`); not in `run_all.sh`, because it takes hours | n = 64 | `n64/` |
| when the period is halved (Section 5), all states | n = 4..14 | `test_45.py` |

## 7. What this does not say

* Powers of two from 128 on (Section 5). At n = 64 the orbit of e_0.
* Which cycles are selected. For n = 6, 8, 18, 22, 24, 26, 28 and 30 it is not all cycles (for example 4409 of 4411 at n = 24 and 23525 of 23528 at n = 30); at the other n from 4 to 30 it is (computed: `proofs_open_c/out/g1/`, `verify_45/out/graph45.txt`).
* Nothing about the constant a in rho ~ a eps^(k*) log(1/eps), and nothing about other rules than 45, 75, 89 and 101.
* Literature: two web searches on 22 December 2026 ("elementary cellular automaton rule 45 finite ring spatial period of image same or half, preimages period doubling, left permutive rule 30 rule 45"; ""rule 45" cellular automaton periodic boundary reversible odd number of cells cycles powers of two transient state zero small noise bit flips").
  That the fixed points of rule 45 are the states of A is stated in arXiv:2509.07797v2, Section 3.3.1 (only what concerns rules 37 and 45 was read). For rule 30, which has the same form (1) without the "not", the doubling of the periods of the diagonals that a single one leaves behind is the subject of a note by M. Brunnbauer (2019, attached to OEIS A364240); of this only a search excerpt was read. No statement on noise for rule 45
  on finite rings and none like Theorem 1 was found. Nothing is claimed about novelty.

## 8. Weakest steps (named by the author)

1. The case v = 111 in the proof of Lemma 2, which has the most kinds of blocks.
2. Lemma 3(a): that the pairs s_k form a cycle of Phi, and the choice of the numbering such that T_1 T_0 is a factor.
3. The use of Lemma 3(b) in Section 4: that C' is not a cycle whose states have period 3.

## 9. After the verification (22 December 2026)

`VERIFICATION_45.md` found Theorem 1 proved as it stands, no gap, one error in the table of Section 5 that no proof uses (Q1), and eight further findings (Q2 to Q9). All are worked in:

| finding | change |
|---|---|
| Q1 | the table of Section 5: for n = 32 the second orbit reaches the first cycle moved by one cell, not the same cycle; `orbit45.c` compares the two cycles now, and the test reads this |
| Q2 | the second paragraph, and the first lines of Section 5: only one direction is proved for powers of two |
| Q3, Q5 | the statement on halving in Section 5: "p(x) is even", its status, and what it uses |
| Q4 | Section 7, first two bullets: the complete list |
| Q6 | the heuristic at the end of Section 5 was not supported by a count and is gone; the remark on n = 64 is new |
| Q7 | Section 6: three places |
| Q8, Q9 | the literature line; two places in Sections 0 and 8 |
| Section 5 of the report | two more tests: the words of the statements, and the list in Section 7 |

The line numbers in the report refer to the version before these changes. The changes themselves were not checked again, except by the tests.

## 10. n = 64 (22 December 2026, morning)

The computation for n = 64 in Section 5 was made after the verification and is not in `VERIFICATION_45.md`, Sections 1 to 9. Section 10 of the report checks it: the conclusion is right; it found one error in the check of the link in `verify64.c` (Z1), one in the count of
the stretches in Section 5 (Z2), and three smaller points (Z3 to Z5). All are worked in: the program is corrected and the link checked again, the count is corrected, the starts of the orbits are named in Section 5, the paper is built again, and the record says
who checked the value at n = 64. The changes after the report were not read again.

## 11. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, statement by statement and with programs of its own, before it opened `VERIFICATION_45.md`: `SECOND_READING_45.md`, with its programs and outputs in
`second_reading_45/`. It found no wrong statement and no gap in a proof. Its two findings are minor:

| finding | place | change |
|---|---|---|
| O1 (inexact wording that no proof uses) | Section 5, on n = 64 | "only if each of them vanishes on all cells of one parity" instead of "only if both vanish": the two alternating states vanish on different cells |
| O2 (record of the recomputation) | Section 5; `out/n64/verify.txt` | the first version of `verify64.c`, which made the only full recomputation, is not kept, and Section 5 says so now. All 2621 stretches were recomputed once more, in one start of `scripts/verify64r.c` (`verify64.c` with a record of the finished stretches, `out/n64/record3.txt`): no stretch differs, and the link is verified again. Run 3 in `out/n64/verify.txt`; one more test in `test_45.py` |

The changes were made by Claude in the conversation that started the reading, not by the reading session. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root). The third run at n = 64 came after that; a further session read its program (`second_reading_45/verify64r_check/REPORT.md`), before the run had ended. The sentences on that run, here and in Section 5, and the new test were read by no separate session.

Claude
