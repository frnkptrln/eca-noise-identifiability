# Verification of `proofs_30/PROOF_30.md`: rule 30, k* = 0 on every ring whose size is neither 3 * 2^k nor 5 * 2^k

> **Handling of the findings.** Added on 22 December 2026 by Claude, who wrote the document (not the verifying session). The report below is
> unchanged; its line numbers are those of the version that it read, commit bbb264d. `proofs_30/PROOF_30.md`, Section 9, lists the changed places.
>
> * V1 to V6 are applied as proposed, or reworded to the same content. For V5 the tests now read the row n = 10, "42 of 49", the three codes at n = 5, "4, 6 or 8" and the words of Theorem 1(b), (c); (5), (6) and (10) and the table of Section 6 are still read by no test.
> * The argument on single flips in the remarks has replaced the longer one of the document. The estimate for n = 80 went into Section 5.
>
> In the history of the branch that is merged into `main` commit bbb264d is commit 9bb639b: the files of `proofs_30/` are the same in both; the paper that the report read is that of commit b1fc09c.
>
> Section 9 was added by the verifying session after this block was written. Y1 to Y9 are applied as proposed, or reworded to the same content; `paper/TRACE.md`, Part N, lists the changed places.

Branch `rule-30`, 22 December 2026, 04:08 to 04:35 CET by `date`. Separate session; I have not written the proof. I committed nothing and changed no existing file. Own code and outputs: `verify_30/`.

Files read, with the first 16 digits of their sha256 (all as in commit bbb264d):

| file | sha256 | |
|---|---|---|
| `proofs_30/PROOF_30.md` | 7a792814d24eddd2 | the object; line numbers below refer to this version |
| `proofs_30/scripts/rule30.py`, `orbit30.c` | d7b74c3c68232278, 97dcb14575d9dbb8 | opened at 04:18, after my own derivation and programs (Section 4) |
| `proofs_30/out/rule30.txt`, `orbit30.txt`, `g1_30.txt`, `direct30.txt` | ba9f3287969b7fa3, 4a2a9ffea04b30ce, 847e793991847d52, 31a4eeaa876be4e7 | the same |
| `proofs_30/test_30.py`, `run_all.sh` | 02fe0810c15fef79, 882410dad5c3f541 | the same |
| `paper/ring_size_paper.tex` | 8cd3a711f9618028 | Section 2, Section 6.2 |

## 0. Result in brief

* **Theorem 1, (a), (b) and (c), is proved as the text stands**, given Lemmas 2.2 and 2.3 and Theorem 2.8 of the paper. I went through every step by hand and found no false step and no missing case. The computed part (d) is right.
* **ERROR: none. GAP: none.**
* **IMPRECISION: five (V1 to V5). WORDING: one (V6).** None touches the proof of Theorem 1.
* The request names one point that was wrong in an earlier draft: an edge of G1 can lead to the cycle of an alternating state (at n = 4 both are in the closed class). No such slip is left. The text denies such an edge only for flips y with p(y) = n (line 158), and in (b) and (c) only for edges that come from a cycle of K, whose flips all have p(y) = n (line 169). Line 27 speaks of orbits that enter such a cycle.
* The cases v = 101 and v = 000 of Lemma 2 are right, also if the ring has only one or two blocks. Lemma 2 is also decided for every n at once by a finite computation of my own that does not follow the proof. For Lemma 3 I went through all products of T_0 and T_1.
* Section 5: all 13 orbits for n = 48 computed with my own program; lengths, codes and the numbers of flips in the table are right. At n = 10, 12, 20 and 24 the whole one-flip graph gives k* = 0 as well.

| statement | verdict | finding |
|---|---|---|
| (1), (2), codes and blocks | correct | |
| alternating states, Q, w | correct | |
| Lemma 2, all six cases, (3) to (6) | correct | |
| (7), the table, Lemma 3(a), (b) | correct | |
| "Single flips": p(x + e_j) = n | correct | a shorter argument in the remarks |
| (8), (9), (10) | correct | |
| Theorem 1(a) | **correct, proved** | |
| Theorem 1(b), (c) | **correct, proved** | |
| Theorem 1(d), n = 3, 5, 6 | correct, computed | |
| the other rules | correct | V3 |
| Section 5, table | all numbers right | V1 |
| introduction, Section 7 | right in substance; two statements about sources are not exact | V2, V4 |
| Section 6, tests | what is claimed is computed | V5, V6 |

