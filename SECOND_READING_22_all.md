# Reading of `proofs_22_all/PROOF_22_all.md` (rule 22)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the session that wrote the proof. The report below is unchanged; its line numbers are those of the document as it stood when it was read (sha256 5fdf4dcc462ea554...). The report itself names no digest, only the time stamp of the file (02:50); its line numbers for the places that both reports name (line 40; lines 320 and 465) are those of the verification, which names this digest.
>
> * O1: followed, in the second of the two ways proposed. The row of Corollary 8.1 in the table of Section 0 begins "For n >= 9:", and "n >= 9" inside its last clause is dropped. The statement of the corollary itself (Section 7 of the document) is unchanged. One wording for O1 and for V1 of the verification.
> * O2: followed, and carried further, because the verification asks for more at the same places (its V2). The statuses of Proposition 7, Theorem 8 and Corollary 8.1 name Theorem 5 "(with a program)"; Theorem 8 names Theorem 6; "(with a program)" is repeated in the rows of Lemma 4 and Theorem 6. Each of the eleven statements of the table has a new line "Status" with the words of its row, and the status is carried to the other places where the same claims stand (the paragraph after the table, 9.3, Section 10, item 4, Section 13, item 1). Other words than proposed for Proposition 7: "the words 'or on a rich cycle' in (b) given Theorem 5 (with a program); (c) given Lemma 4, Theorem 1(c) (for the edge to {0} at n = 2^k - 2) and, where 4 divides n, these words of (b)", because (c) uses (b) where 4 divides n; the words on Theorem 1(c) were added after the check of the changes (its D3).
> * O3: followed. The list of flips of the report is now the step of the proof of Theorem 6; I checked each of its lines. `out/check_units.txt`, column (i), is named as a check only, so the step rests on no program.
> * O4: followed in the claim; the argument is not taken over. "The theorem explains them" is replaced: Theorem 1 gives that the period on the smaller ring divides the period on 4q cells and that the transient is not longer; the document says that the equality is not shown by this and that nothing uses it. The argument of the report for the equality is not taken into a statement, because a proof added now would be read by no separate session. Section 15 names it as a lead, with what it would give.
> * O5: followed: "at least 30 steps on 24 cells for U8a, where the enumeration was cut off", in Section 7 and in Section 11, item 4. In Section 7 the exact value 77 is given as a result of the verification (`verify_22_all/out/cycles_24.txt`). One wording for O5 and for V5 of the verification.
> * R1 (a remark, not a finding): not taken into a theorem, for the reason given under O4. Section 15 names it as a lead: it would remove the exceptions n = 22 and n = 33 from Theorem 8(b) and Corollary 8.1 and give n = 11 through Theorem 8(c). Theorem 8(b) and Corollary 8.1 keep the three exceptions; there k* = 0 is computed.
> * R2 (a remark, not a finding): not taken into a statement, for the same reason. Section 15 names it as a lead, and 9.2 points to it: it would make the four adjacent ones at time 2^(k-1) on 2^k - 3 cells a proved remark for every k >= 4. In 9.2 the words "not proved here" stay.
> * Changed in the same pass for the verification (its V8): `scripts/check_units.py`, `out/check_units.txt` (made again) and one test of `test_22_all.py`. So what this report says of `out/check_units.txt` (O3) holds for the file as it was; its column (i) has the same values in the new file. Of the stored outputs only `out/check_units.txt` differs now.
> * `python3 -m pytest proofs_22_all/test_22_all.py -q -p no:cacheprovider` after the changes: 16 passed. Section 15 of the document lists the changes. They were made by the session that wrote the proof. A separate session read them afterwards, without verifying the unchanged proofs again (`second_reading_22_all/check_of_changes/REPORT.md`). What was changed after that reading is listed in Section 16 of the document and was read by no separate session.
> * Added by Claude in the conversation that started the sessions of that night. `night-base` was the local name of commit 7d4f635, then the head of the branch `rules-73-37-45-30`. Paths that begin with `/home/claude/` are those of
>   the machine of that night: `/home/claude/eca-noise-identifiability` is this repository, `/home/claude/nacht/opus/new_22_all/` is now `second_reading_22_all/`, and its `REPORT.md` is `SECOND_READING_22_all.md`. The session that wrote the
>   proof and the session that verified it were started by that conversation without a choice of model; the conversation ran as Claude Fable 5.2. The second reading was started as a session of Claude Opus 5.6.

Date: 23 December 2026, 03:05 (Europe/Berlin). Reader: Claude, model Opus 5.6 (claude-opus-5-6). Line numbers refer to the file with time stamp 02:50.

