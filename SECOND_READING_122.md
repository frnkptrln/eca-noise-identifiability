# Second reading of the documents on rule 122

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session, and not one of the sessions in which the documents were
> written. The report below is unchanged; its line numbers are those of commit 7d4f635. The programs and outputs of the reading session are in `second_reading_122/`, as it left them.
>
> * O1 is applied as proposed: the last sentence of Corollary R5 in `verify_ring_size/part2_154/PROOF_154.md` has the corrected form, and a dated note at the head of Section 7.1 of that file gives the old
>   wording and the reason. The paper and the two documents on rule 122 cite R5 only for "{0} selected implies CB selected", or not at all; none uses the removed direction.
> * O2 is applied as proposed (`proofs_open_94_122/PROOF_122.md`, Section 4a, remark (ii)).
> * O3 is applied: the closing line of the report is added in Section 2 of the same document, before the formula for |ch(A)|.
> * O4 is applied in the first form that the report proposes: `proofs_open_c/PROOF_122.md`, Section 0, now names `report_ring_size.md`, Section 5.8, as the source of the quoted words.
> * O5 is applied as proposed: a dated note in the header of `proofs_open_94_122/PROOF_122.md` and one at the head of Section 7.1 of `PROOF_154.md`; the entries themselves are unchanged. The title of the row
>   "k* = 1 exactly at odd n" is now "k* = 1 at every odd n".
> * O6: the note at the head of Section 7.1 of `PROOF_154.md` records this reading of Lemmas R1 to R4, and the `README.md` of the repository lists this report with the verifications.
> * Section 7 of each of the two documents on rule 122 lists the changes to it; `PROOF_154.md` has the note only.
> * The folder `proofs_122_even/`, which the report names as not opened, and the session that it says is building on Lemmas R1 to R4 "tonight" belong to unfinished work of the same night. It is not part of this change.
> * A separate session read all changes afterwards (`SECOND_READINGS_CHECK.md`) and found no wrong mathematics in a changed place. Its points are handled as the head of that report says. What was changed after that was not read again.

Date: 23 December 2026 (Europe/Berlin). Reader: claude-opus-5-6 (Opus 5.6). Commit: 7d4f6351ade1c4927179d8e984e655b946e345a5 (branch `night-base`).

Short names: P1 = `proofs_open_94_122/PROOF_122.md`; P2 = `proofs_open_c/PROOF_122.md`;
P3 = `verify_ring_size/part2_154/PROOF_154.md`, Section 7.1. Line numbers are those of the commit.

## Verdicts

