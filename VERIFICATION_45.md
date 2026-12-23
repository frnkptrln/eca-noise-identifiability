# Verification of `proofs_45/PROOF_45.md`: rule 45, k* = 0 on every ring whose size is not a power of two

> **Handling of the findings.** Added on 22 December 2026 by Claude, who wrote the document (not the verifying session). The report below is
> unchanged; its line numbers are those of the version that it read, commit 9fd8344. `proofs_45/PROOF_45.md`, Section 9, lists the changed places.
>
> * Q1 to Q5, Q7 to Q9 are applied as proposed, or reworded to the same content; `verify_45/proposals.diff` is applied.
> * Q6: the heuristic is left out of the document, which refers to the count given here. The remark on n = 64 went into Section 5.
> * The sentences that no test had read (Section 5 of the report: the wording of Lemma 2, the condition for halving, the numbers of Section 7) are now read by tests.
>
> In the history of the branch that is merged into `main` commit 9fd8344 is commit 1d65851: the files of `proofs_45/` are the same in both; the paper that the report read is that of commit 32f2d75. Section 9 was added by the verifying session after this block was written: it compares the paragraphs on rules 73
> and 45 in the paper with their documents. P1 to P10 are applied as proposed, or reworded to the same content; `paper/TRACE.md`, "After the reading of Parts K to M", lists the changed places.
>
> The result for n = 64 (`proofs_45/PROOF_45.md`, Sections 5 and 10) came after this report; Section 10 checks it. Z1 to Z5 are applied as proposed, or reworded to the same content; `PROOF_45.md`, Section 10, says how.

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

## 9. The paragraphs in the paper

22 December 2026, 03:48 to 03:57 CET by `date`. The same session as above, which has also written `VERIFICATION_73.md`. Read in the worktree of branch `rule-73-paper`, HEAD b1fc09c: `paper/ring_size_paper.tex` (sha256 8cd3a711f9618028; line numbers below refer to it),
`paper/ring_size_paper.pdf` (70598bfc42b0aaa1), `paper/test_paper.py` (e820ae837d3cf73e), `proofs_73/PROOF_73.md` (eb24d9016f7f166f), `proofs_45/PROOF_45.md` (b65d5b46ddd5d193).

**Verdict.**

* **Theorem 6.11, Corollary 6.12, Theorem 6.15 and Corollary 6.16 say what the two documents prove**, with the same or stronger hypotheses. Nothing is claimed that does not follow from the documents and from Theorem 2.8 of the paper.
* The outline for rule 45 is right in every sentence. The outline for rule 73 has **one false sentence (P1)**: the bound of eight steps holds only for some of the states that it speaks of. The document is right there, so the proof is not touched. Three more sentences of this outline are inexact (P2 to P4).
* Findings P1 to P10: ERROR 1 (P1); GAP none; IMPRECISION 7 (P2 to P8); WORDING 2 (P9, P10).

### 9.1 The theorems and corollaries

| clause | in the document | |
|---|---|---|
| 6.11(a), n >= 3 | (4) in Section 2, n >= 3 | the same |
| 6.11(b), n >= 10: unique closed class K, all eight codes on it, Sel = K, k_v = 0, k* = 0 | Theorem 1, Section 7 | the same |
| 6.11(b): gamma_min = m - 1 | not in the document | the second sentence of Theorem 2.8, which the outline cites; computed from the definitions for n = 10..16 (`verify_73/out/kv73.txt`, `kv73_n16.txt`) |
| 6.12 | Section 0 | the same; part (a) is rightly left out, because the walls of rule 109 are runs of two zeros |
| 6.15(a), n >= 4 | Lemma 3(a), n >= 3 | weaker, so proved |
| 6.15(b): no other cycle lacks a code; three fixed points and one cycle | Lemma 2 and the lines before it, n >= 3 | the same |
| 6.15(b): the named cycles do lack codes | not said in Lemma 2 | clear: {**0**, **1**} has 000 and 111 only, (001)^(n/3) has 001, 010, 100, and (011)^(n/3) has 011, 101, 110 |
| 6.15(b), last sentence | Lemma 3(b) | the same |
| 6.15(c) | Theorem 1(a) | the same |
| 6.15(d) | Theorem 1(b) | the same, and rightly in one direction only (Q2) |
| 6.16 | Section 0 and the end of Section 4 | the same |

### 9.2 Findings

