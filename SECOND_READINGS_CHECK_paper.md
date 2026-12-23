# Check of the changes after the second readings of Sections 3.3 and 5.1

> **Handling of the points.** Added on 23 December 2026 by Claude, in the conversation that started the two readings and made the changes. The report below is unchanged; its line numbers are those of the files as they stood
> when it was read, before the changes listed here and before the commit. `/home/claude/wt/r73` is this repository on the branch `rules-73-37-45-30`; the programs and outputs of the check
> (`/home/claude/nacht/check/paper2/`) are in `second_readings_check_paper/`.
>
> * E1: applied as proposed. The entry of Table 2 for rule 154 reads "inside M a flip stays on its cycle or joins two cycles in both directions".
> * E2: applied. "Two parts", without "the", in the paper, in `README.md` and in `paper/TRACE.md`; each of the three places names the third part, Section 5.2 with the rest of Appendix B, and says that it was read in its
>   proof document.
> * E3: applied nearly as proposed: "a flip of (3) that leads to another cycle gives an edge of G_1, in both directions when both states are periodic; a flip that leaves the quantity unchanged can also stay on its cycle.
>   Swap and split of rule 94 consist of two such flips each, through a cycle of period 2."
> * E4: applied as proposed.
> * E5: applied. Part O of `paper/TRACE.md` names the statements for which the reading of rule 94 gave a verdict.
> * E6: applied: "Section 3.3 with Appendix A and Section 5.1 with Lemmas B.1 to B.7".
> * E7: the two counts are gone from Part O.
> * The three placeholders that the report names are filled. They say that this check took place and what it found.
> * `test_sentences_changed_after_the_second_readings` now reads the final words of E1, E3 and E4 and computes the example of E1 on four cells. What was changed after this reading (the points above, the test, the three
>   filled places, the page count, this head) was read by no separate session.

* Date: 23 December 2026, 05:48 (Europe/Berlin). Started 05:46.
* Reader: a session of Claude; its system states the model Opus 5.6 (`claude-opus-5-6`). I made none of the changes.
* Object: `/home/claude/wt/r73`, commit 57aeb00 with the uncommitted changes. Line numbers without a file name are those of the changed `paper/ring_size_paper.tex`.

## Verdict

All six findings are handled as the two blocks say, and no change introduces an error into a definition, statement or proof.
Seven points remain. Two are wrong statements: a table entry on rule 154 that has the same fault as the corrected sentence of Section 4 (E1, an old sentence), and a new sentence on the record that forgets Section 5.2 (E2). Two are wording (E3, E4) and three are minor (E5 to E7).

## The six findings

| finding | new words, line | handled as stated | changed place right |
|---|---|---|---|
| 94, O1 | l. 1462-1463: "on the block words, the states whose frozen set is the whole ring, a second number takes over, the number a of short blocks, and for 3 \| n, n >= 6, the set that no single flip leaves consists of the block words with a = 0" | yes | yes |
| 94, O2 | l. 1418: "(for rule 94, where it consists of three closed classes, together with Lemma 2.4)" | yes | yes; "it" is explained in the caption only (E4) |
| 94, O3 | l. 2923-2924: "(the shift commutes with 1+tau and has finite order, so some power of the composed map is a power of 1+tau)"; l. 2931: "(a state that is doubled for both values of p has equal neighbouring cells throughout and is constant)" | yes | yes |
| 94, O4 | l. 1115: "Let n >= 5." | yes | yes |
| 26, O1 | l. 1414-1415: "a move of (3) that leads to another cycle is an edge of G_1, in both directions when both states are periodic; a move that leaves the quantity unchanged can also stay on its cycle" | yes | yes for a single flip; see E3 for swap and split, and E1 for the table |
| 26, O2 | l. 1485-1486: "the number of ones of x whose next one in cyclic order lies on a cell of the other parity (chi(x) = 0 if x has fewer than two ones, and chi(x) = 2 if x has exactly two ones, on cells of different parity)" | yes | yes |

## Question 2: the mathematics