**Verdict.** In my judgment these stand as PROVED: Theorem 1 (given 22.4 and 22.5 of P22, whose proofs I also read), Lemma 3, Lemma I; and, with a finite program search, Theorem 5, Lemma II, and what is built on them: Lemma 4, Theorem 6, Proposition 7, Theorem 8, Corollary 8.1. Theorem 9 stands as conditional on R(n), and it is labelled so everywhere. I found no gap and no wrong step in a proof. One line of the summary table is literally false at one ring size, n = 4 (O1); the numbered statement behind it is correct. The two searches that the author names as weakest were done again with programs of my own, built differently, with the same result.

Findings: 0 wrong theorems, 0 gaps in a proof, 1 wrong line in the summary table (O1), 1 status label that says less than it must (O2), 1 step resting on an unlabelled computation (O3, closed by hand here), 2 minor (O4, O5). Two remarks (R1, R2) are offers, not findings.

## Verdict for each numbered statement

| statement | lines | verdict |
|---|---|---|
| Lemma 0 | 68-69 | complete |
| R1, R2, R3 (from P22, 22.5) | 79-87 | correct; the proof of 22.5 gives them, also at q = 1 |
| Lemma 2 (F1-F4) | 91-101 | complete, also at q = 1 |
| Theorem 1 | 103-124 | complete. Checked: the wrap at 2q-1 / -(2q-1) and 2q-1 / -(2q-2), q = 1 in (a), the parity split in (c), and that 4q, 4q-1, 4q-2 (q >= 2) are all n >= 3 not 1 (mod 4) |
| Lemma 3 | 133-165 | complete. All congruences done again by hand: s = 0, 1, 2, 3, 5; a = 2 with m = 3; a = 2 with m >= 5; a >= 3 |
| Theorem 5 (a), (b) | 187-204 | complete, by hand (also n = 3 and n = 4) |
| Theorem 5 (c), (d), (e) | 206-223 | complete, with a program; see below |
| Theorem 5, converse | 193 | complete; a finite check on one period per word |
| Lemma 4 | 230-234 | complete |
| Theorem 6 | 238-243 | complete; see O3 |
| Proposition 7 | 253-279 | complete; both residues of n mod 4, the step at t+1, t+2 and the seam at the cell h checked by hand |
| Lemma I | 285-302 | complete; all three case distinctions done again |
| Lemma II | 306-317 | complete, with a program; see below |
| Theorem 8 (a)-(d) | 322-350 | complete; the conditions stated are the ones the proof needs. Weights: n/2 and 3n/7 differ by 1 only at n = 14 (family); 5n/11 and n/2 only at n = 22; 5n/11 and 3n/7 at no integer n |
| Corollary 8.1 | 352-359 | complete as stated in Section 7 (n >= 9); its row in the table is not, see O1 |
| Theorem 9 | 366-374 | complete, conditional on R(n) |
| P22: 22.1-22.9 | - | read as far as used; correct |

## The steps that rest on a program

**Theorem 5 (c), (d), (e).** The finite object is the graph G(v, d): edges are the words of length 2d + 3 whose pyramid (rows 0 to d) avoids v. A state of a cycle that lacks v, on a ring of any size n >= 3, lifts to a periodic configuration on Z. Every triple of the lift of F^t y is a neighbourhood on the ring, also for n < 2d + 3, so every window is allowed and the lift is a closed walk of the graph. If every strongly connected component with an edge is a single circuit, the lift is the repetition of a circuit word. `poor_sft.py` starts from all 2^5 words at d = 1. Its step from d - 1 to d is complete: the three windows of length m - 2 cover every triple of rows 0 to d - 1, and the top row is tested. All components are examined; none is discarded except those without an edge, which carry no closed walk. So the program searches the whole object.

**Lemma II.** The finite object is the graph on (i mod 11, word of length 22) with 47357267 edges. The program tests all 11 * 2^23 pairs, removes only nodes without an incoming or outgoing edge, and compares row D with the predecessor state at three cells of every surviving edge. The indices agree (the window starts at i - D - 1, the top of the pyramid is at i, the three cells of row D are at i - 1, i, i + 1). A periodic w with F^11(w) = t uses only surviving edges. The step to "at most 10 steps" (T >= 11, apply to F^(T-11) z) is correct on every ring. In the consequence, n >= 44 suffices both for the 41-cell dependence and for 11 consecutive unchanged cells.

## Findings