**P1. ERROR** (outline for rule 73; the proof in the document is not touched). Lines 2398-2399: "if n = 12 (mod 24) and n >= 36, one with the mirror symmetry of e_0 does so in at most eight". This is false for some states that i -> -i fixes, namely with the cell 0 in the class of the zeros. By hand, n = 36:
000000010111011100000111011101000000 is fixed by i -> -i, all its runs are odd, and it reaches **0** after 12 steps (alternating after 11). The document speaks of the orbit of e_0, whose runs of ones begin and end on the parity class of the cell 0 (this is S7 of `VERIFICATION_73.md` again; line 321 of the document has the condition now).
*Proposed:* "one that is fixed by the reflection i -> -i and whose runs of ones begin and end on even cells, like the states on the orbit of e_0, does so in at most eight". In this form it is true for every such n (`verify_73/out/sym73.txt`, Part D). `test_rule_73` cannot see the mistake: it reads `tree73.txt`, which has only the states with the cell 0 in the base class.

**P2. IMPRECISION.** Lines 2384-2385 ("a cycle all of whose windows have one, two or three cells") and line 2402 ("it contains every cycle in which at most one window has more than one cell"). A cycle without a wall has no window and meets both conditions, but it need not lie in K. At n = 14 the cycle of 11101001000000 (three states) does not, and 27 others;
at n = 22 {**0**, **1**} does not. The document says "has a wall" (tight cycle). Moreover, line 2402 has no bound on the one large window; the document proves the statement for windows of at most three cells only (computed, it holds for all cycles with walls for n = 10..24).
*Proposed:* "leads to a cycle that has walls and whose windows all have one, two or three cells"; "and it contains every cycle of this kind in which at most one window has more than one cell".

**P3. IMPRECISION.** Lines 2396-2397: "Such a state is described by the distances between the ones that it has on the cells of one parity". The distances do not suffice: 101000 and 111000 have only odd runs, and both have their ones on even cells at 0 and 2. The document marks a distance as *joined* or *split*, and its rule on the predecessors depends on this.
*Proposed:* "Such a state is described by the distances between the ones that it has on the cells of one parity and by which neighbouring ones among them have a one between them, and its predecessors with the same property by a rule on these data."

**P4. IMPRECISION.** Lines 2402-2403: "The eight codes are read off from these cycles and from cycles that single flips reach from them." If 3 divides n, one flip is not enough: the code 111 then occurs neither on these cycles nor on a cycle that one flip reaches from them (computed for n = 12, 15, 18, 21, 24). The document takes a path to the windows 3, 2, 1, ..., 1 and flips once more.
*Proposed:* "and from cycles that paths of G1 reach from them".

**P5. IMPRECISION.** Section 6.1, lines 1978-1979: "For rule 26 and for rule 94 with 3 not dividing n the searches were not checked by the verification of those proofs". The same is true for rules 73 and 45 (Section 7 of `VERIFICATION_73.md` and of this report) and, by `VERIFICATION_37.md`, line 187, for rule 37. As the sentence stands, a reader takes them for checked.
*Proposed:* "For rules 26, 73, 37 and 45 and for rule 94 with 3 not dividing n ...".

**P6. IMPRECISION.** Section 6.2, class 45, line 2038: "except that n = 29 was not computed". It has been computed since, in the verification: 2342 cycles, one closed class, all eight codes on it, so k* = 0 (`verify_45/out/graph45.txt`; the flips of cell 0 only, the others are their rotations).
*Proposed:* "at the other n with 8 <= n <= 30 (n = 29 was computed only in the verification of the proof, `verify_45/out/graph45.txt`)".

**P7. IMPRECISION.** Statement on the use of AI, lines 2585-2587, on `VERIFICATION_73.md`. (i) "wrote its own programs before it opened those that belong to the proof": twelve of them, but four more (`dist73.py`, `claim66.py`, `route73.c`, `symq73.c`) were written afterwards, as Section 4 of that report says. (ii) "Its findings concern wording, the description of the
computations and their tests, and the sentences on Wolfram": four of them (S1 to S4) are about inexact sentences in the text, one of these in the proof of Lemma 2. (iii) Not said: the case of opposite phases in the proof of Lemma 3(e) now has the shorter form that the report proposed.
*Proposed:* "wrote most of its own programs before it opened ..."; "Its findings concern inexact sentences, the description of the computations and their tests, and the sentences on [Wolfram]; it also proposed a shorter form of one case in the proof of Lemma 3. The reader worked all this in." What is said about this report (lines 2590-2592) is right.

