# Second reading of rule 94 in the ring-size paper (Subsection 3.3 and Appendix A)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session. The report below is unchanged; its line numbers are those of
> `paper/ring_size_paper.tex` at commit 57aeb00. `/home/claude/wt/r73` is this repository on the branch `rules-73-37-45-30`. The programs and outputs of the reading session are in `second_reading_paper_94/`, as it left them.
>
> * O1: applied in the caption of Table 2, in other words than proposed: on the block words, the states whose frozen set is the whole ring, a second number takes over, the number a of short blocks, and for 3 | n, n >= 6, the set
>   that no single flip leaves consists of the block words with a = 0.
> * O2: applied as proposed, with the reason added: "(for rule 94, where it is the set of the block words with a = 0 and consists of three closed classes, together with Lemma 2.4)"; the words on the block words came with
>   point E4 of the reading of the changes.
> * O3: both clauses are added to the proof of Lemma 3.36, nearly in the proposed words.
> * O4: applied as proposed: the paragraph "Idea" of Section 3.3 begins with "Let n >= 5."
> * The task named `proofs_94_26/PROOF_94.md` as a source document, and the report says rightly that there is no such file. The sources of Section 3.3 are `verify_ring_size/part2_94/PROOF_94.md` and
>   `proofs_94_26/PROOF_94_converse.md`; the reading did not open them. Its object was the text of the paper.
> * `paper/TRACE.md`, Part O, lists the changed places. A separate session then read the changes (`SECOND_READINGS_CHECK_paper.md`).

* Finished: 23 December 2026, 05:38 (Europe/Berlin). Started 05:32.
* Reader: a session of Claude; its system states the model Opus 5.6 (`claude-opus-5-6`).
* Object: `paper/ring_size_paper.tex` in `/home/claude/wt/r73`, commit 57aeb00, sha256 1467340d118028da. All line numbers refer to it.

## Verdict

Every numbered statement from Lemma 3.29 to Theorem 3.43, Remark 3.44 and Proposition A.1 is correct in the range it states, and every proof is complete, in one case (Lemma 3.36) with two short steps left to the reader.
No wrong statement and no gap was found.
There are four findings: two on the wording of Section 4, one on the missing range of the paragraph "Idea", and one on the two steps of Lemma 3.36.

## Verdict per statement

"Computed" names my own exhaustive test, in which no violation occurred. All states of the ring are meant unless something else is said.

| Statement | Claims, range | Verdict on the proof | Computed |
|---|---|---|---|
| Lemma 3.29 (freezing) | n >= 3 | complete | n = 3..22 (one step of F; constancy on cycles follows) |
| Lemma 3.30 (fully frozen) | n >= 3 | complete | n = 3..22 |
| Lemma 3.31 (growth) | n >= 5 | complete; the six cases are exhaustive, also when i-2 = i+1 or k = 2 | n = 5..22, the cell j that the proof names, for every unfrozen cell i |
| Lemma 3.32 (crystal) | n >= 6, 3 divides n | complete; at n = 6 the centres j-3 and j+3 coincide and the argument holds | n = 6, 9, ..., 21, all phases, cells and blocks |
| Lemma 3.33 (windows) | n >= 3 | complete; without content at n = 3 | n = 4..22, with the least common multiple of the periods |
| Lemma 3.34 (cut) | 1 <= l <= n-3 | complete, also at l = n-3, where p-1 = p+l+2 | n = 4..14, all block words, intervals and contents |
| Lemma 3.35 (live words) | every l >= 1 | complete; steps (1) to (7) followed separately for l = 1, 2, 4, 5 | all words, l = 1..22 |
| Lemma 3.36 (empty frozen set) | n >= 3 | complete with two steps left to the reader (O3) | n = 3..22, set equality and the size of P_h |
| Lemma 3.37 (freezing flips) | n >= 3 | complete; no cycle meets the hypothesis at n = 3, 4, 6 | the flips of the proof n = 5..22; existence for every cycle n = 3..15 |
| Lemma 3.38 (swap) | n >= 5 | complete; at n = 5 the cell p+5 is p | (a) n = 5..22; (b) as equality of strong components for every block start, n = 5..22 |
| Lemma 3.39 (merge) | n >= 6 | complete; at n = 6 the cell p+6 is p | n = 6..22 |
| Lemma 3.40 (split) | n >= 8 | complete; at n = 8 the cell p+8 is p; the five steps recomputed by hand | n = 8..22 |
| Lemma 3.41 (one component) | n >= 5, 3 does not divide n | complete; n = 5 and 7 have one class (a, b); b = 0 occurs only for even n >= 8, so the class (a-3, 2) has a-3 >= 1 | n = 5..22 |
| Lemma 3.42 (code 000) | n >= 5, 3 does not divide n | complete; n = 5, 7, 8 and n >= 10 are all residues that occur | the state z for n = 7, 10..23 with every appended block word; the orbits for n = 5 and 8 |
| Theorem 3.43 (i) | n >= 6, 3 divides n | complete, Steps 1 to 6 | closed classes n = 6, 9, ..., 21; selected set and k_v from the definitions n = 6, 9 |
| Theorem 3.43 (ii) | n >= 5, 3 does not divide n | complete, Steps 1 to 4 | one closed class, all cycles with 101 in it, eight codes: n = 5..22; selected set and k_v from the definitions n = 5, 7, 8, 10, 11 |
| Remark 3.44 | n = 3, 4 | correct | n = 3, 4 from the definitions |
| Proposition A.1 (periodic states) | n >= 3 | complete | n = 3..22 |

