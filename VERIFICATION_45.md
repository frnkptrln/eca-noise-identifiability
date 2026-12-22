# Verification of `proofs_45/PROOF_45.md`: rule 45, k* = 0 on every ring whose size is not a power of two

> **Handling of the findings.** Added on 22 December 2026 by Claude, who wrote the document (not the verifying session). The report below is
> unchanged; its line numbers are those of the version that it read, commit 9fd8344. `proofs_45/PROOF_45.md`, Section 9, lists the changed places.
>
> * Q1 to Q5, Q7 to Q9 are applied as proposed, or reworded to the same content; `verify_45/proposals.diff` is applied.
> * Q6: the heuristic is left out of the document, which refers to the count given here. The remark on n = 64 went into Section 5.
> * The sentences that no test had read (Section 5 of the report: the wording of Lemma 2, the condition for halving, the numbers of Section 7) are now read by tests.

Branch `rule-45`, commit 9fd8344, 22 December 2026, 03:11 to 03:46 CET by `date`. Separate session; I have not written the proof.
I committed nothing and changed no existing file. Own code and outputs: `verify_45/`.

Files read, with the first 16 digits of their sha256 (all as in commit 9fd8344):

| file | sha256 | |
|---|---|---|
| `proofs_45/PROOF_45.md` | 81ddb193c28cc051 | the object; line numbers below refer to this version |
| `proofs_45/scripts/rule45.py`, `orbit45.c` | 4b8faff84ea8a3d6, ed27bb6102ef44dd | opened at 03:22, after my own derivation and programs (Section 4) |
| `proofs_45/out/rule45.txt`, `orbit45.txt` | bce9fb040a72c2e8, 4cf28c487da11ad8 | the same |
| `proofs_45/test_45.py`, `run_all.sh` | 501a2d7d1e85ceb6, 08903ba7c9b8a3ab | the same |
| `paper/ring_size_paper.tex` | 460783dfcb961e93 | Section 2, Lemma 3.6, Section 6.2 |

## 0. Result in brief

* **Theorem 1, (a) and (b), is proved as the text stands**, given Lemmas 2.2 and 2.3 and Theorem 2.8 of the paper. I went through every step by hand and found no false step and no missing case.
  With it the conjecture "Class 45" in Section 6.2 of the paper is settled for every n that is not a power of two. For n = 2^k it is open from k = 6 on, as the document says.
* **ERROR: one (Q1), in the table of Section 5; no proof uses it.** For n = 32 the two orbits do not end on the same cycle: one cycle is the other one moved by one cell. k* = 0 at n = 32 stays right.
* **GAP: none.**
* **IMPRECISION: seven (Q2 to Q8).** None touches the proof of Theorem 1. The two that a reader could be misled by: for n = 2^k the reduction to two orbits works in one direction only (Q2), and the heuristic at the end of Section 5 rests on a sentence that a count does not support (Q6).
* **WORDING: one (Q9).**
* The places the request names: (a) Lemma 2, all six cases, right; (b) Lemma 3(a), right; (c) the end of the orbit of x + e_0, right; (d) Theorem 1(b) and the exact statement on halving, right (with "p(x) is even", Q3).
* Lemma 2 and Lemma 3(a) are also decided for every n at once by two finite computations of my own that do not follow the proof.

| statement | verdict | finding |
|---|---|---|
| (1), (2), codes and blocks | correct | |
| A and B, Lemma 2, all six cases | correct | |
| (4), the table, Lemma 3(a) | correct | |
| Lemma 3(b) | correct | Q9 (one word) |
| "Single flips": p(x + e_0) = n | correct | |
| Theorem 1(a) | **correct, proved** | |
| Theorem 1(b) | **correct, proved** | Q2 (what is said about it in lines 6 and 125) |
| the other rules; n = 3 | correct | |
| Section 5, table | **one entry wrong**, all numbers right | Q1 |
| Section 5, when the period is halved | correct, if p(x) is even | Q3, Q5 |
| Section 5, heuristic | not supported as worded | Q6 |
| Section 6 | what is claimed is computed, with three small exceptions | Q7 |
| Section 7 | numbers right; one list incomplete; one source without "read" or "excerpt" | Q4, Q8 |

## 1. Findings