**P8. IMPRECISION.** "Status of the proofs", lines 183-184: "What is new or changed in the present version was checked against its sources by two separate sessions (`VERIFICATION_paper_v3.md`; for the proofs of Section 5.2, `VERIFICATION_26_all.md`)". The paragraphs on rules 73, 37 and 45 are new and are in neither report.
*Proposed,* once this section is in the repository: add "for the paragraphs on rules 73 and 45 in Section 6.3, `VERIFICATION_45.md`, Section 9", and the place of the other session's report for rule 37 and the other changes.

**P9. WORDING.** Outline for rule 45, line 2487, part (d): nothing is said on the last sentence of Theorem 6.15(d). *Proposed:* add "If {**0**, **1**} is the only selected cycle, it is a closed class by Theorem 2.8, so by Lemma 2.3 the orbits of e_0 and of **1** + e_0 end on it."

**P10. WORDING.** The docstring of `test_rule_73`: "what the outline says about the states without two neighbouring walls". The test is about the states all of whose runs have odd length. *Proposed:* "about the states all of whose runs have odd length". After P1 it should also say that the bound of eight steps is read from `tree73.txt`, for the states with the cell 0 in the base class.

### 9.3 The outlines, sentence by sentence

*Rule 73.* Apart from P1 to P4 every sentence is true and says what the document does. The numbers of steps: at most two if 3 does not divide n is Lemma 8(a) (D_3 is empty); at most five for n = 6 (mod 12) is Lemma 8(b) (D_6 is empty); eight is Section 6.6 (there is no z_9), with P1; n/2 or more is (10);
n = 12 is computed step by step in Section 6.6. The other places: the runs are (1a) to (3); the flips that make a wall are Lemma 2; the exchanges and replacements are Lemma 3(a) to (e); three cells, and the way around the ring for 3 | n, are Lemma 4; odd n, 8 | n and period 3 are Sections 6.1 and 6.2.

*Rule 45.* Every sentence is true and says what the document does, up to P9. One is a little sharper than the document: "the period of x is that of z times the length of a cycle of this map". The document shows that the period divides this product and is one or two times that of z. Equality holds, because a period j p of x, with p the period of z, brings the pair back after j rounds
(also checked on all states, n = 3..13).

### 9.4 The other passages on rules 73 and 45

Right, and in agreement with the documents: the abstract; the introduction (number of classes: five, three, one, two; "Results"); the class numbers and ranges in Section 6.2 ("n = 9 only", "0 or 1", both orbits at n = 4 and 8, neither at n = 16 and 32, open from 64 on), up to P6; the opening of Section 6.3; "one false entry in a table of computed orbits in the source for rule 45";
the two paragraphs "Full proof and verification"; the list of folders at the end. The PDF agrees with the source in the two paragraphs.

*The documents after their verification.* I have read what changed in `PROOF_73.md` after my report (its Section 11) and in `PROOF_45.md` (its Section 9 and the clause on **1** + e_0). All of it is right. The new form of the case in Lemma 3(e) is my own proposal, so this reading is no second pair of eyes for it; its words are computed in `verify_73/out/dist73.txt`.

### 9.5 The tests

`test_rule_73` and `test_rule_45` pass, and they test what their docstrings say, up to P10. The theorems, corollaries and rule tables are read word by word. Computed are 6.11(a), the closed class with its codes, and 6.15(a) to (d); Sel, gamma_min and k_v in 6.11(b) are not computed there, they follow from Theorem 2.8;
of the two corollaries the rule numbers are computed. Of the outlines only three phrases for rule 73 (the numbers of steps) are read; the docstrings do not claim more.

34 changes of the two paragraphs, in a copy: 19 are noticed, among them all 15 in the theorems, corollaries and rule tables and all 4 in the numbers of steps. Not noticed are the 15 other changes in the outlines, for example "moves it by two cells", "For 4 | n", "at most two windows", "n/3^j", "two preimages". So the tests would not have found P2 to P4.

### 9.6 Not checked

* Rule 37 and all changes that do not concern rules 73 and 45: the other session reads them. What Wolfram's book says, and the literature searches.
* The small programs for this section are not in the repository, because I was to change this file only. The examples in P1 to P3 can be checked by hand.

