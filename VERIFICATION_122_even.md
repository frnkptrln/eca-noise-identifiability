# Verification of `proofs_122_even/PROOF_122_even.md`: rule 122 on even rings

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the session that wrote the proof. The report below is unchanged; its line numbers are those of the document as it stood when it was read (sha256 bb5ec298c4d4dead...).
>
> * V1: followed as proposed; one wording for V1 and for O1 of the second reading. Section 7.6, first point, and Remark 3 after Theorem 7 now say: for even n >= 8 not of the form 2^k - 2 the condition is sufficient (PROVED, Theorem 6); at n = 14 and 30 it is not (COMPUTED); for n = 2^k - 2 with k >= 6 this is OPEN. The remark after Theorem 6 was changed in the same sense (it no longer says that the theorem "does not hold" at n = 2^k - 2), and the open point stands in the last row of the status table of Section 10.
> * V2: followed. The clause of the title now reads "for n >= 8 not of the form 2^k - 2, k* = 0 exactly if the checkerboard cycle is selected". The first clause of the title was made exact as well: it states Theorem 2 (the orbit of three adjacent ones) instead of "the single defect is a rule-90 orbit". One title for V2 and for O2.
> * V3: followed in the document, not in the programs. A change of the programs would require all stored basin runs again, among them n = 66, which is not a matter of minutes. Row C2 of Section 0, Section 7.3 (new paragraph before the table), Section 8 (table of programs, checks of the basin programs) and row C2 of Section 10 now say what the programs compute (no periodic state other than **0** and the two checkerboard states next to the basin of **0**), that "CB has no edge into {0}" is Proposition 4(b), and that Z(n) is computed given Proposition 4(b) and Theorem `122:thm:checker` [6.7]. The header comments of `scripts/basinz122.c` and `scripts/basin122.c` say the same. `test_basin_programs_small` now counts, from all states for n = 6..14, the single flips of the checkerboard states that lie in the basin of **0** (there are some exactly if n + 2 is a power of two), so the test can notice. The document also reports that the verification's program counts a checkerboard state as a hit and finds none.
> * V4: followed, with the list of the finding; one handling for V4 and for O3 of the second reading. "Given" was completed in the rows of Section 0 (Corollary 3, Proposition 4, Theorems 6 and 7, Proposition 9 with Corollary 10, Corollary 13, C1, C2), in the statements of Proposition 4, Theorems 6 and 7, Proposition 9, Corollaries 10 and 13, in the sentence after Corollary 3, in the first paragraph of Section 7.2, in Section 7.6 and in the table of Section 10. Proposition 5: as the finding proposes, the citation of Theorem `122:thm:checker` in the proof was replaced by Lemma 1(b) (the orbit of T stays in the states without 010), so the proposition needs no "given". This was still incomplete in three points, which the check of the changes found (its D2, D3, D4; `second_reading_122_even/check_of_changes/REPORT.md`) and which are now worked in: Lemma `lem:kzero` [2.2] is needed for k* = 1 as well as for k* = 0; Lemma `lem:edge` [2.3] is named for the computed edges in C1 and C2; Theorem 7 uses Theorem `122:thm:checker` [6.7] through Lemma 1(c) in (a) as well as through Proposition 4(c), and Proposition 4(c) uses Lemma R1 through (b).
> * V5: followed; one handling for V5 and for O4. The row of Section 0 is split into the sentence on the even n <= 66, with the statuses of its parts (COMPUTED at the six n and at n = 26, 58; PROVED at the multiples of 4 by Theorem 7(a) and at n = 6 (mod 8) by Proposition 9), and the open question with OPEN. Beyond the proposal: `basinz122` was run at n = 64 (a hit after 2 classes; `out/basinz122_64.txt`), the table of Section 7.3 has the row, and `run_all.sh` runs n = 64.
> * V6: followed. Section 8 has a new paragraph: the change of 02:19 was in two comment lines of the header; with the final text the author reproduced the summary at n = 20 and the three output files at n = 8, 16, 30, 32, and this report reproduced them at every even n from 4 to 42; n = 44 was not run again with the final text.
> * V7: followed where a correction was named as possible. The runs of `basinz122` without the stop for even n = 4..26 are now stored (`out/basinzfull122_N.txt`, run on 23 December, seconds), `run_all.sh` writes them, and the new test `test_whole_basins_of_both_programs` compares them with `basin122`. The run times were not removed; Section 7.3 now says that they are wall-clock times of the night and in no stored output.
> * V8: followed; the first part is O5 of the second reading. Comments only: `scripts/basin122.c` names Theorem 7(d); the header of `scripts/sample122.c` says that a cycle is named by the smallest rotation over at most MAXSTATES of its states, so that a rotation class of a longer cycle could be counted twice, and quotes the exact count 341 of this report. No program statement was changed. Run again with the changed files, outputs identical to the stored ones: `sample122` at n = 62, `basin122` at even n = 4..26 and n = 34, `basinz122` (comment extended for V3) at n = 10, 18, 34, 42, 50. Not run again: `basin122` at n = 42 and 50, `basinz122` at n = 66 and at the ring sizes with a first hit.
> * V9: followed; corrected after the check of the changes (its D1 and D6; `second_reading_122_even/check_of_changes/REPORT.md`). Section 8 has a paragraph "What the tests read": which tests open the document, where each compared number comes from (stored output, script, constant of the test), and what no test reads. A new test `test_lists_in_prose` reads four of the lists that the finding names (the n with k* = 1 in row C1, the n with Z(n) after the table of Section 7.3, the ring sizes at which the cycle of T was not found, the numbers of classes by odd runs in the sample). As first written, the tests only asked whether a number stood anywhere in the document, and the new paragraph itself contained the numbers of the sample, so those comparisons had no effect. Now every comparison of a number in prose takes a whole phrase that must stand in the document exactly once (the sentence on the sample of row (a) and of Section 7.4 exactly twice), the paragraph no longer contains the numbers, and `scripts/mutate_doc.py` shows that each of these numbers, raised by one in a copy of the document in memory, makes a test fail (`out/mutate_doc.txt`, 42 changes). The other lists in prose, the two sentences of Section 9, the run times and the theorem numbers in brackets are still read by no test, and the paragraph says so.
> * The attempt at n = 74 (Section 4 of the report; not a finding): Sections 7.3 and 10 of the document now say that it ran for 1750 seconds, its time limit, without a hit and without reaching the end of the basin, and that nothing is decided at n = 74.
> * Further changes that follow from the report and are no findings: the head of the document names both reports and what they found; the branch is given as "on top of commit 7d4f635, then the head of `rules-73-37-45-30`"; row C1 and row C2 of Sections 0 and 10 and item 4 of the weakest steps say that the values at n = 42, 50, 66 and the graphs up to n = 44 were recomputed by programs of other sessions; the list "Not checked" was brought up to date. Sections 11 and 12 of the document list the changes. They were made by the session that wrote the proof. A separate session of Claude Opus 5.6 read them afterwards, without verifying the unchanged proofs again (`second_reading_122_even/check_of_changes/REPORT.md`); what was changed after that reading (Section 13 of the document) was read by no separate session. The 20 tests pass.
> * Added by Claude in the conversation that started the sessions of that night. `night-base` was the local name of commit 7d4f635, then the head of the branch `rules-73-37-45-30`. Paths that begin with `/home/claude/` are those of
>   the machine of that night: `/home/claude/eca-noise-identifiability` is this repository, `/home/claude/nacht/opus/new_122_even/` is now `second_reading_122_even/`, and its `REPORT.md` is `SECOND_READING_122_even.md`. The session that wrote the
>   proof and the session that verified it were started by that conversation without a choice of model; the conversation ran as Claude Fable 5.2. The second reading was started as a session of Claude Opus 5.6.

