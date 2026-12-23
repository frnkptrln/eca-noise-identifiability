# Reading of rule 94 on three and four cells, and of Subsections 6.2 and 6.3, in the paper

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session. The report below is unchanged; its line numbers are those of
> `paper/ring_size_paper.tex` at commit 177d1fb. `/home/claude/wt/r73` is this repository on the branch `rules-73-37-45-30`. The programs of the reading session and their summaries are in `second_reading_paper_rest/`;
> the 278 output files of its folder `out/` (4.6 MB), which `rundef.sh` and `run2.sh` make again, are not kept.
>
> * O1: applied, in words close to the proposed ones: the outline for Theorem 6.13(b) now treats n = 6m apart, with the two flips through the cycle of the explicit state in each direction, as the proof of Theorem 1(c) in
>   `proofs_37/PROOF_37.md` does. The four steps were computed again at n = 12, 18 and 24 before the sentence was written.
> * O2: applied in part. One bracket in the item "Class 45" of Section 6.2 says that the orbits at the powers of two are in `proofs_45/out/` and how the orbit at n = 64 was followed. The sentence on the files in
>   `proofs_open_c/out/` is unchanged: it speaks of 8 <= n <= 30. The value k* = 1 at n = 4 is in `data/fw_sweep.csv`; the paper does not name this source.
> * A separate session then read the changes (`SECOND_READINGS_CHECK_paper.md`, second part). With its points G2 and G3 the outline also names the flip of the zero state, and it says "every quiet state with m runs" and
>   "a rotation of the explicit state"; with G8 the bracket on class 45 says that the state that recurred is not constant; with G1 the last sentence of the bullet on O2 is corrected.

Date: 23 December 2026, 06:05 (Europe/Berlin); started 05:57. Reader: a session of Claude Opus 5.6 (this is what my system states).
Object: `/home/claude/wt/r73`, commit 177d1fb (as named in the task; I ran no git command). sha256 of `paper/ring_size_paper.tex`, first 16 digits: 58d4b33f5679bf55.
Line numbers without a file name are those of `paper/ring_size_paper.tex`.

## Verdict

The proofs of Propositions 3.45 and 3.46 are complete, and Corollary 3.47 follows from them and Theorem 3.43 with no n >= 3 left out.
Every numbered statement of Subsection 6.3 is a statement that its document proves, with the same range of n and the same hypotheses, and none disagrees with my computations or with the two data sources; every value that I compared in Subsection 6.2 is right.
There are two minor findings: the outline for rule 37 does not cover the case 6 | n of part (b), and Subsection 6.2 does not name the source of some values for class 45.

## Verdict for each numbered statement

"Def" is my computation from the definitions of Section 2, without Theorem A. "Graph" is my computation of the one-flip graph from all 2^n states. "Sweep" is `data/fw_sweep.csv` (n = 4..20), "summary" is `proofs_open_c/out/summary_g1.md` (n up to 30).

### Part 1

| statement | verdict | computed |
|---|---|---|
| Remark 3.44 | right; the three data files say what the remark says | g1_classes, crystal_radius, sweep at n = 4 |
| Proposition 3.45 (n = 3) | complete | Def: gamma = 3 for {0} and 4 for each fixed point; k = 0,1,1,1,1,1,1,1 for the codes 000 to 111 |
| Proposition 3.46 (n = 4) | complete | Def: gamma = 3 for {0}, 2 for each checkerboard; k = 1,1,0,1,1,0,1,1 |
| Corollary 3.47 | complete: n = 3; n = 4; 3 divides n, n >= 6; 3 does not divide n, n >= 5 | Def n = 3..12, sweep to 20, number of closed classes and codes to 30 |

By hand I checked every image, the code of every cell that the two proofs name, every flip and its end cycle, the lists of codes, and the bounds. The weight 2 of the edge {0} -> {110} and the bound gamma({110}) <= 4 are exact values. At n = 3 the three fixed points have no other edges, because V = 2 between any two of them.

### Part 2, Subsection 6.3