## 1. Findings

**V1. IMPRECISION.** Section 5, line 185, n = 10: "for the cells 0, 2 and 3 they end on a cycle of length 15 with all eight codes". They end on two different cycles: the flips at the cells 0 and 2 on one, the flip at the cell 3 on the other, which is the first one moved by one cell
(`out/orbit30v.txt`, `out/small30.txt`). Length, codes and cells are right. *Proposed:* "they end on cycles of length 15 with all eight codes", as in the other rows.

**V2. IMPRECISION.** Line 5: "at every n from 8 to 24 its index is 0, so it does not change with n in the range of the study." It is true, but no source is given, and the file on which Section 6.2 of the paper rests, `data/ring_size/mechanisms.csv` (n = 8..22), has no row for rule 30.
The values are in `data/fw_sweep.csv` (n = 4..20) and, for n = 21..24, in the new `out/g1_30.txt`. *Proposed:* "its index is 0 at every n from 8 to 20 by `data/fw_sweep.csv`, and up to n = 24 by `out/g1_30.txt`, so it is not one of the classes that change with n there."

**V3. IMPRECISION.** Lines 18 and 177, the other rules. For the complements, rules 135 and 149, not only Q and w have to be replaced: in (c) {**0**} becomes {**1**} and e_0 becomes **1** + e_0, and the codes 000, 010, 101 at n = 5 become 111, 101, 010. Line 177 does not say that the codes move along.
*Proposed* for line 18: "with the mirror images or complements of the states, cycles and codes named in it ({**1**} and **1** + e_0 for rules 135 and 149)"; for line 177: "..., and they map the codes to their mirror images and complements, so k_v goes over to the corresponding code and k* is the same."
(k_v from the definitions for all three rules, n = 3..11: `out/kv30.txt`, `out/compare30.txt`.)

**V4. IMPRECISION.** Line 218: "The two searches for rule 45 (`proofs_45/PROOF_45.md`, Section 7) named rule 30 as well". Of the two search texts quoted there only the first contains "rule 30". *Proposed:* "The first of the two searches for rule 45 (...) named rule 30 as well; what it gave on it is noted there."

**V5. IMPRECISION**, tests. `test_30.py`, lines 3-4: "the tables and the displayed words of the document are read from it and compared with the rule." This holds for the table of T, the kinds of blocks, the images of blocks and the rows n = 12, 20, 24, 40 and 48 of Section 5. It does not hold for the row n = 10 (the test has its own copy of the numbers),
nor for the table of Section 6. Nor do the tests read "rotation by eight cells" in Section 2, (5), (6), "4, 6 or 8 in twelve", (10), the wording of Theorem 1(b) and (c), the three codes at n = 5 and "42 of 49". I changed each of these places, and no test failed (`out/mutate30.txt`). All of them are right in the document.
*Proposed:* read the row n = 10, "42 of 49" and "the codes 000, 010 and 101" from the text, and name in the docstring what is read.

**V6. WORDING.** (i) `scripts/orbit30.c`, line 3, "the rule enters by its number": the program steps with formula (1) and compares it with the number on 100 000 random states; Section 6 says it right. (ii) Line 198, "(d) and the tables of Section 5 are computed": there is one table, and the values for n = 3, 5 and 6 below it are meant as well.
*Proposed:* "(d), with the table and the values of Section 5, is computed."

*Remarks, not findings.*

*Single flips.* A shorter argument gives more: **if p(x) < n, then p(x + e_j) = n for every cell j.** Let p = p(x), and suppose that y = x + e_j has a period q < n that divides n. Let x' be the rotation of x by q cells. Then x + x' = e_j + e_(j+q) has exactly two ones. But x + x' has the period p, so the number of its ones is a multiple of n/p >= 2.
So n/p = 2, the two ones are p cells apart, q = p, and x' = x, a contradiction. This covers every case of the paragraph except w at n = 12, where p(w) = n and the count 4, 6, 8 is needed; and it proves the first sentence of line 27 for every state with p(x) < n. (Computed for all states with p(x) < n, n = 3..24: `out/small30.txt`.)