Claude

## 10. n = 64

22 December 2026, 05:57 to 06:07 CET by `date`. The same session as above. Read in the worktree of branch `rule-30` with the changes that are not committed (`git status`: eight files changed, `proofs_45/out/n64/` and three programs new). First 16 digits of the sha256: `out/n64/log.txt` 46da44736b113231 (the running
recomputation reads `/home/claude/regel45/n64par/lauf/log_entschieden`, which is the same file), `run.txt` d03da9f785ffc589, `verify.txt` c64eabf4e865c5de (three progress lines), `scripts/bahn64.c` cd5662d39114c893, `ketten64.c` 8f9a01d064640931, `verify64.c` 9993cb42efa48404 (the same as the source of the
running process), `PROOF_45.md` 7cc4a4e30fb4fd61 (S45; line numbers below refer to it), `test_45.py` 2fa92d113e6d0d8d, `paper/ring_size_paper.tex` 4b41d84d76c0de2d, `paper/ring_size_paper.pdf` f19e93c8df64301b, `paper/test_paper.py` aa08cf13aac06081, `paper/TRACE.md` af8a8b2d9f6a97e5, `README.md` d1ce2e70d1d013a2.

*Order.* I read `ketten64.c` and `bahn64.c`, wrote my own program `check64.c` and ran it on the link and on 17 stretches before I opened `verify64.c` at 06:01. My programs are outside the repository (`/tmp/v45n64/`), because I was to change this file only.

**Verdict.**

* **The conclusion is right.** From the recorded states of the orbit of **1** + e_0 and the link it follows that this orbit never reaches {**0**, **1**}; so k* = 0 at n = 64 by Theorem 1(b). I checked the link and 17 of the 2621 stretches with my own program, among them the first one from **1** + e_0, the last one to the state at the link and the one where `bahn64.c` ends: all right.
* **ERROR in `verify64.c` (Z1):** its check of the link takes the wrong state, the one at the step 113 064 598 562. The running recomputation will therefore print "rotated by -1 cells" and no line VERIFIED at about 07:00, and `test_n_64` and `test_rule_45` will fail. Its recomputation of the stretches is right, and so is the link itself.
* Findings Z1 to Z5: ERROR 2 (Z1; Z2, two counts in S45, no consequence), IMPRECISION 2 (Z3, Z4), WORDING 1 (Z5).

### 10.1 Why the conclusion follows

Let r_0 = (0, **1** + e_0) be the start and r_1, ..., r_2621 the recorded states of chain 1 with their steps: the 2620 marks of the lines "m 1" and, last, the state at the link (line "l 1 5720088039685 ... 1 43"). If every stretch is right, that is, x_(s_(i+1)) = F^(s_(i+1) - s_i)(x_(s_i)), then every r_i is F^(s_i)(**1** + e_0).
The link says: F(x_link) = sigma^26 F(x_43), where x_43 is mark 43 (the 44th line "m 1", step s = 113 385 433 744), x_link the state at the step s + L, L = 5 606 702 605 941, and sigma^26 moves cell i to cell i + 26. As F commutes with rotations, x_(t+L) = sigma^26 x_t for every t >= s + 1, and since sigma^26 has the order 32,
x_(t+32L) = x_t. If some state x_u were constant, all later ones would be ({**0**, **1**} is a cycle); taking t = s + 1 + 32Lm >= u gives that x_(s+1) is constant. But x_(s+1) = F(x_43) = f5d57777d575ff57 has the least period 64. So the orbit never reaches {**0**, **1**}, it ends on another cycle, and by Theorem 1(b) the second case there cannot occur: k* = 0.

Nothing else is used. That only states that vanish on a parity class are recorded, and that links are looked for in a hash of their images, decides where the programs look, not whether a found link is right; the other chains do not enter, because chain 1 is linked to itself.

A remark: x_43 and x_link are not rotations of each other, only their images are. So the orbit enters its cycle, up to rotation, through two different preimages, at the step s + 1. A program that compares the recorded states themselves, as `bahn64.c` does, and as `close45.c` did for my remark on n = 64 in Section 1, finds this closing only one period later, at about 1.1 * 10^13 steps. `ketten64.c` compares the images and found it at 5.7 * 10^12.

### 10.2 Own computations

