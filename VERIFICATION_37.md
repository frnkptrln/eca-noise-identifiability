# Verification of `proofs_37/PROOF_37.md`: k* of rule 37 on every ring of at least eight cells

> **Handling of the findings.** Added on 22 December 2026 by Claude, who wrote the document (not the verifying session). The report below is
> unchanged; its line numbers are those of the version that it read first, commit 1890682. `proofs_37/PROOF_37.md`, Section 11, lists the changed places.
>
> * U1 to U8, U10 and A1 are applied as proposed, or reworded to the same content.
> * U9: tests were added for the last column of the table, for m = 2, for the moves of the excess and the last flips, and for the words of eight statements; the document says that Lemma 4 has no test of its own.
> * Theorem 1(c) went into the document in the stronger form of Remark 2. The verifying session read this version as well (Section 8).
>
> In the history of the branch that is merged into `main` commit 1890682 is commit 58720ff: the files of `proofs_37/` are the same in both.

22 December 2026, 02:46 to 03:41 CET by `date`, by Claude, in a session that has written neither the proof nor its scripts. It is the session that wrote `VERIFICATION_paper_v3.md`.
Object: commit 1890682 on the branch `rule-37`. I changed no existing file and committed nothing. New: this report and `verify_37/` (own programs, outputs in `verify_37/out/`).

First 16 digits of the sha256:

| file | sha256 | file | sha256 |
|---|---|---|---|
| `proofs_37/PROOF_37.md` (299 lines) | ece2aba71b01ceea | `proofs_37/test_37.py` | 7465f5236e46863f |
| `scripts/balls37.py` | 1565c1999ebcab07 | `out/balls37.txt` | 7591040893b81444 |
| `scripts/flips37.py` | 83a294c96258530b | `out/flips37.txt` | 4384efa6805474b1 |
| `scripts/quiet37.c` | 2ec1f41602ea5ebb | `out/quiet37.txt` | 60ea30620b425ba1 |
| `/home/claude/eca37/ADDITION_c.md` (not in the repository) | 701cd5cf18e41e6e | | |

## Verdict

**Theorem 1 is proved as the text stands**, for n >= 11, given Lemmas 2.2, 2.3 and the first sentence of Theorem 2.8 of the paper, whose hypotheses (any rule, n >= 3) are met. For n = 8, 9, 10 I computed all of it
again from the definitions, and it is right. So the conjecture on class 37 in Section 6.2 of the paper is settled.

I found no error and no gap in a proof. Ten findings: ERROR none; GAP 2 (U6, one line for n = 8, 9, 10; U9, what the tests do not cover); IMPRECISION 6 (U1, U3, U4, U7, U8, U10); WORDING 2 (U2, U5).

**The addition, Theorem 1(c), is proved as it stands**; Section 6 has it, with one imprecision (A1) and two remarks.

*Order of work.* The document was read and every step was derived by hand first (02:46 to 02:52). Then I wrote my own programs. `proofs_37/scripts`, `out` and `test_37.py` were opened for the first time at 03:17:53, when all results of
Section 2 were there, except the run "inside", the random pictures, `quiet_codes.c` and the case n = 18 of k_v, which came later (the other runs of `pictures.c` and `prop5.c` were repeated then with the final versions of the programs). My own values of k_v for rule 37 at n = 3..12 are older than the proof
(21 December, `verify_paper_v3/out_defs_n3_9.txt`, `out_defs_n10_12.txt`).

## 1. The proof, step by step

