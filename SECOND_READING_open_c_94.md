# Second reading of `proofs_open_c/PROOF_94.md` (rule 94: rotations of C_Z; three and four cells)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session, and not the session in which the document was
> written. The report below is unchanged; its line numbers are those of commit 7d4f635. The programs and outputs of the reading session are in `second_reading_open_c_94/`, as it left them.
>
> * O1 is applied in the first form that the report proposes. The two test runs of `proofs_open_c/scripts/direct.py` were repeated on 23 December 2026, with the values of the row (k* = 0, 1, 0, 0 for rule 94
>   at n = 5..8; 1, 0 for rule 35 at n = 6, 7). Their outputs are stored as `proofs_open_c/out/r94/direct94_n5_8.txt` and `direct35_n6_7.txt`, the two calls are added to `scripts/run_all.sh`, and the row of
>   Section 4 names the files and says that the runs were repeated.
> * O2 is applied as proposed, as a dated note after the paragraph "Citations" in the header of the document (`proofs_open_c/PROOF_94.md`); the quoted sentences are unchanged.
> * O3 is applied in another form: not an addition to the four rows, but one dated note in the header of `proofs_open_94_122/PROOF_94_zero_8.md` and one in the `README.md` of its folder, which point to
>   Theorem R and Propositions S3, S4 (see also `SECOND_READING_94_zero_8.md`, O1).
> * Section 7 of the document lists the changes.
> * A separate session read all changes afterwards (`SECOND_READINGS_CHECK.md`) and found no wrong mathematics in a changed place. Its points are handled as the head of that report says. What was changed after that was not read again.

Date: 2026-12-23. Model: Claude Opus 5.6 (`claude-opus-5-6`). Commit read: 7d4f635 (branch `night-base`).
"P94" is `proofs_open_c/PROOF_94.md`; "paper" is `paper/ring_size_paper.tex`.

## Verdict

| statement | verdict |
|---|---|
| Theorem R (a), (b) | **complete** |
| Corollary R (given Theorem D of `PROOF_94_zero_8.md`) | **complete**; Theorem D says what is used |
| Proposition S3 (n = 3) | **complete** |
| Proposition S4 (n = 4) | **complete** |
| Corollary S | **complete** (given paper Theorem `94:thm:main` [3.43]) |
| Paper: Propositions `94:prop:three` [3.45], `94:prop:four` [3.46], with printed proofs | **complete**, same content as S3, S4 |
| Paper: Corollary `94:cor:all` [3.47] | **complete**, same content as Corollary S |
| Paper: Theorem `94:thm:emptyK` (c), (d) | says what Theorem R and Corollary R prove, not more; the outline of (c) is correct as an outline |
| Paper: Theorem `94:thm:emptyK` (a), (b) | agrees with Theorem D of `PROOF_94_zero_8.md`; proof of Theorem D see "Not checked" |

No wrong statement and no gap was found. There are three findings, all minor: one on the record of a check, two on
sentences that the later state of the repository has overtaken.

## Findings

**O1. A stated test has no stored output.** P94 line 259 (table of Section 4, last row). Seriousness: minor; no proof uses it.
The row says that `scripts/direct.py` was also run at n = 5..8 of rule 94 and n = 6, 7 of rule 35, with k* = 0, 1, 0, 0
and 1, 0, and names `out/r94/direct94_n3_4.txt` as the output. That file holds n = 3 and 4 only, and `scripts/run_all.sh` (line 26)
runs `direct.py 94 3 4` only. The six values are right: `data/fw_sweep.csv` has the same k*, and my `g1.py` gives the same
answer to "is k* = 0" for rule 94 at n = 5..8.
*Correction:* store the two outputs and add the two calls to `run_all.sh`; or write "(test runs not stored; the values
agree with `data/fw_sweep.csv`)".
*Earlier verification:* it recomputed the rule 94 values (its Section 2.1, row "Section 4, quoted values"), but does not mention
that the output is missing. **New.**

**O2. References to a paragraph that the paper no longer has.** P94 lines 5-7, 23-25, 195-196, 275. Seriousness: minor.
P94 quotes a paragraph "Rule 94" of Subsection `sec:open` [6.2] ("Not determined by a proof is the number of rotations of C_Z",
"the ring sizes n = 3 and n = 4 are not covered (Remark `94:rem:small`)"). In the paper of this commit `sec:open` has no paragraph on
rule 94; Remark `94:rem:small` [3.44] now points to the two propositions; and the numbers "7 of 9", "10 of 45", "0 of 5", "0 of 33"
(P94 line 195, cited from `sec:open`) stand in `sec:later` [6.3], after Theorem `94:thm:emptyK`. Line 11 names the older
commit, so nothing is false as history, but a reader of version 0.7 looks for these places in vain. The bracketed
numbers that P94 uses ([2.2], [2.3], [2.8], [3.35], [3.43], [3.44], [6.2], [6.3]) do agree with the present PDF.
*Correction:* one sentence after line 11: "In version 3 of the paper these results are Propositions 3.45 and 3.46,
Corollary 3.47 and Theorem `94:thm:emptyK`(c), (d); the paragraph quoted above is no longer in Subsection `sec:open`, and the
counts quoted in Section 2 are now in Subsection `sec:later`."
*Earlier verification:* it compared with the paper as it then was (V16). **New**, because the paper changed afterwards.

