# Reading of `proofs_122_even/PROOF_122_even.md` (rule 122 on even rings)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the session that wrote the proof. The report below is unchanged; its line numbers are those of the document as it stood when it was read (sha256 bb5ec298c4d4dead...).
>
> * O1: followed as proposed, in both places; one wording for O1 and for V1 of the verification. Section 7.6, first point: "for even n >= 8 not of the form 2^k - 2 the condition is sufficient (PROVED, Theorem 6); at n = 14 and 30 it is not (COMPUTED); for n = 2^k - 2 with k >= 6 this is OPEN". Remark 3 after Theorem 7: "if n >= 8 is not of the form 2^k - 2", with the same two further sentences. The remark after Theorem 6 was changed in the same sense, and the open point is in the last row of the status table of Section 10.
> * O2: followed, with the first of the two corrections proposed: the clause of the title now reads "for n >= 8 not of the form 2^k - 2, k* = 0 exactly if the checkerboard cycle is selected". The first clause of the title now states Theorem 2 instead of "the single defect is a rule-90 orbit". One title for O2 and for V2.
> * O3: followed, with the list of the finding; one handling for O3 and for V4. Corollary 3: the sentence on the closed class is given Lemmas R1, R2, R3 (R4 is its case n = 2^k - 2). Proposition 5: not a new "given"; the citation of Theorem `122:thm:checker` for "not 010" was replaced by Lemma 1(b), as V4 proposes, because the orbit of T stays in the states without 010. Theorems 6 and 7: Lemmas R2, R3 (through Proposition 4(b)), Theorem `122:thm:checker` (through Proposition 4(c); in Theorem 7(a) also through Lemma 1(c)) and R4 are named in the rows of Section 0, in the statements and in Section 10. Proposition 4(c): also Lemma R1, through (b). C1: Lemma `lem:edge` [2.3] for the edges; Lemma `lem:kzero` [2.2] for the values of k* and, for k* = 1, in addition Theorem `122:thm:kst` [6.10](a). C2 (rows of Sections 0 and 10): given Lemma `lem:edge` [2.3], Theorem `122:thm:checker` [6.7], because flips with 010 are skipped, and Proposition 4(b) (finding V3 of the verification). In addition Corollary 13, which only the verification names: given Theorem `122:thm:checker` through Lemma 1(c). The path through Lemma 1(c), Lemma R1, Lemma `lem:edge` and the wording on Lemma `lem:kzero` were added after the check of the changes (its D2, D3, D4; `second_reading_122_even/check_of_changes/REPORT.md`).
> * O4: followed as proposed; one handling for O4 and for V5. The row of Section 0 is split: the sentence on the even n <= 66 carries COMPUTED (C2) for the six n, COMPUTED for the existence of an edge into {0} at n = 26 (C1; also the table of Section 7.3) and at n = 58 (C2), and PROVED for the multiples of 4, among them n = 64 (Theorem 7(a)), and for n = 6 (mod 8) (Proposition 9); the open question keeps OPEN. Beyond the proposal: `basinz122` was run at n = 64 and the table of Section 7.3 has the row. The division between C1 and C2 at n = 26 and 58 was added after the check of the changes (its D7; `second_reading_122_even/check_of_changes/REPORT.md`).
> * O5: followed: the comment in `scripts/basin122.c` names Theorem 7(d). The program was run again at even n = 4..26 and n = 34 with identical outputs; not at n = 42 and 50 (a comment only was changed).
> * Further changes that are no findings of this report: the head of the document names this report and says of it what it says (no wrong theorem, no gap in a proof, O1 and O2; its own program gives the same counts and no hit at n = 42, 50, 66); row C2 and item 4 of the weakest steps no longer say that n = 66 rests on one program. Section 12 of the document lists the changes for O1 to O5. They were made by the session that wrote the proof. A separate session of Claude Opus 5.6 read them afterwards, without verifying the unchanged proofs again (`second_reading_122_even/check_of_changes/REPORT.md`); what was changed after that reading (Section 13 of the document) was read by no separate session. The 20 tests pass.
> * Added by Claude in the conversation that started the sessions of that night. `night-base` was the local name of commit 7d4f635, then the head of the branch `rules-73-37-45-30`. Paths that begin with `/home/claude/` are those of
>   the machine of that night: `/home/claude/eca-noise-identifiability` is this repository, `/home/claude/nacht/opus/new_122_even/` is now `second_reading_122_even/`, and its `REPORT.md` is `SECOND_READING_122_even.md`. The session that wrote the
>   proof and the session that verified it were started by that conversation without a choice of model; the conversation ran as Claude Fable 5.2. The second reading was started as a session of Claude Opus 5.6.