| statement | document and statement | (a) same statement | (b) data |
|---|---|---|---|
| Theorem 6.1 (rule 35) | `PROOF_35.md`, Theorem 35, parts 1 to 4 | yes, n >= 3 | agrees: (a) all states n = 3..14; (b), (c) graph n = 3..22; (d) def n = 3..12, sweep to 20 |
| Corollary 6.2 (49, 59, 115) | same, Corollary 35 | yes | agrees: def n = 3..12 |
| Proposition 6.3 (rule 22) | `PROOF_22.md`: (a) 22.1; (b) 22.4 and 22.7(c); (c) 22.5, 22.6, 22.7(b); (d) 22.7(a), 22.8 | yes | agrees: graph n = 3..24; times in (b) at n = 3, 4, 6, 7, 8, 14, 15, 16; codes in (c) at n = 12, 20, 24; in (d) def n = 7, 8. The bound n >= 7 in (d) is needed for the proof; at n = 3, k* = 2 |
| Proposition 6.4 (conditional) | same, Theorem 22.9 (i) to (iv) | yes, still conditional on R(n) | agrees: n = 3..24; summary to 30 |
| Theorem 6.5 (rule 94, zero cycle) | `PROOF_94_zero_8.md`, Theorem Z (a), (b), (c) | yes, n >= 8 | agrees: all periodic states and flips n = 8..17; (b) also graph at n = 19, 20, 22, 26 and summary to 30 |
| Theorem 6.6 (a), (b) | same, Theorem D (a), (b) | yes | agrees: graph, all n = 8..20 with 3 not dividing n, and n = 22, 26 |
| Theorem 6.6 (c), (d) | `proofs_open_c/PROOF_94.md`, Theorem R, Corollary R | yes | agrees: (c) at n = 14, 20, 26; (d) at the same n as (a), (b) |
| Theorem 6.7 (rule 122) | `PROOF_122.md` (first), Theorem C | yes, n >= 3 | agrees: every cycle, n = 3..22 |
| Corollary 6.8 | same, Corollary C5 | yes | agrees: def n = 3..12, sweep to 20 |
| Proposition 6.9 | same, Proposition S | yes | agrees: n = 3, 7, 15, 31, 63 |
| Theorem 6.10 | `proofs_open_c/PROOF_122.md`, Theorem 122.3 | yes | agrees: def n = 3..12, sweep to 20; closed class and codes to 30 |
| Theorem 6.11 (rule 73) | `PROOF_73.md`: (a) is formula (4), (b) is Theorem 1 with Theorem 2.8 of the paper | yes; (a) n >= 3, (b) n >= 10 | agrees: (a) all states n = 3..14; (b) def n = 10..12, sweep to 20, summary to 30. n = 10 is sharp: k* = 1 at n = 9 |
| Corollary 6.12 (109) | same, Section 0 | yes | agrees: def n = 10..12 |
| Theorem 6.13 (rule 37) | `PROOF_37.md`: (a) Section 2; (b) Theorem 1(c); (c) Theorem 1(a), (c); (d) Theorem 1(b) | yes, n >= 11 | agrees: graph n = 11..24, summary to 30, indices from sweep to 20 |
| Corollary 6.14 (91) | same, Section 0 | yes | agrees: def n = 11, 12 |
| Theorem 6.15 (rule 45) | `PROOF_45.md`: (a) Lemma 3(a); (b) Lemmas 2, 3(b); (c), (d) Theorem 1(a), (b) | yes, n >= 4 | agrees: (a) all states n = 4..14; (b) graph n = 4..24, last sentence n = 6, 9, 12; (c), (d) sweep to 20, summary to 30 |
| Corollary 6.16 (75, 89, 101) | same, Section 0 | yes | agrees: def n = 4..12 |
| Theorem 6.17 (rule 30) | `PROOF_30.md`: (a) Lemma 3(a); (b) Lemmas 2, 3(b); (c) Theorem 1(a) | yes, n >= 4 | agrees: (a) all states n = 4..14; (b) graph n = 4..25, with the four cycles at n = 12, 24; (c) sweep to 20, closed class n = 13..25 |
| Corollary 6.18 (86, 135, 149) | same, Section 0 | yes | agrees: def n = 4, 7, 8, 9, 11 |

For residues, the first n of every class that a statement names is in these ranges.

The names of theorems, lemmas and propositions that the paragraphs "Full proof and verification" give exist in the documents, and the results of the paper that they list are those that the documents cite.

