# Verification of `proofs_73/PROOF_73.md`: rule 73, k* = 0 on every ring of at least ten cells

> **Handling of the findings.** Added on 22 December 2026 by Claude, who wrote the document (not the verifying session). The report below is
> unchanged; its line numbers are those of the version that it read, commit 6badcd1. `proofs_73/PROOF_73.md`, Section 11, lists the changed places.
>
> * Applied as proposed, or reworded to the same content: S1 to S8, S10, S11. For S3 the orbit with three flips is replaced by the two flips of the report.
> * S9: the three places of Wolfram's book were read on its web pages on 22 December 2026; the document now says so and says what stands there.
> * The two statements that the tests did not read (Section 5, mutations) are now read by a test (`test_the_words_of_D_6_and_the_list_of_seeds`).

Branch `rule-73`, commit 6badcd1, 22 December 2026, 02:02 to 02:51 CET by `date`. Separate session; I have not written the proof.
I committed nothing and changed no existing file. Own code and outputs: `verify_73/`.

Files read, with the first 16 digits of their sha256 (all as in commit 6badcd1):

| file | sha256 | |
|---|---|---|
| `proofs_73/PROOF_73.md` | 2face639612042b4 | the object; line numbers below refer to this version |
| `proofs_73/scripts/rule73.py`, `uniform73.py`, `tree73.cpp` | 960fc898947ce4f5, b273e1d3c9f25001, 3a0533efa43fedc6 | opened at 02:25, after my own derivation and programs (Section 4) |
| `proofs_73/out/rule73.txt`, `uniform73.txt`, `tree73.txt` | 37301754cd30b0f0, 88375d3cf22f58b4, 928eddf28a0959f8 | the same |
| `proofs_73/test_73.py`, `run_all.sh` | c66e2ee4cdec7e51, 5f1eb9450e96c798 | the same |
| `paper/ring_size_paper.tex` | 460783dfcb961e93 | Section 2 and Section 6.2 |

## 0. Result in brief

* **Theorem 1 is proved as the text stands**, given Lemmas 2.2 and 2.3 and Theorem 2.8 of the paper. I went through every step by hand and found no false step and no missing case.
  With it the conjecture "Class 73" in Section 6.2 of the paper is settled: k* = 0 for every n >= 10.
* **ERROR: none. GAP: none.**
* **IMPRECISION: nine (S1 to S9).** None touches the proof of Theorem 1: S1 is a sentence in the proof of Lemma 2 whose conclusion stays right, S2 and S3 are rows of the summary table, S4 is a remark that is not used,
  S5 to S8 are about the table of computations and one test, S9 is the sentence on Wolfram's book.
* **WORDING: two (S10, S11).**
* The three places that the author trusts least are right: the claim in 6.6 and the parts (11) with k >= 2, both checked by hand and by programs that decide them for every size at once, and Lemma 6 at r' = 3 (by hand; by computation for n <= 2400).
* Own computations, with code of my own from the rule number: no disagreement with any lemma or with the theorem. The whole one-flip graph for 3 <= n <= 30; all k_v from their definition for 3 <= n <= 16;
  Lemma 7 for all odd states with n <= 36; the route of the proof with real flips from 1,071,917 starting points on the rings with 10 <= n <= 63.

| statement | verdict | finding |
|---|---|---|
| (1) to (4), windows, the word map G | correct | |
| Lemma 2, (5) | correct | S1, S2 |
| Lemma 3 (a) to (e), opposite phases | correct | S3 |
| Lemma 4 (a), (b) | correct | |
| Proposition 5, 6.1 (odd n) | correct | |
| 6.2 (n = 8K): (6), Lemma 6, period 3 | correct | |
| 6.3: (7), (8), Lemma 7, (9), (10) | correct | S4 |
| 6.4: Lemma 8 (a), (b) | correct | S11 |
| 6.5, 6.6 with the claim | correct | S11 |
| Theorem 1 (Section 7) | **correct, proved** | S10 (rule 109) |
| Section 8 (computations) | numbers and outputs correct; four rows say more than the programs test (S2, S5, S6, S7), one test less than its name (S8) | S2, S5 to S8 |
| Sections 0 and 9, literature | the wording says more than its stated basis | S9 |

## 1. Findings