*n = 80.* The whole orbit is not needed. If an orbit meets a rotation of an earlier state, all later states are rotations of states already seen, and periods and codes do not change under rotation; so it is decided where the orbit ends. `close30.c` looks for this at the states that contain a long run of zeros.
The orbits of Section 5 close in this way after at most 6.9 million steps at n = 40 and at most 326 million at n = 48, where the longest cycles have 132 million and 3.04 * 10^9 states. For random states the mean number of steps grows from 5.0 * 10^4 at n = 28 to 1.8 * 10^7 at n = 44 (300 to 24 states for each n).
Carried on at this rate it is about 10^13 steps at n = 80, and from the value at n = 48 about 4 * 10^13; (b) needs only one orbit that does not end on Q. This is a rough extrapolation that can be wrong by more than a factor of ten; I have not started such a run.

## 2. Line by line

| place | result | notes |
|---|---|---|
| (1), (2) | correct | 0 failures on all states, n = 3..20 |
| codes and blocks | correct | also if the ring has one block only |
| alternating states, Q, w | correct | 11100 -> 10011 is the rotation by three cells to the right, w goes to its rotation by eight cells to the right; 8 has the order 3 modulo 12, so four cycles of length 3; w has the least period 12 |
| Lemma 2, v = 001, 100; v = 011, 110 | correct | "all b = 1" (or "all a = 1") is used for F x and holds for every state of C |
| v = 010 | correct | b >= 2 is shown first, for every state; the run of a - 1 zeros in F x is a whole run, because 11 follows |
| v = 000 | correct | (3) is used for F x. The run 11 1 has exactly three ones, two zeros follow; no block 100, because its image alone has three ones and the next image adds one; if the ring has the block 100 only, F x = **1**, which C does not contain. B' = 110: the block of F x after 11100 begins where the image of the block after B' begins; every image has at least two cells, so this image begins with 11, and only that of 100 does. So B' = 11100, and going around the ring one comes back to B |
| v = 111 | correct | "no b = 2" is used for F x to exclude 110; the last step also if B' = B |
| v = 101: a = 2, b = 3, (4) | correct | (4) needs finitely many steps along C, all inside C |
| (5) | correct | a single one in a run of its own cannot touch the end of an image, so it is the middle one of the image of an S; every state of C is an image of a state of C |
| the three excluded neighbours, (6) | correct | lengths 2, 6 and 2, all even, against (4); (6): 2 + 1 = 3 after R; before a P stands an S, so 1 + 3 + 1 = 5; "S before an R or S" does not occur by the third point |
| S = 111110000 | correct | b = 4 is used for the S in F x; only an S is followed by a P, because (5) leaves R and S, and the second point excludes R |
| a >= 5, the end | correct | with one block: P gives F x = **1**, U and S are excluded by (5) and the third point, R gives n = 5 and Q; with two blocks: 111110000 100 at n = 12, or 11100 twice at n = 10 |
| (7), the table | correct | |
| Lemma 3(a) | correct | s_0 returns after n/p steps, so the s_k lie on a cycle of Phi; for z not constant p >= 2, and T_1 T_0 are two neighbouring factors after the numbering is chosen; Phi has at most two values |
| Lemma 3(b) | correct | T_0 T_1: 00 -> 11 -> 10 -> 10 and 01 -> 00, so every power has the one fixed point 10 |
| single flips | correct | n = 4: two alternating states differ in all 4 cells; n = 10: 2n/5 = 4; n = 12: 4, 6 or 8. Q at n = 5 is left out: there 2n/5 = 2, and the argument fails (the statement is true there, because 5 is a prime) |
| (8) | correct | y would be the alternating state itself, which has the period 2, but p(y) = n >= 4 |
| (9) | correct | t >= 1, because y is not constant; the state before **1** has the period 3 |
| (10) | correct | "another cycle": other than {**0**} |
| (a) | correct | C' is not C, because C' has all codes; that is what Lemma 2.3 needs; n = 4 included |
| (b), (c) | correct | the edge away from an alternating state comes from (8) as well; {**0**} is excluded in (b) by (9) and in (c) by the assumption; in (c) it does not matter whether some flips of w end on {**0**} |
| the other rules | correct | 86, 135, 149; V3 |