**(a) Section 4, the moves.** The sentence is Lemma 2.3 for a single flip. A move that changes the quantity cannot stay on its cycle, because the quantity is constant on every cycle; so the sentence does not mislead there. Computed: the quantity is constant on every cycle, and no flip to a periodic state on the same cycle changes it, for rules 43, 142, 26, 94 (n = 3..12) and 154 (even n = 4..12).

* 43, 142: slides leave w unchanged and can stay on the cycle; the lemma on slides (`43:lem:slides`) says so ("equal or joined"). Right.
* 154: the quantity has two values. Flips inside M leave it unchanged and can stay on the cycle, as Lemma 3.8(a) says. The sentence is right; the table entry is not (E1).
* 26: flips of free cells stay on the cycle for 160 of 960 pairs at n = 10 and 384 of 4032 at n = 12, none at n = 6 and 8. These are the numbers of the reading. Right.
* 94: growth, freezing flips and merge lead to another cycle by one flip. Swap and split are two flips each (E3).

**(b) The bracket on rule 94.** True for 3 | n, n >= 6: by Theorem 3.43(i) the closed classes are {A_1}, {A_2}, {A_3}, and Step 5 uses Theorem 2.8 and then Lemma 2.4. It stands in the branch "a set that no single flip leaves", which for rule 94 is the case 3 | n; n = 3 is excepted by the first sentence of the section.

**(c) The caption of Table 2.** "The states whose frozen set is the whole ring" is Lemma 3.30, for every n >= 3. The state of all ones has no 101, so its frozen set is empty, and it is not a block word (a block word has a 0). At n = 3 the block words are the three rotations of 011, at n = 4 the two checkerboards; all are fully frozen. Computed: equality of the two sets for n = 3..14. The block words with a = 0 are the crystal phases; no edge leaves them for 3 | n, n >= 6 (Lemma 3.32; computed n = 6, 9, 12), and at n = 3 an edge leaves each of them. The range is right.

**(d) "Idea".** Every sentence holds for n >= 5. Freezing and block words: n >= 3. Suitable flip and path to a block word: Lemma 3.31, n >= 5 (computed n = 5..14). Swap needs n >= 5, merge n >= 6, split n >= 8; on smaller rings the blocks they need do not occur. The windows have 2, 3 and 5 cells, so "at most five" is right. For 3 | n, n >= 5 means n >= 6, which Lemma 3.32 needs. The sentences on 3 not dividing n are Lemmas 3.41 and 3.37 and Theorem 3.43(ii), n >= 5.

**(e) Lemma 3.36.** First clause: F^2 acts on v as tau^(-1)(1+tau)^2 up to the direction of the shift. The factors commute and tau^h = 1, so the h-th power is (1+tau)^(2h). A map and its positive powers have the same periodic points, so the clause is a correct reason, for both p. Second clause: doubled for p = 0 gives equality of cells 2k and 2k+1, doubled for p = 1 of cells 2k+1 and 2k+2; so all neighbours are equal and the state is constant. The sentence before has shown that a non-zero v in P_h is not constant. Both stand where they are needed.

**(f) chi.** On all states for even n = 4..14 the new words, the old words read with ordered pairs, and Definition 5.10 give the same number; it is even, and it is 0 iff x is in E or O. No violation. For exactly two ones of different parity it is 2.

## Question 3: the record

Right: six findings, 4 and 2; the file and folder names; "Lemmas B.1 to B.7"; "Lemma 3.36", "Definition 5.1", "Table 2", "Lemma 2.4"; the table of Part O; "neither found a false statement or a gap"; tests on all states of small rings; the comparison with the abstract, the introduction and Section 4; the example at n = 10. Not right or inexact: E2, E5, E6, E7.

## Question 4: the test

The added part tests what Part O says: the new words at four places, that the old words are gone (three phrases; the fourth place, the bracket on rule 94, is an insertion and had no old words), and the example. I ran the body of this test function alone: it passes. The comment is true: x = 1001000000 has the sources 0 and 3, domains of lengths 3 and 7, the free cells 2, 5, 7, 9; the cycle has length 20 and F^10 x = x + e_7. The caption of Table 2 and the two clauses of Lemma 3.36 are read by no test; Part O does not claim that they are.