### Part 2, Subsection 6.2

Every item was compared with the data sources. For classes 22, 35, 37, 45, 73, 94, 122 and 30 my own computations agree too where n is small; classes 18, 60, 90 and 146 were compared with the data only.

| values | result |
|---|---|
| 13 classes for which it depends on n whether k* = 0, eight of them besides Sections 3 and 5 | right (sweep n = 8..20 gives the 13) |
| classes 18, 146: k* = 2 at n = 4, 7, 8, 15, 16, else 1, n = 4..20 | right |
| classes 35, 60, 90, 73, n = 8..22; one cycle for 60, 90 at n = 8, 16 | right |
| class 37, n = 8..30 | right; at n = 8, 9, 10, k* = 1 also from the definitions |
| class 22, n = 3..30: k* >= 1 exactly at 3 to 8, 14, 15, 16, 30, and there {0} alone; R(n) for n <= 30 | right (R(n) from my graphs for n <= 24, where {0} lies in the only closed class; beyond that {0} lies in the only closed class by the summary) |
| "further ring sizes" where the seed returns | right; up to n = 64 they are 5 and 61 |
| class 45, n = 8..30; the orbits at n = 4, 8, 16, 32 | right (orbits computed again) |
| class 45, n = 64 | not computed again; the document says the same |
| class 122: CB not selected at 10, 18; k* = 0 at 8, 12, 16, 20, 22, 24, 26, 28; k* = 1 at 4, 6, 10, 14, 18, 30; 2^k +- 2 | right |
| class 122: {0} the only closed class at n = 7, 15; the orbit of e_0 at odd n <= 91 | right (all odd n <= 91 computed again); at n = 7, as at n = 3, {0} is the only cycle |
| rule 94, doubled words in K: 0 of 5, 7 of 9, 10 of 45, 0 of 33 (6.3) | right |
| rule 30: k* = 0 for n = 7..24, and at 10, 20, 40, 12, 24, 48; k* = 2, 1, 1 at n = 3, 5, 6 (6.3) | right; the orbits at n = 40 and 48 computed again (the cycle of e_0 at n = 48 has length 3 035 918 676) |

(d) I found nothing in 6.2 or 6.3 that is said to be proved and is only computed, and nothing said for all n that is shown only in a range. The statements that rest on computation say so. The conditional statement 6.4 is marked as conditional, and 6.2 says that R(n) is not proved.

## Findings

**O1. Minor: a case is missing in an outline (no gap in the proof, no wrong statement).** Lines 2461-2464, outline for Theorem 6.13(b).
The outline joins the cycles of quiet states with the same number k of runs of ones if 6k < n, and it goes from k to k + 1 runs if at least seven cells are spare. It concludes: "So there is a cycle that can be reached from every cycle", and that the cycles with floor(n/6) runs can be reached from it. If 6 does not divide n, this is right. If n = 6m, a state with m - 1 runs has only six spare cells, so the step to m runs is not covered, and the cycles with m runs have no spare cell, so the step that joins cycles does not apply to them.
My computation at n = 12, 18 and 24 shows that the case is a different one: no edge leads from a cycle of quiet states with m - 1 runs to one with m runs, and every edge from a cycle with m runs leads to a cycle that is not quiet (`q37.out`). The document treats n = 6m separately (`PROOF_37.md`, lines 274-279), so Theorem 6.13(b) is not affected.
*Proposed,* in place of the sentence that begins "So there is a cycle": "If $6\ndiv n$, every cycle therefore has a path to the cycles of quiet states with $\lfloor n/6\rfloor$ runs of ones, and these are joined with one another. If $n=6m$, the same holds with $m-1$ runs; from these cycles one flip leads to the explicit state of the preceding paragraph, and one flip of that state leads to a quiet state with $m$ runs. In the other direction one flip leads from a quiet state with $m$ runs to the explicit state, and one flip of that state to a quiet state with $m-1$ runs."
*Earlier reports:* new. `VERIFICATION_paper_v3.md` (line 602) calls the outline right but for X4 and X5, which concern other sentences; `SECOND_READING_37.md` (line 38) says that the outline agrees with the document.

