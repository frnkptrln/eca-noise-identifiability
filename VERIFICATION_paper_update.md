# Verification of the paper update of 14 December 2026 (pull request #19, Section 6.3)

Branch `paper-open-cases-update`, commits 489a4fb and f1ad449 on top of `main` (7c53585), read on 14 December 2026
by a session that did not write any of it. Object: `git diff main...paper-open-cases-update`, i.e. the new
Subsection 6.3 (`sec:later`) of `paper/ring_size_paper.tex` with Theorem 6.1 to Proposition 6.9, the changed
paragraphs of `sec:open`, the Introduction, "Status of the proofs", the statement on the use of AI, "Code and data",
the rebuilt PDF, `paper/TRACE.md` (Part H), `paper/test_paper.py`, `README.md`, `report_ring_size.md` and
`code/ring_size/report_template.md`. Sources compared against: `proofs_open_35_22/PROOF_35.md`,
`proofs_open_35_22/PROOF_22.md`, `proofs_open_94_122/PROOF_94_zero_8.md`, `proofs_open_94_122/PROOF_122.md`, and the
reports `VERIFICATION_open_35_22.md`, `VERIFICATION_open_94_122.md`. Definitions: Section 2 of the paper (read
first) and the definitions paragraph of Subsection 3.3 (rule 94).

Handling of the findings (added on 14 December 2026 by Claude, in the session that wrote Section 6.3; the report
below is unchanged). G1: applied; the numerals 15 and 25 are admitted only inside four listed phrases, and a new
test compares the quoted values with the proof documents and their output files (`paper/test_paper.py`,
`test_values_quoted_from_the_proof_documents`). W1 to W3: corrected by the verifying session, as it says. W4, W5:
applied (W5 with the full list, per rule, in place of the suggested clause). W6: applied. In addition the two
sentences of the paper that said the new text had not been verified now name this report. The line numbers below
are those of the branch before these changes. The version line and the release metadata are unchanged; they are the
author's decision. These changes were not checked again; `paper/TRACE.md`, Part H, lists them.

## Verdict

**No mathematical error.** Every new statement restates its source with the same hypotheses, quantifiers, ranges of
n and conclusions; none is stronger than its source, and everything the proof documents mark as conditional, computed
or open is marked so in the paper (rule 22: R(n) computed for n <= 25 only and the statements beyond it conditional;
rule 122: even n open, k* = 1 at odd n computed only; rule 94: Theorems 6.5(b) and 6.6 rest on Theorem 3.43(ii)
(`94:thm:main`(ii)), n = 64 not recomputed independently, the count n/2 of rotations of C_Z computed only). The proof
outlines describe the arguments of the proof files and add no step that the files do not contain. The definitions
used by the proof files are the paper's. An independent recomputation from the paper's definitions (Section 3 below)
agrees with every numerical claim of the new subsection and of the changed parts of `sec:open`. No existing label or
statement number moved; the committed PDF is the build of the committed `.tex`; `test_paper.py` passes (12 tests).

Findings: **0 errors, 1 gap, 6 wording points** (three of them corrected here, mechanical). Two points need a
decision and are listed under "For Frank".

## 1. Statement by statement