## Question 5: other places

* chi: no other place of the paper uses the old words. The proof of Lemma 5.3 (cyclic changes of parity), Table 2 ("the number of parity changes"), the text after Definition 5.10 and Lemma 5.4 fit the new words.
* `paper/TRACE.md`: the rows for Definition 5.1 (l. 104), Lemma 3.36 (l. 90) and Lemma 2.4 do not quote the changed words and stay right. Part H has no row on Definition 5.1, Section 4 or "Idea".
* Section 4: Table 2, row 154 (E1).

## Points

**E1. Wrong statement (old, not made by the changes; no proof uses it). Table 2, row 154, l. 1445-1446.** "inside M every flip joins two cycles in both directions". A flip inside M can stay on its cycle; Lemma 3.8(a), which the entry cites, says "either C_y = C or both ... are edges". Computed (pairs of a state of M and a cell with both states in M): 8 of 24 stay at n = 4 (for example 1100 and the flip of cell 2), 36 of 252 at n = 6, 16 of 1680 at n = 8, 780 of 9300 at n = 10, 792 of 46872 at n = 12. This is the fault of finding O1 for rule 26, and the entry now contradicts the new sentence at l. 1415.
*Correction:* "inside M a flip stays on its cycle or joins two cycles in both directions".

**E2. Wrong statement (on the record). l. 2671; `README.md` l. 202 and l. 247; `paper/TRACE.md` l. 1072.** "the two parts of this paper that are proved in its own text and are not formalized in Lean". There is a third: Section 5.2 with Lemmas B.8 to B.10 and the other proofs of Appendix B is also proved in the text and not in Lean (`README.md` says that rules 94 and 26 are not formalized). Its second reading is `SECOND_READING_26_all.md`, which read the proof document and compared the statements of the paper with it.
*Correction:* "two parts of this paper that are proved in its own text and are not formalized in Lean" (without "the"), and, if wanted, "the third, Section 5.2 with the rest of Appendix B, had been read in its proof document (`SECOND_READING_26_all.md`)".

**E3. Wording. l. 1414.** "a move of (3) that leads to another cycle is an edge of G_1". Table 2 lists swap and split of rule 94 as moves of (3). Each consists of two flips through a 2-cycle D (Lemmas 3.38 and 3.40), and the block words at its two ends are not joined by an edge: computed for every swap (n = 5..14) and every split (n = 8..14), no single edge. The old sentence had the same fault.
*Correction:* "a flip of (3) that leads to another cycle gives an edge of G_1, ...; swap and split of rule 94 are two such flips, through a cycle of period 2".

**E4. Wording. l. 1416-1418.** In the text "it" is the set of cycles with the extreme value of the quantity. For rule 94 the quantity of Table 2 is the set of cells that are not frozen, and its extreme value is taken by all block words, which are not three closed classes. Only the caption says that the number a takes over.
*Correction:* "(for rule 94, where it is the set of the block words with a = 0 and consists of three closed classes, together with Lemma 2.4)".

**E5. Minor. `paper/TRACE.md` l. 1074.** "Each gave a verdict for every numbered statement". The report on rule 94 says that of Propositions 3.45 and 3.46 only the statements were read and that their proofs were not examined; they and Corollary 3.47 are not in its table. The proofs were read on the same day in `SECOND_READING_open_c_94.md`. The paper (l. 2671-2673) and `README.md` name Section 3.3 without this exception.
*Correction:* add in Part O "(for rule 94 without the proofs of Propositions 3.45 and 3.46, which `SECOND_READING_open_c_94.md` had read)", and a short form of it in the paper.

**E6. Minor. `.zenodo.json`, notes.** "Sections 3.3 and 5.1 of the paper with their appendices": of Appendix B only Lemmas B.1 to B.7 were read as part of this.
*Correction:* "Sections 3.3 and 5.1 of the paper with their proofs in the appendices".

