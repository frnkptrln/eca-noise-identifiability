# Second reading of `proofs_open_35_22/PROOF_35.md` (class 35)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session, and not the session in which the document was
> written. The report below is unchanged; its line numbers are those of commit 7d4f635. The programs and outputs of the reading session are in `second_reading_35/`, as it left them.
>
> * O1 is applied, with the steps written out that the proposed parenthesis leaves implicit: Part 4 now gives the edge of G1 from `C_0` to the cycle of `e_0` and says why that cycle is then selected
>   (`proofs_open_35_22/PROOF_35.md`, Section 4), and item 1 of Section 7 names both facts that Part 4 takes from the inclusion of L in K.
> * O2 is applied as proposed (Section 7, item 1).
> * O3 is applied as proposed, in the first and the last row of the table of Section 5 and in the paragraph "Status" of Section 1. The last row has one restriction more than the report proposes: of Lemma 4
>   the script `check35_random.py` tests only that c does not increase; this is from the text of the script. The scripts are unchanged. The sentences on class 35 in the `README.md` of the folder,
>   which the report does not name, were brought into line after the reading of the changes (`SECOND_READINGS_CHECK.md`, C10).
> * Section 8 of the document lists the changes.
> * A separate session read all changes afterwards (`SECOND_READINGS_CHECK.md`) and found no wrong mathematics in a changed place. Its points are handled as the head of that report says. What was changed after that was not read again.

Date: 23 December 2026. Reader: Claude Opus 5.6 (`claude-opus-5-6`). Commit: `7d4f635` (branch `night-base`).
Line numbers without a file name refer to `proofs_open_35_22/PROOF_35.md`.

## Verdict

The theorem and the corollary are proved as stated, for every n >= 3. No statement is wrong, and no step is missing
in a proof. Three minor findings (O1 to O3) concern remarks about the proof and the description of the checks.

| statement | verdict | what was checked in particular |
|---|---|---|
| (0.1), Section 0 definitions | complete | 35 = 32 + 2 + 1; S and W exclude the constant states for n >= 3; definitions agree with Section 2 of the paper |
| Lemma 1 (run map) | complete | first cell of a 0-run separately for q = 1 and q >= 2; kappa = 1; lengths add up to n |
| Lemma 2 (S) | complete | start and length of run i of F^2 x |
| Lemma 3 (W, crystal) | complete | q = 1 and q = 2; three distinct rotations of the crystal |
| Lemma 4 | complete | equality clause |
| Lemma 5 (periodic states) | complete | indices j - 1 and j - 2, second use of (2.1) on Fy, case q = 1 by (A), wrap-around at d = kappa - 1 |
| Lemma 6 (a) to (d) | complete | boundary 3 kappa = n; W-states with c = 0 |
| Lemma 7 | complete | n = 3; constant states |
| Lemma 8 (down) | complete | kappa = 1 (step to the constant cycle); 0-runs of x^(t) stay >= 2 |
| Lemma 9 (up) | complete | start at C_0; the case q_i = 2; kappa = 1 |
| Lemma 10 (levels of S) | complete | the first cell of run 1 is never flipped; q_kappa = 2 + n - 3 kappa at the end; kappa = 1 |
| Lemma 11 (hop) | complete | (i), (ii), the induction, i + 1 != i, j reached before i; exact index shift |
| Lemma 12 (levels of W) | complete | a = 1 or b = 0 apart; existence of the block needed for each h <= g_{t-1}; order of passing |
| Theorem 35, parts 1 and 2 | complete | |
| Theorem 35, part 3 | complete | K is contained in L (including 3 kappa = n); L is contained in K; residue of c mod 3; both directions of the description of the complement |
| Theorem 35, part 4 | complete | cells of each code at n = 4; n = 3; 3 divides n; 3 does not divide n |
| Corollary 35 | complete | the three rule numbers; image of 101 and, at n = 3, of the three codes |

Cited results of the paper: Lemma `lem:kzero`, Lemma `lem:edge` and Theorem `thm:A` say what is used, with the same
hypotheses. The only hypothesis of the second sentence of `thm:A`, a unique closed class, is proved in part 3 before
the theorem is applied. No computed fact is used inside a proof, so no computed range has to cover a use.

## Findings

**O1. Part 4 also needs that the cycle of e_0 is selected; Section 7 says otherwise.**
Lines 430-432 against lines 339-340 and 352. Seriousness: minor (a remark about the proof; the proof is complete).
Section 7, item 1, says that part 4 does not use Lemmas 11 and 12 because it "needs only that the top level contains
one selected cycle". Part 4 uses a second fact, that the cycle of e_0 is selected: for the seven codes other than 101,
and for k_101 <= 1 at 3 | n. As written, this comes from K = L, and the inclusion of L in K is proved with
Lemma 12 at its last level. The conclusion of the remark is true, because Lemma 12 is not needed at kappa = 1.
Proposed correction, line 340: "so its cycle is selected (the flip 0^n + e_0 gives an edge of G1 from C_0 to it, and
C_0 is in K)"; and in Section 7: "Part 4 needs only that the cycle of e_0 and one cycle of the top level are selected;
`lem:edge` and Lemma 9 give both."

