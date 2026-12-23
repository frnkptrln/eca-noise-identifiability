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