**E7. Minor. `paper/TRACE.md` l. 1086 and l. 1088.** "five sentences on these two readings": there are four now (l. 2671-2675); the number is right only if `@@CHECK2@@` becomes one sentence. "two sentences in its statement on the use of AI" (`README.md`): there is one, with a colon and a semicolon.
*Correction:* count again after the placeholders are filled.

## Not checked

* The PDF was not built and the test file was not run as a whole. Numbers of statements were taken from the stored PDF.
* The proofs of the lemmas that the changed sentences cite were read only as far as the questions needed; Lemma 3.32 for general n rests on its proof in the paper.
* The programs in the two `second_reading_*` folders were neither read nor run.
* The texts that will replace the three placeholders.

Own programs: `check.py` (output `check.out`), `check2.py` (output `check2.out`), in this folder.

---

# Second part. Check of the changes after the readings of Section 5.2 and of "the rest" in the words of the paper

> **Handling of the points.** Added on 23 December 2026 by Claude, in the conversation that started the readings and made the changes. The report below is unchanged; its line numbers are those of the files as they stood
> when it was read, before the changes listed here and before the commit. `/home/claude/wt/r73` is this repository on the branch `rules-73-37-45-30`; the programs and outputs of the check
> (`/home/claude/nacht/check/paper3/`) are in `second_readings_check_paper/part2/`.
>
> * G1: the sentence in the head of `SECOND_READING_paper_rest.md` is corrected as proposed.
> * G2: applied as proposed: "one flip of 0 leads to a cycle of quiet states with one run of ones" (computed again for n = 11 to 40 before the sentence was written).
> * G3: applied: "one flip leads from every quiet state with m runs to the cycle of a rotation of the explicit state", and "from a suitable quiet state with m - 1 runs".
> * G4: applied in the paper, in `paper/TRACE.md` and in `README.md`: "further parts of this paper in its own words, most of which had so far been read a second time in the documents".
> * G5: the entry of `README.md` says which changes each part of this file read.
> * G6: applied in `paper/TRACE.md` ("that it compared", and what was not compared) and in `README.md` ("one of them in part").
> * G7: the docstring of the test names the three places and the computation; the PDF is built again after these changes; the sentences on the build say "the paper's own text".
> * G8: applied as proposed, and the test reads the new words.
> * The placeholders that the report names are filled. What was changed after this reading (the points above, the filled places, this head) was read by no separate session.

* Date: 23 December 2026, 06:18 (Europe/Berlin). Started 06:15.
* Reader: a session of Claude; its system states the model Opus 5.6 (`claude-opus-5-6`). I made none of the changes.
* Object: `/home/claude/wt/r73`, commit 177d1fb with the uncommitted changes; `paper/ring_size_paper.tex` has sha256 88a5a05ff979290c (first 16 digits). Line numbers without a file name are those of this file.
* The placeholders `@@CHECK3...@@` are not findings.

## Verdict

The three changed places of the paper are right as mathematics, and no change introduces an error into a statement or a proof. All three findings are handled as the two blocks say; the reason that one block gives for the part of O2 that was not applied is not right (G1).
There are eight points: one wrong statement, in the record and not in the paper; four on wording; three minor.

## 1. The three findings

| finding | handled as stated | the changed place right | new words |
|---|---|---|---|
| Section 5.2, O1 | yes; the text is the proposed one, word for word; the two other examples are unchanged, as the block says | yes | l. 1850-1851: "are the only values that satisfy them at n = 12, but (7) also gives p 2^a <= l(2^a+1), which they violate; so no cycle contains 111 there" |
| the rest, O1 | yes; close to the proposed words, n = 6m apart, two flips in each direction | yes; two steps are left unsaid (G2, G3) | l. 2465-2468: "If 6 does not divide n, every cycle therefore has a path to ..."; "If n = 6m, a quiet state with m-1 runs of ones has only six spare cells and one with m runs has none. Here one flip leads ..."; "So in both cases there is a cycle that can be reached from every cycle" |
| the rest, O2 | yes, in part, as the block says; the reason for the part not applied is wrong (G1) | yes | l. 2050-2051: "(the orbits are in `proofs_45/out/`; at n = 64 the orbit was followed until a state recurred up to a rotation, as the document on rule 45 describes)" |