23 December 2026, 02:57 to 03:13 (Europe/Berlin). Reader: Claude Opus 5.6 (`claude-opus-5-6`).

**Theorem 2, Theorem 6 and Theorem 7 (a) to (e) stand as PROVED in my judgment**, as do Lemmas 1, 8, 11, Corollaries 3, 10, 13 and Propositions 4, 5, 9, 12, given the
cited results. I found no wrong theorem and no gap in a proof. One sentence outside the theorems carries PROVED for more than is proved (O1), and the title is false as
worded for n = 2^k - 2 (O2). The value at n = 66 no longer rests on one program: my own program gives the same counts and no hit.

Findings: 5. Wrong statement: 0 in the theorems, 1 in a heading (O2). Gap in a proof: 0. Status claims more than is shown: 1 (O1). Computed range does not cover its
use: 0. Incomplete dependencies or wording: 2 (O3, O4). Minor: 1 (O5).

## Verdict per numbered statement

| statement | verdict | what I followed |
|---|---|---|
| Lemma 1 | complete | (b) also for n = 3; the two consequences at the end of Section 2 (at least three ones; F x = three adjacent ones forces x = **1** + e_a) |
| Theorem 2 | complete | see below |
| Corollary 3 | complete | folding for s <= m; the splitting of GF(2)[z]/(z^(n+2) - 1); q = 1; recovery of A_t from the state and the parity of t; doubling the period to fix the parity |
| Proposition 4 | complete | n = 4 included (there e_(j-1) + e_(j+1) is itself a checkerboard state, and the argument still holds) |
| Proposition 5 | complete | n = 8, 10, and a = 2, q = 3 (smallest case) in all inequalities |
| Theorem 6 | complete | cited results say what is used |
| Theorem 7 (a) to (e) | complete | see below |
| Lemma 8, Proposition 9, Corollary 10 | complete | k = 0 (n = 6) included |
| Lemma 11, Proposition 12, Corollary 13 | complete | one long run only; no long run; kappa = 0; odd n |

**Theorem 2.** The six cases are exhaustive (0, 1..m-1, m, each with two parities) and each triple is right. At j = m - 1 the neighbour m is given by the same formula, and
case 2 there uses A(m+1), which is in range. The induction never refers to the rule-90 orbit on Z. It uses only the reflection symmetry of A_t on the ring of n + 2 cells and
the two zeros A_t(0) = A_t(m+1) = 0, which hold for every t >= 0. So nothing changes when the orbit wraps around the ring. The base case holds from m = 2 on.

**Theorem 7(d).** The hypothesis is enough, and no statement about gamma is needed. If a closed class K contained {0}, it would contain CB and Omega (edges {0} -> CB -> Omega).
Omega is neither {0} nor CB, since n + 2 is not a power of two. K is strongly connected, so a path in K leads from Omega to {0}, and its last edge enters {0} from another
cycle, against the hypothesis. By (b), CB is in no closed class either. Lemma `lem:inclosed` [2.7] says that every selected cycle lies in a closed class, so CB is not selected.
It does not matter how many closed classes exist or which of them has minimum gamma. Theorem A itself is used only in (c) (a class with one selected cycle consists of selected
cycles) and in (e) (a unique closed class equals Sel), both as the paper states it. The last sentence of Corollary R5 of `PROOF_154.md` is not used anywhere: K = {{0}, CB}
in (e) comes from uniqueness of the closed class.

**Cited results.** I compared Lemmas 2.2, 2.3, 2.6, 2.7, Theorem A, 6.7, 6.8(ii), 6.10(a) and Lemmas R1 to R4 with their use; hypotheses and ranges fit. I also followed the
proofs of R1 to R4.

**Dichotomy.** It is used only in a sentence that begins "If the dichotomy holds". That inference is correct.

## Findings

**O1. Line 444 (Section 7.6, first bullet); also line 273 (Remark 3). Status claims more than is shown.** "For even n >= 8 the condition is sufficient *exactly* if n is not of the
form 2^k - 2 (PROVED, Theorem 6)." Theorem 6 proves one direction: the condition is sufficient if n is not of that form. That it is not sufficient at n = 2^k - 2 is computed at
n = 14 and 30 only (and at n = 6, outside n >= 8). For k >= 6 it is open. If CB were selected together with a second closed class that contains the codes 001, 011, 100, 110, 111,
then k* = 0 at that n, and nothing proved excludes this. I cannot close it; it would follow from H(n). This matters because the section is a list for whoever edits the paper.
Correction: "for even n >= 8 not of the form 2^k - 2 the condition is sufficient (PROVED, Theorem 6); at n = 14 and 30 it is not (COMPUTED); for n = 2^k - 2 with k >= 6 this is OPEN."
In Remark 3 replace "except at n = 2^k - 2" by "if n is not of the form 2^k - 2".