**S1. IMPRECISION.** Lemma 2, line 67: "So the new state has all walls of x and one more". It can be two more: if the run in case (i) has exactly five ones, the flip of the third one leaves 11011. First on a cycle at n = 8:
01111100 lies on a cycle of six states without a wall, and the flip gives 01101100, which has two. The lemma says "more walls" and needs no more than that, so nothing else changes. Lines 21 and 314 have the same "one more wall";
the program behind line 314 tests "at least one more". *Proposed:* "all walls of x and at least one more".

**S2. IMPRECISION.** Two rows describe the hypothesis of Lemma 2 wrongly. Line 21 ("as long as two walls are more than three cells apart") leaves out the case that there is no wall, which (5) needs.
Line 314 ("every cycle with no wall or a window of length >= 5 has a flip that makes one more wall") includes the uniform cycle, where it is false for n >= 4: e_0 has no wall and **1** + e_0 has a run of n - 1 ones. The script leaves this cycle out.
*Proposed* for line 21: "one flip gives at least one more wall, from every cycle other than {**0**, **1**} that has no wall, or more than three cells between a wall and the next one"; for line 314: "every cycle other than the uniform one with ...".

**S3. IMPRECISION.** Line 22: "five moves by which one flip or two rearrange close walls". The proof of (e) uses three flips when the two windows of length 3 have opposite phases (one to bring them together, then the two of the table).
The row is true all the same, because two flips are always enough (computed, `out/dist73.txt`), but the text does not show it. Either write "one to three flips", or shorten the proof: with opposite phases the word reads 01011000 and 00011010 in turn. Take a time with 00011010:

| z, j | G-orbit after the flip | ends on |
|---|---|---|
| 00011010, 4 | 00001010, 01100000 | {01100000, 01101110, 01101010} |
| 01101110, 7 | 01101100 | windows (1,1,2) |

These two rows replace the orbit of eight words in lines 109-110. (Two moves can also be done with one flip instead of two: 000110, 4 gives 000010, 011000, windows (1,3); and 0001100, 4 gives 0000100, 0110000, 0110110, windows (1,1,1).)

**S4. IMPRECISION.** Line 194: "An odd state is determined by its base class, one mark and this word." The word is cyclic, so it must also be said where the mark stands in it. At N = 3, with the even cells as base class and the mark 0, the word (J 2) belongs to
111000 and to 100011. The sentence is not used later. *Proposed:* "by its base class, one mark and the word read from this mark on".

**S5. IMPRECISION.** Line 315: "the flips of the table and their mirror images". The table and the opposite phases have 12 flips, 23 with the mirror images. The list `MOVES` in `rule73.py` has 19: the mirror images of 001100, 3; 0100010, 3; 00011000, 4 and 01101000, 6 are missing.
The lemma does not need them. *Proposed:* add them (`verify_73/proposals.diff`), or write "and the mirror images that the lemma uses".

**S6. IMPRECISION.** Line 319: "(7), (8), Lemma 7 against all odd states". `uniform73.py` does not test (8): no assertion computes "u_j = 0 or v_(j-1) != v_j" or "u_j = u_(j+1) = 0"; tested are its consequences (F x is an odd state with the same base class or **0**, and **0**
only for an alternating x) and Lemma 7. Of (7) it tests one direction (the states with (7) are odd states), not that every odd state satisfies (7). Both are true: `verify_73/odd73.c` tests (7) in both directions and (8) on every state for n = 4, 6, ..., 26.
*Proposed:* the assertion for (8) in `proposals.diff`, and "(7) in one direction".

**S7. IMPRECISION.** Line 321: "all symmetric odd states with a depth: the largest depth is 8". The program has, as its header says, only the states with a base-class cell at 0. This is the case that 6.6 needs. For all odd states that i -> -i fixes the row is false:
with the cell 0 in the class of the zeros the largest depth is 12 at n = 36 and at n = 60 (`out/symq73.txt`). *Proposed:* "all odd states that are symmetric under i -> -i and have the cell 0 in their base class". With this condition 8 is right not only
for the five values of n but for every n = 12 (mod 24) from 36 on (`out/sym73.txt`, Part D).

