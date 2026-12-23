# Second reading of `proofs_73/PROOF_73.md` (rule 73, k* = 0 for every n >= 10)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session, and not the conversation in which the document
> was written. The report below is unchanged; its line numbers are those of commit 7d4f635. The programs and outputs of the reading session are in `second_reading_73/`, as it left them.
>
> * O1 is applied as proposed; the next sentence now says "these windows of length 1" (`proofs_73/PROOF_73.md`, proof of Lemma 4(a)).
> * O2 is applied as proposed, in the table of Section 0 of the document and in the outline in the paper (Section 6.3; `paper/TRACE.md`, Part O). Section 12 of the document lists both.
> * The report calls its reader a different model from the one that wrote and verified the document. The reading session did not find that out itself; it was told so when it was started.
>   Recorded is this much: the reading session ran as Claude Opus 5.6, and the conversation that started it as Claude Fable 5.2. Which model wrote the document and which verified it first,
>   the repository does not record.
> * A separate session read all changes afterwards (`SECOND_READINGS_CHECK.md`) and found no wrong mathematics in a changed place. Its points are handled as the head of that report says. What was changed after that was not read again.

23 December 2026, 00:56 to 01:05 CET. Reader: Claude Opus 5.6, not the author and not the first verifier.
Object: branch `night-base`, `PROOF_73.md` as it stands there, that is, after the changes of its Section 11. Line numbers refer to this version.

**Result.** I found no wrong statement and no gap in the proof. Two minor points of wording (O1, O2); neither affects a proof.

## 1. Verdicts

| statement | verdict | what was looked at in particular |
|---|---|---|
| (1a), (1b), (2), (3), (4), windows | complete | all eight codes; runs of one cell; one long run on the ring; a window of one cell |
| Lemma 2 | complete | run of exactly three ones; a single one on the ring; only one wall; L = 4 against L >= 5; the exclusion of the uniform cycle |
| (5) | complete | the new cycle has a wall, so it is not the uniform one, and the step can be repeated |
| Lemma 3 (a) to (e) | complete | all eleven rows and the words for opposite phases recomputed by hand; which cases follow by reflection |
| Lemma 4(a) | complete, wording O1 | n = 10 with windows (3,3), where the two outer walls are the same one |
| Lemma 4(b) | complete | q = 3 for n = 10 and 11; q = 4 for n = 12, where only one window is passed |
| Proposition 5, odd n (6.1) | complete | parity of (n - 5)/2 in both residues; n = 7 |
| (6), Lemma 6, period 3 (6.2) | complete | r' = 0, 1, 2, 3 and i = 0, i = 2 mod 4, i = 4K separately; K = 1 |
| (7), (8), Lemma 7, (9), (10) (6.3) | complete | a state with one gap or two gaps; both directions of the bijection |
| Lemma 8(a), (b) (6.4) | complete | M = 1, M = 2, a single gap with c = 1; k = 1, k = 2, k >= 3 |
| 6.5, 6.6 with the claim | complete | see below |
| exhaustion of n >= 7 | complete | even n not divisible by 8 and divisible by 3 is 6, 12 or 18 mod 24 |
| Theorem 1 (Section 7), rule 109 | complete | all eight codes in each residue class of n mod 3; K closed and unique; the conjugation by the complement |
| Paper: `73:thm:main`, `73:cor:class`, the outline, abstract, introduction, `sec:open`; README on rule 73 | say no more than the document proves | Section 3 |

"Given" results: `lem:kzero` [2.2], `lem:edge` [2.3] and `thm:A` [2.8] say what is used, for every rule and n >= 3. The numbers are right by count in the source.

No computed range stands in for a proof. The only computation inside a proof is the orbit of e_0 at n = 12. It is complete for its purpose (the sixth and the eighth word agree) and I recomputed it (`orbit12.txt`).

*The claim in 6.6, which the author trusts least.* The functions s and s' may be used because z_7, z_8 and z_9 exist (depth at least 18). The symmetry is used only at b_0, at a_k and for s(a_0) = 0, and k >= 1 makes a_0 and its mirror image different gaps.
In the step from m_i to m'_i the cases x_1 = 1 and x_2 = 1 exclude each other and are exhaustive by (R3). In the case x_1 = 1 the mark g_3 is empty also when m'_i is not empty, because s' = 0 on the gap after g_3 then. In the step from m'_(i-1) to m_i the excluded word needs the value 1 on a gap
of z_8 that stands next to a J, and this is exactly what the second half of the claim supplies. The end contradicts (R3).

## 2. Findings

**O1. Minor (wording inside a proof).** `PROOF_73.md`, lines 119-120, Lemma 4(a): "Suppose that two windows have a length other than 1. With (a) and (b) of Lemma 3 we move one of them past windows of length 1 until the two are neighbours."
If a third window of length 2 or 3 stands between the two, neither (a) nor (b) moves a window past it. The step is right if the two are chosen with only windows of length 1 between them, which is always possible.
*Proposed:* "Suppose that at least two windows have a length other than 1. Take two of them with only windows of length 1 between them (or none)."
*Earlier verification:* its line-by-line table reads the step in this correct way ("with only windows of length 1 between them"), but does not list the wording as a finding. New as a finding.