Propositions 3.45 and 3.46: only the statements were read for this task. They agree with my computation from the definitions. Corollary 3.47 uses Theorem 3.43 (i) for n >= 6 and (ii) for n >= 5, as the theorem states them; together with n = 3 and n = 4 every n >= 3 is covered.

Abstract, introduction (l. 70-71, 95-98, 116-122) and Theorem 3.1(c): what they say about rule 94 is what Subsection 3.3 proves. Section 4: see O1 and O2.

## Findings

**O1. Wording. Section 4, l. 1414-1417 (and caption, l. 1459-1462).**
The text says that the arithmetic of n enters through the set of cycles with the extreme value of the quantity: this set is either left by no single flip, or joined in both directions to cycles with the missing codes. For rule 94 the quantity is the set of unfrozen cells, and its extreme value, the empty set, is taken by all block words. For 3 | n and n >= 9 that set of cycles is not one that no flip leaves: at n = 9 the flip of cell 3 of 011010101 leads to a 2-cycle that is not a block word (`sec4.out`: 36 such flips at n = 9, 144 at n = 12, none at n = 6). What no flip leaves are the three block words with a = 0. The deciding value is that of a second number, the number a of short blocks, which is defined on block words only. The next paragraph (l. 1424-1425) and the table use a; the general sentence and the caption do not say that it is a second quantity.
*Correction,* to be added to the caption: "For rule 94 a second number decides, the number a of short blocks, which is defined on the block words, the states whose frozen set is the whole ring: for 3 | n the set that no single flip leaves consists of the block words with a = 0."
*Earlier reports:* not there. D17 of `VERIFICATION_paper.md` makes the corresponding point for rule 154.

**O2. Wording. Section 4, l. 1416-1417.**
"a set that no single flip leaves, so that it is selected by Theorem 2.8". For rule 94 with 3 | n there are three closed classes, and Theorem 2.8 gives only that the selected set is a non-empty union of them. That all three are selected needs the rotation (Lemma 2.4), as Step 5 of the proof and the sentence at l. 376-378 say.
*Correction:* "... so that it is selected by Theorem 2.8, for rule 94 together with Lemma 2.4, ...".
*Earlier reports:* not there.

