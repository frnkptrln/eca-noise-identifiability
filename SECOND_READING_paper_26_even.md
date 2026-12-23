# Second reading: rule 26 on even rings (Subsection 5.1 of the paper, with its proofs in Appendix B)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session. The report below is unchanged; its line numbers are those of
> `paper/ring_size_paper.tex` at commit 57aeb00. `/home/claude/wt/r73` is this repository on the branch `rules-73-37-45-30`. The programs and outputs of the reading session are in `second_reading_paper_26_even/`, as it left them.
>
> * O1: applied, in other words than proposed: "a flip of (3) that leads to another cycle gives an edge of G_1, in both directions when both states are periodic; a flip that leaves the quantity unchanged can also stay on its cycle.
>   Swap and split of rule 94 consist of two such flips each, through a cycle of period 2." The second sentence, and "flip" for "move", came with point E3 of the reading of the changes; with its point E1 the entry of Table 2 for
>   rule 154, which had the same fault as the old sentence, became "inside M a flip stays on its cycle or joins two cycles in both directions".
> * O2: applied nearly as proposed: chi(x) is the number of ones of x whose next one in cyclic order lies on a cell of the other parity, with the two cases of fewer than two ones and of exactly two ones in brackets.
> * The two points under "Examined and not a finding" are left as they are.
> * `paper/TRACE.md`, Part O, lists the changed places. A separate session then read the changes (`SECOND_READINGS_CHECK_paper.md`).

* Date: 23 December 2026, 05:39 (Europe/Berlin).
* Reader: a session of Claude Opus 5.6 (this is what my system states).
* Object: `/home/claude/wt/r73`, commit 57aeb00, `paper/ring_size_paper.tex`, sha256 (first 16 digits) 1467340d118028da.

## Verdict

Every numbered statement of Subsection 5.1 and of the first part of Appendix B is correct for the whole range it claims, and every proof is complete; I found no wrong statement and no gap.
The two findings are wordings: one sentence of Section 4 calls every move an edge of the one-flip graph although some moves stay on their cycle (O1), and the definition of chi does not say how the pairs are counted when a state has two ones (O2).
The abstract, the introduction and Section 4 claim no more about k* at even n than is proved, and Subsections 5.1 and 5.2 agree wherever both speak about even n.

## Verdict per statement

"Tested" means: by my own programs, on all states (or all cycles) for every even n = 4, ..., 24 that the statement allows, unless a range is given.

| statement | label | claims | rests on | proof | tested |
|---|---|---|---|---|---|
| Definition 5.1 | `26:def` | definitions; chi even, chi = 0 iff x in E or O; form of the domain states | - | the claims inside it hold; wording O2 | yes |
| Lemma 5.2 | `26:lem:frame` | formula for U, every state | rule table | complete | yes |
| Lemma 5.3 | `26:lem:chi` | chi does not increase; effect of a flip | 5.2 | complete | yes |
| Lemma 5.4 (a), (b), (c) | `26:lem:domain` | domain states, action of U, periodicity | 5.2 | complete | yes |
| Lemma 5.5 (a), (b) | `26:lem:singleton` | singleton groups | 5.4(a) | complete | yes |
| Lemma 5.6 | `26:lem:parity` | rule 90 on E and O; nilpotent for n = 2^k | - | complete | yes (n = 4, 8, 16 for n = 2^k) |
| Theorem 5.7 (a) to (d) | `26:thm:main` | n = 2^k >= 4: paths, closed class, potentials | 5.3 to 5.6, 2.3 | complete | n = 4, 8, 16, potentials for every root |
| Proposition 5.8 (a) to (c) | `26:prop:indices` | n = 2^k >= 8: k_v | 5.7, B.1, B.3, B.4, B.5 | complete | n = 8, 16 from the definitions; the states named in the proof for k = 3, ..., 12 |
| Proposition 5.9 | `26:prop:even` | even n >= 6, not a power of two: closed class | 5.4, B.2, B.4, B.6, B.7, 2.2, 2.8 | complete | graph for n = 6, ..., 24; k_v from the definitions for n = 6, 10, 12, 14 |
| Lemma B.1 | `26:lem:ancestors` | 111 after r steps | 5.2, 5.4(a) | complete | yes |
| Lemma B.2 | `26:lem:kinds` | three kinds of cycles | 5.3, 5.4, 5.6, B.1 | complete | yes |
| Lemma B.3 | `26:lem:carrier` | F^2 w = sigma w | rule table | complete | yes |
| Lemma B.4 | `26:lem:codes` | codes on the cycles | 5.4, 5.6, B.2 | complete | yes |
| Lemma B.5 | `26:lem:domaingamma` | gamma = m on domain cycles, n = 2^k >= 8 | 5.4(c), 5.7, 2.3 | complete | n = 8, 16; intermediate states also on random states, n up to 256 |
| Lemma B.6 | `26:lem:topar` | paths into E or O, every even n >= 4 | the passage in the proof of 5.7(a) | complete (that passage uses only that n is even) | yes |
| Lemma B.7 | `26:lem:oneparity` | cycles in E or O are strongly connected | 5.6, 2.3 | complete | as part of 5.9 (non-powers of two up to 24) |