**O3. The companion document still lists as open what P94 proves.** `proofs_open_94_122/PROOF_94_zero_8.md` lines 28, 30, 337, 339
(line 337: "COMPUTED ONLY", line 339: "OPEN (not attempted)"). Seriousness: minor (status label outdated; it claims less than is proved).
It says that the number of rotations of C_Z is "COMPUTED ONLY" for eight n and that n = 3, 4 are "OPEN". Both are settled by P94, and
both documents go into the same archive. I found no pointer to P94 in that file or in its folder's `README.md`.
*Correction:* add to the four rows "(settled later: `proofs_open_c/PROOF_94.md`, Theorem R / Propositions S3, S4)".
*Earlier verification:* I found no mention in the parts of its report that concern P94. **New.**

The one finding of the earlier verification on P94 (V2, the garbled parenthesis in Step 3) is corrected in line 130, and the
corrected sentence is right.

## What was checked in the proofs

*Theorem R.* Each step re-derived by hand.
- Step 1: the representation of doubled words, the case y = 1 in (1b), both phases in (1c) and (1d), the induction for F^t.
- Step 2: the zeros of v1 are at 3, 6, ..., 3k = h - 1, so (x^3 + 1) w = x^(h+2) + x^3; the cancelled factor x + 1 is a
  unit modulo Phi^(2^e). k = 1 (n = 8) falls under the power-of-two case. For q = 1 the ring A_1 is zero and is not used.
- Step 3: the parity of i - s is defined because n is even; the comparison of phases needs non-constant states, which q >= 3
  gives; both directions of (3.2) hold, with b taken modulo h.
- Step 4: 2b - s may be zero or negative; h | 2b - s still follows. The multiplicity argument gives q | q' and e' >= e.
- Step 5, h odd: T/h is an odd integer because h | T comes from Step 4 (no circle). h even: w^2 = z, w^q = 1, kernel of
  kappa, Y^q, Y^(-1), G, the odd order T0, well-definedness of psi, and 2b - s = h all check, for e = 1 as well as e >= 2.
- Step 6: orbit and stabiliser.

*Corollary R.* 3 not dividing n leaves the residues 1, 2, 4, 5 mod 6; the cases are exhaustive and disjoint; 2^m = 2 (mod 6) iff m is odd.
No step of Theorem R or of Corollary R uses a computed fact.

*S3, S4.* All 8 and all 16 states, all flips of all periodic states, the code lists with their cells, the in-tree of
weight 4 and the bound k <= 4 + 0 - 3 were recomputed by hand, in P94 and separately in the printed proofs.
Lemmas 2.2, 2.3 and Theorem 2.8 are used within their hypotheses (n >= 3).

*Corollary S.* n = 3, 4 and Theorem 3.43 (n >= 6 with 3 | n; n >= 5 with 3 not dividing n) cover every n >= 3.

*Paper.* Also compared: abstract, introduction and Theorem `thm:main`(c) on rule 94, Remark 3.44, the sentence on n = 5
and n = 7 after Theorem `94:thm:emptyK`. No discrepancy. Subsection `sec:open` has no sentence on rule 94 that needs comparison.

## Own programs (this folder; no code of the author used)

| program, output | result |
|---|---|
| `small.py`, `small.out` | n = 3, 4 from the definitions: V over all paths, gamma over all in-trees, k_v from (1). n = 3: gamma 3, 4, 4, 4; k = 0,1,1,1,1,1,1,1. n = 4: gamma 3 for {0000} and 2, 2 for the checkerboards; k = 1,1,0,1,1,0,1,1. Edge lists of G1 as stated. The stationary law, solved exactly at eps = 2^-12 and 2^-14, gives exponents of nu_v within 0.001 of these k_v |
| `cz.c`, `cz.out`, `cz_122.out` | C_Z by the dynamics on the full ring, n = 6k + 2 <= 200: C_Z = {0} at n = 8, 32, 128; Stab = {0, n/2} at 28 of the 30 others, including n = 98, 122, 188, 194, which the author's run did not follow. The program finds the first s > 0 at which F^s y0 is a rotation of y0; that rotation and the symmetry of y0 generate Stab. Not reached: n = 134, 158 |
| `alg.py`, `alg.out` | order of x, unit property of v1, and the explicit pair (s, b) of Step 5 with 2b - s = h mod n: all 46 non-powers of two n = 6k + 2 <= 300 |
| `g1.py`, `g1.out` | whole one-flip graph, n = 3..14: closed classes, codes (k* = 0 or not) as in Corollary S; cycles without 101 in K at n = 8, 10, 11, 13, 14: 1, 0, 0, 0, 7, as in Corollary R; {0} in K at n = 5, 7 |

## Not checked

- Theorem `94:thm:main` and its lemmas were used as given. Theorem D and Lemmas 1 to 6 of `PROOF_94_zero_8.md` were read once for what
  they state and how they are used, not refereed.
- The author's scripts were not run; `direct.py` was read in full, `check94_rotations.py`, `count94_doubled.py` and `g1ring.c` were not
  read. The stored outputs in `out/r94/` were compared with the numbers in P94.
- Corollary R was not recomputed above n = 14 (the stored output goes to n = 29).
- Of `VERIFICATION_open_c.md` only the lines on P94 and the list of findings were read, after the work above.
- One departure from the order of work: a listing of files showed me names of the verification's outputs earlier, not
  their contents.