**O2. Line 1 (title). Wrong as worded.** "k* = 0 exactly if the checkerboard is selected" is false at n = 4, 6, 14, 30, where CB is selected and k* = 1 (the document says so in Section 7.2 and
after Theorem 6). Correction: add "unless n = 2^k - 2" (with n >= 8), or leave the clause out.

**O3. Lines 22, 24 to 26, 29, 30, 206, 629. Dependencies named incompletely.** The rules of the night ask that "given" names the results used. No proof is affected.
* Corollary 3, line 22: the sentence on the closed class {{0}, CB} needs Lemmas R1 and R2 (and R4 is quoted); only R3 is named. Line 621 has R1 to R3.
* Proposition 5, lines 24 and 206: no "given", but "not 010" is Theorem 6.7 (line 623 has it).
* Theorems 6 and 7, lines 25 and 26: through Propositions 4 and 5 they also rest on Theorem 6.7 and Lemmas R1, R2, R3; Theorem 7(e) also on R4, which line 26 omits.
* C1, line 29: the value k* = 1 (not only k* >= 1) needs Theorem 6.10 or Corollary 6.8(ii), and k* = 0 needs Lemma 2.2. Section 7.2 names 6.10.
* C2, lines 30 and 629: both basin programs skip flips that contain 010, so Z(n) is computed given Theorem 6.7. Section 8 says this, the two status rows do not.

**O4. Line 33. Status and range.** "It holds at n = 10, 18, 34, 42, 50, 66 and at no other even n <= 66" stands in a row with the single status OPEN, but it is a computed statement. The table of Section 7.3
has no row for n = 64. The claim is right there, by Theorem 7(a) (4 divides 64), but the text does not say so. Correction: give the sentence the status COMPUTED (C2; n = 64 by Theorem 7(a)) and keep OPEN for the question.

**O5. `scripts/basin122.c`, line 2. Minor.** The comment refers to the source criterion as "Proposition 3 of PROOF_122_even.md"; it is Theorem 7(d).

## Own tests (programs in this folder, none of the author's code)

* `t2.py`: Theorem 2 for every even n = 4..200 and t = 0..max(3n, 2^(a+1) + 4), 30395 states, no failure. On the same rings: Corollary 3(a), (b); the two special cases after Corollary 3
  (n = 2^k up to 128, n = 2^k + 2 up to 130); the two states of Proposition 5. Corollary 3(c), (d) for n <= 60.
* `g.py`: all 2^n states and the whole one-flip graph, even n = 4..18. Lemma 1; Proposition 4(a), (b), (c); Proposition 5; Theorem 6 and Theorem 7 against the closed class and
  the k_v (Sel taken as the unique closed class, by Theorem A); Proposition 9 at n = 6, 14; Corollary 10; the statements of Corollary 13 on the cycles. No failure. Cycles, size of K, in-degrees and missing codes
  equal the rows of Section 7.2.
* `p12.py`: Lemma 11 and Proposition 12 on all states, n = 3..13. No failure.
* `z.cpp`: own backward search of the basin of **0** with one representative per rotation class. No periodic state other than **0** next to the basin at n = 10, 18, 34, 42, 50, 66.
  At n = 42, 50, 66 the numbers of classes (774615; 1045274; 201617175), states (32500492; 52250392; 13306501752) and periodicity tests equal the author's. n = 66 was run in four parts (`z66.txt`).
  At n = 6, 8, 10, 14, 18, 26, 34, 42 (`z42nf.txt`) the test was run without the 010 filter, that is, without Theorem 6.7.
  The representative rule (smallest state under the stabiliser of the image) is the same idea as in `basinz122.c`; the code is separate.
* `w.py`: the stored witnesses of an edge into {0} at every even n <= 62 where one is claimed (n = 26, 46, 54, 58, 62 among them) are right; the tables of 7.2 and 7.3 equal the stored outputs.

## Not read or not checked

* The proofs of Theorems 6.7 and 6.10 and of Theorem A's lemmas were not re-derived; I read the paper's statements, its proofs of 2.2 to 2.8, and the proof of Theorem 122.3.
* The graphs for n = 20 to 44 were not computed again; I read `q122.c` and found no error. k* = 1 at n = 42, 50, 66 follows from my basin runs with Theorem 7(d).
* k_v was not computed from the definition with gamma; the tests use Theorem A.
* `sample122.c`, `make_*.py`, `compare_g1.py` and most of `test_122_even.py` were not read, the author's tests were not run, and the sample at n = 62 and the run at n = 74 were not repeated.
