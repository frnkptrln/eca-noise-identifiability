# Check of the changes in `proofs_122_even/PROOF_122_even.md` after its two readings

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the session that wrote the proof. The report below is unchanged; its line numbers are those of the document as it stood when it was read (754 lines, sha256 a8efee743d3b7b34...).
>
> * D1: followed as proposed. In `test_122_even.py` the five tests that open the document read it through one function `document()`, and every comparison of a number in prose takes a whole phrase that must stand in the document exactly once (the sentence on the sample of row (a) of Section 0 and of Section 7.4 exactly twice). The paragraph "What the tests read" of Section 8 no longer contains the numbers of the sample, the list of ring sizes or the count of ring sizes, and it says what was wrong before. Tried, as the coordinator of the night asked: `scripts/mutate_doc.py` raises every number of these phrases by one, one number at a time, in a copy of the document in memory and runs the five tests on the copy. Each of the 42 changes makes a test fail, among them 2000, 1623, 341 (in each of its places), 13454, the three numbers 116, 218 and 7, the count 56 and each of 92, 104, 116, 120 (`out/mutate_doc.txt`). Table rows and the lines of `out/kinks122.txt` and `out/kappa_cycles.txt` are still compared as "the line stands in the document"; the paragraph says so.
> * D2: followed as proposed, in row C1 of Section 0 and in the first paragraph of Section 7.2: "Lemma `lem:kzero` [2.2] and, for k* = 1, in addition Theorem `122:thm:kst` [6.10](a)". Row C1 of Section 10 was right in this point.
> * D3: followed, in both ways proposed. Lemma `lem:edge` [2.3] is named in rows C1 and C2 of Section 0, in Section 7.2 (first paragraph and the sentence on n = 42), in Sections 7.3 and 7.6 and in rows C1 and C2 of Section 10. Section 8 now says at its start that the programs compute single flips of periodic states and the cycles on which their orbits end, and that these are the edges of G1 by Lemma `lem:edge` [2.3].
> * D4: followed as proposed. Theorem 7 (row of Section 0 and the statement): Theorem `122:thm:checker` [6.7] "through Proposition 4(c), in (a) to (d), and through Lemma 1(c) in (a)"; the row of Section 10 has the same without the parts. Proposition 4(c) (row of Section 0, the statement, row of Section 10): "and, through (b), Lemma R1".
> * D5: followed as proposed. Row V3 of Section 11 now reads: "given Proposition 4(b)" stands in rows C2 and in Sections 7.2, 7.3 and 7.6; the other places refer to C2.
> * D6: followed, in the rewritten paragraph "What the tests read". (i) "Five read stored outputs and not the document" in place of "stored outputs of this folder only". (ii) The pair `out/basinz122_N.txt` against the in-degree of {0} in `out/q122_N.txt` is named. (iii) "The verification checked the lists named in its finding V9", and the comparison of the list of Section 7.6 is named as one that this report made.
> * D7: followed as proposed. Row "Z(n), n <= 66" of Section 0: "COMPUTED (C2) at these six n; the existence of an edge into {0} COMPUTED at n = 26 (C1; also the table of Section 7.3) and at n = 58 (C2)". The dichotomy, in its rows of Sections 0 and 10 and in Section 7.5: "COMPUTED for even n = 4..44 (C1, under its conditions)".
> * D8: followed as proposed. The head now says that in the night nothing outside `proofs_122_even/` was changed and that the author afterwards wrote the blocks that stand at the heads of the reports. The list "Not checked" of Section 10 says that `run_all.sh` was changed after its one run (n = 64, the runs of `basinz122` without the stop, and now the call of `scripts/mutate_doc.py`), that these commands were run by hand and that the rest was not run again.
> * D9: followed as proposed. Section 7.6, first point: "For every even n >= 8, CB is selected iff {0} is (PROVED, Theorem 7(c))."
> * The addition in Section 2 of the report (for n = 2^k - 2 with CB selected, k* = 0 iff some cycle other than {0} and CB is selected) is named in Section 13 of the document as a statement of the report. It is not among the statements of the document, and the document does not use it.
> * The head, the list "Not checked" of Section 10 and the last sentences of Sections 11 and 12 now say that a separate session read the changes of Sections 11 and 12 without verifying the unchanged proofs again, that it and the second reading were both sessions of Claude Opus 5.6, and that what was changed after that reading was read by no separate session.
> * `python3 -m pytest proofs_122_even/test_122_even.py -q -p no:cacheprovider` after the changes: 20 passed. Section 13 of the document lists the changes. They were made by the session that wrote the proof, after this check, and were read by no separate session. So what this report quotes holds for the document as it stood (754 lines). Of the other files of `proofs_122_even/`, `test_122_even.py` and `run_all.sh` differ now, and `scripts/mutate_doc.py` and `out/mutate_doc.txt` are new; no other program and no other stored output was changed.
> * Added by Claude in the conversation that started the sessions of that night. Paths that begin with `/home/claude/` are those of the machine of that night: `/home/claude/eca-noise-identifiability` is this repository, and
>   `/home/claude/nacht/check/new_122_even/` is this folder. The private copy of the proof folder in which the check ran the tests (`copy/`) and its scratch files are not kept. The check was started as a session of Claude Opus 5.6.