## 3. What is used from the paper

The labels exist and carry the numbers that the document gives.

| result | says what is used? | hypotheses |
|---|---|---|
| 2.2 `lem:kzero` | yes | n >= 3, any rule |
| 2.3 `lem:edge` | yes, for two different cycles | n >= 3, any rule |
| 2.8 `thm:A`, first sentence | yes; that the set of selected cycles is not empty is clear | n >= 3, any rule |

Section 6.2 of the paper does not name rule 30, as line 5 says.

## 4. Own computations (`verify_30/`)

*Order.* I read the document at 04:08 and wrote and ran `states30.c`, `graph30.c`, `lemma30.py`, `cases30.py`, `flips30.c`, `orbit30v.c` (also for n = 48), `kv30.c` and `kv_small.py` before I opened the author's scripts, outputs and tests at 04:18. V1 to V4 were found before that. Written after: `compare30.py`, `mutate30.py`, `close30.c`, `small30.py`.
Three mistakes of my own, corrected before 04:18: my list of expected cycles for v = 000 lacked the alternating states; in `cases30.py` one condition was too weak (b = 4 for the blocks S of F x); and the first version of `orbit30v.c` gave one short cycle several numbers. In the first two cases the text was right.
The rule enters by its number; `orbit30v.c` and `close30.c` step with formula (1) and compare it with the number on a million states for each n.

| what | range | result | file in `out/` |
|---|---|---|---|
| **Lemma 2 for all n at once**: words of 5, 7, 9 or 13 cells in which v does not occur in x, F x, ... | every n | the graphs have only simple circuits, with the words 0, 1, 01, 001, 00001, 00111, 000010011111; those on a cycle of F without v are 0, 01, 00111, 000010011111, as in Lemma 2 | `lemma30.txt` (A) |
| **Lemma 3 for all n at once**: all products of T_0 and T_1 with the factor T_1 T_0 | every n | 34 maps, none with a cycle longer than 2; the cycles of T_0, T_1 and T_0 T_1 | `lemma30.txt` (B) |
| the tables, the products, the images of blocks and the rule numbers, read from the text | - | all right | `lemma30.txt` (B), (C) |
| the inside of the six cases, each statement at the number of steps that it needs | all states, n = 3..16 | none false | `cases30.txt` |
| (5), the three excluded neighbours, (6) and the end of v = 101, under exactly the conditions used | all sequences of 1 to 5 blocks with a <= 7, b <= 6 | none false; the last statements are put to the test only 6 to 28 times, because so few sequences are left | `cases30.txt` |
| (1), (2), codes and blocks, Lemma 3, p(x + e_j) = n | all states, n = 3..20 | 0 failures | `states30.txt` |
| all cycles, their codes, the one-flip graph | n = 3..26 | the cycles that lack a code are those of Lemma 2; one closed class for every n; it has a cycle with all eight codes except at n = 3, 5, 6 | `graph30.txt` |
| where the orbits of all flips of **0**, the alternating states, Q (n >= 10) and w end | n = 4..32 | never on an alternating state; on {**0**} only at n = 6, on Q only at n = 5 and 10, on a cycle of w never | `flips30.txt` |
| (9): states with p = n whose orbit becomes constant within 400 steps | n = 4..16 | 234 states, all through a state of period 3 and then **1** | `small30.txt` |
| k_v from the definitions; tested against the full matrix (n <= 7) and the stationary law (n <= 9) | n = 3..16; rules 86, 135, 149: n = 3..11 | k* = 2 at n = 3, 1 at n = 5 and 6, otherwise 0; the k_v of Section 5 | `kv30.txt` |
| the orbits of Section 5, with the number of the cycle on which each ends | n = 10, 12, 20, 24, 40, 48 | the table of Section 5; V1. At n = 48 e_0 and the ten flips end on three different cycles of length 3 035 918 676, the cells 4 and 10 on one of length 185 040 | `orbit30v.txt`, `orbit48.txt` |
| the same orbits, up to rotation | n = 20, 24, 40, 48 | the remark on n = 80 | `close30.txt` |