| paper | source | hypotheses / range | conclusion | status in source | status in paper | result |
|---|---|---|---|---|---|---|
| Thm 6.1 (`35:thm:main`) (a) | PROOF_35 Thm 35.1 | n >= 3 | kappa(Fx) = kappa(x), Fx non-constant; F0 = 1, F1 = 0 | PROVED | stated as theorem | identical |
| Thm 6.1 (b) | Thm 35.2 | n >= 3 | periodic = {0, 1} ∪ S ∪ W; F^2 = sigma on S, F = sigma^-1 on W; 101 iff 3 kappa > n | PROVED | theorem | identical (S, W written out; the clause "c(x) = 3 kappa - n on W" is moved to the outline: weaker, not stronger) |
| Thm 6.1 (c) | Thm 35.3 | n >= 3 | unique closed class K = {kappa <= ceil(n/3)}, Sel = K, gamma_min = m - 1; complement = W-words with >= a0 + 3 blocks 10 | PROVED (uses Theorem A) | theorem | identical ("a0 in {0,1,2}" omitted) |
| Thm 6.1 (d) | Thm 35.4 | 3 \| n, n >= 6; n = 3; 3 ∤ n | k_101 = 1, others 0; n = 3: k = 1 on 011, 101, 110; all 0 | PROVED | theorem | identical |
| Cor 6.2 (`35:cor:class`) | Corollary 35 | n >= 3 | same k* for 49, 59, 115; code 010 for 59, 115 | PROVED | corollary | identical |
| Prop 6.3 (`22:prop:seed`) (a) | Lemma 22.1 | n >= 3 | {{0}} closed iff seed returns | PROVED | proposition | identical |
| Prop 6.3 (b) | Prop 22.4, Cor 22.7(c) | n = 2^k - 2 (k >= 3), 2^k - 1 (k >= 2), 2^k (k >= 2) | reaches 0 at time exactly 2^(k-1); {{0}} closed | PROVED | proposition | identical |
| Prop 6.3 (c) | Prop 22.5, Lemma 22.6, Cor 22.7(b) | 4 \| n | seed returns iff power of two; otherwise C_seed has all eight codes and Sel != {{0}} | PROVED | proposition | identical |
| Prop 6.3 (d) | Cor 22.7(a), Prop 22.8 | Sel = {{0}}; n >= 7 for the indices | seed returns; k_000 = 0, other k_v = 1, k* = 1 | PROVED | proposition | identical |
| Prop 6.4 (`22:prop:cond`) (i)-(iv) | Thm 22.9 (i)-(iv) | **R(n)** in the head; (iii) 4 \| n; (iv) families of 22.4, n >= 7 | as in source | PROVED conditional on R(n) | "conditional" in the title, R(n) in the hypothesis | identical |
| 6.3, rule 22, "Computed, and open" | table rows R(n), 22.10, return set, k* for n >= 26 | 3 <= n <= 25 | zero selected alone exactly at n = 3..8, 14, 15, 16; k* >= 1 exactly there | COMPUTED | "computed statement for 3 <= n <= 25 only" | identical |
| Thm 6.5 (`94:thm:zero`) (a), (b), (c) | Thm Z (a), (b), (c) | n >= 8; (b) 3 ∤ n; (c) 3 \| n | edge into {0} iff n = 2^k, k odd; {0} in K iff same; no edge | PROVED; (b) given 94:thm:main(ii) | "Part (b) rests on Theorem 3.43(ii)" | identical (m -> k, because m is the number of cycles) |
| Thm 6.6 (`94:thm:emptyK`) (a), (b) | Thm D (a), (b) | n >= 8, 3 ∤ n; (a) n ≡ 4 (6) or odd; (b) n ≡ 2 (6) | no empty-frozen cycle in K, K = cycles with 101; empty-frozen cycle in K iff sigma^i C_Z; C_Z = {0} iff power of two | PROVED, given 94:thm:main(ii) | "Both parts rest on Theorem 3.43(ii)" | identical; Z = 1^6 00 (111100)^((n-8)/6) equals Z = 1^6 00 (1111 00)^(k-1), n = 6k + 2 |
| 6.3, rule 94, "Computed only" | Section 0 row, Table 6 | n = 14, 20, 26, 38, 44, 56, 62, 68 | number of rotations of C_Z = n/2 | COMPUTED ONLY | "computed only, for the ring sizes named in the proof document" | identical |
| Thm 6.7 (`122:thm:checker`) | Theorem C | n >= 3 | periodic state with 010 is a checkerboard; n even | PROVED | theorem | identical |
| Cor 6.8 (`122:cor:k`) (i), (ii) | Corollary C5 | odd n >= 3; even n >= 4 | k_010 = 1, k* >= 1; k_010 = 0 iff CB selected, else 1 | PROVED given lem:kzero | corollary | identical |
| Prop 6.9 (`122:prop:seed`) | Proposition S | n = 2^k - 1, k >= 2 | F^(n-1) e_j = 1, F^n e_j = 0; {{0}} closed | PROVED | proposition | identical |
| 6.3, rule 122, "Open" | Section 0 table, "What remains open", Section 4a remark (ii) | even n; odd n; n = 2^k - 1 | CB selection open; k* = 1 at odd n computed for odd n of 8..22 (source: 9..21); {{0}} the only closed class: n = 3 trivial, 7, 15 computed, open beyond; seed at other odd n undecided | COMPUTED / OPEN | the same words | identical |
| `sec:open`, class 35 | Theorem 35, Corollary 35 | n >= 3 | k* = [3 \| n] for the class | PROVED | "is no longer computed only" | identical |
| `sec:open`, class 122 | Corollary C5 | odd n >= 3; even n | k* >= 1; k* = 0 implies CB selected; "k* = 1 there is computed in the range and not proved" | PROVED / COMPUTED | the same | identical |
| `sec:open`, class 22 | 22.4, 22.8, 22.9, 22.10 | 2^k - 2 (k >= 3), 2^k - 1 (k >= 2) | no single flip leaves 0; k* = 1 if 0 is selected alone and n >= 7; selected-alone set computed for 3..25, open beyond | PROVED / COMPUTED / OPEN | the same | identical |
| `sec:open`, rule 94 | Thm Z, Thm D, Section 0 (V1-corrected line); PROOF_94_converse Prop 3 for n = 5, 7 | n >= 8, 3 ∤ n | {0} in K iff n = 2^k, k odd; doubled-word cycle in K iff n ≡ 2 (6), not a power of two, rotation of C_Z | PROVED, given 94:thm:main(ii) | "both rest on Theorem 3.43(ii)" | identical; the four values of `\NinetyFourDoubledInK` (0 of 5, 7 of 9, 10 of 45, 0 of 33) agree with `verify_open_94_122/out/v1_rule94_bruteforce.jsonl` (fields `cycles_without_101` minus 1 and `E_in_K`) and, for n = 10 and 14, with my own computation |