23 December 2026, 05:22 CET. Reader: Claude Opus 5.6 (`claude-opus-5-6`). I wrote none of the files that I read. Line numbers are those of the document as changed (754 lines).

## Verdict

All fourteen findings are handled in substance as stated. No numbered mathematical statement changed in substance, and I found no wrong mathematical statement and no gap in a proof in the changed places.
One new statement about the tests is wrong (D1). The other eight findings are wording (3) or minor (5).

## 1. The fourteen findings

| finding | handled as stated | changed place right | new wording and remark |
|---|---|---|---|
| V1 | yes | yes | Line 473: "for even n >= 8 not of the form 2^k - 2 the condition is sufficient (PROVED, Theorem 6)"; line 474: "at n = 14 and 30 it is not (COMPUTED); for n = 2^k - 2 with k >= 6 this is OPEN". Lines 286 to 287 (Remark 3), 244 to 246 and 687 agree with it |
| V2 | yes | yes | Line 1: "for n >= 8 not of the form 2^k - 2, k* = 0 exactly if the checkerboard cycle is selected" |
| V3 | yes | yes | Line 36: "except the flips with a code 010 and the flips that give a checkerboard state"; lines 387 to 391, 430 to 435, 490, 491, 525 to 527, 684. The row V3 itself says a little too much about the places (D5) |
| V4 | yes | yes, with remainders | Lines 28, 29, 31 to 36, 171, 183 to 186, 217, 237, 257 to 259, 301, 312, 340, 475, 600, 676 to 684. Every item of the list of V4 is done. What V4 did not list: D2, D3, D4 |
| V5 | yes | yes | Line 39: "COMPUTED (C2) at these six n and, for the existence of an edge into {0}, at n = 26 and 58; PROVED at the other n"; line 40 OPEN; line 425 is the row n = 64. Remark on n = 26: D7 |
| V6 | yes | yes | Lines 517 to 521: "changed once more at 02:19, in two comment lines of its header"; agrees with V6 (42 is the last n reproduced; n = 44 not) |
| V7 | yes | yes | Line 525: "are now stored (`out/basinzfull122_N.txt`, added after the verification, finding V7)"; line 439: run times "are in no stored output" |
| V8 | yes | yes | Lines 546 to 547; the diffs of the three C files touch comments only |
| V9 | yes | no | Lines 549 to 566. The paragraph is false for the sample numbers (D1) and imprecise in two sentences (D6) |
| O1 | yes | yes | As V1 |
| O2 | yes | yes | As V2 |
| O3 | yes | yes, with remainders | As V4 |
| O4 | yes | yes | As V5 |
| O5 | yes | yes | `scripts/basin122.c`, line 2: "Theorem 7(d) of PROOF_122_even.md" |

The text of the second reading under the author's block is identical to the reader's `REPORT.md`.

## 2. "The checkerboard cycle is selected" as a condition for k* = 0

True as worded, with the right status, in lines 1, 31, 44 to 45, 236, 244 to 246, 284, 286 to 287, 473 to 474 and 687.