**S8. IMPRECISION** (test). `test_the_table_of_lemma_3_is_the_one_in_the_document` compares the first two columns of the table and leaves out the third, "ends on". Two wrong entries there pass all 13 tests: "windows (1,3)" in row (c), and 010000 for 010010 in the cycle of row (b) (`out/mutate73.txt`).
*Proposed:* the change in `proposals.diff`; with it both are noticed.

**S9. IMPRECISION.** Line 28 ("is known: Wolfram, *A New Kind of Science*, pp. 699, 885 and 954") and line 330 ("are in Wolfram's book"). The stated basis is two web searches. The text does not say whether the three pages were opened or only seen in search excerpts; elsewhere the
repository says this for its sources. What it records as read in this book (`literature_ring_size.md`, lines 77, 85, 315) covers p. 954, not pp. 699 and 885. And "cut the ring" is the setting of this document; whether the book speaks of rings is not said.
I did not search and did not open the book, so I say nothing on whether the content is there. *Proposed* for line 28: "According to the two searches of Section 9, Wolfram's *A New Kind of Science* says of this rule, on pp. 699, 885 and 954, that runs of two ones stay for ever and
separate independent regions, and that runs of odd length stay odd (pages opened: ...; only seen in search excerpts: ...). Both facts are proved below." The other sentences of line 330 claim no more than two searches can carry.

**S10. WORDING.** Line 15: "The same holds for rule 109, the complement of rule 73" gives no reason. *Proposed:* add "x -> x + **1** takes the one rule to the other, keeps all Hamming distances and so all resistances, and takes the code v to its complement."
(From the definitions, n = 3..12: k_v of rule 109 is that of rule 73 at the complementary code.)

**S11. WORDING.** Two small places. Line 227: "The state of D_2 has the word (J 2 J 2 ... J 2)" is meant for a state of D_2 with an odd preimage; two sentences earlier the states of D_2 have the words J g_1 ... J g_m. *Proposed:* "So a state of D_2 with an odd preimage has the word ...".
Line 274: "on both gaps of z_7 that end at m": one ends there, the other begins. *Proposed:* "on both gaps of z_7 at m".

## 2. Line by line

| place | result | notes |
|---|---|---|
| (1a), (1b), (2), (3) | correct | all eight codes; a run of a single zero has the code 101 |
| (4), windows, G | correct | the cells next to a wall are zeros that stay; a window of length 1 is its own first and last cell |
| Lemma 2, cases (i) and (ii) | correct | S1; also with one wall, and with a single one in the ring |
| Lemma 2, the rest | correct | without a wall every state of C would be alternating, and F x = **0** would lie on C; a window of length L >= 4 reads 0 1 0 ... 1 0 and then 0 ... 0, or 0 ... 0 at once, and one step later it has a run of L - 2 ones. So no cycle has a window of length 4 |
| (5) | correct | "tight" is the negation of the hypothesis of Lemma 2, for every cycle other than the uniform one |
| Lemma 3 | correct | the eleven rows and the eight words for opposite phases by hand; no flip changes the first or the last letter. "One wall twice" is needed for n >= 10 only for (3,3) at n = 10: two windows have n = L + L' + 4 cells, three have n = L + L' + L'' + 6 <= 9 in (d) |
| Lemma 4(a) | correct | two neighbours among the windows of length 2 or 3, with only windows of length 1 between them; the three replacements lower the number by 1 or 2 |
| Lemma 4(b), n = 3q + 1, 3q + 2 | correct | q >= 3, so the two outer walls of a move are different ones; 3 and n have no common divisor |
| Lemma 4(b), n = 3q | correct | the places {0,1,2}, {5,6}; then {5}, {8,9}; ...; {n - 4, n - 3}; at q = 4 the outer walls of the last move are {6,7} and {3,4} |
| 6.1 | correct | n - 1 - 2t runs through n - 1, ..., 4, 2; at the length 4 the run consists of zeros for the seed that is chosen |
| (6) | correct | twelve cases and three |
| Lemma 6 | correct | the zero at r = 1 differs from H only for a = 3, so at r' = 3 only for i = 2 (mod 4), where 100 gives 0 = H_2(0); i = 0 with its own formula; i = 4K occurs only with r' < 0. (The formula even holds up to t = 4K; not needed.) |
| period 3 from t_0 | correct | K = 1 included; the cell 4K - 2 carries 0 always, as H_2 = 0 |
| (7), (8), "same base class or **0**" | correct | |
| Lemma 7 | correct | one gap and two gaps included; x is neither **1** nor **0** |
| (9), depth, (10) | correct | |
| Lemma 8(a) | correct | S11 |
| Lemma 8(b), D_4, (11) | correct | also if c has a single one: then k = M - 1 |
| Lemma 8(b), first case | correct | M = 1 included, where the gap 2 before and the gap 2 after are the same one |
| Lemma 8(b), second case | correct | k = 2 and k >= 3 are separate, as they must be: for k = 2 the fourth gap has two neighbours with s = 0, for k >= 3 the fifth gap is a gap 2 |
| D_6 for even M | correct | distances 2 and 4; 1, 1, 1 and 3 |
| 6.5 | correct | D_3 and N >= 4; D_6 and N >= 9 |
| 6.6, n = 12 | correct | the eight words by hand |
| 6.6, z_6, z_7 | correct | both fixed indices exist because N is even; k >= 1, so a_0 and b_k are not their own mirror images |
| 6.6, z_8 | correct | "at least two gaps with s = 0" is used for a_0 only; s(b_k) = 0 is right and not used |
| the claim | correct | the beginning uses the symmetry at b_0, the two steps use (R1) to (R3) and (9), once for z_7 (it has the preimage z_8) and twice for z_8 (z_9). The step from m'_(i-1) to m_i uses exactly the statement on the J that the step before gives |
| end | correct | the symmetry at a_k; only z_6 to z_9 are used, and N >= 18 gives them |
| "Every n >= 7 is treated" | correct | n = 7 and 8 included |
| Section 7 | correct | An edge out of K would lead to a cycle that has a path back into K, so K is closed, and it is the only closed class. For n = 3q + 2 the T-cycle itself has 001 and 100 too (when its window reads 000), so the row (b) is needed for 111 only |