**Q1. ERROR** (a table entry; no proof uses it). Section 5, line 132, n = 32: "the same cycle after 865 183 steps". The orbit of **1** + e_0 ends on another cycle. The two cycles have the same length, 26 636 800, and no state in common; the second one is the first one moved by
one cell (`out/orbit45v.txt`; independently, by marking all states of the first cycle, `out/same45.txt`). At n = 16 "the same cycle" is right. The lengths and the numbers of steps are right for both n, and k* = 0 needs only that one of the orbits does not end on {**0**, **1**}.
Cause: `orbit45.c` prints the lengths and does not compare the cycles, and `test_the_orbits_of_section_5` takes equal lengths for the same cycle. The test even demands the wrong words: with the right statement in the document it fails (`out/mutate45.txt`).
*Proposed:* "reaches this cycle, moved by one cell, after 865 183 steps". `verify_45/proposals.diff` has this line, a comparison of the two cycles in `orbit45.c`, and the test for it; with it all tests pass.

**Q2. IMPRECISION.** Line 6: "reduces it for n = 2^k to the orbits of two states", and line 125: "For n = 2^k the question is whether the orbits of e_0 and of **1** + e_0 both end on {**0**, **1**}." Theorem 1(b) gives one direction: if one of them does not, k* = 0. If both do, {**0**, **1**} is a closed class,
but k* = 1 only if no other closed class is selected; all other closed classes consist of cycles with all eight codes. The document proves nothing on this, so the two orbits alone do not decide the case. At n = 4 and 8 the whole one-flip graph decides it (one closed class).
*Proposed* for line 6: "and shows for n = 2^k that k* = 0 if the orbit of one of two states does not end on {**0**, **1**}"; for line 125, at the end: "If both do, {**0**, **1**} is a closed class, and the one-flip graph has to show whether it is the only selected one, as at n = 4 and 8."

**Q3. IMPRECISION.** Lines 136-137: "p(F x) = p(x)/2 holds iff x is an alternating state, or x vanishes on all cells of one parity and x_(i+p(x)/2) = 1 + x_i on the cells of the other". It must be said that p(x) is even; for x = **0** the condition has no meaning. The alternating states are then the case p(x) = 2 of the second
condition. *Proposed:* "holds iff p(x) is even, x vanishes on all cells of one parity and x_(i+p(x)/2) = 1 + x_i on the cells of the other (for p(x) = 2 these are the two alternating states)". In this form it is right for every state with n <= 22 (`out/states45.txt`), and it follows from Lemma 3.6 and Lemma 3(a) as the text says.

**Q4. IMPRECISION.** Line 158: "For n = 24 and n = 30 it is not all cycles". The two pairs of numbers are right, but the same files (`proofs_open_c/out/g1/`) show it also for n = 8 (1 of 7), 18 (199 of 201), 22 (271 of 272), 26 (1348 of 1353) and 28 (6124 of 6127); and it holds at n = 6 (5 of 6).
*Proposed:* "For n = 6, 8, 18, 22, 24, 26, 28 and 30 it is not all cycles (for example 4409 of 4411 at n = 24); at the other n from 4 to 30 it is."

**Q5. IMPRECISION.** The list "Used from the paper" in Section 1 leaves out Lemma `154:lem:collisions` [3.6], which Section 5 uses, and the equivalence on halving in Section 5 has no status word. *Proposed:* in Section 1 "Section 5 uses Lemma `154:lem:collisions` [3.6] as well; Theorem 1 does not"; in Section 5 "**PROVED** (given Lemma 3.6)".