| place | result |
|---|---|
| Section 1, what is used | The paper states 2.2, 2.3 and 2.8 for every rule and every n >= 3; the quotations are right. Mirror image and complement (rule 91): right |
| (1), quiet states, excess, 6m <= n | right, also with one run of ones, where both neighbours of a run are the same run |
| Pictures | Every cell lies in exactly one interval, also for N = 2 and with empty O-intervals. The state **0** has pictures (all O-intervals empty), **1** has none (U3) |
| Lemma 2, the table and the moves | All ten entries checked against the eight codes. For N = 2 with an empty O-interval, a and b are the last and the first symbol of the same Z-interval; the table holds |
| Lemma 2, (i) | right: an end cell whose ball stays gets 0 because the O-interval is not empty |
| Lemma 2, (ii) | right. If q gets a 0, only L on the left or R on the right can be the reason, and neither pushes the ball beside q; so the distance is at least 1 |
| Lemma 2, (iii) | right. An empty interval does not move its balls, and the four words are all cases |
| Lemma 2, several full intervals | right. Two Z-intervals share no ball, so the removals do not disturb each other; the O-intervals between them join. If all balls go, F x = **1**, also for N = 2, where the two neighbours are one interval |
| Lemma 3(a) | right. The bound P_k(v' + 1) + n <= P_k(v + 1) + 3N comes out as stated; N = 2 included |
| Lemma 3(b) | right. With one fixed ball (h = N - 1) the inequality reads n < 3N directly. In a sum with several fixed balls each segment of h + 1 intervals contributes at most 3(h + 1), h = 0 included |
| Lemma 3(c) | right. I looked for a way around the ring that ends too early or jumps over a run: at even times the runs from e to e', e' to e'', ... are maximal runs, one after the other; the walk closes when the run of zeros is reached that contains the cells from P_k to P_(k+1); at odd times it cannot run into these cells, because they carry 1. With one run of zeros and one of ones the walk is e, e', e'' = e. "e(t) never grows" needs c <= e - 1 only, which holds |
| Lemma 4 | right. All pictures of the later states have exactly N(C) balls, because their orbits end on C as well. After the first step there is no type e with distance 0, so (2) holds after the balls are removed. For N(C) = 2 the outcome is **0** or **1**, or a contradiction (one interval B beside one cell: F x = **1**) |
| Proposition 5, the reduction | right; m >= 2 because n >= 13 |
| Lemma 6 | right except for one case in the wording (U4) |
| The table | All 17 lines derived by hand. p + q = b - 1 with 1 <= p <= q, b <= 8 for zeros and b <= 6 for ones gives exactly these 17 kinds. The conditions on a in the last column cover all cases. Lemma 6: the only runs 000 besides the one between the two single ones are 0^(a'+1) with a' = 2 (Z13, Z23), 0^(a-1), 0^(a'-1) with 4 (O11, O12) and the second 000 of Z14; each of them has a single one beside it |
| Z13 with a = 2 | right, also for m = 2: at the time 4 the flip has reached exactly the last cell of the run to the left and the first cell of 1^(a') |
| (S7), (S8) | right; x' is quiet, because a - 1, a - 2, a' - 2 are at least 2 where they occur as runs of ones |
| m = 2 | The runs next to the flipped run are different, those after them are one and the same run. No line reaches it by the time s <= 3, and none needs that it is two runs |
| Lemma 7 | All displays computed by hand. Every cell of the image depends on seven cells that lie in one display or its mirror image, for I_1 and J_0 too. The cell to the left of the last run of zeros of E carries 1, 0, 1 also if E has three runs |
| Lemma 8 | right for every place of the run with excess 1; the case (b) occurs at most once, and only for i < m - 1, where the first and the last run of E_i are different. The words at the end are right |
| Section 6, Proposition 9 | right. T >= 7 leaves T - 3 >= 4 zeros; from T = 0 or 5 (mod 6) only 0, 5, 6 are left. n = 11 (k = 1, m = 1, T = 5) and n = 12 (k = 2; T = 6 or T = 0) are covered |
| Section 7 | right. (b) needs only that every closed class contains the cycle of a rotation of w |

## 2. Own computations (`verify_37/`)

All programs are written from the definitions and from the text of the lemmas; F is built from the number 37 and compared with a cell-by-cell version.

| what | range | result | file |
|---|---|---|---|
| Lemma 2, one step of **every admissible picture**, not only of those that occur in orbits: table, moves, (i) to (iii), removal; each cell in exactly one interval; the new picture is one of F x; (2), no type e with distance 0; N does not grow; (3) | n = 3..17, 17 929 046 pictures (one ball at the cell 0). 13 997 444 steps have a full interval, 7 632 052 several at once, 52 525 734 O-intervals are in case (iii) | 0 failures. Without condition (2) the table is wrong at once (n = 3) | `lemma2_all_pictures.txt` |
| Lemma 3 for every state with a picture of N balls, n > 3N | all pictures: N = 2, n <= 60; N = 4, n <= 40; N = 6, n <= 40; N = 8, n = 25..31 | all orbits end on a quiet cycle | `lemma3_all_pictures.txt` |
| the same, many balls and hardly any room | N = 8, 10, ..., 20, n = 3N + 1..3N + 6 (n <= 64), 100 000 random pictures each | the same | `lemma3_random_pictures.txt` |
| the inside of its proof: s = 0, two neighbouring fixed balls at a distance of at least 4 (steps (a), (b)); step (c) by itself, which does not use n > 3N: if there are two such balls, the state is quiet | all pictures n = 3..13, N <= 6 for n = 14..23; 1 567 106 of them end with n > 3N, 39 304 others have two such balls | holds in all. The inequality of (b) for moving balls between fixed ones is not put to the test: in these runs no ball moves for ever while another one stands still | `lemma3_inside.txt` |
| Lemma 3 for runs of ones, Lemma 4, Proposition 5 for quiet cycles with any number of runs, closed classes: the whole one-flip graph from all 2^n states | n = 3..30 | every cycle has a path to a quiet one; for n = 1, 2, 3, 4 (mod 6), n >= 8, no edge leads from a quiet cycle to one that is not; one closed class at every n | `graph37.txt` |
| N(C) as Section 4 defines it (least number of balls over all pictures of all states that end on C; the count was compared with the enumeration of all pictures, n <= 13): each cycle that is not quiet has an edge to a cycle with N(C') <= N(C) - 2; none has 3 N(C) < n | n = 3..27, 203 such cycles | holds for all | `graph37.txt`, `minballs.txt` |
| the table: the word of every line written over F^s x, compared with F^s y cell by cell; Z13 with a = 2 at the times 4 and 5; **the last column**: number of runs, the assumptions of Lemma 6, (S7), (S8) with the excesses | m = 2, 3, 4, r = 1..4, every quiet state up to rotation, all 8186 flips inside a run | all right; exactly the 17 kinds occur | `table37.txt` |
| Lemma 6 on all states that satisfy its assumptions | n = 6..28, 246 279 states | fewer runs, or F F z = **1** (24 states, U4). The assumption on 000 is needed: without it the claim fails from n = 18 on | `lemma6.txt` |
| Lemma 7, with the place of the words on the ring | E with 3, 5, 7 runs and small excesses, i <= 3; 3000 random E with up to 25 runs, i <= 12: 16 240 equations | all right. With other first and last runs of E it fails (tried with 1^a 0000 1^b, a, b <= 4, and I_1) | `lemma78.txt` |
| Lemma 8: the states at **all** times 2, 5, ..., 3m - 1, the gaps at the time 3m, the end | m = 2..40, (S7) with r = 3, with r = 4 and every place of the run with excess 1, (S8) fourth and fifth cell: 1716 orbits | all right; at most m runs of ones for the first time at 3m + 3 (r = 3) and 3m + 2 | `lemma78.txt` |
| Proposition 5: all quiet states with floor(n/6) runs of ones, all flips | n = 8..124 with r = 1..4: 646 392 states up to rotation, 67 909 492 flips; the final cycle for n <= 82 | at most m runs of ones after at most 3m + 5 steps (5 steps for r = 1, 2); all end on quiet cycles. For r = 0, 5 some flip does not, n = 11..126. The numbers of these flips are those of `quiet37.txt` | `prop5.txt` |
| Section 6: w, its images, eight codes; the path from every quiet cycle, flip by flip; from {**0**, **1**}; the six codes and the flip in Section 7(a) | n = 11..400; n = 11..30 (17 335 states) and 200 random ones up to n = 120; n = 7..400; n = 7..29 | right | `section6.txt` |
| k_v from the definitions (resistances, in-trees), no closed class used | rule 37: n = 8..18; rule 91: n = 8..12 | as in Theorem 1. The bound n >= 8 is sharp: at n = 7 all k_v are 0, although 7 = 1 (mod 6) (`verify_paper_v3/out_defs_n3_9.txt`) | `indices_from_definitions.txt` |

*Statements that could hold for the tested sizes only.* I looked for such places in the text and found none: the proofs of Lemmas 2, 3, 4, 7, 8 and of Proposition 9 put no bound on n, N or m, and the table in Section 5 is a finite list because the
excesses add up to at most 4.

## 3. The scripts and tests against the table in Section 8

`test_37.py`: 12 passed in a copy. `run_all.sh` gives the files of `out/` byte for byte. Row by row:

| row | what the script does |
|---|---|
| Lemma 2, Lemma 3, n = 3..16 | as stated: the pictures that occur along the orbits of the plain ones |
| the words of the table, 9250 | as stated; the rings have three runs of ones, so m = 2 is not in this row; the last column is not tested (U9) |
| Proposition 5, n = 8..40 | as stated (r = 1..4) |
| Lemma 8, m = 2..20 | less than stated for the run with excess 1 (U7) |
| Section 6 | as stated; the way up is the step for T >= 7. The moves of the excess and the last flip (T = 0, 5, 6) are not tested |
| Proposition 5 and its converse, n = 8..70 | as stated; "not quiet" means not quiet within 100 n steps. My program finds the cycle; the numbers agree |
| closed classes, n = 8..30; k*, n = 8..22 | as stated. The 23 files `g1_37_n.txt` agree with my graphs (size, codes, one class), `mechanisms.csv` with my values from the definitions (n = 8..18) |
| "Computed, not proved", n = 8..28 | right. The test compares the number of cycles; I compared the cycles themselves: the closed class consists of the quiet cycles with m and, unless n = 4 (mod 6), with m - 1 runs of ones |

## 4. The wording of Sections 0 and 9

The idea of the paragraph "Why the remainder mod 6 decides" is right and is what the proof does. Three places say something that is not so, or not clearly: U1, U2, U3. Section 9 claims nothing that is not shown; it could say more (U10).
Its remark that uniqueness of the closed class is not proved ends with the addition. The fact for the line on the literature is right and has a proof of one line: in a fixed point each 1 has the code 010 and each 0 the code 001 or 100, so the state is a rotation of
(001)^(n/3) and 3 | n (also computed, n = 3..17).

## 5. Findings

**U1. IMPRECISION** (Section 0, l. 19). "apart from **0** and **1**, the states that rule 37 leaves in peace consist of runs of at least four zeros and at least two ones". For 3 | n the rotations of (001)^(n/3) are fixed points and not of this kind.
*Proposed:* "apart from **0** and **1**, the states in which a disturbance has come to rest consist of runs of at least four zeros and at least two ones, which exchange their roles at every step. (For 3 | n the rotations of (001)^(n/3) are fixed points of another kind; the noise
leads away from them, Lemma 4.)"

**U2. WORDING** (Section 0, l. 21-22). "If a flip adds a pair for which there is no room, two points meet and vanish, except when exactly one cell is missing (n = 5) or none (n = 0)". If no cell is missing, there is room; for n = 0 (mod 6) the disturbance that runs for ever has n/6 pairs, not one more.
And "n = 5", "n = 0" are meant mod 6. *Proposed:* "If a flip adds a pair for which there is no room, two points meet and vanish, except when only one cell is missing (n = 5 (mod 6)): then the disturbance can run around the ring for ever. It can do so too if the pairs fill the ring exactly (n = 0 (mod 6))."

**U3. IMPRECISION** (Section 0, table, Lemma 2, l. 26). "every state is described by points": the state **1** has no picture, and Section 3 says it of the states that are not constant. *Proposed:* "every state that is not constant is described by points ...".

**U4. IMPRECISION** (Lemma 6, l. 146-147). For z = (1000)^(n/4), n = 4k >= 8, all assumptions hold and F(F z) = **1**; a constant state has no runs (Section 1), so "has fewer runs of ones than z" is not defined there. No harm: Section 5 allows a constant state, and with m >= 2 this z does not
occur. *Proposed:* "Then F(F z) is constant or has fewer runs of ones than z."

**U5. WORDING** (proof of Lemma 7, l. 196). "In the first two displays the word begins with the last run of zeros of E": the third one does so as well, and the two for I_0 too, which also end with the first run of zeros of E. *Proposed:* "All displays begin with the last run of zeros of E, shown with four cells (those for I_0 also
end with the first one); more cells in such a run only prolong its image, and the cell beyond it carries 1, 0, 1 ...".

**U6. GAP, closed by one line; n = 8, 9, 10 only** (Section 8, l. 283). Theorem 1(a) also says that every noise-selected cycle consists of quiet states. For n = 8, 9, 10 the named sources give the codes of the closed class and k*, and the text does not say how this follows. It does, and it is true (computed: the closed classes consist of
13, 19, 25 cycles, all quiet; from the definitions the same numbers of cycles are selected). *Line to add:* "The cycles of the closed class are quiet there: if no state of a cycle other than {**0**, **1**} contains 010 or 101, all runs have length at least 2; a run 000 would give 010 one step later; and a run 00 gives no run of
ones, so the number of runs of ones would drop, which is impossible on a cycle." (Computed for n = 3..24: the cycles without 010 and 101 are exactly the quiet ones, `quiet_codes.txt`.)

**U7. IMPRECISION** (Section 8, l. 277). "Lemma 8: the states at the times 3i + 2, every place of the run with excess 1". For this run `check_long_orbits` compares only the times after it has left E_i (i > i0), and for the middle place the time 3m - 1. The times before are not compared. The statement is right (my program compares all times, m <= 40).
*Proposed:* put these lines before `for i in range(i0 + 1, m):` in `flips37.py` (tried in a copy, passes for m = 2..12); they contain the case of the middle place:

    for i in range(i0 + 1):                                  # before that it is in E_i, whose runs are those of E_0 without i runs at each end
        e = [(a, l) if i % 2 == 0 else (1 - a, l + (2 if a else -2)) for a, l in rs[i:len(rs) - i]]
        assert power(y, 3 * i + 2) in rotations(state(e) + word(I2(i)))

**U8. IMPRECISION** (Section 8, l. 270, and two comments). "The rule enters by its number": in `quiet37.c` it is a formula (the right one). *Proposed:* "The rule enters by its number, in `quiet37.c` by the formula of Section 1." Two labels are out of date: `balls37.py`, l. 64, "(M)" is (3); `flips37.py`, l. 113, "Proposition 6" is Proposition 5.

**U9. GAP (tests, not the proof).** No script and no test covers: the last column of the table in Section 5, which is where the proof decides between Lemma 6, (S7) and (S8); the words of the table for m = 2; Lemma 4; in Proposition 9 the moves of the excess and the last flip. The tests read the words of the table, the displays of Lemma 7 and the words
of Section 6 from the document, but no statement: of 15 changes of the text that I made in a copy, one at a time, 3 are noticed (a word of the table, a display, w). Not noticed are, for example, "0 or 5" -> "0 or 4" in Theorem 1(b), n > 3N -> n >= 3N in Lemma 3, J -> J* in Lemma 7(b), (S7) <-> (S8) in the last column.
*Proposed:* either tests for these, or one sentence in Section 8: "The last column of the table, the table for m = 2, Lemma 4 and the last flips of Proposition 9 have no test here; the verification tested them (`verify_37/`)."

**U10. IMPRECISION** (Section 9, l. 289). "for n = 0, 5 (mod 6) only that the cycle of w or one of its rotations is among them". The set of selected cycles is invariant under rotation (Lemma `lem:sym` [2.4] of the paper), so all of them are. *Proposed:* "for n = 0, 5 (mod 6) only that the cycles of w and of all its rotations are among them."

*A remark, no finding.* In Section 5 one could say for the reader that for m = 2 "the two nearest runs that the flip has not reached" are one run, seen from both sides.

## 6. The addition: Theorem 1(c)

**Verdict: proved as it stands.** For n >= 11 there is exactly one closed class K, the selected cycles are those of K, and for n = 1, 2, 3, 4 (mod 6) they are quiet and contain every quiet cycle with floor(n/6) runs of ones.

*Read by hand.* The round trip of one cell of excess: 2k moves for 2k borders, each border moves once, by one cell to the left; at every stage the run whose last cell is flipped has positive excess (T >= 1), so all states are quiet, and neighbouring ones lie on one cycle or are joined in both directions (Lemma 2.3). k = 1 is included. The step from k to
k + 1 runs in the proof of Proposition 9 needs T >= 7 only, not T = 0, 5 (mod 6). If 6 does not divide n, T >= 6 + r >= 7 for k <= m - 1; if n = 6m, T >= 12 for k <= m - 2. (0000 11)^m -> w -> m - 1 runs: right; for m = 2 this gives k = 1. A cycle to which every cycle has a path lies in every closed class, so there is exactly one.

*Computed.* The steps: `addition_c.py`, every k at n = 8..120, and n = 6m for m <= 20. The result: exactly one closed class at every n = 3..30 (whole graph). Which quiet cycles it contains, by the number of runs of ones (0 stands for {**0**, **1**}), m = floor(n/6), n = 8..30:

| n mod 6 | K contains all quiet cycles with this number of runs of ones, and no other quiet ones | cycles in K that are not quiet |
|---|---|---|
| 1, 2, 3 | m and m - 1 | none |
| 4 | m | none |
| 5 | m and m - 1 | 2, 8, 26, 82 at n = 11, 17, 23, 29 |
| 0 | m, m - 1 and m - 2 | 9, 21, 57, 129 at n = 12, 18, 24, 30 |

From the definitions the number of selected cycles is the size of K at n = 8..18.

**A1. IMPRECISION.** "**PROVED** (given Theorem 2.8 of the paper)": the second sentence of 2.8 is used, and Lemma 2.3 for the edges. Section 1 of the document lists only the first sentence. *Proposed:* "(given Lemma 2.3 and Theorem 2.8 of the paper)", and in Section 1 "Theorem `thm:A` [2.8] (...; if G1 has exactly one closed class K, they are the cycles of K)".

**Remark 1.** These places have to follow when (c) goes in: Section 8, last paragraph (that there is one closed class, and that K contains the quiet cycles with m runs, is then proved for n >= 11; computed are the ones with m - 1 and that there are no others); Section 9, first bullet ("for n = 0, 5 only ...", "That G1 has only one closed class is not proved for any residue").

**Remark 2.** The second sentence holds for every n >= 11, not only for r = 1, 2, 3, 4: for r = 5 the proof gives it as it is, and for n = 6m the flip of the zero after the single one of w gives (0000 11)^m. So (c) can say: "K contains every quiet cycle with floor(n/6) runs of ones; if n = 1, 2, 3 or 4 (mod 6), all cycles of K are quiet." For n = 6m one has
to add that w is in K: a quiet cycle with m - 1 runs of ones and T = 6 leads to it by one flip (proof of Proposition 9).

## 7. Not checked, and how to repeat this

* The literature (Section 9), as agreed. The proofs of 2.2, 2.3, 2.8 in the paper: read again, not verified again.
* The whole graph beyond n = 30; k_v from the definitions beyond n = 18; the final cycle after a flip beyond n = 84 (only the number of runs of ones, which is what the proof needs, up to n = 124).
* That the closed class for r = 1, 2, 3 consists of the quiet cycles with m and m - 1 runs is computed (n <= 27), not proved, as the document says.
* The programs that made `g1_37_n.txt` and `mechanisms.csv`: compared with my numbers, not read.

    cd verify_37 && sh run.sh          # 20 to 30 minutes on one core, 5 GB for n = 30;  "sh run.sh short" takes a few minutes

`rule37.h` (the rule, quiet states), `pictures.c` (Section 3), `graph37.c` (Section 4, closed classes), `table37.py`, `lemma6.c`, `lemma78.py`, `prop5.c` (Section 5), `section6.py` (Sections 6, 7), `quiet_codes.c` (U6), `addition_c.py`; k_v with `verify_paper_v3/defs.c`.
One mistake of my own on the way: the first count of the least number of balls in `graph37.c` was wrong (a macro captured a loop variable); the comparison with the enumeration of all pictures showed it, and all results above come from the repaired program.

## 8. The changed version

At 03:35 the findings were worked into the working tree, not by me. I read the changed text sentence by sentence against the findings (`PROOF_37.md` d138c82bdbd12d41, `test_37.py` 10f5500ec181610e, `balls37.py` 9a8bc82cc9576f38, `flips37.py` ecbd482bea91fa64; line numbers above are those of commit 1890682).
U1 to U9 and A1 are done as proposed; U10 is overtaken by Theorem 1(c). Theorem 1(c) stands there in the stronger form of Remark 2, and its proof is right, the new sentences for n = 6m included. The new last paragraph of Section 8 says what the table in Section 6 of this report says. **No new finding.**

In a copy: 15 tests pass. Of the 15 changes of the text (U9) 10 are noticed now, and one more that I made in Theorem 1(c). Not noticed are the ones in the table and in (3) of Lemma 2, in the second of the last three states of Lemma 8, in the flip for T = 5, and in the number 9250. The web searches that Section 9 now names were not repeated.

Claude