## 3. What is used from the paper

The labels exist and carry the numbers that the document gives (counted in the source).

| result | says what is used? | hypotheses |
|---|---|---|
| 2.2 `lem:kzero` | yes: k_v = 0 iff a state of a selected cycle contains v | n >= 3, any rule |
| 2.3 `lem:edge` | yes, for two different cycles; every edge of the document leads to a different cycle (more walls, other windows, or not the uniform cycle) | n >= 3, any rule |
| 2.8 `thm:A` | yes: one closed class K gives Sel = K | n >= 3, any rule |

I read their proofs again and found nothing against them. By computation, without Theorem 2.8: the cycles with the least stochastic potential are as many as K has, and the k_v that are 0 are those of the codes on K, for n = 3..16 (`out/kv73.txt`, `out/kv73_n16.txt`, `out/graph73.txt`).

## 4. Own computations (`verify_73/`)

*Order.* Until 02:25 I had read the document (twice) and the parts of the paper named above, and had written and run: `steps73.c`, `graph73.c` (to n = 30), `kv73.c`, `moves73.c`, `table73.py`, `odd73.c`, `sft73.py`, `sym73.py`, `symbrute73.c`, `seeds73.py`, `brent73.c`, `parts8.py`.
Then I opened the author's scripts and outputs. Written after that: `compare73.py` and `mutate73.py`, which need the author's files, `dist73.py`, `claim66.py`, `route73.c`, `symq73.c`; `gaps73.py` holds functions that stood in `parts8.py` before; `graph73.c` got one more check (what the windows of a tight cycle read), and `r73.h` the rule number as a parameter.

The rule enters by its number. "All k at once" and "all N at once" mean: the statement is about words that pass a local test, so it is decided by a finite graph or by a sequence of finite sets that becomes periodic.

