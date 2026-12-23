# Second reading of `proofs_37/PROOF_37.md` (rule 37)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session, and not the conversation in which the document
> was written. The report below is unchanged; its line numbers are those of commit 7d4f635. The programs and outputs of the reading session are in `second_reading_37/`, as it left them.
>
> * O1 is applied as proposed in the paper (Section 6.2, "Class 37": "Computed for 8 <= n <= 30"; `paper/TRACE.md`, Part O). The sentence that the bound n >= 8 is sharp was not added. The report did not
>   check the parallel sentences on the other classes; Claude read them in that subsection: each names its range.
> * O2 is applied as proposed (`proofs_37/PROOF_37.md`, "Starting point"). Section 12 of the document lists both.
> * The report calls its reader a different model from the one that wrote and verified the document. The reading session did not find that out itself; it was told so when it was started.
>   Recorded is this much: the reading session ran as Claude Opus 5.6, and the conversation that started it as Claude Fable 5.2. Which model wrote the document and which verified it first,
>   the repository does not record.
> * A separate session read all changes afterwards (`SECOND_READINGS_CHECK.md`) and found no wrong mathematics in a changed place. Its points are handled as the head of that report says. What was changed after that was not read again.

23 December 2026, from 00:56 (Europe/Berlin), by Claude (model claude-opus-5-6), in a session that wrote neither the proof nor `VERIFICATION_37.md`.
Object: branch `night-base`, commit 7d4f635 (sha256 of `PROOF_37.md` begins 2cfbb3ea268edf31, of the paper 29d291844a7e061a); line numbers refer to it.

## Verdict

I found no wrong statement and no gap in a proof. Theorem 1 is proved for n >= 11 as written, given Lemmas 2.2, 2.3 and Theorem 2.8 of the paper, and it is right at n = 8, 9, 10 by my own computation.
The theorem and the corollary in the paper say no more than the document proves. There are two findings, both minor and both about wording outside the proofs.

| statement | verdict |
|---|---|
| (1), quiet states, excess (Section 2) | complete |
| Lemma 2 | complete |
| Lemma 3 | complete |
| Lemma 4 | complete |
| Proposition 5, with the table and Z13 for a = 2 | complete |
| Lemma 6 | complete |
| Lemma 7 | complete |
| Lemma 8 | complete |
| Proposition 9 | complete |
| Theorem 1(a), n >= 13 | complete |
| Theorem 1(b), n >= 11 | complete |
| Theorem 1(c), n >= 11 | complete |
| Theorem 1(a) at n = 8, 9, 10 | computed, right; the sources that Section 8 names cover it, and its argument that the cycles are quiet is complete |
| Rule 91 | complete |
| Paper: Theorem `37:thm:main`, Corollary `37:cor:class`, outline, introduction, abstract | agree with the document |

## Findings

**O1. Minor (wording that is false as written, without consequence for the theorem). New.**
`paper/ring_size_paper.tex`, line 2026: "Computed up to n = 30, k* = 0 at n = 11, 12, 17, 18, 23, 24, 29, 30."
The sentence gives no lower end for the range. At n = 6 and n = 7 the computed value is also k* = 0 (`data/fw_sweep.csv`; my `g1.txt`: one closed class, all eight codes). The number macro is made for n >= 8 only (`paper/make_numbers.py`, line 371).
*Proposed:* "Computed for 8 <= n <= 30, k* = 0 at n = ...". It would help the reader to add that the bound n >= 8 is sharp, because k* = 0 at n = 7 = 1 (mod 6).
The earlier verification notes that n >= 8 is sharp (its Section 2, row on k_v), but not this sentence. I did not check the parallel sentences on other classes.

**O2. Minor (reference out of date). New.**
`proofs_37/PROOF_37.md`, "Starting point" (line 5): it cites Section 6.2 of the paper for "the conjecture". In the version of the paper on this branch that place states the theorem, and the conjecture is no longer there. A reader of the archive will look for it in vain.
*Proposed:* "Starting point: Section 6.2 of the paper as it stood before this proof ...".

By seriousness: wrong statement 0; gap in a proof 0; computed range that does not cover its use 0; wording that claims more than is proved 0; minor 2.

## The places where I expected an error