## 5. The author's scripts, outputs and tests

In a copy, `rule30.txt`, `g1_30.txt`, `direct30.txt` and `orbit30.txt` without n = 48 are reproduced byte for byte, in 52 seconds. For n = 48 I did not run the author's program; mine gives the same lengths, periods and codes for all 13 orbits. The 14 tests pass.
`out/compare30.txt`: the author's numbers and mine agree wherever both exist (cycles, cycles that lack a code, numbers of preimages, closed classes, the circuits of the finite graphs, k_v, all orbits), and so does `data/fw_sweep.csv`.

Do they test what the table in Section 6 says?

| row | answer |
|---|---|
| (1) and (2); Lemma 2 on all cycles | yes |
| Lemma 2 for all n | yes, also that 1 and 001 become constant and 00001 a state of Q |
| Lemma 3 and the number of preimages | yes; the preimages also by the pairs of (7) |
| p(x + e_j) = n | yes; Q at n = 5 is left out, where it is true as well (5 is a prime) |
| Theorem 1, the whole graph; the older program | yes, for all closed classes |
| the orbits of Section 5 | lengths, periods and codes yes; whether two orbits end on the same cycle is not looked at (V1) |
| k_v and k* from the definitions | yes |

Mutations (`out/mutate30.txt`): 31 changes of the document, the scripts and the outputs; 19 are noticed. The 12 that are not noticed are all changes of the document (V5): 11 make it wrong, one makes (c) a statement that the document does not prove.

## 6. Numbers and claims in the text

* the lengths 15, 102, 3 420, 6 150, 59 742, 185 040, 19 211 080, 131 664 120 and 3 035 918 676, "ten" and "two" at n = 48, the cells at n = 10: right (V1).
* "a factor of 23" and "more than 10^14 states": right (23.06, and 8.6 * 10^14 at this rate); the text says that it is an extrapolation from two values.
* "42 of 49" at n = 24: right.
* n = 3, 5, 6: the numbers of cycles, the selected cycles and all k_v are right.
* the words of the circuits and the word lengths 7, 9, 13 in Section 6: the same circuits as mine; for 001, 011, 100 and 110 words of 5 cells are enough.

## 7. Not checked

* n = 3 * 2^k from 96 on and n = 5 * 2^k from 80 on; open, as the document says.
* The searches for rule 45 and the source on rule 30 that they gave. I used no network.
* The programs of `proofs_open_c/`; only their results for rule 30 were compared.
* The numbers of steps before the cycle in `orbit30.txt`; the document does not use them.
* The author and I are both Claude, in separate sessions, so a common blind spot is possible. Against one speak the computations that do not follow the proof: Lemma 2 for all n, Lemma 3 on all states with n <= 20, and the one-flip graph.

## 8. Files

`verify_30/`: `r30.h` (F, codes, period), `states30.c`, `graph30.c`, `lemma30.py`, `cases30.py`, `flips30.c`, `kv30.c`, `kv_small.py`, `orbit30v.c`, `close30.c`, `small30.py`, `compare30.py`, `mutate30.py`, `run_verify.sh` (the commands for all files of `out/`). The programs are built on mine for rules 45, 73 and 26.
The files of `out/` were written with these commands in several steps; `run_verify.sh` was not run as a whole in its last form.

Claude

## 9. The paper and the changes after this report