**O2. Minor (summary table only).** `PROOF_73.md`, line 21, the row on Lemma 2: "or two consecutive walls with more than three cells between them". A cycle with exactly one wall has no two consecutive walls in the plain sense, but Lemma 2 covers it and (5) needs it
(every cycle with one wall on n >= 6 cells). Lemma 2 itself is right, since Section 2 defines the window for this case.
*Proposed:* "or more than three cells between a wall and the next one (which may be the same wall)".
The paper has the same shortening in its outline (`ring_size_paper.tex`, line 2393: "The cells between two consecutive walls, a window"); there "(all cells outside the wall, if there is only one)" could be added.
*Earlier verification:* its S2 concerned the same row and proposed "between a wall and the next one"; the row was then reworded differently. New in this form.

By seriousness: wrong statement 0; gap in a proof 0; computed range that does not cover its use 0; wording that claims more than is proved 0; minor 2.

## 3. The paper against the document

* Theorem `73:thm:main`(a) is (4) of the document. (b) is Theorem 1; "gmin = m - 1" is not in the document but is part of `thm:A`, which the paper cites. The corollary is the paragraph on rule 109 in Section 0.
* The outline gives three bounds on depths. "At most two steps if 3 does not divide n" and "at most five if n = 6 mod 12" are Lemma 8. "At most eight" for n = 12 mod 24, n >= 36, for symmetric states with runs of ones on even cells, is what 6.6 proves: its argument uses only the symmetry, the base class and the existence of z_6 to z_9, not that the state is e_0.
* "In the range of the study k* >= 1 at n = 9 only" agrees with the document and with the stored graphs (n = 8..30).

## 4. The earlier verification

Read after Sections 1 to 3 of the reading. `VERIFICATION_73.md` reports no error, no gap, S1 to S11. My reading agrees with its verdict on every numbered statement.
Section 11 of the document says that the changes made afterwards were not checked again except by tests. I have now read those that belong to proofs and statements: the new two-flip treatment of opposite phases in Lemma 3(e), "at least one more" in Lemma 2, "the word read from this mark on", the wording in 6.4 and 6.6, and the reason for rule 109. All are right.

## 5. Own programs (in this folder)

They use the rule number only and none of the author's code. When I wrote `graph.cpp` and `lemmas.py` I had seen the author's `test_73.py` and stored outputs, but not the files in `scripts/`; `route.py` and `seeds.cpp` were written after I had seen those too.

| program, output | what | range | result |
|---|---|---|---|
| `graph.cpp`, `graph.txt` | (1) to (4); the exact flips of Lemma 2 at every place of every cycle; one closed class, its codes, all T-cycles in it | all states, n = 3..18 | no failure; for n >= 10 one closed class with all eight codes |
| `lemmas.py`, `lemmas.txt` | Lemma 3 on rings, all tight words that begin with the windows concerned, all phases, mirror images | n = 10..17, 286 cases | no failure |
| | (6), Lemma 6 cell by cell, period 3 | n = 8, 16, ..., 312 | no failure |
| | 6.1 | odd n = 5..299 | no failure |
| | (7) in both directions, Lemma 7 against the preimages found with F | all states, n = 4, 6, ..., 18 | no failure |
| | Lemma 8: the words of D_3 and D_6, emptiness | N = 2..27 | no failure |
| | 6.6: the two steps of the claim as local implications, without symmetry, on chains z_6 to z_9 that exist | M = 4, 6, 8, 10, 12; 3576 instances of each step | no failure |
| | 6.6: symmetric states by depth | n = 12, 36, 60, 84 | largest depth 7, 8, 8, 8 |
| `route.py`, `route.txt` | the paths of Lemma 4(b) and the edges of Section 7, flip by flip | n = 10..60 | no failure |
| `seeds.cpp`, `seeds.txt` | which seeds end on the uniform cycle | n = 3..62 | e_0: 3, 6, 7; **1** + e_0: 4, 5, 6, 12, 13, as the document says |

The test of the two steps matters because on the rings of 6.6 the claim is about chains that do not exist; without the symmetry such chains exist, and the implications hold on them.

The author's test file passes here (15 tests).

## 6. Not read or checked

* Wolfram's book and the statements on literature (Sections 0 and 9, and the sentences of the paper that cite it).
* (8) has no direct test of mine; I checked it by hand, and it enters the tests of Lemma 7.
* I did not run `run_all.sh` or `verify_73/`, and did not read the programs in `verify_73/`. I read the author's scripts only for what they test.
* The proofs of the three results of the paper: I read their statements and proofs in Section 2 but did not re-derive them.
* k_v from its definition (resistances and in-trees): not recomputed; the earlier verification has it for n <= 16.
* The outputs of `proofs_open_c/` were read, not recomputed; my own graph stops at n = 18.
* A run of the symmetric states at n = 108 and beyond exceeded the memory limit and was dropped; the proof does not need it.