**O3. Minor; two steps left to the reader. Proof of Lemma 3.36, l. 2915-2917 and l. 2921-2923.**
(a) From "F^2 is conjugate to a shift composed with (1+tau)^2" the proof concludes that periodicity is periodicity under 1+tau. The reason is not given: the shift commutes with 1+tau and has finite order, so a power of the composed map is a power of 1+tau. (b) That Delta_0(v) and Delta_1(v') are different states is stated after "v is not constant" without the linking reason. Both steps are true.
*Correction:* (a) add "(the shift commutes with 1+tau and has finite order, so some power of the composed map is a power of 1+tau)"; (b) add "(a state that is doubled for both p has all neighbouring cells equal and is constant)".
*Earlier reports:* not there as a finding; `VERIFICATION_94_26.md`, Section 3, lists the step (b) among the correct ones.

**O4. Minor; range. Paragraph "Idea", l. 1117-1128.**
The paragraph gives no range. Two of its sentences are false at n = 3: "every cycle has a path in G_1 to a block word" (no edge leaves the zero state, Proposition 3.45) and "no single flip leaves a crystal phase" (every flip does). The lemmas cited there carry the right ranges.
*Correction:* begin the paragraph with "Let n >= 5."
*Earlier reports:* not there for this paragraph. D1(b) of `VERIFICATION_paper.md` found the same missing range in the introduction, where it is corrected.

By seriousness: wrong statement 0; gap 0; status or range that claims more than is shown 1 (O4, minor); wording 2 (O1, O2); minor 1 (O3).

## Earlier findings on this part

C2 (Lemma 3.37, the fully frozen case), C5 (Lemma 3.42, n-7 >= 2), D1 (introduction), D9 (Lemma 3.32, the remaining cells) and D10 (Remark 3.44) are corrected in the present text. I read the corrected places and found them right.

## Own computations

All in this folder, written from the definitions of Section 2 and Subsection 3.3, without opening a program of the repository.

* `lem94.c`, outputs `lem94.out` (n = 3..20), `lem94_21_22.out`, `cut14.out`: the lemmas on all states, the one-flip graph, its closed classes, their codes. 0 failures.
* `live.c`, `live.out`: live orbits for l = 1..22.
* `kv94.py`, `kv94.out`: potentials, selected set, all k_v and k* for n = 3..11 from the definitions (shortest paths and a minimum in-tree for every root), without the one-flip graph and without Theorem 2.8.
* `extra.py`, `extra.out`: Lemma 3.42 and Lemma 3.37 for every cycle. `sec4.py` (with `extra_f.py`), `sec4.out`: O1.
* `cmp.py`, `cmp.out`: comparison with `data/fw_sweep.csv`. Number of cycles, number of selected cycles, their codes, and whether k* > 0 agree for n = 4..20; the least potential, all k_v and k* agree for n = 4..11.
* `mutations.out`: six deliberately changed versions of the test. Five are caught. The sixth (l up to n-2 in Lemma 3.34) changes nothing, because for l = n-2 the two conditions on the ends contradict each other. The first (1001 not live) cannot be seen at n = 8, where no periodic state has a window of four cells, and is caught at n = 10 and 12.

The numbers of cycles of doubled words in K that follow from my output at n = 10, 14, 20, 22 (0, 7, 10, 0) are those of `paper/numbers.tex`.

## Order of reading

1. `RULES.md`; the abstract, introduction and Section 2; Subsection 3.3; Appendix A. The text with the proofs was opened before my programs were written, so the programs were written with the proofs in view; the tests of Lemmas 3.31 and 3.37 use the flips that the proofs name.
2. Section 4, all lines of the paper that mention 94, `numbers.tex`; own programs. The rows of `fw_sweep.csv` for rule 94 were printed in the same step as the first valid run.
3. The proofs line by line.
4. `VERIFICATION_94_26.md` (its first 230 lines, as far as the output was not cut off) and the passages of `VERIFICATION_paper.md` on rule 94; searches in `VERIFICATION_paper_v3.md` and `VERIFICATION_paper_update.md`.

## Not read or not checked

* The source documents. `proofs_94_26/PROOF_94.md`, which the task names, does not exist; the document for 3 not dividing n is `proofs_94_26/PROOF_94_converse.md`. Neither it nor `verify_ring_size/part2_94/PROOF_94.md` was opened.
* Section 2 was read, not verified. The proofs of Propositions 3.45 and 3.46 were not examined.
* `VERIFICATION_paper.md` and the version 3 reports were searched, not read in full. "Not there" in the findings rests on these searches.
* The passages on rule 94 in Section 6 (Theorems `94:thm:zero`, `94:thm:emptyK`) and in the section on related work, and the citation of Lemma 3.7 of Martin, Odlyzko and Wolfram.
* Whether the PDF was built from this source; only the numbers of the statements were taken from it.
* For Theorem 3.43 (i) the potentials were not computed from the definitions beyond n = 9.