22 December 2026, 04:39 to 04:50 CET by `date`. The same session as above, which has also written `VERIFICATION_73.md` and `VERIFICATION_45.md`. Read in the worktree of branch `rule-30`: `git diff b1fc09c..HEAD` with HEAD d2217ed, for `paper/ring_size_paper.tex` (d603dbfa2f62b76c;
line numbers without a file name refer to it), `paper/test_paper.py` (c6933f03b0041dcb), `paper/TRACE.md` (d3b904f0daf7c8ef), `README.md` (b9f2b8c977bc4e9b), `.zenodo.json` (c5e108cdc36c32fd), `proofs_30/PROOF_30.md` (S30, 4f96850d3af2821d) with its scripts and tests, and the heads of the
reports V30, V37, V45 and `VERIFICATION_paper_v3.md`. Tests, build and deliberate changes in copies outside the repository.

**Verdict.**

* **Theorem 6.17 and Corollary 6.18 say what S30 proves**, for every n >= 4. The paragraph after them and the outline are right in every sentence, except one on this report (Y3).
* **P1 to P10 and X1 to X18:** every change is right and says what the finding asked for, except that one of the six phrases of X17 is still read by no test (Y7).
* **S30:** the changes after the report are right, except one sentence of the introduction (Y2) and one reference (Y8). The proof with the new paragraphs on single flips is complete.
* The 47 tests pass.
* Findings Y1 to Y9: ERROR 1 (Y2, a sentence that no proof uses), GAP 1 (Y4, a source), IMPRECISION 6 (Y1, Y3, Y5, Y6, Y7, Y9), WORDING 1 (Y8).

### 9.1 Theorem 6.17, Corollary 6.18 and the paragraph after them

| clause | in S30 | |
|---|---|---|
| 6.17(a), n >= 4 | Lemma 3(a), n >= 3 | contained in it; "period" is defined in the paragraph on rule 45 |
| 6.17(b): no other cycle lacks a code | Lemma 2, n >= 3 | the same |
| 6.17(b): the named cycles do lack codes | not said in Lemma 2 | clear: {**0**} has 000 only, a checkerboard state 010 and 101 only, (11100)^(n/5) lacks 000, 010 and 101, the rotations of (111110000100)^(n/12) lack 101 |
| 6.17(b): fixed points without another preimage; one cycle if 5 divides n, four if 12 does | Lemma 3(b), Section 2 | the same |
| 6.17(c) | Theorem 1(a) | the same |
| 6.18 | the sentence after Theorem 1 and the end of Section 4 | the same, rightly for (c) only |
| "one or two orbits that must not end on an exceptional cycle"; k* = 0 at n = 10, 20, 40, 12, 24, 48; k* at n = 3, 5, 6; open from 80 on | Theorem 1(b) to (d), Section 5 | the same |

### 9.2 Findings

**Y1. IMPRECISION.** Introduction, lines 107-108: "computed k* for the 13 classes of rules for which it depends on n whether k* = 0, for n = 8, ..., 22". The number 13 needs its range. In `data/fw_sweep.csv` (n = 4..20) it depends on n for 27 classes, and rule 30 is one of them (k* = 1 at n = 5 and 6), as the paper says itself in Section 6.3.
The 13 classes were chosen by the values for n = 8..20 (`report_ring_size.md`, line 61); in the study, n = 21 and 22 were computed for these classes only. *Proposed:* "computed $\kst$ for $n=\OpenNmin,\dots,\OpenNmax$ for the \NumSwitching{} classes of rules for which it depends on $n$, in the range $8\le n\le20$, whether $\kst=0$ (data file ...".

**Y2. ERROR** (introduction of S30, line 5; no proof uses it). "at every n from 7 to 24 its index is 0 (...), so it is not among the classes for which it depends on n whether k* = 0." As it stands this is false: k* = 1 at n = 5 and 6, by Theorem 1(d). The words "in the range of the study" were lost in the change for V2.
Moreover, "Rule 30 is not among the open cases of Section 6.2" is no longer true: Section 6.2 now ends with a paragraph "Rule 30". The same holds for the clause in the statement on the use of AI, line 2645, "which is not among the classes of Section 6.2".
*Proposed* for S30: "Rule 30 is not one of the 13 classes of the ring-size study, for which it depends on n in the range 8 <= n <= 20 whether k* = 0: its index is 0 at every n of this range (`data/fw_sweep.csv`), and also at n = 7 and n = 21..24 (`out/g1_30.txt`). This document shows ..."; for line 2645: "which is not one of the classes of the study".