Apart from the quoted blocks, the two filed reports are those in `/home/claude/nacht/opus/paper_26_all/` and `paper_rest/`, and the two folders hold the same files, without `out/` (278 files) of the second.

## 2. The mathematics

### (a) The remark after Theorem 5.14

* *The triples.* The theorem has p >= 1 and l >= 1. At n = 12 the length d = 2^(a+1)+1 is 3 or 5 or 9. For d = 3, 12 = p + 3l with p even and positive leaves l = 2, p = 6 only (l = 1, 3 give p = 9, 3). For d = 5 (a = 1), l must be even, so l = 2, p = 2, and l/2 = 1 is not congruent to p. For d = 9 (a = 2), l = 1 is not divisible by 4. So (0, 2, 6) is the only triple. My program agrees. (With p = 0 the formulas would also admit a = 0, l = 4; the theorem excludes this, because p >= 1 on its cycles.)
* *The inequality.* In Step 5, l(2^a+1) is the sum of the p numbers L_Q. By Step 4 each L_Q is T' - T with T' > T, so positive, and 2^a divides it; so each is at least 2^a. This gives p 2^a <= l(2^a+1). For (0, 2, 6) it reads 6 <= 4, which is false.
* *The conclusion.* By the first sentence of the theorem a cycle with 111 has p >= 1; it would have a triple that satisfies (a), (b) and the inequality. There is none at n = 12. The equation number (7) is right: `26:eq:lap` is the fourth numbered equation of Section 5.2, after (4), (5) and (6).
* *Program.* Of the 4096 states on 12 cells 847 lie on cycles of rule 26, and none of them contains 111. For n = 3..16 there are cycles with 111 exactly at n = 5, 8, 10, 11, 13, 14, 15, 16, which are the n that have a triple with (a), (b) and the inequality.

### (b) The outline for Theorem 6.13(b)

* *6 does not divide n.* Let m = floor(n/6). For k < m at least 6 + 1 = 7 cells are spare, so the step from k to k+1 applies for 1 <= k < m; and n - 6m >= 1, so the cycles with m runs are joined. With the end of the paragraph on borders ("every cycle has a path to a cycle of quiet states") every cycle reaches the cycles with m runs, for every n >= 11, if the constant cycle, which has no run of ones, also has a path to a cycle with one run. That is true (G2) but not said. It matters most at n = 11, where m = 1.
* *n = 6m.* Here m >= 2. The step from k to k+1 covers 1 <= k <= m-2, because n - 6k >= 12. For k = m-1 exactly six cells are spare, for k = m none: both statements are right. From (0000 11)^m the flip of the second one of a run 11 gives a rotation of w; all quiet states with m runs are rotations of this state. The flip of the single one of w gives 0^10 11 (0000 11)^(m-2), with m-1 runs. In the other direction the flip of the fifth zero of 0^10 gives w, and the flip of the zero after the single one of w gives (0000 11)^m. So the four one-flip steps are right for every m >= 2.
* *The conclusion.* Every cycle reaches the cycles with m-1 runs: those with m runs through the cycle of a rotation of w, the others by the steps up. These cycles are joined with one another because 6(m-1) < n. From them the cycles with m runs are reached through the cycle of w. This is what the last sentence says. It gives the unique closed class and the second half of (b).
* *Against the document.* The two paragraphs "There is a cycle ..." and "A cycle to which ..." of `PROOF_37.md`, Section 7, contain the same steps. The document also names the path from {**0**, **1**} and says "a rotation of w"; the outline does neither (G2, G3).
* *Program.* n = 12, 18, 24: F^3 w is w moved by three cells, and the cycle of w has all eight codes. All 6 quiet states with m runs have a flip to the cycle of a rotation of w. Of the quiet states with m-1 runs, 84 of 84, 306 of 756 and 648 of 3696 have one. So "a quiet state with m-1 runs" is an existence statement; this suffices, because these cycles are joined. Among the flips of w itself exactly one gives a quiet state with m-1 runs and one a quiet state with m runs.
  For n = 12 and 18, starting from one cycle with m-1 runs and using only quiet cycles with m-1 or m runs and the cycles of the rotations of w, all of these are reached, and each cycle with m runs has a path of two edges back. For n = 11..40 the step from {**0**, **1**} to one run, the step from k to k+1 if at least seven cells are spare, and the round trip of one spare cell have no failure. For n = 11..16 the whole one-flip graph has a path from every cycle to the quiet cycles with floor(n/6) runs.