**Q6. IMPRECISION.** Lines 137-138, the heuristic: "if the states of the orbits behaved like random states, each halving would have a probability that stays away from 0 and 1". The text gives no count, and a count gives something else. Let n be divisible by 4. Of about 2^n states with period n,
2^(n/4+1) have an image with period n/2, so a halving takes about 2^(3n/4-1) steps. An orbit can run into its own past only through the 2^(n/2+1) states that vanish on one parity class (Lemma 3.6). This alone would take about 2^(3n/4) steps, and the probability of a halving before it would be e sqrt(pi) erfc(1) = 0.76 for every n.
But it is enough that the orbit meets a *rotation* of an earlier state: from then on it repeats itself up to rotation, and no halving can come. There are n rotations, so this happens already after about 2^(3n/4)/sqrt(n) steps. The probability of a halving at the period n is then the integral of 2 exp(-2t - n t^2), about sqrt(pi/n), and it goes to 0.
Random states for n = 8, 12, 16, 20, 24, 28 (`out/close45.txt`): mean number of steps in units of 2^(3n/4) 0.23, 0.15, 0.16, 0.18, 0.11, 0.12, by this count 0.22, 0.19, 0.17, 0.16, 0.15, 0.14; share with a halving 0.56, 0.67, 0.60, 0.20, 0.40, 0.10, by this count 0.44, 0.38, 0.34, 0.31, 0.29, 0.27 (it varies strongly from ring to ring).
The conclusion of the sentence stays and becomes stronger: the probability that both orbits end on {**0**, **1**} would fall faster than geometrically in k.
*Proposed:* "each halving at the period p would have a probability of about sqrt(pi/p), because an orbit repeats itself as soon as it meets a rotation of an earlier state", and "faster than geometrically"; or leave the bracket out.

**Q7. IMPRECISION.** Section 6. (i) Line 148, last part ("of the states made of them only those of Lemma 2 are periodic"): the script tests only that 01 and 0001 do not return after six steps. It is true, because they become constant; `proposals.diff` tests that. (ii) Line 142, "The rule enters by its number": `orbit45.c` steps with formula (1) and compares it with
the number on 100 000 random states for each n. (iii) The exact statement on halving is tested in `test_45.py` for all states with n = 4..14, but the table does not say so. *Proposed:* one more row for (iii); "in `orbit45.c` by formula (1), which is compared with it".

**Q8. IMPRECISION.** Line 161: for arXiv:2509.07797v2 it is not said whether Section 3.3.1 was read or only seen in a search excerpt; for the other source it is said. *Proposed:* add it. (I did not search. The statement itself is right: if F x = x, a one has a zero before it, and a zero has two different neighbours, so x consists of blocks 100.)

**Q9. WORDING.** Line 22 ("one of the four cycles of period 3") and line 168 ("a cycle of period 3"): three of the four cycles are fixed points; the period meant is the spatial one. *Proposed:* "cycles whose states have period 3", as in line 20.

*Remark, not a finding: n = 64.* Line 134 gives the length of the orbits as the reason why n = 64 was not computed. The whole orbit is not needed. If an orbit meets a rotation of an earlier state that is not constant, it never becomes constant, and it is enough to look for this at the states that vanish on one parity class (about one step in 2^31 at n = 64).
`close45.c` does this. It closes both orbits after 154 and 542 steps at n = 16, after 4.0 and 2.6 million steps at n = 32, after 238 and 123 million at n = 40. By the count in Q6 one can expect about 2^48/8, that is 3 * 10^13 steps, at n = 64. My program needs 3 to 4 ns for a step, so this is one to one and a half days for each of
the two states on one core. It is an estimate by a heuristic, not a promise. If one of the two orbits closes in this way, k* = 0 at n = 64 by Theorem 1(b). I have not started this run.

## 2. Line by line