**Y3. IMPRECISION.** Line 2544: "it also decided (a) and the exceptions in (b) for all $n$ at once, by two finite computations that do not follow the proof". This is right for (b). For (a) my computation starts from the same maps of the pairs as the proof and only goes through all of them instead of using that they take at most two values (Section 0 of this report).
The same is true of the sentence on rule 45, line 2506; it repeats an inexact sentence of my own report (`VERIFICATION_45.md`, Sections 0 and 7). *Proposed* for both rules: "it also decided the exceptions in (b) for all $n$ at once by a finite computation that does not follow the proof, and (a) by going through all maps of the pairs that can arise".

**Y4. GAP** (a source, Section 6.1). S30, Section 7, says what the three searches gave on rule 30, among it two notes of Wolfram's book: on the configurations of the infinite line that repeat after a given number of steps (p. 954), and on the growth of the longest cycle on a ring (p. 1087). Theorem 6.17(b) names the fixed points and cycles of length 3 and 5 of rule 30, that is, configurations of the first kind.
The paper names such sources for rules 73, 37 and 45 (lines 1957-1961), but says nothing for rule 30. *Proposed* after line 1961: "For rule 30, notes in~\cite[pp.~954 and~1087]{Wolfram2002} treat the configurations of the infinite line that repeat after a given number of steps and the growth of the longest cycle on a ring; of these two notes only search excerpts were read."
I have not seen the notes; the words follow S30.

**Y5. IMPRECISION.** What is said about the last readings. (i) Lines 185-187 name no report for the paragraph on rule 30, which is new. *Proposed:* add "; for the paragraph on rule~30, \texttt{VERIFICATION\_30.md}". (ii) Lines 2647-2649 say who compared the paragraphs on rules 73, 45 and 37, but not that on rule 30, and with this section "no one has read the changed places again" is no longer true. They call what was found outside the outline for rule 73 "inexact"; but X1, a sentence of the README, was false.
*Proposed:* "The session that had checked the documents on rules~73, 45 and~30 compared the paragraphs on these three rules with them; the session that had checked the revised text compared the paragraph on rule~37 with its document and read the other changes. They found one false sentence in the outline for rule~73, one in the README, and inexact ones in the outlines and in the other changes.
The reader worked these findings in, and the first of the two sessions read the changed places again (\texttt{VERIFICATION\_30.md}, Section~9); what was changed after that no one has read again." (iii) The same in `paper/TRACE.md`, line 982 ("These changes were not read again by a separate session"), and in the last lines of S30, Section 9 ("The changes themselves were not checked again"); Part N of TRACE should say who compared the paragraph on rule 30.

**Y6. IMPRECISION.** The heads of this report (line 9) and of `VERIFICATION_45.md` (line 10): "the two are the same". This is true of the files of `proofs_30/` and `proofs_45/`. But both reports also list the paper with its hash "as in commit bbb264d" and "9fd8344", and in 9bb639b and 1d65851 the paper is another version (caba3f64786c424f, 7e088a72dce71d20).
*Proposed:* "the files of `proofs_30/` are the same in both; the paper that the report read is that of commit b1fc09c" and "the files of `proofs_45/` are the same in both; the paper that the report read is that of commit 32f2d75". In S30, line 247, "(commit bbb264d)" -> "(commit 9bb639b, in the report bbb264d)", because bbb264d is not in the history of the branch.

**Y7. IMPRECISION.** `VERIFICATION_paper_v3.md`, third part of the head: "for X17 the tests read the proposed phrases of the outline on rule 37". They read five of the six; with "eight" instead of "seven cells are spare" all tests pass. *Proposed:* add to `test_rule_37` the phrase "if at least seven cells are spare, one flip leads to a cycle of quiet states with $k+1$ runs of ones".

**Y8. WORDING.** S30, line 172, (b) and (c): "By Lemma 2 and the first paragraph all flips y of states of the cycles of K have p(y) = n." The first paragraph of Section 4 now covers the states with p(x) < n only; the rotations of w at n = 12, which (c) needs for k = 2, are in the second one. *Proposed:* "By Lemma 2 and the first two paragraphs".