**O2. "The top level has several cycles" is false at n = 4 and n = 7.**
Lines 429-430. Seriousness: minor (a remark outside the proofs).
At n = 3k + 1 the top level has a = 2 blocks `10` and b = (n - 4)/3 blocks `100`, hence floor(b/2) + 1 cycles: one at
n = 4 and n = 7, two at n = 10 and 13, three at n = 16 and 19. Proposed correction: "at n ≡ 1 (mod 3), n >= 10".

**O3. The table of checks names more than the scripts evaluate.**
Lines 381 and 392 (and the summary in lines 91-94), against `scripts/check35_lemmas.py` and
`scripts/check35_random.py`. Seriousness: minor (description of a check; no proof uses it).
(a) The row for n = 3..18 lists Lemmas 4 and 6 without restriction. The script does not evaluate the equality clause
of Lemma 4, nor Lemma 6(d) (on which cycle the orbit of an arbitrary state ends). Both follow at once from what
it does evaluate: the formula for c(Fx), and the conservation of kappa with Lemma 5 and Lemma 6(a), (b).
(b) The row of the random checks lists Lemma 1; that script tests only that kappa is conserved, not the run map.
Proposed correction: in the first row "4 (without the equality clause)" and "6(a) to (c)"; in the random row "Lemma 1
(number of runs)". My program evaluates the missing parts directly for n = 3..14, without a failure.

## Comparison with the paper

`35:thm:main` (a) to (d), the concluding sentence of the theorem, `35:cor:class`, the item "Class 35" in `sec:open`,
the sentences on rule 35 in the abstract and in the introduction, and the line in the root `README.md` state what the
document proves, not more. The paper prints an outline, not the proof, and says so. I read the outline sentence by
sentence and found no false sentence; in particular "a cycle with 3 kappa >= n consists of words over 10 and 100" is
right at equality, where the state is the crystal, and the outline does take the selection of the cycle of e_0 from
(c), so O1 does not arise there. The description of the first verification in the paper agrees with that report.

## Computations

Own programs. `lem.cpp` and `direct.cpp` were written before the first verification and the author's scripts were opened;
`hop.py` was written after that, from the text of the proof.

* `lem.cpp`, output `lem.txt`: all states, n = 3..14. Lemma 1 with positions and numbering; Lemmas 2, 3, 4 (with the
  equality clause), 5, 6(a) to (d), 7; Lemmas 8 and 9 on the whole one-flip graph; Lemma 10 by carrying out the path
  of the proof from every S-state (each intermediate state in S, each step an equality of cycles or a pair of edges,
  end state N_{s_1}); Lemma 11 from every W-state with c >= 1 and every block `100`, with the arrival time 2t + 1;
  Lemmas 10 and 12 as connectedness inside each level; K = L; the codes on K. No failure.
  A first version reported failures of Lemma 2. The cause was my program: it read the table of S before the table was
  filled. After that correction there is no failure.
* `hop.py`, output `hop.txt`: the intermediate claims of the proof of Lemma 11 (the forms A(r; v) and B(r; v) at every
  step, and the exact shift tau^(2t+1)); all cases with n <= 14, and random sequences with kappa <= 40 (sampled).
* `direct.cpp`, output `direct.txt`: gamma, Sel and all k_v from `eq:kv`, by shortest paths on all states and a least
  in-tree for every root, without Theorem A and without the one-flip graph; rules 35, 49, 59, 115, n = 3..10. All
  values are as claimed, including the three codes at n = 3.

The programs were compiled with `g++ -O2`; the binaries are not kept.

## Relation to `VERIFICATION_open_35_22.md`

* Its verdict on the theorem, the lemmas and the corollary is the same as mine.
* O1 is new in this form. The earlier finding W2 concerned the same remark in Section 7, but only the selection of a
  cycle of the top level; that was corrected (lines 345-349). The same question for the cycle of e_0 was not raised:
  the earlier report calls the remark right and notes only "e_0's cycle is selected (kappa = 1)".
* O2 is new.
* O3 is new. W1 concerned the ranges in the summary sentence, and the ranges have been corrected; which clauses the
  scripts evaluate was not raised.
* W3 (a test of the checker that was not stored) has been worked in, lines 394-397. W4 (order in time of conjecture and
  proof) cannot be checked and was not looked at again.

## Not read or not checked

* The proofs of `lem:kzero`, `lem:edge` and `thm:A` were read for what they state, not refereed.
* The author's scripts were not run again. `check35_lemmas.py`, `check35_graph.py` and `check35_random.py` were read;
  `eca.py` in part; `check35_direct.py`, `direct.py`, `check35_blocks_csv.py` and `crosscheck_repo.py` were not. Of the stored
  outputs, those for class 35 were searched for failures (none) and read in part.
* The code of the first verification in `verify_open_35_22/` was not read, apart from the output of its mutation test.
* Nothing was computed exhaustively beyond 14 cells. The author's values for n = 15..22 were not recomputed.
* `PROOF_22.md` and the part of the verification on it are not part of this reading.