| place | result | notes |
|---|---|---|
| (1), (2) | correct | the eight values of f; the first cell of a run of zeros has the code 100, the last one 001, a single one 101 |
| codes and blocks | correct | also if the ring has one block only |
| A, B | correct | 110 -> 101 moves the zero by one cell, so B is one cycle of length 3 |
| Lemma 2, v = 001, 100 | correct | the run in F x also if the ring has only one block 110: then n = 2j + 3, and the run has 2j + 2 ones; "a <= 2" is used for F x and was shown for all states of C |
| v = 011, 110 | correct | 1000 -> 1010 contains a block 10, excluded by "b is 2 or 3" for F x |
| v = 010 | correct | the case v = 001 needs all b = 1 in every state of C, which is what was shown |
| v = 101 | correct | a + 1 zeros in F x, and all b = 2 there |
| v = 000 | correct | "a run of ones that is followed by two zeros has length 1" is used for F x; the block before is 100, because of the four images only that of 100 ends with 0; the same block if the ring has only one |
| v = 111 | correct | (3) holds in every state of C, so it may be used for F x; of the seven images only that of 110 ends with 1; the step for 110000 uses "a block 110 gives all blocks 110" for F x, where it was shown for every state of C; at the end only 100 and 1100 are left, both images end with 0, and 1000 in F x was excluded before |
| (4), the table | correct | |
| Lemma 3(a) | correct | s_k = Phi(s_(k+1)), so s_0 returns after n/p steps and lies on a cycle of Phi; for z not constant p >= 2 and T_1 T_0 are two neighbouring factors after the numbering is chosen; a map whose image has two elements has no cycle of length 3 or 4 |
| Lemma 3(b) | correct | in both cases one fixed point attracts all four pairs, so every power has one fixed point; the states of period 3 are exactly those of A and B |
| single flips | correct | y = y' gives x + x' = e_0 + e_p; two different states of A, or of B, differ in 2n/3 cells |
| Theorem 1(a) | correct | y is not on a cycle in A or B, because p(y) = n; the period on C' is n/2^j, which is not 1; and not 3 with C' in A or B by Lemma 3(b), also for n = 3 * 2^j; C' has all codes and C has not, so they are different, as Lemma 2.3 needs |
| Theorem 1(b) | correct | S = {{**0**, **1**}} is a union of closed classes, so it is one, and no edge leaves it; k_v >= 1 for the six codes by Lemma 2.2, and k_v <= 1 by the flips e_0 and **1** + e_0 |
| the other rules | correct | 101, 75, 89; e_0 and **1** + e_0 change places under the complement |
| n = 3 | correct | five cycles, all selected |
| Section 5: collisions, halving | correct | Q3. If p(F x) = p(x)/2, then x and its rotation by p(x)/2 are two states with the same image; p(x)/2 odd is possible only for the alternating states |
| "ends on {**0**, **1**} iff it meets such a state k times" | correct | p(e_0) = 2^k |

## 3. What is used from the paper

The labels exist and carry the numbers that the document gives (counted in the source).

| result | says what is used? | hypotheses |
|---|---|---|
| 2.2 `lem:kzero` | yes, both parts | n >= 3, any rule |
| 2.3 `lem:edge` | yes, for two different cycles | n >= 3, any rule |
| 2.8 `thm:A`, first sentence | yes; that S is not empty is clear | n >= 3, any rule |
| 3.6 `154:lem:collisions` | yes, for the mirror image with the complement of the output, which changes neither the pairs with the same image nor (for even n) the two parity classes | n >= 3; only in Section 5 (Q5) |

## 4. Own computations (`verify_45/`)

*Order.* I read the document twice and the parts of the paper named above, and wrote and ran `states45.c`, `graph45.c` (to n = 30), `lemma45.py`, `orbit45v.c`, `kv45.c`, `cases45.py` and `flips45.c` before I opened the author's scripts and outputs at 03:22. Q1 was found before that. Written after: `compare45.py`, `mutate45.py`, `close45.c`, `same45.c` (its content was run at 03:16).
The rule enters by its number; `close45.c` steps with formula (1) and compares it with the number on a million states for each n.

| what | range | result | file in `out/` |
|---|---|---|---|
| **Lemma 2 for all n at once**: words of 7 cells (9 for v = 111) in which v does not occur in x, F x, ... | every n | the graphs have only simple circuits, with the words 0, 1, 01, 001, 011, 0001; those on a cycle of F without v are 0, 1, 001, 011, as in Lemma 2 | `lemma45.txt` (A) |
| **Lemma 3(a) for all n at once**: all products of T_0 and T_1 | every n | 20 maps, none with a cycle longer than 2 | `lemma45.txt` (B) |
| the table of T, the three products, the images of blocks, rule numbers, read from the text | - | all right | `lemma45.txt` (B), (C) |
| the inside of the six cases: which blocks are left if x, F x, F^2 x, ... avoid v | all states, n = 3..16 | exactly the lists of the text; no violation of any step | `cases45.txt` |
| (1), (2), codes and blocks, Lemma 3(a), all pairs of states with the same image, the condition for halving in both directions, Lemma 3(b), p(x + e_0) = n | all states, n = 3..22 | 0 failures | `states45.txt` |
| all cycles, their codes, the one-flip graph | n = 3..26, 28, 30; modulo rotation n = 27..30, so also n = 29 | the cycles that lack a code are those of Lemma 2; one closed class for every n (at n = 27 and 29 because {**0**, **1**}, which every rotation fixes, is in it); it has a cycle with all codes except at n = 4 and 8 (and 3) | `graph45.txt`, `graph45_full.txt` |
| where the orbits of x + e_0 end, for x = **0**, **1** and all six states of A and B (Section 4) | n = 4..30 | never on A, B or {**0**, **1**} unless n is a power of two; period n/2^j; the period does fall on the way, for example to 6 at n = 12 and 24 | `flips45.txt` |
| k_v from the definitions; tested against the full matrix (n <= 7) and the stationary law (n <= 9) | n = 3..16; rules 101, 75, 89: n = 3..11 | k* = 1 at n = 4 and 8 with k_000 = k_111 = 0, the six others 1; otherwise 0 | `kv45.txt` |
| both seeds, own cycle finding | n = 4, 8, 16, 32 and 12, 20, 24, 28, 36 | the numbers of Section 5; Q1 | `orbit45v.txt`, `same45.txt` |
| orbits up to rotation, random states | n <= 44 | Q6 and the remark on n = 64 | `close45.txt` |