**Y9. IMPRECISION** (what the tests read). (i) `test_30.py`, docstring: "the rows and the values of Section 5". The rows are read. Of the values below the table only the three codes at n = 5, the factor 23 and "10^14" are; "only Q is selected" and, for n = 6, "all codes other than 000" can be changed and no test fails.
*Proposed:* "the rows of the table in Section 5 and the codes at n = 5 below it". (ii) `paper/TRACE.md`, Part N, last lines: "Changed: the claims of the abstract and the introduction." Two more tests changed. *Proposed:* add "; the 13 classes and classes 18 and 146, from `data/fw_sweep.csv`; the sentence on class 122 in Section 6.2".

### 9.3 The changes for P1 to P10 and X1 to X18

| findings | place | result |
|---|---|---|
| P1 to P4 | outline for rule 73 | as proposed; right |
| P9 | outline for rule 45 | as proposed; right |
| X4, X5 | outline for rule 37 | as proposed; right |
| P5, X6, X7, X8 | Section 6.1; S73, Section 9 | right. The statement on the fixed points of rules 37 and 45 is true (by hand: a one needs the code 010, zeros stand in pairs) |
| P6, X11 | Section 6.2, class 45 | right; n = 29 is in `verify_45/out/graph45.txt` |
| P7, X9, X10 | statement on the use of AI | right; now Y5 |
| P8, X18 | introduction | right; now Y5 |
| X12 | Code and data | right |
| X1, X2, X3, X13, X18 | README, `.zenodo.json` | right; the JSON file is valid |
| X2, X15 | TRACE | right |
| X14 | heads of V37 and V45 | right for the proof folders (Y6) |
| P10, X16, X17 | tests | right, up to Y7. The example on 36 cells is that of P1 and takes 12 steps |

### 9.4 The other new sentences

Right are: the abstract ("these five proofs" are 35, 73, 37, 45, 30); "Results"; the class of rules 30, 86, 135, 149; item (vi) and the numbers of searches in Section 6.1; in Section 6.2 the values of k* for classes 18 and 146 (no other class has k* >= 1 at every n = 8..20 and a value that changes), the pattern for class 122
(k* = 1 at n = 4, 6, 10, 14, 18, 30 among the even n up to 30) and the paragraph "Rule 30"; the sentences on rule 30 in the statement on the use of AI, up to Y2; the seven folders; the README, also its paragraph in plain words on rule 30; Part N of TRACE, up to Y5 and Y9; the numbers 6.17 and 6.18.
In S30: the general argument on single flips and the case n = 12; the row n = 10; the other rules; the estimate 2^(0.63 * 80) = 1.5 * 10^15; the sentence on 1.6956^n (4674 states with none or two predecessors at n = 16, and 1.6956^16 is 4669).

### 9.5 Tests and build

`python3 -m pytest -p no:cacheprovider paper/test_paper.py proofs_30 -q` with PYTHONDONTWRITEBYTECODE=1, in a copy of HEAD: 47 passed, 26 seconds. The PDF built from the source is byte for byte the one of the repository: 50 pages, no overfull line, no undefined reference.
`test_rule_30` tests what its docstring says, and it would fail if Theorem 6.17(a) or (b) were false for some n <= 14 or (c) for some n <= 13. Of 15 deliberate changes 3 are noticed (6.17(a), classes 18 and 146, class 122). Not noticed are four in the paragraph on rule 30 outside the theorem, two in Section 6.1, "These five proofs", "seven folders",
the phrase of Y7, and three in S30 (line 5 and two values of Section 5); with these twelve changes made at once the complete suite still passes. The docstrings do not say that these sentences are read, except for Y9.

### 9.6 Not checked

* All that needs the web: the entry `DonosoLeiva2025` and what stands there; the three searches for rule 30 and the sources that they gave; Wolfram's notes.
* P1 to P10 and the argument on single flips are my own proposals, so this reading is no second pair of eyes for their content.
* Files outside the request (`CITATION.cff`, the older reports and documents, `lean/`).

Claude