* *The reference.* "The explicit state of the preceding paragraph" is right: that paragraph ends with "one flip of a suitable quiet state gives an explicit state that three steps move by three cells", and for n = 6m this is w. The paper does not print w, so a reader has to take the four flips from the document.

### (c) Class 45

* `proofs_45/out/orbit45.txt` has both orbits at n = 4, 8, 16 and 32, with the values that the paper uses: both end on {**0**, **1**} at n = 4 and 8, neither at n = 16 and 32. The file holds the lengths and the end of each orbit, not its states.
* `proofs_45/out/n64/` (`run.txt`, `log.txt`, `verify.txt`, `record3.txt`) has the orbit of **1** + e_0 at n = 64: the image of the state at step 5 720 088 039 685 is that of the state at step 113 385 433 744, moved by 26 cells, and not constant.
* `PROOF_45.md`, Section 5, describes this in the same way. It adds that the state is not constant, which the conclusion needs (G8).

## 3. The sentences on the two readings

* Counts: the reports have one and two findings, all under "minor". "Three findings" and "all minor" are right everywhere.
* Names: the statement and lemma numbers, the file names and the labels in the paper, `TRACE.md` and `README.md` are those of the reports. The formula (6) of `PROOF_26_all.md` with the brackets after it is as Part O says.
* The paper's "no false statement and no gap in a proof" and "every numbered statement of Section 6.3 to be one that its document proves" are what the reports say.
* `.zenodo.json` is right. It leaves out Section 6.2 and Corollary 3.47, so it says less than the reports, not more.
* Points: G4 (what had been read before), G5 (`README.md`), G6 (Section 6.2 in Part O).

## 4. The test

The addition does what Part O says: it reads new words of the three places, checks that the old words of the first two are gone, and computes the bound at n = 12. The old words that it looks for are those of commit 177d1fb. The list of triples is the conditions (a) and (b) with p >= 1 and l >= 1; `range(4)` for a is wide enough, since a <= 2 at n = 12. Of the outline it reads one sentence, not the four flips. I ran this one test; it passes. Its docstring is not brought up to date (G7).

## 5. Consistency

Nothing else in the paper contradicts the changes. Theorem 6.13, Corollary 6.14, Theorem 5.14 and Section 6.2 on class 37 are untouched and agree with the new words. In the record: G1, G5, G7.

## Points

**G1. Wrong statement (on the record).** `SECOND_READING_paper_rest.md`, the block, O2: "for the class of rule 45 the values at n = 4 to 7 are those of the study (`data/fw_sweep.csv`), as the sentence before it says". The sentence before it (l. 2031) speaks of 8 <= n <= 22 (`\OpenNmin` is 8), so it does not say this. The values are in `data/fw_sweep.csv` (k* = 1 at n = 4, k* = 0 at 5 to 7). The paper itself is not wrong; it names no source for k* = 1 at n = 4.
*Correction:* "The sentence on the files in `proofs_open_c/out/` is unchanged: it speaks of 8 <= n <= 30. The value k* = 1 at n = 4 is in `data/fw_sweep.csv`; the paper does not name this source."

**G2. Wording. L. 2465, outline for Theorem 6.13(b).** "every cycle therefore has a path ...". The sentences before it begin with quiet states that have k >= 1 runs of ones. The cycle {**0**, **1**} consists of the constant states, which are quiet, and the outline does not say how it goes on. This is a missing case of the same kind as O1; the document has it (0 + e_0 goes in two steps to a quiet state with one run of ones).
*Correction:* after "$k+1$ runs of ones": "; one flip of $\zero$ leads to a cycle of quiet states with one run of ones."