* Even n >= 8 not of the form 2^k - 2: PROVED (Theorem 6). Every place has both restrictions.
* n = 14 and 30: COMPUTED. The table of Section 7.2 has CB in K, one closed class and k* = 1.
* n = 2^k - 2, k >= 6: OPEN in lines 246, 287, 474 and 687.
* n = 4: CB is selected and k* = 1 (line 345). No sentence claims sufficiency there, because n >= 8 is required. n = 6: line 244 has CB selected and k* = 1 (COMPUTED); this is outside the range of Theorem 6 in two ways, and the document does not claim more.
* Lines 245 to 246 say that k* = 0 at n = 2^k - 2 "would need a second selected closed class whose states contain 001, 011, 100, 110, 111". This is right. In fact every cycle other than {0} and CB has all five codes when 4 does not divide n.
  Reason: its states are not constant and have no 010, so 011 and 110 occur. If 001 and 100 never occur, all zero runs have length 1 in every state. By the run lengths in the proof of Lemma 11 the states are then rotations of (1110)^j, and 4 divides n.
  If 111 never occurs, all runs of ones have length 2 in every state. A state x of the cycle has a run of at least three zeros (F x is not **1**), and by Lemma 1(a) F x then has a run of ones of length at least 4, a contradiction.
  The stored class files agree (`five_codes.txt`, n = 6, 10, ..., 42). So for n = 2^k - 2 with CB selected, k* = 0 iff some cycle other than {0} and CB is selected. This is an addition, not a correction.

## 3. Proofs and citations that were touched

(a) Proposition 5 (line 217): "T has no code 010, so no state of its orbit has one (Lemma 1(b)), and 010 does not occur." This suffices. T is one run of three ones and one run of n - 3 >= 5 zeros, so T is in N. F maps N into N. Every state of Omega lies on the orbit of T.
The rest of the proof uses Theorem 2, Corollary 3(c), (d), the folding step of the proof of Corollary 3(a) (which does not use Lemma R3) and Lemma 1(a). So the proposition needs no result from outside the document.

(b) The completed "given" clauses:

| place | complete | named without use |
|---|---|---|
| Corollary 3, row and line 171 | yes (R1, R2, R3) | nothing; R4 is marked as the special case |
| Proposition 4 | (a), (b) yes; (c) uses "{0} -> CB is an edge by (b)", that is Lemma R1, which is not named for (c) (D4) | nothing |
| Theorem 6 | yes; R1 and Theorem `122:thm:checker` are rightly not named | nothing |
| Theorem 7 | all names are there; one path is missing (D4) | nothing |
| Proposition 9 | yes (`lem:edge`; Lemma 8 and Lemma 1(a) are internal) | nothing |
| Corollary 10 | yes | nothing |
| Corollary 13 | yes | nothing |
| C1 | no: `lem:kzero` is needed for k* = 1 as well (D2); `lem:edge` is missing (D3) | nothing |
| C2 | `lem:edge` is missing (D3) | nothing |

I compared these with the wording of `lem:kzero`, `lem:edge`, `lem:closure`, `lem:inclosed`, `thm:A`, `122:thm:checker`, `122:cor:k`, `122:thm:kst` in the paper and of Lemmas R1, R2, R4 in `PROOF_154.md`. Hypotheses and ranges fit.

(c) No numbered statement (Lemma 1 to Corollary 13) changed in substance. The diff shows only added "given" clauses in the statements of Proposition 4, Theorems 6 and 7, Proposition 9 and Corollaries 10 and 13. Rows C2 and the row on Z(n) changed in what they say is computed; that is V3 and V5.

## 4. The computed statements

* Rows C1 and C2 and Sections 7.2, 7.3, 8 and 10 say what the programs compute. `basinz122.c` skips the flips that give 0, c_odd or c_even and the flips with an isolated one; the text says so in each of these places. The step to Z(n) by Theorem `122:thm:checker` and Proposition 4(b) is named in lines 36, 376, 387 to 390, 429 and 684. Proposition 4(b) applies at every n = 2 (mod 8), because n + 2 = 4 (mod 8) and n + 2 > 4.
* Row n = 64 (line 425) equals `out/basinz122_64.txt`: 2 classes, 2 states, stopped at the first hit, witness **1** + e_0. A build from the stored text gives the same file byte for byte.
* The twelve files `out/basinzfull122_N.txt` (even N = 4 to 26) are complete runs (no stop, not truncated). In each the number of states in the basin of 0 equals `basin_of_zero` in `out/basin122_N.txt` (for instance 13246 at N = 14, 214242 at N = 26), and no edge is reported exactly at N = 10 and 18. I ran both programs again from the stored text for all twelve N: all 24 files are identical byte for byte.
* What both readers did at n = 34, 42, 50 and 66 (lines 36, 432 to 435, 698, 708) agrees with the two reports and with `z66.txt`, `z42nf.txt` and the `basin_nf` runs.