### Boundary cases that I followed by hand

* n = 4: there is one cycle and no domain state. Theorem 5.7 holds with m = 1; its clauses on other cycles are empty. Propositions 5.8 and 5.9 exclude n = 4, and 5.8(a) would be false there (k_011 = k_110 = 2).
* n = 6: the domains have lengths 3 and 3; in the proof of 5.9, e = 0 and d >= q = 3 = 2^(e+1) + 1 with equality, so the cell a + 2 is the last free cell. The argument needs no more.
* n = 12 (e = 1): d is odd and at least 7, and 2^(e+1) = 4 <= d - 1.
* n = 8 in 5.8(b): e_(-2) + e_1 + e_2 has its preceding one at distance 3, so r = 1 applies. In 5.8(c), q = 1.
* Lemma B.1 with 2r + 1 = n - 1: the cells p and j + 1 coincide; the cell keeps its one, and the induction goes through.
* States with exactly two ones, and a domain state with exactly two sources: the source distances d and n - d are both treated correctly in 5.4, 5.5 and B.5.
* Domains of length 3 (one free cell): used correctly in 5.4(b) (d >= 3 is needed for the source to stay) and in B.4 (r = 1, where z_1 is both the first and the last free cell).
* Cells at the wrap-around: the order of the sets N(p) in 5.3 and the block borders in B.3 are cyclic, and the proofs use no first cell.

## Findings

By seriousness: wrong statement 0; gap in a proof 0; status or range that claims more than is shown 0; wording 1 (O1); minor 1 (O2).

### O1. Section 4: not every move is an edge (wording)

Place: line 1414. "By Lemma 2.3 the moves of (3) are edges of G_1, in both directions when both states are periodic."

Lemma 2.3 gives an edge only if the two states lie on different cycles. For rule 26, "flips of free cells of domain states: chi unchanged" is listed as a move of (3) in Table 2, and such a flip can stay on its cycle. Example, n = 10: x = 1001000000 (cells 0 to 9) is a domain state with the sources 0 and 3, its cycle has length 20, and F^10 x = x + e_7. At n = 10 this holds for 160 of 960 pairs (domain state, free cell), at n = 12 for 384 of 4032, at n = 6 and n = 8 for none (`extra.py`).

No proof is affected. The proofs of Theorem 5.7(a), Lemma B.5 and Lemma B.7 say each time that the cycles are equal or joined by an edge.

Proposed: "By Lemma 2.3 a move of (3) whose two ends belong to different cycles is an edge of G_1, in both directions when both states are periodic; a move that leaves the quantity unchanged may also stay on its cycle."

Earlier reports: not in `VERIFICATION_94_26.md`, not in `VERIFICATION_paper.md` (D17 there concerns Section 4 for another reason, rule 154).

### O2. Definition 5.1: how the pairs are counted (minor)

Place: lines 1483 to 1484. "chi(x) is the number of cyclically consecutive pairs of ones whose cells have different parity ... chi(x) is even".

For a state with exactly two ones of different parity there is one pair of ones as a set and there are two as (a one, the next one). The paper needs the second count: chi = 2, as in "chi drops from 2 to 0" (Lemma 5.5(b)). Read with the first count, "chi(x) is even" would be false. Definition 5.10 has no such ambiguity (it counts the ones with an odd gap).