| what | range | result | file in `out/` |
|---|---|---|---|
| (1) to (4), the word map G on every window, the walls along the orbit (n <= 16) | every state, n = 3..20 | 0 failures | `steps73.txt` |
| the eleven rows, the opposite phases, H, (6), the orbit at n = 12, the codes of Section 7, read from the text of the document | codes: n = 10..40 | all right | `table73.txt` |
| Lemma 2 with exactly the flips of its proof, at every place of every state of every cycle; walls constant; no window of length 4; what tight cycles read | n = 3..30, 1,474,797 cycles, 34,156,413 flips | 0 contradictions; two more walls in 1,023,270 cases | `graph73.txt` |
| the one-flip graph from all 2^n states | n = 3..30 | one closed class for every n; for n >= 10 all codes and all T-cycles (3 or n) on it | `graph73.txt` |
| k_v from the definitions (resistances, in-trees); tested against the full matrix (n <= 7) and the stationary law (n <= 9) | n = 3..16; rule 109: n = 3..12 | k* = 1 at n = 3, 4, 6, 9, otherwise 0 | `kv73.txt`, `kv73_n16.txt` |
| Lemma 3 in whole rings: every tight state with a window that begins at 0, every phase, every place, both mirror images, the flips of the table; the cells outside compared with the orbit without the flip | n = 4..40, 6,485,760 moves, 735,568 with opposite phases, 46 with one wall twice | 0 failures | `moves73.txt` |
| Lemma 4(a) from all these states; 4(b) by the path of the text | n = 10..40; n = 10..63 | 0 failures, at most 12 moves in (a) | `moves73.txt` |
| the least number of flips for each move | words of the lemma; ring of 10 | S3 | `dist73.txt` |
| the route of the proof with real flips: seed of Section 6 or a random state, Lemma 2 until tight, Lemma 4(a) | n = 10..63, 1,071,917 routes, one from the uniform cycle on each ring, 30,862 from a cycle without a wall | 0 failures | `route73.txt` |
| 6.1: the wall at the time (n - 3)/2 and not before | odd n = 5..2001 | right | `seeds73.txt` |
| Lemma 6 cell by cell, the cells after t_0, least period 3 | n = 8, 16, ..., 2400 (every t for n <= 320 and every 25th K) | right | `seeds73.txt` |
| both seeds followed to their cycles | n = 3..126 | the uniform cycle only at n = 3, 6, 7 (e_0) and 4, 5, 6, 12, 13 (**1** + e_0) | `brent73.txt` |
| (7) in both directions, (8), the image of an odd state | every state, n = 4, 6, ..., 26 | 0 failures | `odd73.txt` |
| Lemma 7 (functions s against the preimages found with F), (9), the words of D_1 to D_3 and D_6 | all 54,018,483 odd states with one base class, N = 2..18 | 0 failures | `odd73.txt` |
| Lemma 8 | **all N at once** | D_3: one circuit, word (3); D_6: two circuits of 12 cells, (2 4) and (1 1 1 3) | `sft73.txt` |
| the inside of the proof of Lemma 8(b): triples, parts (11), what x' reads after r | N = 3M, M = 1..12, 18,051 states of D_5, 12,390 cases of a part with k >= 2 | as in the text | `parts8.txt` |
| 6.6: symmetric chains z_6 to z_9 | **all k at once** | none from the middle of a gap 2 to the middle of a gap 4, also not at n = 12; chains between two gaps 2 exist | `sym73.txt`, Parts A, C |
| the four statements of the claim (s(a_i) = 0, s'(m_i) = 0, s'(m'_i) = 0, the J) on chains that are symmetric at b_0 and free at the other end | i = 0..4, and from i = 2 on the sets repeat | hold on all chains (18 for i = 0, 54 for i >= 1 at the shortest length; m'_i empty in 12 and 36) | `sym73.txt`, Part B |
| the same in the terms of the document | N = 18, 30, 42, 54, 66: what needs z_8 only, 0 chains with z_9; N = 12, 24, 36, 48 with gaps 2 at both ends: all four statements | no violation; without symmetry they fail, as they should | `claim66.txt` |
| depth of all symmetric odd states, by F alone | n = 4, 8, ..., 60 | largest depth 8 at n = 36 and 60 (0 in the base class), 12 (0 in the other class; n = 12, 36, 60) | `symbrute73.txt`, `symq73.txt` |

On "true for the tested sizes only": for z_9 on the rings N = 18, 30, ... the claim is empty, because no such chain exists. That is why the statements are also tested where chains exist (free end, or gaps 2 at both ends). The statements of the proof that depend on a size are
Lemma 8 (N) and 6.6 (k), and both are decided for every size; Lemma 6 is an induction with a finite number of local cases, all of which occur for n <= 2400.

## 5. The author's scripts, outputs and tests

`run_all.sh` in a copy of the commit: all three files of `out/` are reproduced byte for byte, in 74 seconds. The 13 tests pass. `out/compare73.txt`: the author's numbers and mine agree wherever both exist (cycles, cycles of Lemma 2, closed class, missing codes, depths of the odd states for n = 4..24,
symmetric states at n = 36, 60, 84, 108, 132, the seeds, the graphs of 15 December for n = 8..30).