**O1. Line 40 (summary table, Corollary 8.1): false at n = 4. Wrong statement in the table, not in the corollary.** The row reads "for every n = 4 (mod 8) with 5 not dividing n", without a lower bound. n = 4 satisfies this, but the seed returns there and k* = 1 (lines 246 and 394; my `small.txt`). The corollary in Section 7 has "n >= 9" and is right. The other clauses of the row need no bound: n = 3, 7 and n = 6 are in the family, and the last clause has its own "n >= 9". *Correction:* "for every n = 4 (mod 8), n >= 12, with 5 not dividing n", or put "n >= 9" in front of the row.

**O2. Lines 36, 39, 40 (table: Proposition 7, Theorem 8, Corollary 8.1): the status does not name Theorem 5, and so does not say that a program is used. Status claims more than is shown.** Proposition 7 is plainly "PROVED", but "or on a rich cycle" in its part for 4 | n uses Theorem 5. Theorem 8 is "PROVED, no use of R(n); the part for multiples of 11 with Lemma II", which reads as if a program entered only there; Claim 1 uses Theorem 5 (d), (e) for every n. Line 19 says that "given" names what a proof rests on, and Section 13 (lines 489-490) does state the dependence, so this is a labelling fault only. *Correction:* "PROVED, given Theorem 5 (with a program)" for Proposition 7 (the words "or on a rich cycle"), Theorem 8 and Corollary 8.1; add Theorem 6 for Theorem 8(d). Rows 34 and 35 (Lemma 4, Theorem 6) do name Theorem 5; "(with a program)" could be repeated there.

**O3. Lines 241-242 (Theorem 6): one step of the proof is only a reference to an output file. Minor.** That every code lacked by a cycle of the seven types appears after one flip is taken from `out/check_units.txt`, column (i), while the status names no program for this step. The table is right, and the step closes by hand. A code is always read inside five consecutive cells, all different for n >= 7:
U2 (lacks 000, 001, 100, 011, 110, 111): 01010 -> 01110 contains 011, 111, 110, and 10101 -> 10001 contains 100, 000, 001.
U4 (lacks 000, 010, 101, 111): 0011 -> 0010 contains 010; 1001 -> 0001 contains 000; 1001 -> 1101 contains 101; 0011 -> 0111 contains 111.
U7, U7', U8b (lack 111): 101 -> 111.
U8a, U10, U11, U11' (lack 101): each has a state with 1001 (00001001, 0000001001, 00001001111 and its mirror image), and 1001 -> 1011 contains 101.

**O4. Lines 126-129: "The theorem explains them" claims equality of transient and period, but the reason given shows only "divides" and "not longer". Minor.** Nothing later uses it. The equality is true and can be proved: the map y_t -> x_t is injective on the seed orbit of 4q cells.
For 4q - 1 cells only the cell 2q is dropped, where y_t = 0 (F2).
For 4q - 2 cells, y_t(+-(2q-1)) is 0 for even t and x_t(2q-2) for odd t (F3), so x_t and the parity of t determine y_t. Suppose x_t = x_t' with t even and t' odd. Then y_t' vanishes at the odd cells |i| <= 2q - 3. By (F4) y_t'(2q-2) = 0, so by (F3) y_t' vanishes at +-(2q-1) as well. Hence R_t' = 0 and y_t' = R_(t'-1), whose ones are isolated and survive one step; but F(y_t') = R_(t'+1) = L R_t' = 0. So y_t' = 0, thus x_t = 0, and y_t = 0 by Theorem 1(c).
An injective image of the orbit has the same transient and period. (`peel.txt`: equal for all 38 values of q <= 40 that closed within 200000 steps.)

**O5. Lines 320 and 465: "more than 30 steps on 24 cells for U8a". Wording.** The stored output says "at least 30": `basin_depth.py` stopped at its limit of 300000 states after finding states at depth 30. *Correction:* "at least 30 steps". Nothing depends on it.

## Remarks (not findings)

**R1.** The exceptions n = 22 and 33 in Theorem 8(b) can be removed with what is in the folder. At these n my direct run shows that after 10 steps none of the eleven flips is a state of type U11 or U11' (`compare.txt`), so by the first part of Lemma II none ends there. The rest of Claim 2 applies: at n = 22 the state z has weight 9 or 11 but is not a checkerboard state, and at n = 33 there are no other types. At n = 11 three of the eleven flips do fall back on the cycle and eight do not, so one good flip and Theorem 8(c) suffice.