Proposed: "chi(x) is the number of ones of x whose next one in cyclic order lies on a cell of the other parity (chi(x) = 0 if x has fewer than two ones; chi(x) = 2 if x has exactly two ones and they have different parity)."

Earlier reports: not in either of them.

### Examined and not a finding

* Section 4 (3) says that the moves "change the quantity by a fixed amount". This is true of the flipped state (chi(x + e_j) = chi(x) - 2). The cycle on which its orbit ends can have a chi that is smaller by 4 (n = 8, x with ones at 0, 1, 2, 5, flip of cell 2; `drop.c`). The proof of 5.7(a) correctly uses "at most chi(C) - 2".
* Section 4 names Lemma 5.6 beside Lemma 3.4 for "nilpotent iff n is a power of two". Lemma 5.6 has only the direction from n = 2^k; the converse is Lemma 3.4(b), which speaks of the same linear map. The two citations together carry the sentence.

## Abstract, introduction, Section 4

* k* = 2 for powers of 4, k* = 1 for the other powers of two, and 0 or 1 according to W for the other even n: at even n this needs 5.7 to 5.9 and Subsection 5.2, and it is cited so. All of it agrees with the computed values for even n up to 30.
* "On 2^k cells the zero state is the only noise-selected cycle" is Theorem 5.7(d). "For the other n every cycle that does not contain 111 is noise-selected" is, for even n, Proposition 5.9 with Lemma B.2. The introduction says that the selected cycles with 111 are not determined.
* "Rule 90 sends every state to the zero state exactly when n is a power of two" is correct.
* The row for rule 26 of Table 2 says what 5.3 to 5.6 prove, apart from O1.

## Where 5.1 and 5.2 have to agree, for even n

| point | 5.1 | 5.2 | agree |
|---|---|---|---|
| chi, sources, domain states | Definition 5.1 | Definition 5.10 | yes; checked on all states for n = 4, ..., 12 |
| n = 2^k, k odd | 5.8(c): k* = 1 | Theorem 5.16 and Lemma B.8: n in W, k* = 1 | yes |
| the cycle used for it | 5.8(c): 11100(100)^q | Proposition 5.15 with a = 0, p = 2, l = q + 1 | the same word (checked for k = 3, 5, 7, 9) |
| n = 2^k, k even | 5.8(b): k* is 1 or 2; the text announces 2 | Theorem 5.16: k* = 2 | yes |
| k_v for v other than 111, n = 2^k | 5.8(a) | cited by 5.16 | yes |
| even n, not a power of two | 5.9: k* = 0 iff a cycle with 111 lies in K | 5.16: iff n in W, otherwise 1 | yes; computed: 0 at n = 14, 20, 22, 26 and not 0 at n = 6, 10, 12, 18, 24, 28, 30, as W says |
| n = 4 | "Computed values": k_v = 0, 1, 1, 2, 1, 1, 2, 2 | last part of the proof of 5.16 | yes |

There is no circle: 5.1 uses nothing of 5.2 in a proof.

## Own computations

All programs were written from the definitions of the paper. All but `extra.py` were written before I opened a report of the repository; `extra.py` came after the reports and tests the two findings and the comparison of 5.1 with 5.2. I opened no program of the repository at any time.

| program | output | content | result |
|---|---|---|---|
| `t.c` | `t.out`, `t_22_24.out` | every lemma on all 2^n states, all cycles, the full one-flip graph, reachability from and to {0}; for n = 2^k the cycles with V({0}, C) = 2 | even n = 4, ..., 24: no failure |
| `m1.c`, `m2.c`, `m3.c` | `mut.out` | `t.c` with a wrong definition of domain states, with rule 154, and with n = 10 declared a power of two | each error is noticed |
| `kv.c` | `kv.out` | resistances by 0-1 search, potentials for every root by Edmonds' algorithm, k_v and k* from (1), without Theorem A | even n = 4, ..., 16 |
| `steps.py` | `steps.out` | single steps of the proofs of B.5, 5.8 and 5.9 on larger rings | no failure; in part (1) the search for a return was cut off after 2^19 steps in 12 cases |
| `per.py` | `per.out` | y = e_a + e_(a+2^(e+1)) is periodic, by a power of rule 90 | all 1489 even n <= 3000 that are not powers of two; this closes the 12 cases. A first version had a wrong exponent of mine and was corrected |
| `drop.c` | `drop.out` | chi of the end cycle after deleting a singleton group | n = 6, ..., 16; stopped by the time limit in n = 18 |
| `extra.py` | `extra.out` | O1; agreement of Definitions 5.1 and 5.10; the word of 5.8(c) against 5.15 | see above |