**G3. Wording. L. 2466-2467.** "one flip leads from a quiet state with m runs to the cycle of the explicit state": the argument needs this for every quiet state with m runs, and it holds up to a rotation only. The reader can add both, since a quiet state without spare cells is unique up to rotation.
*Correction:* "Here, up to rotation, one flip leads from every quiet state with $m$ runs to the cycle of the explicit state of the preceding paragraph, and one flip of that state to the cycle of a quiet state with $m-1$ runs; in the other direction one flip leads from a suitable quiet state with $m-1$ runs to ...".

**G4. Wording. L. 2682; `paper/TRACE.md` l. 1096; `README.md` l. 202 and l. 247.** "what had so far been read a second time only in the documents" is not exact for all that is then listed. Section 6.2 consists largely of computed values that are in no document of the second readings (classes 18, 60, 90 and 146, for example). The earlier second readings had already compared the paragraphs of the paper on their rules with the documents, as the paper says at l. 2662 and l. 2668. Remark 3.44, which Part O lists, had a verdict in the reading of rule 94 (Part O, l. 1075).
*Correction:* "read in the words of this paper what had so far been read a second time in the documents only, or not at all" is short but still loose; better: "read further parts of this paper in its own words, most of which had so far been read a second time in the documents".

**G5. Wording. `README.md` l. 202.** The entry ends "`SECOND_READINGS_CHECK_paper.md` with `second_readings_check_paper/` - the reading of the changes that followed". The two new readings now stand before these words, so they seem to include the changes of tonight's last step. That report covers the changes after the first two readings only.
*Correction:* move the clause to the place after "(rule 26 on even rings)", and name the present report after the two new readings.

**G6. Minor. `paper/TRACE.md` l. 1100.** "the computed values of Section 6.2 agree with the data (the orbit at n = 64 was not computed again)". The report says "every value that I compared", and lists as not checked also the sentence on rule 26 in Section 6.2, Proposition 1 of the note (classes 60 and 90 for all n) and what is cited from the literature.
*Correction:* "the computed values of Section 6.2 that it compared agree with the data (not compared: the value at n = 64; the report lists what else it did not check)". In `README.md` l. 247, "their three minor findings are worked in" could read "are worked in, one of them in part".

**G7. Minor. The record around the changes.** The docstring of `test_sentences_changed_after_the_second_readings` (`paper/test_paper.py`) does not name the three new places or the computation at n = 12. The paragraph "Build: 51 pages ... The PDF in `paper/` is from this build" (`paper/TRACE.md` l. 1112) and the head of `SECOND_READINGS_CHECK.md` (C11: "from the last build of that day, after the second readings of two parts of the paper itself") describe the build of commit 177d1fb; the source has changed since.
*Correction:* add one clause to the docstring; build the PDF again after the placeholders are filled, and bring the page count (also `README.md` l. 193) and the two sentences up to date.

**G8. Minor. L. 2050.** "until a state recurred up to a rotation": the conclusion that the orbit does not end on {**0**, **1**} needs that this state is not constant.
*Correction:* "until a state that is not constant recurred up to a rotation". The test reads the present words and has to follow.

By seriousness: wrong statement 1 (record), wording 4, minor 3.

## Own programs

In `/home/claude/nacht/check/paper3/`: `chk.py` with `chk.out` (triples; rule 26, all states, n = 3..16; rule 37 at n = 12, 18, 24; the one-flip graph of rule 37, all states, n = 11..16), `chk2.py` with `chk_lib.py` and `chk2.out` (the steps for n = 11..40; reachability at n = 12 and 18). They use the rule numbers only; no program of the repository was opened for them.

## Not checked

* The proofs of Theorem 5.14 before Step 4 and of `PROOF_37.md` before Section 6, beyond what the changed places use.
* The two reading reports themselves: their verdicts and runs are taken as they state them. That the coordinator computed the four steps before writing the sentence is taken from the block.
* The orbits of rule 45 were not computed again; the output files were read, of `log.txt` and `record3.txt` only the presence.
* The PDF was not built, and the other tests were not run. The number (7) was counted in the source and compared with the reports, not read in a PDF.