* **Lemma 2, pictures with empty O-intervals and N = 2.** With N = 2 and an empty O-interval both neighbours of a Z-interval are that interval itself. The table still holds, and if the new interval is full, F x = **1**. Two full intervals share no ball, so several removals at once do not interfere. In case (ii) a 0 at q forces L on the left or R on the right, and neither pushes the ball beside q; so the distance stays at least 1.
* **Lemma 3(a).** Each step back costs at most 3, because the ball to the left moves at most to the left between its last move to the right and the time in question. After N steps the sum is 3N against n. The bound on how far a ball can fall uses P_k(t + p) >= P_k(t), which the choice s >= 0 gives.
* **Lemma 3(b).** One fixed ball only (h = N - 1) is included.
* **Lemma 3(c).** To repeat the argument at odd times one needs a cell that is 0 at all odd times and whose left neighbour is 0 then and 1 at even times. The cells e + 1, e + 2 serve. The walk passes through every maximal run at even times and closes at the run that it started from.
* **Lemma 4 (no test in `proofs_37/`).** By minimality of N(C) every later picture has exactly N(C) balls, since the later states end on C too. The three cases are exhaustive: L or R somewhere; a one-cell O-interval between two intervals of type e; one with a B beside it. If both neighbours push, the number of balls drops, a contradiction; so exactly one pushes and an L (or R) arises one step later, still on C. After removal condition (2) holds, because after one step no type e has distance 0. For N(C) = 2 the flipped state is constant and N(C') = 0. The number falls by at least 2 each time, so C' is not C and the induction ends.
* **The table of Section 5.** p + q = b - 1 with p <= q, b <= 8 (zeros) and b <= 6 (ones) gives exactly the 17 lines. The limits on a in the last column follow from r <= 4. m = 2 is covered.
* **Lemma 8.** E_i has at least three runs for i <= m - 2, so Lemma 7 applies m - 1 times. The run with excess 1 can be at an end only once with i < m - 1, and then the other end has two ones.
* **Residues and small n.** r = 1, 2, 3, 4 needs m >= 2, that is, n >= 13. r = 5 starts at n = 11 (m = 1, T = 5), r = 0 at n = 12 (T = 6 or T = 0). n = 8, 9, 10 are the only sizes left. No residue is missing.
* **Theorem 1(c), n = 6m.** The step from k to k + 1 runs needs T >= 7, which holds for k <= m - 2. The quiet cycles with m runs are reached back from w by the flip of the zero after its single one.
* **Cited results.** Lemmas 2.2 and 2.3 and Theorem 2.8 of the paper say what is used, for every rule and every n >= 3.
* **Computed facts inside proofs.** None is used for n >= 11.

## Own programs (this folder; `run.sh` writes the outputs again)

| what | range | result | file |
|---|---|---|---|
| Lemma 2: one step of every admissible picture (moves, words, removal, (2), (3), image) | n = 3..16, one ball at cell 0; 4 206 246 pictures at n = 16 | no failure | `pictures.cpp`, `pictures.txt` |
| Lemma 3: every such picture with n > 3N | n = 3..16 | no failure | same |
| Lemma 4: N(C) as the least number over all pictures; every cycle that is not quiet has an edge to one with N(C') <= N(C) - 2 | n = 3..16 | no failure | same |
| one-flip graph from all states: closed classes, codes, codes after one flip, edges from quiet to not quiet, path of every cycle to a quiet one | n = 4..22 | one closed class at every n; Theorem 1 holds for n = 8..22; the last paragraph of Section 8 holds there | `g1.cpp`, `g1.txt` |
| Lemma 6, all states that satisfy the assumptions | n = 4..18 | no failure | `words.py`, `words.txt` |
| the table: words and last column, Z13 with a = 2 at times 4 and 5 | all quiet states with m = 2..5, r = 1..4, p <= q: 2976 flips | no failure; all 17 kinds occur | same |
| Lemma 7 | E with 3 to 9 runs, i = 0..4: 12 150 cases | no failure | same |
| Lemma 8, with the state at time 3m - 1, the gaps, and the last three states | m = 2..15, every place of the run with excess 1: 266 cases | no failure | same |
| w, its images and codes; the step for T >= 7; the round trip of one cell of excess | n = 11..120; n = 8..89 | no failure | same |
| Proposition 5: at most m runs of ones at some time | all quiet states with m runs, all cells, n = 13..40 | no failure | same |
| controls: Lemma 3 with n >= 3N; pictures without condition (2) | n <= 12; n <= 6 | both fail, as they must | `controls.txt` |

The tests of the repository (`test_37.py`) pass in a copy: 15 passed.

## Comparison with `VERIFICATION_37.md`

I opened that report after reading the proof and after writing and first running my programs. The controls and the runs at n = 15, 16 (pictures) and n = 21, 22 (graph) came later.
It reaches the same verdict. Its findings U1 to U10 and A1 are worked into the present text, and I found none of them still open. O1 and O2 are not in it. Its ranges are mostly larger than mine.

## Not read or not checked

* The proofs of 2.2, 2.3 and 2.8 in the paper: read for their statements, not verified.
* k_v from the definition (resistances and in-trees): not computed by me. My values rest on the one-flip graph with Theorem 2.8 and Lemma 2.2.
* `balls37.py` and `quiet37.c`: not read. `flips37.py` and `test_37.py`: read through, not checked line by line. The programs in `verify_37/`: not read. `run_all.sh`: not run.
* The literature statements of Section 9 and the web searches. Only the fact on fixed points was tested: for n = 4..22 there are three if 3 | n and none otherwise.