n = 29, which the paper lists as not computed: 2342 cycles, all in one closed class, all but {**0**, **1**} with all eight codes.

## 5. The author's scripts, outputs and tests

`run_all.sh` in a copy of the commit: both files of `out/` are reproduced byte for byte, in 7 seconds. The 11 tests pass. `out/compare45.txt`: the author's numbers and mine agree wherever both exist (cycles, cycles that lack a code, states without a preimage, closed classes, lengths and steps of all 18 orbits, the graphs of 15 December, `mechanisms.csv`).

Do they test what the table in Section 6 says?

| row | answer |
|---|---|
| (1) and (2); Lemma 2 on all cycles | yes |
| Lemma 2 for all n | yes, except the half sentence on "periodic" (Q7) |
| Lemma 3(a) and the number of preimages; Lemma 3(b) and p(x + e_0) = n | yes; the preimages also by the pairs of (4) |
| Theorem 1(a), the whole graph; the graphs of 15 December | yes |
| the orbits of Section 5 | lengths and steps yes; "the same cycle" no (Q1) |

Mutations (`out/mutate45.txt`): 22 changes of the document, the scripts, the test and an output; 18 are noticed. One of these 18 is the true statement for n = 32, which the test rejects (Q1). Of the four that are not noticed one is the same statement in other words (halving without the alternating states, see Q3); three are sentences of the document that the tests do not read
(the wording of Lemma 2, the condition for halving, the numbers of Section 7). For all three the tests have their own copy, and it is right.

With `proposals.diff` (Q1, Q7) all programs and tests pass, `rule45.txt` stays the same, and `orbit45.txt` gets one more line for each n.

## 6. Numbers and claims in the text

* k* = 1 at n = 4, 8 and k* = 0 at n = 16 and 32: right; n = 32 follows from Theorem 1(b) and either of the two orbits.
* 14 and 18 steps at n = 8; 976, 81, 469 at n = 16; 26 636 800, 2 205 592, 865 183 at n = 32: right.
* "between 10^7 and 2 * 10^8 states" for n = 32 and 36: right (2.9, 2.8, 13.6 and 13.6 times 10^7).
* 4409 of 4411 and 23525 of 23528: right (Q4).
* the circles 0, 1, 01, 001, 011, 0001 in Section 6: the same as mine.

## 7. Not checked

* The two web searches and the two sources they gave (Q8). I used no network.
* n = 2^k from 64 on.
* The programs of `proofs_open_c/`; only their results for rule 45 were compared.
* The author and I are both Claude, in separate sessions, so a common blind spot is possible. Against one speak the computations that do not follow the proof: Lemma 2 and Lemma 3(a) for all n, and the one-flip graph.

## 8. Files

`verify_45/`: `r45.h` (F, codes, period), `states45.c`, `graph45.c`, `lemma45.py`, `cases45.py`, `flips45.c`, `kv45.c`, `kv_small.py`, `orbit45v.c`, `same45.c`, `close45.c`, `compare45.py`, `mutate45.py`, `proposals.diff` (the changes proposed in Q1 and Q7; it applies to commit 9fd8344), `run_verify.sh` (writes `out/` again, in 6 minutes).
`graph45.c`, `kv45.c` and `kv_small.py` are built on my programs for rules 26 and 73. All files of `out/` are from one run of `run_verify.sh`, except `graph45_full.txt`, which was added to it afterwards and written by a separate run.

Claude