## 5. Head, "Not checked", weakest steps, n = 74

* Head (lines 5 to 10): agrees with the two reports.
* n = 74 (lines 437 to 438, 709, 733): 1750 seconds, time limit, no hit, basin not finished, nothing decided. This is what the verification and `run_basin.log` say.
* Weakest step 4 (lines 696 to 699): agrees with the reports, including that all three values rest on Theorem `122:thm:checker` through Proposition 4(c).
* "Not checked" (lines 702 to 712): agrees with the reports. Two sentences in the document need a small addition (D6, D8).

## 6. The tests

On the unchanged copy 20 tests pass (1.2 seconds). The counts of the paragraph (20 = 10 + 5 + 5) are right. I made 19 changes in the copy, one at a time (`mutate.py`, output `mutate.txt`), and restored it after them.

| line | change | the paragraph says | result |
|---|---|---|---|
| 546 | "(116, 218 and 7 classes)" to 117 | read | **all tests pass** |
| 546 | 13454 to 13455 | read | **all tests pass** |
| 546 | 1623 to 1632 | read | **all tests pass** |
| 546 | 341 to 342 (the whole line) | read | **all tests pass** |
| 41 | 1623 to 1632 | read | **all tests pass** |
| 35 | list of row C1, 42 to 44 | read | `test_lists_in_prose` fails |
| 429 | list of Z(n), 66 to 58 | read | `test_lists_in_prose` fails |
| 542 | list 92, 104, 116, 120 | read | `test_lists_in_prose` fails |
| 542 | 56 of 60 to 57 | read | `test_numbers_of_the_document` fails |
| 425 | row n = 64 of Section 7.3 | read | `test_tables_of_the_document` fails |
| 362 | row n = 38 of Section 7.2 | read | `test_tables_of_the_document` fails |
| 377 | 36694794 | read | `test_prose_numbers_at_42` fails |
| 431 | 5967962700 | read | `test_prose_numbers_at_50` fails |
| 459, 476, 36, 636, 436, 367 | four lists of ring sizes, "10 and 36", "seven minutes" | not read | all tests pass, as the paragraph says |

## 7. Consistency

I found no place where the same mathematical claim carries two different statuses. The remaining differences are in D2, D7 and D9.

## 8. Findings

**D1. Lines 558 to 559 and 562 to 563; `test_122_even.py`, `test_numbers_of_the_document` and `test_lists_in_prose`. Wrong statement (about the tests, not about rule 122).** The paragraph says that the tests read 2000, 1623, 341, 13454 and "(116, 218 and 7 classes)" of the document. The tests only ask whether the string occurs somewhere in the document, and the paragraph itself now contains all five strings.
So a wrong number in line 41, 449 or 546 is not noticed. For 13454 the paragraph removed a check that worked before: in the document as it was read, 13454 stood in one place only. For "(116, 218 and 7 classes)" the new test was without effect from the start. The numbers themselves are right.
Correction: let the tests compare whole phrases that occur once ("1623 orbits end on {0}", "end on 341 rotation classes of cycles (largest period met: 13454)", "(116, 218 and 7 classes). This is a sample") and leave the literal numbers out of the paragraph. Or say in the paragraph that these numbers are not effectively read.

**D2. Lines 35 and 340. Wording.** "Lemma `lem:kzero` [2.2] (for k* = 0) and Theorem `122:thm:kst` [6.10](a) (for k* = 1)". Theorem [6.10](a) gives k* <= 1 only. That k* >= 1 where a code is missing is the other direction of Lemma `lem:kzero`; the proof of Theorem 7(e) cites it for this (line 281).
Correction: "Lemma `lem:kzero` [2.2] and, for k* = 1, in addition Theorem `122:thm:kst` [6.10](a)". Line 683 is right as it stands.