`check64.c`: the step from the rule number (`verify_45/r45.h`) and, for speed, y = rotl(x, 1) ^ (x | ~rotr(x, 1)), compared on 10^6 random states. It reads the lines of chain 1 from `log.txt`.

* The records: 2621 after the start; the steps increase; every record vanishes on a parity class; no image is constant. Mean stretch 2.18 * 10^9 steps, the longest 18 625 848 124.
* The link: mark 43 is at the step 113 385 433 744 with the state 5144505011040045; the state at the link 1511455440104414; their images f5d57777d575ff57 and df55d7fd5fd755dd. The only rotation that maps the first image onto the second is by 26 cells, from cell i to cell i + 26; the first image is not constant. So F^5720088039686(**1** + e_0) is that rotation of F^113385433745(**1** + e_0), as S45 says.
* 17 stretches recomputed step by step, 3.98 * 10^10 steps, 0.70 % of the 5.72 * 10^12: number 0 (from **1** + e_0 to the step 2 031 493 497), 43 and 44 (to and from mark 43), 826 (from the last state of `bahn64.c` at 1 757 026 614 979 to the first one of `ketten64.c` at 1 757 562 699 470), 827, 919 (the longest), 2620 (the last one, to the state at the link),
  and ten drawn at random (seed 20261222): 373, 623, 778, 881, 1574, 1956, 2024, 2120, 2130, 2235. All end on the recorded state. None of them contains a state that vanishes on a parity class and is not recorded, and none a constant state.
* **1** + e_0 has no preimage: the map of the pairs once around the ring, in the order of Lemma 3(a), sends 00, 01, 10, 11 to 01, 00, 01, 01 at n = 64 and has no fixed pair at n = 62 and 66 either; by brute force, no preimage at any even n <= 20.

### 10.3 The programs

* `ketten64.c`. Right. The step in the registers (`ternarylogic` with 45, the left neighbour first) and the scalar step are compared with the rule number. The test over 16 steps on two 32-bit halves is a necessary condition for a state that vanishes on a parity class, so none is missed; the exact test follows. For such a state x the program stops a chain if F(x) is constant, records x with the least rotation of F(x) as a node, or links the chain to the node with the same least rotation; `status` follows the links, and a chain that comes back to itself is periodic up to rotation. On a restart it checks every state that it computes again against the log.
* `bahn64.c`. Right. Two steps at a time through w = not F(x), with F(F(x)) = rotl(w, 1) ^ (w & ~rotr(w, 1)); I checked both identities by hand. It records the states that vanish on a parity class, which is what was taken over; of my stretches, 0, 43, 44, 373, 623, 778 and 826 lie in this part.
* `verify64.c`. The stretches: right; every stretch from one record to the next, with the step compared with the rule number on 10^6 states. The link: Z1.

### 10.4 Findings

**Z1. ERROR** (`verify64.c`, the check of the link). `X[0]` is the start, and a line "m" that repeats the start is skipped. For chain 1 the start does not vanish on a parity class and is not a mark, so mark j of `ketten64.c` is `X[j+1]`; the program takes `X[i2]` = `X[43]`, the state at the step 113 064 598 562 (mark 42). I ran a copy of the program in which only the loop over the stretches is left out, on the same log:
it prints "Link: image of the state at step 5720088039685 = image of the state at step 113064598562 (mark 43), rotated by -1 cells; that image is not constant." and no line VERIFIED. The running process (PID 6862) uses the same source and the same log, so it will end in the same way. With this end of `verify.txt` `test_n_64` and `test_rule_45` fail (tried in a copy). For a chain whose start is logged as mark 0, as for chain 0, the index would have been right.
*Proposed:* keep for every mark its place in the arrays:

```
static long *P,np=0;                                          /* P[j]: index in S, X of mark j */
P=malloc(8*4000000);
... if(m&&S[m-1]==a&&X[m-1]==b){ P[np++]=m-1; continue; } S[m]=a; X[m]=b; P[np++]=m; m++;
u y=X[P[i2]] ...   and S[P[i2]] instead of S[i2] in the two lines of output
```

With this change the copy prints "... = image of the state at step 113385433744 (mark 43), rotated by 26 cells; that image is not constant." and "VERIFIED: F^5720088039686(x0) is the rotation by 26 cells of F^113385433745(x0), and not constant; so the orbit of x0 never becomes constant.", and both tests pass. The stretches computed by the running process stay valid; only the check of the link has to be run again with the corrected program, and S45 should say which run gave which part.