Do they test what the table in Section 8 says?

| row | answer |
|---|---|
| (1) to (4) | yes |
| Lemma 2 | yes, with "at least one more wall" and without the uniform cycle (S1, S2) |
| Lemma 3 | 19 of 23 flips (S5). The three rests of the rings have windows 1 and 2 only, so other windows of length 3 with their phases are not tested; mine are |
| Theorem 1 and Lemma 4 | yes (T-cycles inside the closed class, 3 or n of them) |
| 6.1; Lemma 6 and period 3 | yes |
| (7), (8), Lemma 7, Lemma 8 | Lemma 7 and the depths yes; (8) no, (7) in one direction (S6) |
| Proposition 5, n = 8..60 | yes: the named seed for even n; for odd n by the last line of `uniform73.txt`, which gives both seeds for n = 3..60 |
| 6.6, symmetric states | yes, for the states with a base-class cell at 0 (S7) |
| the graphs of 15 December | yes |

Mutations (`out/mutate73.txt`): 26 changes of the document, the scripts and an output; 20 are noticed. Of the other six, two are the last column of the table of Lemma 3 (S8); two are true statements, which must not be noticed (Lemma 6 up to t = 4K; the largest depth 8 also without
the condition "odd state"); two are statements of the document that the tests do not read (the words of D_6 in Lemma 8(b), the list of seeds in line 324). For the last two the scripts have their own copy, and it is right. Section 8 does not claim more.

With the changes of `proposals.diff` (S5, S6, S8) all the author's programs and tests pass; the only difference in `out/` is "23 flips" for "19 flips" in `rule73.txt`.

## 6. Numbers and claims in the text

* 158 of 162 cycles at n = 12: right. K is smaller than the set of all cycles at n = 12, 14, 15, 16, 19, 20, 22, 23, 24, 25, 28, 29, 30 (in 10..30).
* "nothing is said about whether the uniform cycle is selected": for n = 10..30 it is, except at n = 22, 23 and 30.
* k* >= 1 at n = 3, 4, 6, 9: k* = 1 there, from the definitions.
* the seeds that end on the uniform cycle for n <= 60: right, and there are no others up to n = 126.
* the largest depth 8 at n = 36, 60, 84, 108, 132: right in the sense of S7.
* rho ~ a eps^(k*) log(1/eps) in Section 9 is Proposition 2.1 of the paper.

## 7. Not checked

* Wolfram's book and the two web searches (S9). I used no network.
* The programs of `proofs_open_c/`; only their results for rule 73 were compared.
* The paper has no text on Theorem 1 yet, so there was nothing to compare.
* The author and I are both Claude, in separate sessions, so a common blind spot is possible. Against one speak the tests that use neither gap words nor the functions s of Lemma 7 to find their states: `graph73.c`, `sft73.py`, `sym73.py`, `symbrute73.c`, `route73.c`.

## 8. Files

`verify_73/`: `r73.h` (F, walls, windows, codes), `steps73.c`, `graph73.c`, `kv73.c`, `kv_small.py`, `moves73.c`, `dist73.py`, `route73.c`, `table73.py`, `seeds73.py`, `brent73.c`, `odd73.c`, `gaps73.py`, `parts8.py`, `sft73.py`, `sym73.py`, `claim66.py`,
`symbrute73.c`, `symq73.c`, `compare73.py`, `mutate73.py`, `proposals.diff` (the changes proposed in S5, S6, S8; it applies to commit 6badcd1), `run_verify.sh` (writes `out/` again in 7 minutes). `r73.h`, `graph73.c`, `kv73.c` and `kv_small.py` are built on my own programs in `verify_26_all/`.
All files of `out/` are from one run of `run_verify.sh`, except `kv73_n16.txt` and `symq73.txt`, which were written by separate runs.

Claude