**D3. Lines 35, 36, 340, 376, 429, 477, 683, 684. Wording.** The programs compute single flips and the cycles on which their orbits end. That these are the edges of G1 is Lemma `lem:edge` [2.3], because G1 is defined by V(C, C') = 1. The "given" of C1 and C2 does not name it; neither report asked for it. Correction: add Lemma `lem:edge` [2.3] in rows C1 and C2 of Sections 0 and 10, or one sentence at the start of Section 8.

**D4. Lines 29, 32, 185 to 186, 257 to 258, 677, 680. Wording.** The proof of Theorem 7(a) uses Theorem `122:thm:checker` also directly, through Lemma 1(c) ("y is periodic and not a checkerboard state, so y is in N", line 263); the text names only the way through Proposition 4(c). Proposition 4(c) uses Lemma R1 through (b) for the edge {0} -> CB (line 210), which its "given" does not name.
No proof is affected. Correction: "(through Proposition 4(c), in (a) to (d), and through Lemma 1(c) in (a))"; for Proposition 4(c) add "and (b)".

**D5. Line 725 (row V3). Minor.** "'given Proposition 4(b)' stands wherever Z(n) is called computed" is not literally true: lines 39, 445, 451 and 459 call Z(n) computed, or say that it holds, without it, and refer at most to C2. Correction: "stands in rows C2 and in Sections 7.2, 7.3 and 7.6; the other places refer to C2".

**D6. Lines 550 to 554 and 566. Minor.** (i) Five tests read "stored outputs of this folder only", but `test_stored_graphs_and_statements` also reads `proofs_open_c/out/g1/`, as the next sentence says. (ii) The pairs of compared files omit `out/basinz122_N.txt` against the in-degrees of `out/q122_N.txt` (`test_stored_basin_outputs_agree_with_graphs`).
(iii) "The verification checked the lists that no test reads ... (V9)": the line list of V9 does not contain the lists of Section 7.6, which the paragraph names as unread. I compared the list of line 476 with `out/summary_122_even.md` and the table of Section 7.3; it is right. Correction: delete "only", add the pair, and write "the lists named in V9".

**D7. Lines 38, 39 and 686. Minor.** Line 39 cites C2 for n = 26, but row C2 names no result at n = 26; the source is C1 or the table of Section 7.3. The dichotomy is COMPUTED for even n = 4..44 without a condition (lines 38, 686), while C1, on which it rests, is given Theorem `122:thm:checker` (for n <= 36 the verification's census removes this condition). Correction: "(C1 at n = 26, C2 at n = 58)"; "COMPUTED for even n = 4..44 (C1, under its conditions)".

**D8. Lines 4 and 703. Minor.** "`run_all.sh` as a whole was run once, in the night" does not say that the script was changed after that run (n = 64, and the runs without the stop). "Nothing outside `proofs_122_even/` was changed" is true for the night, but the author has since added a block to each of the two report files. Correction: one clause each.

**D9. Line 474. Minor.** "CB is selected iff {0} is (PROVED, Theorem 7(c))" has no range; the theorem is for even n >= 8, and the list is meant for the paper, where the item covers n >= 4. Correction: add "for every even n >= 8".

By seriousness: wrong statement 1 (D1, about the tests); gap in a proof 0; status that claims more than is shown 0; wording 3 (D2, D3, D4); minor 5 (D5 to D9).

## 9. Not checked

* The unchanged proofs were not verified again; I read them only as far as the changed citations need.
* The proofs of the cited results of the paper and of Lemmas R1 to R4 were not read again, only the statements.
* The long runs (`q122`, `basin122` at n = 34, 42, 50, `basinz122` at n = 34 and above except 64, `sample122`, `ttest122`) were not repeated. The author's statements on his reruns (line 730) and on file times and scratch files (lines 517 to 539) were not checked beyond their agreement with the reports.
* `run_all.sh` was read in the diff, not run.
* The text of the verification under the author's block was not compared with an earlier copy, because I found none.