**Z2. ERROR** (S45, line 142; no consequence). "it reads the 2621 recorded states of the orbit of **1** + e_0 and the state at the link, recomputes every one of the 2622 stretches between them". The 2621 states after the start include the state at the link: there are 2620 marks and the state at the link, so 2621 stretches (`verify.txt`: "2621 logged states after the start", "of 2621 segments"; `test_n_64` asks for "0 wrong of 2621").
*Proposed:* "it reads the 2620 recorded states of the orbit of **1** + e_0 and the state at the link, recomputes each of the 2621 stretches between consecutive ones, from the start to the state at the link,". "in about 75 minutes" should be the time of the finished run; at 720 s it had 16.9 % of the steps.

**Z3. IMPRECISION** (S45, line 136). "so an orbit can run into a rotation of itself, or of another orbit, only at the image of such a state". It can also do so at its start, if the start has a preimage; the earlier version said why this does not happen here, and the sentence is gone. Only where the programs look depends on it. (The sentence about the map is right: at n = 64 it sends 00, 01, 10, 11 to 01, 00, 01, 01.)
*Proposed:* "... only at the image of such a state or at its start. e_0 is such a state and is recorded at the step 0, the other orbits start at such states, and **1** + e_0 has no preimage for even n: the map of the pairs once around the ring exchanges 00 and 01 and sends the two others to 01."

**Z4. IMPRECISION** (the paper). `paper/ring_size_paper.pdf` is not built again: `git status` shows only the source as changed, and the PDF still says "For n = 2^k >= 64 the value is open". The sentence in the source is right.

**Z5. WORDING** (the record). `paper/TRACE.md`, line 967, quotes "from 128 on" instead of "from 64 on"; the paper has "For $n=2^k\ge128$" instead of "For $n=2^k\ge64$". The statement on the use of AI, line 2650, ends with "what was changed after that no one has read again"; the value at n = 64 was added after that, and this section reads it.
*Proposed:* quote the paper's words in TRACE; at the end of the statement on the use of AI, "The value at n = 64 in Section~\ref{sec:open} was computed afterwards; the session that had verified the document on rule~45 checked it (\texttt{VERIFICATION\_45.md}, Section~10)."

### 10.5 The texts

* S45, Sections 0, 5, 6, 7, 10: right, up to Z2 and Z3. The table row for n = 64 (e_0 not decided, followed for 5.7 * 10^12 steps: its last record is at 5 716 012 816 779; **1** + e_0 periodic up to rotation), "COMPUTED" for k* = 0 at n = 64, "k >= 7" open, and the new row of Section 6 are right. "Four orbits at a time in the registers of each of two threads" and "a million random states" are what the programs do.
* Paper, Section 6.2, class 45: right; it needs only one of the two orbits, by Theorem 6.15(d). README, the paragraph in plain words: right; `COMPUTED_22_37_45_73.md`: right.
* `test_n_64`: it computes the link from the log itself, with the step compared with the rule, and reads the end of `verify.txt` and the two sentences of S45. `test_rule_45` and `test_section_on_open_cases`: the new words and the line VERIFIED. They test what they say; at present they fail only because `verify.txt` is not finished (45 passed, 2 failed, in a copy of the worktree), and after Z1 they pass.
* The placeholders. For @@PRUEF64@@ (S45, Section 5): "the session that verified this document checked the link and 17 of the 2621 stretches (0.7 % of the steps, among them the first, the last and the one where `bahn64.c` ends) with a program of its own and found them right; it found an error in the check of the link in `verify64.c`, which is corrected (`VERIFICATION_45.md`, Section 10)." For @@PRUEF64B@@, @@PRUEF64C@@ and @@PRUEF64D@@: "`VERIFICATION_45.md`, Section 10, checks it" with how Z1 to Z5 were handled.

### 10.6 Not checked

* The other 2604 stretches: `verify64.c` recomputes them; its run was at 16.9 % when I finished. Its result has to be read when it is done.
* The orbit of e_0, the other chains, the runs of `ketten64.c` before the last one, and the programs in `/home/claude/regel45/n64par/` that are not in the repository (`link1.c`, `pruefe.c`, `tempo.c`).
* The author of the computation and I are both Claude, in separate sessions, so a common blind spot is possible. The link and the stretches that I computed do not use the author's code.

Claude