23 December 2026, 02:57 to 04:58 CET by `date`, by Claude (`claude-fable-5-2`), in a session that has written neither the document nor its programs and has not seen
how they were written. Object: commit 7d4f635 on the branch `night-base`, with the folder `proofs_122_even/`, which is not committed. I changed no existing file and
committed nothing. New: this report and `verify_122_even/` (own programs; outputs in `verify_122_even/out/`).

First 16 digits of the sha256 and time of the last change of the files that were read (all 130 checksums of the author's folder: `verify_122_even/out/author_files.sha256`; the files were
the same at the end, `out/author_files_check.txt`):

| file | sha256 | last change | file | sha256 | last change |
|---|---|---|---|---|---|
| `PROOF_122_even.md` (657 lines) | bb5ec298c4d4dead | 02:52:58 | `scripts/q122.c` | 9f3a00cd394a20d6 | 02:19:23 |
| `test_122_even.py` | 3f791dd5df8e45cd | 02:53:47 | `scripts/basinz122.c` | 99cb9d434fa84c38 | 01:36:30 |
| `run_all.sh` | da9755ffc762110a | 02:52:20 | `scripts/basin122.c` | 3c56fb421cf5cca4 | 01:09:33 |

## Verdict

**No theorem falls.** Lemma 1, Theorem 2, Corollary 3, Propositions 4 and 5, Theorems 6 and 7(a) to (e), Lemma 8, Proposition 9, Corollary 10, Lemma 11,
Proposition 12 and Corollary 13 are proved as the text stands, given the results that they cite. I found no error and no gap in a proof. Theorem 2: the six cases are
exhaustive, every triple is right, and the induction does not see the wrap-around of the rule-90 orbit, because it uses only the reflection symmetry of A_t on the ring of
n + 2 cells and A_t(0) = A_t(m+1) = 0. Theorem 7(d): that neither {0} nor CB is selected needs only Proposition 4(b), (c), Theorem 7(b) and Lemma `lem:inclosed` [2.7], and no
potential is computed; k\* = 1 then comes from Corollary `122:cor:k` [6.8](ii) and Theorem `122:thm:kst` [6.10](a). Corollary R5 of `PROOF_154.md` is not used.

**The three computed values k\* = 1 at n = 42, 50 and 66.** I confirm all three with programs of my own. `basin.c`, which decides them, was written before I opened
the proofs and the author's scripts:

* Z(n), "no cycle other than {0} has an edge of G1 into {0}", holds at n = 34, 42, 50 and 66 by my own backward enumeration of the basin of the zero state
  (`basin.c`; a preimage search with a table of the pairs that can be completed, not the author's depth-first search; a periodicity test of my own). The numbers of
  rotation classes and of states of the basin equal the author's at all four sizes (at n = 66: 201617175 classes, 13306501752 states; my run took 33 seconds).
  With Theorem 7(d), which I had derived before I read its proof: k\* = 1 at n = 34, 42, 50, 66.
* At n = 34, 42 and 50 my search does not use Theorem `122:thm:checker` [6.7]: every single flip of every state of the basin was tested by its orbit. At n = 66 flips
  that contain 010 were skipped, so there Z(66) is given that theorem, in the author's program and in mine.
* At n = 42 the value is confirmed a second time by my own computation of the whole one-flip graph (`g1own.c`): 111193 cycles, 58402077 edges, exactly one
  closed class, of 32380 cycles, without {0}, without CB and without the code 010. All numbers equal the author's.

So none of the three values rests on the author's programs alone any more. All three rest on Theorem `122:thm:checker` [6.7] of the paper, which Theorem 7(d) uses
through Proposition 4(c) and which I did not prove again; my census (below) confirms its statement for every even n <= 36. (A second reader of the night repeated the backward search at n = 42, 50, 66 as well; its
report is `/home/claude/nacht/opus/new_122_even/REPORT.md`. I opened it at 03:40, after my own reading of Theorem 7 and after my runs at n = 34 to 66.)

**The one-flip graph and "exactly one closed class".** With my own programs: for every even n from 4 to 26 from all 2^n states (`full.c`); for n = 28, 30, 32, 34, 36
without an array over the states, with a census that shows that every one of the 2^n states lies in the basin of a stored cycle, so the list of cycles is complete
without Theorem `122:thm:checker`; for n = 38, 40, 42, 44 by the same program without the census (complete given that theorem). At every one of these ring sizes there is
exactly one closed class (by the components, and a second time by a backward search from one cycle, Section 4), and cycles, periodic states, edges, components, the closed class, its codes and the degrees at {0} and CB equal the author's stored output.
What still rests on the author's programs alone: in the lists of cycles, the component, the mark "closed" and the out-degree of each
single class, which I compared only through the totals.

**Findings: 9.** Wrong statement: 0 in the theorems (the title is false as worded, V2). Gap in a proof: 0. Status that claims more than is shown: 1 (V1).
Computed range does not cover its use: 2 (V3, closed by Proposition 4(b), and my runs cover it; V5, n = 64, closed by Theorem 7(a)). Wording and incomplete
"given": 3 (V2, V4, V8). Minor: 3 (V6, V7, V9).
V1, V2 and V5 were first named by the second reader (there O1, O2, O4). I had not seen them in my own reading; I checked them and they are right.

## 1. What I expected before reading the proofs

Read first: Section 2 of the paper, the item "Class 122" of `sec:open`, the paragraph "Rule 122" of `sec:later`, then lines 1 to 83 of the document and the wording of
every numbered statement. Before opening a proof or a script I wrote down the following and wrote `full.c` (03:07) and `basin.c` (03:10).

* **Lemma 1.** Immediate from the table of the rule; (c) is the paper's theorem.
* **Theorem 2.** Expected true. Plan: induction on t for the cells 0 <= j <= m, with a = A_t symmetric on the ring of n + 2 cells and a(0) = a(m+1) = 0 (both because
  A_t is the image under rule 90 of a symmetric state). The triples that occur are (p, q, q), (p, p, q), (p, p, p) and (p, 0, p); none is 010, so rules 122 and 126
  agree on them and Lemma 1(b) is not needed. I checked t = 0 at n = 4 and the cell m for both parities by hand. This is the proof of the document.
* **Corollary 3.** (b) to (d) from GF(2)[z]/(z^(n+2) - 1) = (a part on which z^(-1)(1+z)^2 is nilpotent) x (a part on which it is a bijection); (a) from Lemma R3 at
  t = m - 1, where the orbit on n + 2 cells has not yet wrapped. This is the proof of the document.
* **Proposition 4.** (a): on one parity class the ones spread by OR; a preimage of a state with ones on one class has the codes 000, 010, 111 on the other class, and
  111 forces the state **1**. (c): a single flip of a periodic state x into the basin of CB leaves x with one run of ones, of length 2 or 3; I excluded length 2
  because that state is D(e_0), which is not in the image of Lambda. The document excludes it by "F y has at least three ones"; both work.
* **Theorem 7(d).** {0} has no edge into it and CB has an edge only from {0}, so each of them is a strongly connected component with an edge out of it; then
  Lemma `lem:inclosed` [2.7]. The document argues through (b); the content is the same.
* **Lemma 8.** Derived the formula. I also derived a criterion that the document does not state: D(y) is periodic iff for every residue r modulo 2^(a+1), the exact
  power of two in n, the number of ones on the cells congruent to r is even. `basin.c` uses it; its self-test confirms it on all states for n <= 20.
* **Lemma 11.** Derived, with the same count of long runs and of blocks of short runs, and with the criterion for equality that the proof of Proposition 12 states.
* I did not try to predict Propositions 5, 9 and 12, and I had no expectation for the computed statements beyond n = 30.

## 2. Verdict for every numbered statement

"Tested" names my own programs; the ranges are in Section 4.

| statement | verdict | what I followed; tests |
|---|---|---|
| Lemma 1(a) to (d) | complete; (c) is Theorem `122:thm:checker` [6.7], as the document says | the two consequences at the end of Section 2: three ones, and F x = three adjacent ones forces x = **1** + e_a (true from n = 4 on, which is all that is used). Tested on all states, even n <= 26 |
| Theorem 2 | complete | t = 0 for m = 2 (the second one of A_0 is at 2m + 1 > m + 1); cases 1 to 6 are disjoint and cover 0 <= j <= m; at j = m - 1 and j = 1 the neighbours m and 0 follow the general formula; f(u,v,v), f(v,v,w), f(u,u,u), f(u,0,u) checked against the rule table; (i) to (iii) hold for every t >= 0, also after the orbit has wrapped. Tested for even n = 4..124, t <= 8n |
| Corollary 3(a) | complete, given Lemma R3 | no wrap for s <= m; Lemma R3 read case by case, including its step from Z to the ring; D_n and the coordinates are those of `PROOF_154.md`. Tested for even n = 4..124, with the formula of R3 for all t <= m - 1 |
| Corollary 3(b), (c), (d) | complete | g(1) = 1 because q is odd; the component in R_1 vanishes iff 2(t+1) >= 2^a; the state F^t(T) and the parity of t determine A_t; the doubling of the period. Tested: (b) for even n = 4..124; (c) on all t <= 4n for n <= 26 and at the two times around the threshold for n <= 124 (not decided at n = 104, 116, 120: step limit); (d) for n <= 26 |
| The sentence after Corollary 3 ({{0}, CB} closed iff n = 2^k - 2) | complete, given Lemmas R1, R2, R4 | V4: the row of Section 0 names only R3 |
| The two special cases after Corollary 3 | not proved in the document, and it says so | tested: n = 4, 8, 16, 32, 64 and n = 10, 18, 34, 66 |
| Proposition 4(a) | complete | the induction "F x in S\* implies x in S\*"; the count. Tested on all states, n <= 26 |
| Proposition 4(b) | complete, given Lemma R2 and Corollary 3(a) (so R3) | the first sentence also follows from (a) without R1. Tested from the graph, n <= 26 |
| Proposition 4(c) | complete | n = 4 included; the case of two adjacent ones. Tested, n <= 26; in every graph up to n = 44 the in-degree of CB is 1 for n = 2 (mod 4) |
| Proposition 5 | complete | all inequalities at the smallest case a = 2, q = 3 (n = 10); R_s for s = 2^a - 1 and s = 2^(a+1) - 2; the fold of A(2). Tested: the two states for n <= 124, the codes of Omega for n <= 26 |
| Theorem 6 | complete | the cited results say what is used (`lem:kzero`, `lem:closure`, `122:cor:k`(ii), `122:thm:kst`(a)). Tested against the unique closed class for n <= 26 and against the stored potentials of `data/fw_sweep.csv` for n <= 20 |
| Theorem 7(a) | complete | y = **1** + e_b. Tested, n <= 26 |
| Theorem 7(b), (c) | complete | (b) for n + 2 a power of two uses R4. Tested, n <= 26 |
| Theorem 7(d) | complete | Section 3 below. The hypothesis holds at n = 10, 18 in the range of all states; there the stored sweep (potentials from the definition) has CB and {0} not selected and k\* = 1 |
| Theorem 7(e) | complete | K = {{0}, CB} comes from the uniqueness of the closed class, not from Corollary R5. Tested, n <= 26 |
| Lemma 8 | complete | tested for every y, n <= 26 |
| Proposition 9, Corollary 10 | complete | k = 0 (n = 6) included. Tested at n = 6, 14, 22; Corollary 10 against every graph |
| Lemma 11 | complete | tested on all states without 010, n = 3..22 (`out/prop12.txt`) |
| Proposition 12 | complete | one long run; r = 3; a block with c = 0; the two sequences of runs have n + kappa cells. Tested on all states without 010, n = 3..22 (`out/prop12.txt`) |
| Corollary 13 | complete, given Theorem `122:thm:checker` (through Lemma 1(c); V4) | tested: kappa is constant on every cycle and n + kappa is no power of two, all cycles for n <= 26 and all listed cycles for n <= 44 |
| C1 | confirmed by my programs for n = every even n from 4 to 44 | Section 4 |
| C2 | confirmed at n = 10, 18, 34, 42, 50, 66 and, for the existence of an edge, at every other even n <= 64 | V3; Section 4 |
| Pattern | right | k\* = 1 at n = 42 and 50 as above; the palindrome count checked by hand |
| Dichotomy (conjectured) | computed statement confirmed for n = every even n from 4 to 44 | the inference "if the dichotomy holds, then ..." is right (Z(n) forces n = 2 (mod 8), so n + 2 is no power of two) |
| Rows (a), (b) | statuses right | the sample at n = 62 repeated with the same pseudo-random numbers and my own code: 1623, 341, 13454, and an edge into {0} for each of the 341 classes (`sample_keys.c`) |

## 3. The points that the author named as weakest

**Theorem 2.** Read case by case; see the table. The boundary cases: n = 4 (m = 2; the only inner cell is j = 1, with the neighbours 0 and m), n = 6, n = 8; t = 0;
the times at which the rule-90 orbit wraps (t + 1 > m): nothing in the step refers to the orbit on Z, so there is nothing to check there, and my test runs to t = 8n at
every n. t = n/2 - 1 enters only through Corollary 3(a), where the orbit on n + 2 cells has not wrapped (s = m).

**Theorem 7(d).** Hypotheses: n = 2 (mod 4), n + 2 no power of two, no cycle other than {0} has an edge into {0}. Used: {0} -> CB -> Omega are edges and Omega is
neither {0} nor CB (Proposition 4(b), through Lemma R2, Corollary 3(a), (b), (d)); the only edge into CB comes from {0} (Proposition 4(c), through Theorem
`122:thm:checker` and Corollary 3(d)); every selected cycle lies in a closed class (Lemma `lem:inclosed` [2.7], proved in the paper; I read the proof again). If a closed
class contained {0}, a path inside it from Omega back to {0} would end with an edge into {0} from another cycle. So {0} is in no closed class, and by (b) neither is
CB. It does not matter how many closed classes there are. Then k_010 = 1 by Corollary `122:cor:k`(ii) and k\* <= 1 by Theorem `122:thm:kst`(a). At n = 42, 50, 66 the
hypotheses hold: 42, 50, 66 = 2 (mod 4), and 44, 52, 68 are no powers of two.

**The programs.** Section 5.

## 4. Own computations

All programs are mine; none of the author's code is used in them. Bit i of a word is the cell i. `full.c`, `basin.c`, `basin_nf.c`, `g1own.c`, `thm2.c`,
`chkclasses.c` and `sample_keys.c` test their bit formula of the rule against the rule number 122 before they run (`check_witness.py` on five states per ring
size); `prop12.c` uses the same formula without that test. One process at a
time, `nice`, 2.5 GB.

| program | what it does | range | output |
|---|---|---|---|
| `full.c` | all 2^n states: the cycle of every state, the one-flip graph on the cycles, components, closed classes; a line `CHECK` for Lemma 1, Theorem 2 (t <= 8n), Corollary 3, Proposition 4, Proposition 5, Theorems 6 and 7 (selection by Theorem A, one closed class), Lemma 8, Proposition 9, Corollary 10, Lemma 11 (n <= 22), Corollary 13; the size of the basin of **0** | even n = 4..26; no check failed | `out/full_N.txt` |
| `basin.c` | the basin of **0** backwards, one representative per rotation class; every single flip tested exactly for a periodic state other than **0**, the checkerboard states included | complete at n = 4..26, 34, 42, 50 and 66 (128-bit build); first hit at n = 28..62 and 64; all flips by their orbit (no use of Theorem 6.7) at n = 34 and 42 | `out/basin_N.txt`, `out/basin_34_allflips.txt`, `out/basin_42_allflips.txt` |
| `basin_nf.c` | `basin.c` with a faster exact test of the flips that contain 010 (the orbit is followed until it enters the states without 010; a cycle lies inside or outside that set by Lemma 1(b)) | all flips at n = 34, 42, 50 | `out/basin_nf_N.txt` |
| `g1own.c` | written at 03:20, after I had read Section 8 of the document and before I read `q122.c`. The whole one-flip graph without an array over the states: cycles from the least rotation of every state without 010 (the idea of the document; own necklace recursion, own orbit test), edges forward; with the census: all preimages backwards from every periodic state, one representative per rotation class of states, and the edges a second time from the single flips of the states met | with the census: even n = 4..34, 36; without: n = 38, 40, 42, 44 | `out/g1own_N.txt` |
| `thm2.c` | Theorem 2 (t <= 8n), Corollary 3(a), (b), (c), Lemma R3, the two states of Proposition 5, the two special cases | even n = 4..124 (61 ring sizes); no test failed; (c) not decided at 3 sizes | `out/thm2.txt` |
| `prop12.c` | Lemma 11, the criterion for equality, Proposition 12 on every state without 010 | n = 3..22, odd n included | `out/prop12.txt` |
| `chkclasses.c` | the author's stored lists of cycles `q122_N.classes.txt`: every listed state periodic with the listed period, number of rotated cycles and codes; the sums; the table "cycles by kappa"; 20000 random states (200000 for n >= 36) whose orbits must end on a listed cycle | even n = 4..44; all 21 lists right; no sampled orbit ends on a cycle that is not listed | `out/chkclasses.txt` |
| `sample_keys.c` | the author's sample at n = 62 with the same pseudo-random numbers: starts that end on **0**, largest period, rotation classes of cycles counted as in `sample122.c` and exactly, and for every class the search for a single flip that leads to **1** | n = 62, 2000 states, seed 1; the numbers 1623, 341, 13454 and the 341 classes with such a flip are those of the author's output (the classes by odd runs were not recomputed) | `out/sample_keys_62.txt` |
| `check_witness.py` | the author's stored witnesses of edges into {0} and into CB (`q122_N.witness.txt`), from the rule: the state lies on the cycle of its class, and the orbit of its single flip reaches **0** or a checkerboard state | even n = 4..44; 1283 lines, none wrong | `out/check_witness.txt` |
| `check_numbers.py` | the tables of Sections 7.2, 7.3 and 9 of the document against the author's stored outputs and against mine; the consequences of Propositions 4, 5, Theorems 6, 7 and Corollary 10 in my graphs | | `out/check_numbers.txt` |
| `make_report_table.py`, `audit_report.py`, `scan_numbers.py` | the table of my graphs below; every number that this report quotes, read from its output file and looked up in the report; the integers of the document looked up in the author's outputs | | `out/gtable.md`, `out/audit_report.txt`, `out/scan_numbers.txt` |

**Checks of my own programs against each other.**
* `basin.c` against `full.c`: the number of states of the basin of **0** is the same at every even n from 4 to 26 (for instance 214242 at n = 26), and so is the verdict
  (no hit exactly at n = 10 and 18). The periodicity test and the preimage search of `basin.c` agree with brute force on all states for every even n <= 20 (64-bit build; the 128-bit build at
  n = 12 and 14); the two builds give identical outputs for every even n <= 26. The same self-test passes for `basin_nf.c` (`out/selftest.txt`).
* `g1own.c` against `full.c`: cycles, periodic states, edges, components, closed classes with size and codes, the degrees at {0} and CB, the cycles with a path to
  {0} and the rotation classes are the same at every even n from 4 to 26; the census is complete and the two edge sets are equal at each of them.

**The one-flip graph beyond all states.** My numbers; each row equals the author's `q122_N.txt` in the columns that both have (`out/check_numbers.txt`).

| n | cycles | periodic states | edges | components | closed classes | cycles of K | {0} and CB in K | codes missing on K | in-degree of {0} | cycles with a path to {0} | census | equal to the author's output |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 28 | 3682 | 77763 | 568496 | 6 | 1 | 2371 | both | none | 3369 | 3682 | complete: 9587580 classes, 268435456 states; edges forward = backward | yes |
| 30 | 5198 | 79589 | 209018 | 14 | 1 | 2 | both | 001, 011, 100, 110, 111 | 5197 | 5198 | complete: 35792568 classes, 1073741824 states; edges forward = backward | yes |
| 32 | 17186 | 417999 | 3549035 | 8 | 1 | 14892 | both | none | 17110 | 17186 | complete: 134219796 classes, 4294967296 states; edges forward = backward | yes |
| 34 | 25724 | 537373 | 7043591 | 9 | 1 | 17866 | neither | 010 | 0 | 1 | complete: 505294128 classes, 17179869184 states; edges forward = backward | yes |
| 36 | 22303 | 316741 | 3556613 | 10 | 1 | 10461 | both | none | 18 | 22303 | complete: 1908881900 classes, 68719476736 states; edges forward = backward | yes |
| 38 | 44056 | 1140611 | 13065049 | 4 | 1 | 21997 | both | none | 19 | 44056 | not run | yes |
| 40 | 58331 | 2647171 | 21650489 | 70 | 1 | 18695 | both | none | 20 | 58331 | not run | yes |
| 42 | 111193 | 5163517 | 58402077 | 12 | 1 | 32380 | neither | 010 | 0 | 1 | not run | yes |
| 44 | 210768 | 3546715 | 52358595 | 8 | 1 | 92217 | both | none | 22 | 210768 | not run | yes |

**Exactly one closed class, seen a second way.** The count of closed classes above comes from the strongly connected components (Tarjan; my routine in `full.c`
and `g1own.c`, the author's in `q122.c`). It can be seen without components: if every cycle has a directed path to one fixed cycle w, every closed class contains w, so there is
one. At the ring sizes with H(n) the column "cycles with a path to {0}" shows this with w = {0} (a backward search from {0}). At the ring sizes with Z(n) I ran
`g1own.c` built with `-DREVCHECK`, which takes for w a cycle of the closed class found: every cycle has a path to w at n = 10, 18, 34 and 42 (and at n = 26;
`out/g1own_rev_N.txt`; at n = 42 all 111193 cycles, and every other line of the output is that of the first run). The default build of `g1own.c` is byte for byte the binary that wrote `out/g1own_N.txt` (compared with `cmp` at 04:00, before the binaries were
removed from the folder).

"Census" means: the backward search from the stored periodic states met every rotation class of states (their number is the number of binary necklaces of length n)
and 2^n states in all; the edges found forward and backward are the same set. Then the list of cycles is complete without Theorem `122:thm:checker`, and that theorem
is confirmed at this n (every stored periodic state other than the checkerboard states has no 010).

**The backward search.**

| n | rotation classes of the basin of **0** | states | single flips tested | periodic states other than **0** next to the basin | author's counts |
|---|---|---|---|---|---|
| 34 | 9909 | 336568 | 336906 (all flips, by the orbit) | 0 | same |
| 42 | 774615 | 32500492 | 32533830 (all flips, by the orbit; `basin.c` and `basin_nf.c`) | 0 | same |
| 50 | 1045274 | 52250392 | 52263700 (all flips, `basin_nf.c`); 181955 without 010 (`basin.c`) | 0 | same |
| 66 | 201617175 | 13306501752 | 10513282 (the flips without 010, and the checkerboard states) | 0 | same |

At the other even n from 4 to 64 my search stops at the first hit; the verdict "an edge into {0} exists" is the author's at each of them (`out/check_numbers.txt`).
n = 64 has no row in the document; there the edge exists (first hit after 2 classes), as Theorem 7(a) says.
An attempt at n = 74, which the document leaves undecided: my search ran for 1750 seconds, its time limit, without a hit (a hit would have ended the run) and without
reaching the end of the basin (`out/run_basin.log`). Nothing is decided at n = 74.

**Theorems 6 and 7 against potentials computed from the definition.** I did not compute potentials again. `data/fw_sweep.csv` (the stored sweep, potentials by
in-trees) has for rule 122 at n = 4, 6, ..., 20 the number of selected cycles 4, 2, 8, 25, 19, 2, 38, 99, 287, gamma_min = m - 1, and k\* = 1, 1, 0, 1, 0, 1, 0, 1, 0.
These are the sizes of the closed classes of `out/full_N.txt` and the values of the document. At n = 10 and 18, where Z(n) holds, CB is not selected there and
k_010 = 1: Theorem 7(d) agrees with the definition at the two sizes where that can be seen.

**After the restart of the machine at 03:13.** No run of mine was in flight. Every output written before (the last at 03:12:44: `full_N`, `basin_N` for n <= 66,
`basin_34_allflips`, `basin_42_allflips`) has its last line, and the logs have exit status 0 for each. Nothing had to be repeated for that reason. Repeated after the
restart for another reason: `full_N.txt` for n = 4..26 at 03:27, with one more output line (the count of states by odd runs); all checks as before. A run of
`basin.c` at n = 50 with all flips was stopped by hand after 282 seconds and replaced by a run of `basin_nf.c`.

**The interruption at about 04:04.** The server process behind this session was restarted at about 04:04; the machine was not. I continued at 04:05 from the files.
One run of mine was going on at that moment: `g1own 36 1`, the graph with the census at n = 36, started at 04:03:09 by `run_rest.sh`. It went on undisturbed.
It ended at 04:12:58 with exit status 0 (`out/run_g1own.log`) and with its last line; its result is the row n = 36 of the table above (census complete:
1908881900 rotation classes, 68719476736 states). Every other output had either been written before 04:04, with its last line, or comes from a run that started after 04:05: `out/check_witness.txt`
(04:11), the line for n = 42 of `out/author_rerun.txt` (04:17:31), `out/g1own_rev_42.txt` (04:22:23); the files that only read other files
(`out/check_numbers.txt`, `out/gtable.md`) were written again at the end. The runs after 04:05 were started by scripts that were waiting at 04:04 (`run_rest.sh`,
`run_last.sh`) or by hand; the last was the attempt at n = 74 (04:26 to 04:55). A process `neck_graph_fast 39` that ran at the same time is not mine.

## 5. The author's programs, read as a referee reads code

**`q122.c`.** `step` is rule 122 ((l|r) & ~(l&x&r): a OR c for b = 0, a XOR c for b = 1) and is tested against the rule number. The enumeration `rec` visits every word
with top bit 0, bit 0 equal to 1 and no 010 along the word, then tests 010 on the ring and the least rotation; the least rotation of a state other than **0** and
**1** has top bit 0 and bit 0 equal to 1, so no rotation class of states without 010 is lost. The count agrees with my own necklace recursion: my number of start
states is the author's minus 1 at every n where both exist (the author starts from **0**, **1** and c_odd separately). With D = 32 the argument of the header is
right: a periodic x gives c on a rotation of its cycle, and when c was met first its cycle was stored with all rotations. The loop `for a` stops at the first a with
sigma^a z in the table; before it no rotation of the cycle is stored (cycles are stored with all rotations), so this a is the number of rotated cycles. Edges:
`label_by_probe` probes the table at the times 0, 1, 2, 4, ...; once the orbit is periodic every probe hits, so the label is the cycle on which the orbit ends, given
that the table is complete; the edges of sigma^a C are the rotated edges; `stamp` removes repeated targets and the cycle itself. Tarjan, the closed classes and the
reverse search are right. Counters are 64-bit where they must be (edges, offsets); states use 62 bits at most. What would make it report wrongly: a cycle that
contains 010 and is not CB (excluded by Theorem 6.7; excluded by my census for n <= 36), or a wrong table of the rule (excluded by the self-test and by the
agreement with all states up to n = 30 and with my programs).

**`basinz122.c`.** The preimage search fixes x_0, x_1 and extends cell by cell; the two closing conditions are tested; **0** is not entered again. The rule for the
representatives (least state under the rotations that fix the image) visits every rotation class once; my program uses the same rule, written separately, and the
counts agree. States are 128-bit, the number of states is 128-bit, the number of classes 64-bit: no overflow at n = 66. The periodicity test is exact. Line 87 skips the
flips that give **0** or a checkerboard state: V3.

**`basin122.c`.** The same search without rotations, from **0**, c_odd and c_even; the three roots are not entered again. Right. Line 2 names "Proposition 3": V8.

**`ttest122.c`.** Read. The doubled image, rule 90 on n + 2 cells, the rows R_s on a ring of n + 6 cells (no wrap up to s = m) and the formula of Lemma R3 are as in the
document; right.

**`sample122.c`.** Read. It names a cycle by the least rotation over its first 4096 states after the state at which the cycle search stopped, not over the whole
cycle as its header says (V8). I repeated the sample with the same pseudo-random numbers and my own code (`sample_keys.c`): 1623 of the 2000 starts end on **0**, the
largest period is 13454, and the number of rotation classes is 341 by the author's count and 341 by the exact count; 6 of the 377 other starts end on cycles with
more than 4096 states. For each of the 341 classes a state of the cycle and a cell are found whose flip leads to **1** within 64 n steps, as the author's output says.

**`kinks122.py`, `kappa_cycles.py`, `make_summary.py`, `make_tables.py`, `compare_g1.py`.** Not read line by line. The outputs of the author's programs were
compared with mine where I computed the same thing: `ttest122.txt` (no failure in either file on the 60 common ring sizes; my `thm2.txt` also decides the threshold of Corollary 3(c) at
n = 92, where the author's run did not find the cycle), `kinks122.txt` (identical counts, n = 4..18), `kappa_cycles.txt` (both columns, n = 4..44, from the class files), the tables of
7.2 and 7.3.

**Reruns of the author's programs from the stored sources**, in a private directory, compared byte for byte with the stored outputs: `q122` with D = 32, as `run_all.sh` runs it, at every even n from 4 to 42: the summary, the class file and the witness file of each n are identical to the stored
ones. `basinz122` at n = 10, 18, 34, 42, 50: identical (`out/author_rerun.txt`). Not rerun: `q122` at n = 44, `basinz122` at n = 66 and at the ring sizes with a first hit,
`basin122`, `ttest122`, `sample122`, the Python scripts.

## 6. Findings

**V1. Line 444 (Section 7.6, first point); also line 273 (Remark 3). A status that claims more than is shown.** Line 444: "the condition is sufficient exactly if n is
not of the form 2^k - 2 (PROVED, Theorem 6)". Line 273: "is therefore also sufficient, except at n = 2^k - 2", which can be read in the same way. Theorem 6 proves one
direction: if n is not of that form, the condition is sufficient. That it is not sufficient at n = 2^k - 2 is computed at n = 14 and 30 (and at n = 6). For k >= 6 it is
open: if CB is selected, {{0}, CB} is a selected closed class, and k\* = 0 would follow if a second closed class with the same potential carried the codes 001, 011, 100,
110, 111; nothing proved excludes this. That it does not happen would follow from H(n). Correction: "for even n >= 8 not of the form 2^k - 2 the condition is sufficient (PROVED, Theorem 6); at n = 14 and 30 it is not (COMPUTED);
for n = 2^k - 2, k >= 6, OPEN". (Second reader: O1.)

**V2. Line 1, the title. Wording; false as worded.** "k\* = 0 exactly if the checkerboard is selected" is false at n = 4, 6, 14, 30. Correction: add "for n >= 8 not of
the form 2^k - 2". (Second reader: O2.)

**V3. Lines 30 (row C2), 367 to 370 and 629; `scripts/basinz122.c` line 87, `scripts/basin122.c` line 70; `test_122_even.py` lines 265 to 272. The computation does not
cover the statement; closed by a proved statement.** Both basin programs skip the single flips that give a checkerboard state. So `no_edge_into_zero=1` says: no
periodic state other than **0**, c_odd, c_even lies next to the basin of **0**. Z(n) also says that CB has no edge into {0}. This is true when n + 2 is no power of
two, by Proposition 4(b) (the edges out of CB go to the rotations of Omega, and Omega is not {0}); the document does not say that it uses this, and the test compares
with a brute-force count that leaves the checkerboard states out as well, so it cannot notice. At n = 6, 14, 30, 62 the skipped flip is an edge CB -> {0}. My program
counts a checkerboard state next to the basin as a hit and finds none at n = 10, 18, 34, 42, 50, 66. Correction: one sentence in Section 7.3 and "given Proposition
4(b)" in row C2.

**V4. Lines 22, 24 to 26, 28 to 30, 545, 629. "Given" names fewer results than are used.** No proof is affected. Line 22: the sentence on the closed class needs
Lemmas R1, R2 and R4, the row names R3 only (line 621 has R1 to R3). Lines 24, 206, 209: the proof of Proposition 5 cites Theorem 6.7 for "not 010", and the row has
no "given"; the citation is not needed, because the orbit of T stays in the states without 010 by Lemma 1(b), as the proof of Corollary 3(d) says. Lines 25, 26:
through Proposition 4(b) and Corollary 3(a), Theorems 6 and 7 rest on Lemmas R2 and R3; Theorem 7(b), (c), (d) rest through Proposition 4(c) on Theorem 6.7 directly;
Theorem 7(b), (e) on R4, which the statement in line 246 names and the row in line 26 does not. Lines 28, 545: Corollary 13 uses Lemma 1(c), that is Theorem 6.7. Line 29: the values of k\* use Lemma `lem:kzero` and Theorem `122:thm:kst`(a) (Section 7.2
names the second). Lines 30, 629: Z(n) is computed given Theorem 6.7, because flips with 010 are skipped (Section 8 says so). At n = 34, 42, 50 my runs remove this
condition; at n = 66 it stays. (Second reader: O3, with the same list except Corollary 13.)

**V5. Line 33 and the table of Section 7.3 (lines 372 to 405). Status word, and a computed range that does not cover its use.** The row has the single status OPEN, and contains the computed sentence "It holds at
n = 10, 18, 34, 42, 50, 66 and at no other even n <= 66". The table has no row for n = 64; the sentence is right there by Theorem 7(a), and my run at n = 64 finds the
edge. Correction: status COMPUTED for the sentence (C2; n = 64 by Theorem 7(a)), OPEN for the question. (Second reader: O4.)

**V6. `scripts/q122.c` and the files `out/q122_N.txt`. Minor.** The stored program text was last changed at 02:19:23. The stored outputs were written between 01:43:23
(n <= 30) and 01:50:17 (n = 42), and at 02:16:25 (n = 44): all of them before the last change of the program (`out/author_file_times.txt`). Section 8 says that n = 8, 16, 30, 32 were computed again
and are identical; for the other n the document does not say which text of the program wrote the output. I rebuilt `q122` from the stored text and ran it at every even n from 4 to 42: the three output files of each n are identical byte for byte to the
stored ones (`out/author_rerun.txt`). So the last change did not alter these outputs. n = 44 was not rerun; my own program gives the same numbers there. Correction: say in Section 8 that the outputs
were reproduced with the final text, or which change was made at 02:19.

**V7. Lines 410, 474, 489 to 491; `run_all.sh` lines 3 to 5 and 23. Minor: statements that are in no stored output.** The run times (seven minutes at n = 66, four and
fourteen minutes at n = 42 and 44, 8.5 minutes, the limit of 1300 seconds) and the sentence "for the other even n <= 26 the equality was seen in runs of basinz122
without the stop, which are not stored". The file times are compatible with the run times at n = 42 (01:46:09 to 01:50:17) and at n = 44 (the file was written at 02:16:25, the one before it at 02:02:46). The equality itself holds for my programs at every
even n <= 26 (Section 4). Correction: none needed for the run times; the unstored runs could be stored.

**V8. Comments in two programs. Wording.** `scripts/basin122.c`, line 2: the comment calls the source criterion "Proposition 3 of PROOF_122_even.md"; it is Theorem 7(d)
(second reader: O5). `scripts/sample122.c`, lines 6 to 7 against lines 42 to 44: the header says that a cycle is identified by the smallest state over the cycle and its
rotations; the program takes the smallest over the first 4096 states only, so a rotation class of a longer cycle could be counted twice. In the stored sample it is
not: the exact count is 341 as well (`out/sample_keys_62.txt`).

**V9. `test_122_even.py`. Minor: what no test reads.** The 18 tests pass (2.5 seconds; run from a private directory, so that nothing is written into the author's folder; `out/author_pytest.txt`). Not read by any test: the lists of ring sizes in prose (lines 29 to 35, 316 to 322, 353 to 358, 407,
414 to 422, 430 to 433: for instance "k\* = 1 at n = 4, 6, 10, 14, 18, 30, 34, 42", "Z(n) holds at n = 10, 18, 34, 42, 50, 66", "it fails at n = 26 and at n = 58");
"not at n = 92, 104, 116, 120" (line 507; only the count 56 is read); "(116, 218 and 7 classes)" (line 511); the sentences on the direct preimages of **1** (line 581)
and on the closed class by kappa (lines 611 to 613); the run times. Theorem 6 and Theorem 7(c), (d) are tested through Theorem A (one closed class), never against a
potential. Each of these I checked against the stored outputs by reading or with `check_numbers.py`, and found them right.

## 7. Status words

Apart from V1 and V5, every status says what the body shows. PROVED statements carry complete proofs. COMPUTED statements name their ranges: C1 even n = 4..44; C2
the six sizes; the dichotomy even n = 4..44; the description by palindromes and the fit of Section 7.5 are called descriptions, not conjectures. The sample at n = 62 is
called SAMPLED with its size. Rows (a) and (b) say OPEN from k = 6 and k = 7 on. The numbers in brackets for the paper's statements are right: I counted the
environments of Sections 2 and 6 in the LaTeX source (2.2, 2.3, 2.6, 2.7, 2.8; 6.7, 6.8, 6.10; `sec:open` is 6.2). Every number of the tables of Sections 7.2, 7.3 and 9
is in a stored output of the author (`out/check_numbers.txt`: no difference); the numbers in prose at n = 42, 50, 62 that I looked up (32500492, 774615, 36694794,
4194302, 119359254, 5967962700, 1623, 341, 13454, 116, 218, 7, 56 of 60) are in the stored outputs as well. A scan of the whole document (`out/scan_numbers.txt`):
of its 100 different integers with four or more digits, all occur in a stored output of the author except 10101 and 11001, the binary expansions of 21 and 25, which
are right.

## 8. What I did not check

* The proofs of Theorem `122:thm:checker` [6.7], Corollary `122:cor:k` [6.8] and Theorem `122:thm:kst` [6.10] of the paper. I read their statements and the proofs of
  Lemmas 2.2 to 2.7 and Theorem 2.8. Of `PROOF_154.md` I read the statements of R1 to R5 and the proofs of R1 to R4.
* Potentials from the definition: not computed; the stored sweep was used for n <= 20.
* The census was run up to n = 36 only (it searches about 2^n / n rotation classes). For n = 38, 40, 42, 44 the list of cycles is complete given Theorem 6.7; in
  addition 200000 random states at each of these n end on listed cycles, which is a sample. A census at n = 38 was started at 04:22 and stopped by hand at 04:26:
  by the run at n = 36 it needs about 1400 seconds of processor time, more than the time limit allowed at the share of the machine that I had (`out/run_g1own.log`).
* Z(66) without Theorem 6.7 (all 13306733550 single flips by their orbits) was not run.
* In `q122_N.classes.txt` the columns component, closed and out-degree were compared only through the totals of `q122_N.txt`.
* `run_all.sh` was not run: it writes into the author's folder and needs more than half an hour. Single programs were rebuilt and rerun in a private directory (Section 5).
* The sample at n = 62 was repeated with the author's pseudo-random numbers only; I drew no sample of my own there.
* The Python scripts of the author were not read line by line.
* Corollary 3(c) for n = 104, 116, 120 (the cycle of T is longer than my step limit of 2^24); the proof covers them.

Claude