**O2. Minor: source of computed values not named.** Lines 2031-2032 and 2048-2050, class 45.
Lines 2031-2032 say that all computed values below, up to n = 30, come from the one-flip graph, with output files in `proofs_open_c/out/`. For rule 45 that folder begins at n = 8, so the value at n = 4 is not there. The values at n = 32 and n = 64 are outside the range of that sentence, and the text gives no place for them; the one at n = 64 is not of the same kind, because the orbit was followed until it repeated up to a rotation, not until it closed. All the values are right as far as I computed them (n = 4, 8, 16, 32).
*Proposed,* after "so at these three ring sizes $\kst=0$": "(these orbits are in \texttt{proofs\_45/out/}; at $n=64$ the orbit was followed until a state recurred up to a rotation, see \texttt{proofs\_45/PROOF\_45.md}, Section 5)".
*Earlier reports:* not found by a search for the ring size and the folder names in `VERIFICATION_45.md`, `SECOND_READING_45.md` and `paper/TRACE.md`.

By seriousness: wrong statement 0; gap in a proof 0; status or range that claims more than is shown 0; wording 0; minor 2.

## Outlines

I read all outlines of 6.3 and followed the short steps by hand. I tested these claims by program, and all hold:

* rule 35: cycles with the same number of runs are joined in both directions; the edges up for 3k < n, none for 3k >= n; the paths down (n = 3..15, `lev35.out`);
* rule 94: the pairs of a periodic state and a cell whose orbit ends on a cycle without 101 exist only for n = 2 (mod 6), there are 4n of them, and all the flipped states are rotations of Z or FZ (n = 8..17, `pairs94.out`);
* rule 122: the cycles without a state that has both 011 and 100 are as many as the outline names (n = 3..20, `outline.txt`);
* rule 73: states whose runs are all odd reach 0 in at most two steps for even n not divisible by 3 and in at most five at n = 6 and 18 (n = 6..22, `outline.txt`); the orbit of **1** + e_0 has period 3 at n = 16, 24, 32, 40, 48 (`orb73.txt`);
* rule 37: states with fewer than n/6 runs of ones end on quiet cycles (n = 8..22, `outline.txt`).

The bound of eight steps for rule 73 at n = 36 and beyond was not tested.

## Own computations

| file | what |
|---|---|
| `kv.cpp`, `rundef.sh`, `run2.sh`, `out/` | V by breadth-first search, gamma by minimum in-trees, all k_v from (1), and the one-flip graph; 19 rules from the definitions for n = 3..12; graphs for 8 rules to n = 20, for some to 22, 24, 25 or 26 |
| `check.py`, `check.out` | the statements against these outputs and the sweep; no failure |
| `summ.py`, `summ.out` | the stated values against the summary (to n = 30) and `mechanisms.csv` (to n = 22); no failure |
| `orb.cpp`, `orbs.sh`, `orbs.txt`, `orb30_48.txt`, `orb73.txt` | orbits of single states; ten runs from w at n = 48 were stopped at 10^8 steps, and the two others end on cycles of period 185 040 that are not rotations of w, which is enough |
| `q37.py`, `lev35.py`, `pairs94.py`, `outline.cpp` with outputs | the tests for O1 and for the outlines |

At n = 3..12 the k_v from the definitions agree with the sweep for every one of the eight class representatives (n >= 4), and where the graph has one closed class it is the set of cycles of least potential, with gamma_min = m - 1.

## Order of reading, and what was not read

I read `RULES.md`, then Section 2, Theorem 3.43 with its proof and lines 1319-1402, then 6.2 and 6.3, then the head of the data files. I wrote and ran `kv.cpp` before I opened any proof document. Then I read the statements and status tables of the ten documents, parts of their proofs where they came up, and Section 7 of `PROOF_37.md`. I looked into the earlier reports last, by searching them, not by reading them in full. I opened no program of the repository.

Not checked: Section 2, Theorem 3.43 and its lemmas (used as given); the full proofs in the documents; Proposition 1 of the note (classes 60 and 90 for all n); the sentence on rule 26 in 6.2; what 6.2 cites from the literature; the value of class 45 at n = 64; the computations for n = 27..30 (taken from the summary); the sentences of 6.3 on what the verification reports found; the PDF, except for the numbers of the statements.