The sentences about the verification reports ("re-derived every lemma by hand", "confirmed every statement that the
document tags as proved ... no statement tagged as proved rests on R(n)", "recomputed a part of this range"
(n = 3..23), "its computation at n = 64 did not finish", "supplied one counting step for a sharper form of
Theorem 6.5(a)" (V2, the distinctness of the 4n pairs)) match `VERIFICATION_open_35_22.md`, Sections 0, 3, 5, and
`VERIFICATION_open_94_122.md`, Sections 0, 3 (V2), 4.1, 4.5.

## 2. Outlines and definitions

**Outlines.** Each outline was read against the proof it summarises. Rule 35: run map (Lemma 1), Lemmas 2-5 (the
"induction along the ring" is Claim(d) of Lemma 5), Lemma 6 (counting cells), Lemmas 7-12 for (c) (the "flip whose
orbit ends on the word in which a block 100 and the first block 10 after it have exchanged their places" is the hop of
Lemma 11), Part 4 for (d) including e_0 + e_2, and the conjugation argument for the corollary. Rule 22: Lemma 22.1,
Lemmas 22.2-22.3, the three cases of Proposition 22.4, Proposition 22.5, Lemma 22.6 (state e_p + e_(p+D),
D = 2^a), Corollary 22.7, Proposition 22.8 (e_0, Fe_0, F^3 e_0), Theorem 22.9 (C_seed edge in (iii)). Rule 94:
Lemmas 1-6 and the proofs of Theorems Z and D; "two occurrences removed by one flip leave a run 000" is the
two-centre case of Lemma 4 (which then applies Lemma 1; the outline states the odd-run fact two sentences before);
"rotations of Z or of FZ" is "Z or Z'" with F(Z) = sigma Z' (Lemma 6(a)). Rule 122: Lemmas C1-C4, Steps 1-3 of
Theorem C, Corollary C5, Lemma S and Proposition S. No outline contains a step that its proof file lacks.

**Definitions.** The proof files cite Section 2 of the paper verbatim: rotation (sigma x)_i = x_(i-1); rule number
by the bit 2^(4a+2b+c); "contains" by (x_(i-1), x_i, x_(i+1)) = v; resistance H(Fx, y); edge C -> C' of G1 iff
V(C,C') = 1, read through `lem:edge` in the same direction; closed class; Sel = cycles of least potential; k_v as in
eq. (kv). Rule 94: Occ, Fz, alpha, beta, alpha_l, Delta_p(v) and tau as in Subsection 3.3 ("written from the cell 0 on"
in the paper = "words list the named first cell first" in the source). The renamings are recorded in TRACE Part H
(S -> written out, C_0 -> {0, 1}, m -> k, E -> "cycles with empty frozen set", {0} -> {{0}} for closed classes). No
mismatch of convention was found.

## 3. Independent recomputation

Code of my own, written from Section 2 of the paper only (nothing of the repository imported or copied), kept under
`/tmp/indep/` of the verifying session and run on the author's computer (single process). Method: global map from
the rule number; periodic states as the eventual image; cycles; for every cycle C an exact level-by-level search of
the resistance graph (from a set of states: close under F, then flip one cell at cost 1), giving V(C, C') for all
cycles and R(C -> D_v) for all eight codes; closed classes of G1 = {V = 1}; gamma(C) by an exact minimum in-tree
(Chu-Liu/Edmonds, dense) for one cycle of each closed class, and for any further cycle that could lower some k_v
(gamma(C) >= gamma_min + 1 for C not selected); k_v and k* by eq. (kv). Theorem A is not used. The minimum in-tree
code was checked against brute force over all in-trees for every case with m <= 7 (rules 35, 22, 94, 122, 154,
n = 3..6).

| rule | n recomputed | k_v, k* | further checks | agreement |
|---|---|---|---|---|
| 35 | 3..19 | k* = 1 exactly at 3, 6, 9, 12, 15, 18; at n >= 6 only k_101 = 1; n = 3: k = 1 on 011, 101, 110 | Sel = {kappa <= ceil(n/3)}, one closed class, every n | Thm 6.1 |
| 49 | 3..19 | as rule 35 (code 101) | | Cor 6.2 |
| 59, 115 | 3..19 | k* = 1 exactly at 3 \| n; at n >= 6 only k_010 = 1 | | Cor 6.2 |
| 22 | 3..22 | k* = 2 at n = 3; k* = 1 at 4..8, 14, 15, 16; k* = 0 at 9..13, 17..22 | Sel = {{0}} exactly at 3..8, 14..16; seed returns exactly there, at time 2 (n = 3, 4), 4 (n = 6, 7, 8), 8 (n = 14, 15, 16), 5 (n = 5); R(n) holds at every n | Props 6.3, 6.4 and "Computed, and open" (k_000 = 0, k_v = 1 otherwise wherever Sel = {{0}}) |
| 94 | 3..18 | k* = 1 at 3 \| n with k = (1,1,1,0,1,0,0,1); k* = 0 at the other n >= 5; n = 3, 4: k* = 1 | edges into {0} only at n = 3, 5, 7, 8; {0} in K only at 5, 7, 8 (3 ∤ n, n >= 5); doubled-word cycles in K: 0 of 5 (n = 10), 7 of 9 (n = 14), none at 16 and at odd n; K = cycles with 101 at 10, 11, 13, 16, 17; at n = 14 the empty-frozen cycles of K are exactly the 7 = n/2 rotations of C_Z; at n = 8, C_Z = {0}; at 3 \| n the three closed classes are singletons with 101 | Thms 6.5, 6.6, `sec:open` |
| 122 | 3..21 | odd n: k_010 = 1, k* = 1; even n: k* = 0 at 8, 12, 16, 20, k* = 1 at 4, 6, 10, 14, 18 | Theorem 6.7 on all periodic states; CB selected at 4, 6, 8, 12, 14, 16, 20, not at 10, 18; k_010 = 0 iff CB selected; {{0}} the only closed class at 3, 7, 15 and at no other n; F^(n-1) e_0 = 1 and F^n e_0 = 0 exactly at 3, 7, 15 | Thm 6.7, Cor 6.8, Prop 6.9, "Open", `sec:open` |

**No disagreement** with any statement or number of the new subsection or of the changed parts of `sec:open`. Not
reached: n = 20..25 for rules 35/49/59/115 (the statements are proved; my computation is evidence only), n = 23..25
for rule 22, n >= 19 for rule 94 (n = 20 of `\NinetyFourDoubledInK` and n = 22 were taken from the verification's
own output file, not recomputed by me), n = 22 for rule 122.

## 4. The rest of the diff

* **Numbering.** `.aux` of `main` and of the branch, both built here: the 89 labels of `main` have the same numbers;
  10 labels are new (`sec:later` = 6.3, `35:thm:main` 6.1, `35:cor:class` 6.2, `22:prop:seed` 6.3, `22:prop:cond`
  6.4, `94:thm:zero` 6.5, `94:thm:emptyK` 6.6, `122:thm:checker` 6.7, `122:cor:k` 6.8, `122:prop:seed` 6.9),
  as TRACE Part H says. Appendices A and B keep their letters.
* **PDF.** Rebuilt from the branch's `.tex` (pdflatex, BibTeX, pdflatex twice): 36 pages, no undefined reference;
  `pdftotext -layout` of the rebuild and of the committed `paper/ring_size_paper.pdf` are identical.
* **`test_paper.py`.** The only change adds `"49", "59", "115", "15", "25"` to the allowlist of numerals. No assertion
  was removed or loosened; but see finding G1. `python -m pytest paper/test_paper.py`: 12 passed (before and after
  the corrections below).
* **`report_ring_size.md`, `report_template.md`.** Only dated notes were inserted (seven, identical in both files);
  no line of the recorded text was changed or deleted (`git diff` shows additions only). Each note says what it
  supersedes and names the file; their content agrees with the proof documents.
* **README and TRACE.** README line 10 (new bullet) and TRACE Part H say what the paper now says. TRACE's count
  "89 labels unchanged, 10 added" and "12 passed" are confirmed.

## 5. Findings

Severity: **error** (a false mathematical statement), **gap** (a missing check or argument), **wording**.
Lines are lines of the branch before the corrections of this session.

1. **G1 (gap), `paper/test_paper.py` l. 345-349.** The allowlist is global: adding "15" and "25" lets any
   hand-typed 15 or 25 anywhere in the paper pass `test_no_number_typed_by_hand`, not only the ones of Section 6.3.
   And the values that Section 6.3 quotes from the proof documents (n = 3..8, 14, 15, 16 and the range 3..25 for
   rule 22; n = 7, 15 for rule 122; the rule numbers of Corollary 6.2) are compared with nothing: unlike the ranges
   of the statement on the use of AI (`test_ranges_of_the_reader_checks`), no test checks them against
   `PROOF_22.md` / `PROOF_122.md`. All of them are correct today (Section 1). Not changed here; for Frank.
2. **W1 (wording), README.md l. 113.** "(32 pages)"; the PDF in the repository now has 36. **Corrected** to 36.
3. **W2 (wording), proofs_open_94_122/README.md l. 4.** "Nothing is committed." is stale: the folder is on `main`.
   **Corrected** to "Nothing was committed at the time of writing; the folder has since been merged into the
   repository."
4. **W3 (wording), PROOF_94_zero_8.md l. 360 and PROOF_122.md l. 256.** "No reader other than the author has checked
   the proof(s)" contradicts the header of each file (verified on 8 December), although the header already explains
   it. **Corrected** by adding "(the state before the independent verification of 8 December 2026,
   `VERIFICATION_open_94_122.md`; see the header)". The proofs themselves are unchanged.
5. **W4 (wording), ring_size_paper.tex l. 135.** "For rule 35, the smallest rule of one of the other classes for
   which k* changes with n" can be read as "the smallest rule among the classes whose k* changes", which is false
   (rule 22 is smaller). Intended: rule 35 is the representative (smallest rule) of a class whose k* changes. Suggested:
   "For rule 35 (class 35 of Section 6.2)". Left for Frank: it is a change of the paper's text, not a mechanical one.
6. **W5 (wording), ring_size_paper.tex l. 1737.** "Lemmas 2.2 and 2.3 and Theorem A are used as stated in Section 2."
   True, but the proof documents also use Lemma 2.6 (closure) and Lemma 2.4 (rotation) for rule 22, and the rule-94
   results of Subsection 3.3 (`94:lem:freeze`, `94:lem:windows`, `94:lem:live`, `94:lem:empty`, `94:lem:growth`,
   `94:prop:periodic`, `94:thm:main`(ii)); a reader may take the sentence as the complete list. The dependence on
   `94:thm:main`(ii) is stated at Theorems 6.5 and 6.6. Suggested: add "and, for rule 94, the results of
   Subsection 3.3". Left for Frank.
7. **W6 (wording), ring_size_paper.tex l. 1752.** "the first of these two kinds" refers to the last two items of a
   four-item list (the non-constant states without 101, and the words over 10 and 100). Readable, not wrong.
   Left as is.

Checked and in order, no finding: the version line l. 58 ("Version 2, 24 November 2026") is unchanged as the author
intended (TRACE Part H) and README l. 9-10 discloses that the PDF differs from version 2; `CITATION.cff` and
`.zenodo.json` are unchanged.

## For Frank

* **Version line and release.** The PDF on this branch is not version 2 (four more pages, nine new statements) but
  says "Version 2, 24 November 2026" with the DOI of version 2. Whether this becomes version 3 (new date, archive,
  `CITATION.cff`, `.zenodo.json`) is your decision; nothing was changed.
* **G1.** Whether to scope the new allowlist entries to Section 6.3 or to add a test that compares the quoted values
  with `PROOF_22.md` and `PROOF_122.md`.
* **W4, W5.** Two sentences of the paper; suggested wording above.
* **Recomputation code.** My code is not in the repository (the task said `/tmp`); if you want it kept, it is a single
  self-contained script of about 200 lines.

## Corrections made in this session

`README.md` (W1), `proofs_open_94_122/README.md` (W2), `proofs_open_94_122/PROOF_94_zero_8.md` and
`proofs_open_94_122/PROOF_122.md` (W3, one parenthesis each), and this file. The `.tex` and the PDF were not changed,
so no rebuild was needed; `test_paper.py` passes.

Claude