Numbers from `kv.out` (all from the definitions):

| n | cycles | gmin | k_v (000, ..., 111) | k* | selected | gamma = m (with 111) |
|---|---|---|---|---|---|---|
| 4 | 1 | 0 | 0 1 1 2 1 1 2 2 | 2 | 1 | 0 |
| 6 | 7 | 6 | 0 0 0 0 0 0 0 1 | 1 | 7 | - |
| 8 | 10 | 9 | 0 1 1 1 1 1 1 1 | 1 | 1 | 9 (1) |
| 10 | 19 | 18 | 0 0 0 0 0 0 0 1 | 1 | 18 | - |
| 12 | 64 | 63 | 0 0 0 0 0 0 0 1 | 1 | 64 | - |
| 14 | 76 | 75 | 0 0 0 0 0 0 0 0 | 0 | 76 | - |
| 16 | 552 | 551 | 0 1 1 1 1 1 1 2 | 2 | 1 | 548 (0) |

Comparison with the repository:

* `data/fw_sweep.csv`: the number of cycles, gmin, the number of selected cycles, the eight k_v and k* are equal for n = 4, ..., 16. For n = 18 and 20 I compared the number of cycles, the size of the closed class and whether k* = 0.
* `proofs_open_c/out/g1/g1_26_N.txt`: cycles, edges, and size and codes of the closed class are equal for even n = 8, ..., 24. For n = 26, 28, 30 I read these files only.
* "Computed values" in 5.1: the values for n = 4, and for n = 16 k_111 = 2, three cycles with 111, none of them reachable from a cycle at resistance 2 from {0}, are confirmed.

## The earlier reports

* `VERIFICATION_94_26.md` found one false sentence in the source of Lemma 5.4(c) (C1) and two wordings on rule 26 (C3, C4). The paper has the corrected forms.
* `VERIFICATION_paper.md` found two unwritten steps, D7 (periodicity under F^2 in the proof of 5.9) and D8 (F permutes the domain states, 5.4(c)). Both steps now stand in the text, and I checked both. D18 (Lemma B.6 is proved inside a theorem for n = 2^k) is applied in part; the lemma is proved for its whole range. D38 (the letter e as exponent and in e_a) is not applied; I agree that no sentence is ambiguous.
* Neither report has O1 or O2.

## Order of reading, and what was not read or checked

Order: the rules; lines 60 to 390, 1395 to 1720 and 3055 to the end of the paper, statements and proofs; `t.c` with its run up to n = 20; lines 1720 to 1893, `paper/numbers.tex` and the data files; `kv.c`, `steps.py`, `per.py`, `drop.c`; then `VERIFICATION_94_26.md`, `VERIFICATION_paper.md`, `paper/TRACE.md` and three rows of `proofs_94_26/out/g1_26.jsonl`; last `extra.py`, the mutations and a second look at the findings. The statements and the proofs were therefore read before the programs were written, and not in two separate passes as the task asked: my line-by-line reading of the proofs came before my first program.

Not read or not checked:

* The proofs of Section 2 (by instruction); I used the statements.
* Subsection 5.2 and its part of Appendix B were read only for the comparison above, not verified.
* `VERIFICATION_paper.md` was read in parts: its summary, D6 to D20, a few rows of the cosmetic findings, and the lines that contain "26". `paper/TRACE.md` and the other reports were only searched for passages on rule 26 and on the two findings.
* `proofs_94_26/PROOF_26.md` was not compared with the paper line by line.
* The citations of Martin, Odlyzko and Wolfram (Lemma 3.5, Section 5) after Lemma 5.6 were not checked; there was no network.
* Theorem 5.7 and Lemma B.5 were computed at n = 4, 8 and 16 only. The next power of two, n = 32, was tested only through single steps of the proofs.
* The typeset PDF was used only for the numbers of the statements.