**R2.** Line 419 calls the four adjacent ones at n = 2^k - 3, time T = 2^(k-1), "not proved". It follows in two steps for k >= 4. At time T - 2 the ones are c_r = -(T-2) + 4r, r = 0..L, with c_L and c_0 adjacent. At time T - 1 the inner c_r have become blocks of three; c_L and c_0 have died, and c_L - 1 and c_0 + 1 are born. At time T the blocks die, each cell c_r + 2 has two neighbouring ones and stays 0, c_L - 1 and c_0 + 1 are isolated and stay, and c_L and c_0 are born. The ones are c_L - 1, c_L, c_0, c_0 + 1. (`peel.txt`: k = 4..12.) The return time 2^k + 14 stays a conjecture.

## Own programs and results (all in this folder)

| file | what | result |
|---|---|---|
| `sft_own.py`, `sft_own.txt` | Theorem 5 (c), (d), (e) by another recursion: only words in strongly connected parts are extended, and the image of a word must have survived at the depth before | circuits only at d = 2, 7, 14, as in the document; 2, 11, 28 circuits; the words on cycles that lack the code are exactly those of the table |
| `depth_own.py`, `depth_own.txt` | Lemma II by building preimages step by step (at most a few thousand words instead of 47 million edges) | 2041 surviving edges with 299 violations at D = 9; 2403 with 0 at D = 10, the author's numbers; 0 also at D = 11, 12. Lemma I: no violation for D = 0..3. U8b: none from D = 2 |
| `small.c`, `small.txt` | all states, n = 3..18: all cycles, their types and lacking codes, Lemma I, G1, closed classes, k* | Theorem 5 and Lemma I: no deviation. R(n) holds, one closed class each. k* = 2, 1, 1, 1 at n = 3..6; 1 at 7, 8, 14, 15, 16; 0 at the others: Theorems 6, 8, 9 agree |
| `walks.py`, `walks.txt` | larger rings: every ring state with no 101 for 4 steps (n = 12..30), no 111 for 3 steps (12..30), no 000 for 1 step (12..40), then its whole orbit | the cycles lacking the code are exactly those of Theorem 5 on every ring |
| `sim.py`, `sim.txt` | Theorem 1 (a)-(c) for q <= 100, t < 1500 (rings up to 400 cells); `peel.py`: transients and periods, and R2; Proposition 7 (H), (a), (b) for even n = 6..300; the eleven flips of Lemma II at n = 44, 55, 99 | no mismatch; 5 to 10 cells differ, the same numbers as in the document |
| `big.c` (mode s), `seed_own.txt` | the seed, n = 3..320, at most 2 * 10^7 steps | 39 undecided within this budget; the others agree with Theorem 1 and with the stored table; every non-returning cycle found is rich. With 1.5 * 10^9 steps (`seed_own_more.txt`) the cycle is rich, so the seed does not return, at n = 185, 209, 273, 281, 285, 289, 293, 301, 309, 313, 317: all n = 1 (mod 4) up to 320 except 305 |
| `big.c` (mode f), `flips_in.txt`, `flips_own.txt` | the 87 stored flips that Theorem 8(c) uses (U8a, U8b, U10 for n <= 256, U11 for n < 44), with the codes of the final cycle read directly | 78 end on a rich cycle, 9 in the zero state, none otherwise |
| `compare.py`, `compare.txt` | the seed against Theorem 1 and the stored table; the counts of line 430; the flips of R1 | 14 returning, 162 by 8(b), 40 by 8(c), n = 208 left: as stated |

## Status words and consistency

Nothing that depends on R(n) is called PROVED without "conditional": Theorem 9, the values k* = 1 at n = 31, 32 ("rests on R(n)", which is computed there) and Section 10, item 4 (iii) are all marked. The summary table, the theorems and Section 11 agree except for O1 and O2. For n = 1 (mod 4) the "PROVED" of Corollary 8.1 needs a computed seed orbit, which the document says at each place. R(n) for n >= 40, the values k* at 61, 62, 63, 64 and the value at 208 are correctly left open.

## Not read or not checked

* R(n) for n = 19..39 was not recomputed; I read `g1neck22.c` and its method (lines 385-387) and found no error.
* The seed at n = 305 (undecided for the author as well) and the 27 ring sizes not 1 (mod 4) that my budget left undecided (Theorem 1 decides them); the quick table for n up to 4093.
* The samples at n = 61 and 62, and `sample22.c`.
* The flips of the types U4 and U7, and of U11 for n >= 44, in `poor22*.txt` (not needed by Theorem 8).
* `test_22_all.py` and `run_all.sh` were not run; `summary22.py` was not read; the comparisons with `data/` and `proofs_open_c/` were not repeated.
* Rule 151.