| statement | verdict |
|---|---|
| P1 Lemma C1 | complete |
| P1 chains, children, the count m - 1 + l + r | complete up to one unstated line, closed here (O3) |
| P1 Lemma C2, Lemma C3, Lemma C4 | complete |
| P1 Theorem C = paper `122:thm:checker` | complete (with O3) |
| P1 Corollary C5 (i), (ii) = paper `122:cor:k` | complete, given `lem:kzero` |
| P1 Lemma S (1), (2) | complete |
| P1 Proposition S = paper `122:prop:seed` | complete, given `lem:edge` |
| P1 Section 4a, remarks | (i), (iii) correct; (ii) wording claims more than is proved (O2) |
| P2 Lemma 122.1, Lemma 122.2 | complete |
| P2 Theorem 122.3 (a), (b), (c) = paper `122:thm:kst` | complete |
| P2 C122.4, C122.5 (computed) | agree with the stored files that I opened (n = 3, 4, 28, 30, and the summary for n = 3..30); recomputed by me for n = 3..14 only |
| P3 Lemmas R1, R2, R3, R4 | complete |
| P3 Corollary R5 (not in the task's list, but in the section) | first two claims complete; the last "iff" is wrong as written (O1); nothing uses it |
| Paper, the four `122:` statements, their outline, item "Class 122" in `sec:open` | say what the documents prove or compute, not more |

No wrong statement and no open gap was found in the statements that the paper prints, or in R1 to R4.

## Findings

**O1. P3, lines 365-367, Corollary R5: one direction of an "iff" fails if there is a tie.** Seriousness: wrong statement
(as written; tagged "proved"); not used in P1, P2 or the paper.
Text: at n = 2^k - 2 the selected set "is exactly { {0}, CB } ... iff this closed class has minimum gamma".
If the class has minimum gamma, Theorem A gives only that both cycles are selected. Another closed class could have the same
minimum gamma, and then the selected set is larger. No such n is known (at n = 6, 14, 30 the class is the only one), so this is an
unproved direction, not a refuted instance. The other direction and the addition "in particular if it is the only closed
class" are correct.
Correction: "it contains both iff this closed class has minimum gamma, and it is exactly { {0}, CB } iff this is the only
closed class of minimum gamma - in particular if it is the only closed class". Anyone who builds on R1 to R5 tonight should
use R5 in this form.

**O2. P1, lines 213-215, remark (ii).** Seriousness: wording that claims more than is proved.
"at n = 2^k - 1 the set of noise-selected cycles is a union of closed classes, one of which is {0}" can be read as: {0} is
selected at every n = 2^k - 1. That is proved at n = 3, computed at n = 7 and 15, and open from n = 31, as the
rest of the remark says. Correction: "... is a union of closed classes, and {0} is a closed class; that it is the only one ...".
The paper's wording has no such ambiguity.

**O3. P1, lines 87-90: the m + 1 candidates of one chain are not shown to be distinct.** Seriousness: minor gap in a proof,
closed here. The formula |ch(A)| = m - 1 + l + r, used in Step 2 of Theorem C, needs j0 - 1, j0 + 1, ..., j1 + 1 to be m + 1
different cells. The text argues it for the m cells of A and for candidates of different chains, not for these.
Closing line: two of them coincide only if 2s = 0 (mod n) for some 1 <= s <= m. For odd n this needs s >= n, but
m <= (n - 1)/2, because j0 + n - 1 = j0 - 1 is a zero. For even n it needs m >= n/2, and then all cells of one parity are
isolated ones and y is a checkerboard state, which is excluded.

**O4. P2, lines 25-27: a quotation with the wrong source.** Seriousness: minor. The words in quotation marks ("that this closed
class is the only one ... is computed (n = 6, 14) and open from n = 30") are attributed to `PROOF_154.md`, Section 7.1. They
are in `report_ring_size.md`, Section 5.8 (lines 624-625). P3 says the same thing in other words (lines 369-372). Correction: name
the report, or drop the quotation marks.

**O5. Statuses in P1 and P3 that later documents of the same archive supersede, without a pointer.** Seriousness: minor (a
reader of the archive meets contradictory statuses; each was correct at its date).
* P1 lines 36, 225-227, 244: "k* <= 1 is not proved for odd n", "COMPUTED ONLY (odd n = 9..21)". Proved for every odd n >= 3 by P2, Theorem 122.3.
* P1 lines 37, 221-224, 228, 245: the selection of CB and the uniqueness of the closed class to n = 26 or 22; P2 has both to n = 30.
* P3 lines 369-372 and the row on n = 2^k - 2 in its Section 8: "open for n = 30, 62, ..."; n = 30 is computed in P2.
* P1 line 36 also has the row title "k* = 1 exactly at odd n". Read as "at odd n and only there" it is false (k* = 1 at n = 4, 6, 10, 14, 18, 30). Suggested title: "k* = 1 at every odd n".
Correction: one dated note at the head of P1 and of Section 7.1 of P3, as `report_ring_size.md` has in its Sections 5.3 and 5.4.

**O6. R2, R3 and R4 have no line-by-line check by a separate session on record.** Seriousness: minor (record, not mathematics).
`VERIFICATION_open_c.md` re-derives R1 only. `VERIFICATION_ring_size.md`, D4, says that the lead of the project in which they were
written read them. `verify_paper/reading/part2_abstract_tables_sections4_6.md`, line 229, says "Proofs R1-R4 not refereed".
The paper (lines 2052-2054) calls the partial results proved and does not claim a verification, so it is not wrong. The present reading found
all four complete; if the archive keeps a list of verifications, this can be entered there.

By seriousness: wrong statement 1 (O1, unused corollary); wording that claims more than is proved 1 (O2); gap in a proof 1 (O3,
minor, closed); computed range that does not cover its use 0; minor 3 (O4, O5, O6).

## Did an earlier verification have them?

| finding | earlier verification |
|---|---|
| O1 | new. `VERIFICATION_ring_size.md`, D4, repeats only the correct part of R5 |
| O2 | new. V6 in `VERIFICATION_open_94_122.md` treats the same remark, but only the missing case n = 3 |
| O3 | known in substance: `VERIFICATION_open_94_122.md`, Section 2.5, row "chain structure", gives the reason and marks the item CONFIRMED; it did not list the line as missing, and P1 was not changed |
| O4 | new |
| O5 | new as a finding on these files |
| O6 | the fact is recorded in the reading file named above; not listed as a finding there |

V12 and V13 of `VERIFICATION_open_c.md` are worked into P2, and V6 into P1. I found no mathematical disagreement with either report.

## How the proofs were read

The three objects were read before the two verification reports were opened. Points on which an error was expected and none was found:

* C1 to C3 at n = 3, 4, 5, where i - 2 and i + 2, or j + 3 and j, coincide: every step is the rule at one cell, so coincidences do no harm. For even n a chain
  of n/2 - 1 cells has a checkerboard as image; Lemma C2 and Theorem C exclude that case by hypothesis.
* Theorem C, Step 2: the successor sequence has period pT, not T; the argument uses only monotonicity along the sequence. Step 3: P(s - 1) is used at time
  t + 1 with b_(t+1) = b_t + 1, for all t; the induction passes s = n.
* Lemma S: the exterior has odd length n - 2s - 2, so both ends carry 0; the last single exterior cell (s = t0 - 1) and the double prescription at s = t0 are consistent.
* Lemma 122.1: runs of length 2 or 3 only; the count 3a + 3; the case of a single run of length 3; n = 3; n = 4, where W has one block.
* Theorem 122.3: the cases are exhaustive (n even and {0} selected leads to Case 1 through R1 and `lem:closure`). Case 2a uses `eq:kv` with
  gamma({0}) minimal, which holds in that case. At n = 5 the cells p - 2 and p + 3 are the same cell. Case 2b at n = 4 (1111 -> 0000) and n >= 8.
* R3: the seven cases for j >= 0 are exhaustive and disjoint; the two ends of the ring; n = 4. R4: n/2 = 2^(k-1) - 1 is the index of the row used.
* No computed fact is used inside a proof of these statements.
* No circle: P3 R1 to R4 use only the rule table and P3 Lemma 0 (general, equal to `lem:edge`). P1 uses `lem:kzero` and `lem:edge`, and cites R1, R4, R5
  only in remarks (and the argument of R1, written out again, in Lemma S). P2 uses P1, R1 and Section 2 of the paper. Neither P1 nor P3 uses P2.
* The cited lemmas of the paper (`lem:kzero`, `lem:edge`, `lem:closure`, `thm:A`, `eq:kv`) say what is used.

A remark without a number: P2 lines 43-45 say that the orbit of e_0 "reaches a checkerboard state at time n/2". It is one at n/2, and already at
n/2 - 1. `VERIFICATION_open_c.md` notes this; nothing depends on it.

## Own computations (this folder; no code of the authors)

| program | output | what | result |
|---|---|---|---|
| `brute.py` | `brute.txt` | all 2^n states, n = 3..14: Theorem C; C2, C3, C4 and the child count; Lemmas 122.1, 122.2, W-cycles; out-edges of {0} and CB (R1, R2); closed class {{0}, CB} exactly at n = 6, 14 (R4); no out-edge of {0} exactly at n = 3, 7 (Proposition S; 14 is the last n); codes and k* on the closed class | 0 violations; one closed class at each n |
| `orbits.py` | `orbits.txt` | n = 3..400: Lemma S at every step (odd n); R1, the flip statement of R2, R3 at every step (even n) | 0 violations; 1^n is reached at the times stated exactly for n = 2^k - 1 and n = 2^k - 2 |
| `bigpow.py` | `bigpow.txt` | Proposition S at n = 2^k - 1, k = 2..12; R4 at n = 2^k - 2, k = 3..12; first checkerboard time of e_0, even n = 4..300 | true; true; n/2 - 1 |
| `kv_def.py` (with `orbits_lib.py`) | `kv_def.txt` | k_v from the definition, with all V(C, C') and minimum in-trees, no Theorem A, n = 3..10 | k* = 1, 1, 1, 1, 1, 0, 1, 1; every k_v <= 1; as in P2 |

Compared by eye with the macros in `paper/numbers.tex`: CB not selected at 10, 18; k* = 0 at 8, 12, 16, 20, 22, 24, 26, 28; k* = 1 at 4, 6, 10, 14, 18, 30;
{0} alone at 7, 15; orbit of e_0 to n = 91 (`data/ring_size/seed_orbits.csv`: no cut-off run below n = 93). All agree with the summary of the stored outputs.

## Not read or not checked

* The computed values for n = 15..30 were compared with stored outputs, not recomputed. The authors' programs were not read or run.
* The table of P3 for n = 16..26 beyond the columns that P2 repeats, and the fate of the defect orbit for n = 4..100.
* P3 outside Section 7.1, apart from Section 1 (with Lemma 0) and the rows on rule 122 in Section 8. P1 on rule 94 (`PROOF_94_zero_8.md`) and the other documents of `proofs_open_c/`.
* The transfer to the other rules of the class, which the documents and the paper do not claim. The literature.
* `proofs_122_even/` was not opened. The two verification reports were read only in the parts on rule 122.
