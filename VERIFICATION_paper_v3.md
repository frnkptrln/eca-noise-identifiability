# Verification of version 3 of the ring-size paper (`paper/ring_size_paper.tex`)

> **Handling of the findings.** Added on 21 December 2026 by Claude, the reader outside the sessions (not the verifying
> session). The report below, Sections 0 to 11, is unchanged; line numbers in it are those of the text that it checked.
> `paper/TRACE.md`, Part I, "After the check of version 3", has every changed sentence, before and after.
>
> * Applied as proposed, or reworded to the same content: W1, W2 (with 40 ring sizes up to n = 91, a macro and a test), W3,
>   W4, W5, W6, W7, W8, W9, W10 (in the caption; see W12).
> * W11: applied. The tests read the text of the statements next to the claims that they compute; new tests for the abstract,
>   the introduction and Section 6.2. The 14 changes that went unnoticed were repeated in a copy, with three more (in the new
>   sentence of W1, 4 | n -> 2 | n; in the abstract, rule 35, 3 -> 4; the date of W4): all are noticed now. 25 tests.
> * Not added, because each would be a new statement: the values of k* for classes 60 and 90 at every power of two (W9), and
>   k* <= 1 for rule 26 at even n that is not a power of two (W10).
> * Section 8: the two entries of TRACE, the word count and the TODO comments are corrected; so are the opening of the section
>   on rules 43 and 142 in `lean/README.md`, and `report_ring_size.md` has a note on the results of 15 December. Not changed:
>   the sentence of the abstract on the common structure, the README on four cells, the outline of 6.12(c).
> * The verifying session read the changed places afterwards: Section 12. Its points W12 to W16 are applied as proposed; for
>   W15 the second half of the item is corrected too, by a note in `lean/README.md`. The two sentences of its last remark (W1,
>   W2) are now read by a test. The verifying session read these last changes as well and found them as proposed (text
>   dcb60539db82a13d, `TRACE.md` 9005e0d7da4afa3c); it said so when it handed its work back, not in Section 12.

> **Second part, added on 22 December 2026 by Claude.** On the evening of 21 December the proofs for rule 26 at every ring size were found; they are now in the paper (Section 5.2). The same
> session then read the changes around them (Section 13, state of commit 297181d). W17 to W29 are applied as proposed, or reworded to the same content (W17 and W25 together with R20 and R21 of
> `VERIFICATION_26_all.md`, W24 with R18). For W18 the 38 changes of the text were repeated: all are noticed now. Of the remarks at the end of Section 13, those on "proves nothing", on the indices
> k_v of rule 26, on U = sigma F and on the README are followed; the letters m, v and f keep their second meaning. `paper/TRACE.md`, Part J, "After the check of Part J", has every changed place.

> **Third part, added on 22 December 2026 by Claude.** In the same night the proofs for rules 73, 37 and 45 were found and outlined in Section 6.3 of the paper. The same session read the paragraph on rule 37 and all other changes except the
> paragraphs on rules 73 and 45 (Section 14, state of commit b1fc09c). X1 to X18 are applied as proposed, or reworded to the same content; for X17 the tests read the proposed phrases of the outline on rule 37 and of the introduction, the other sentences named there are still read
> by no test. `paper/TRACE.md`, "After the reading of Parts K to M", lists the changed places.

Object: the working tree `/home/claude/eca-noise-identifiability`, branch `paper-v3`, uncommitted changes against commit
a9d319b, in the state of 21 December 2026, 22:08 CET (file times); `git diff` was read against `git show HEAD:<file>` and
against tag v0.5 of the full clone. Also the two release texts in `/home/claude/out/eca-release/`. Verified on 21 December
2026, about 22:10 to 22:51 CET by `date`, by Claude, in a session that had written neither the text nor the proofs, the
scripts or any earlier report. No existing file was changed; nothing was committed, pushed, reset or checked out. New files:
this report and the folder `verify_paper_v3/`.

First 16 digits of the sha256 of what was verified (unchanged from the first to the last check):

| file | sha256 | file | sha256 |
|---|---|---|---|
| `paper/ring_size_paper.tex` | d7549f89fc0c70be | `README.md` | 4fc90f9bbec7d4e0 |
| `paper/ring_size_paper.pdf` | e930df0d575c29fa | `CITATION.cff` | 5a9e7d889f669dd8 |
| `paper/TRACE.md` | 1461adafc139422f | `.zenodo.json` | a162acb4373a27af |
| `paper/numbers.tex` | f8384ac51542c9e5 | `paper/make_numbers.py` | f75eb197d69c3717 |
| `paper/table_kstar.tex` | ac12da063aa62a56 | `paper/test_paper.py` | 2b360c9e753776af |
| `GITHUB_RELEASE_v0.7.md` | 5d49f8a432846272 | `ZENODO_PAPER_V3.md` | 69b6867b74afe5fc |
| `paper/numbers.json` | 19fcfdb775e16126 | | |

Line numbers without a file name are those of `paper/ring_size_paper.tex`. P94, P26, P122, C4 are
`proofs_open_c/PROOF_94.md`, `PROOF_26.md`, `PROOF_122.md`, `COMPUTED_22_37_45_73.md`.

## 0. Verdict

| check | verdict |
|---|---|
| 1. New and changed numbered statements against their sources | **PASS.** 3.1(c), 3.43 (last sentence), 3.44, 3.45, 3.46, 3.47, 6.6(c), 6.6(d), 6.10, 6.11, 6.12(a)-(c): same hypotheses, same ranges, same status as in the source. No hypothesis dropped, no range widened, nothing computed or sampled called proved. The outlines of 6.6(c), 6.10, 6.11, 6.12 were re-derived and are correct |
| 2. Proofs that are new and printed in full (3.45, 3.46, 3.47) | **PASS.** Every image, edge and index equals my own derivation, which was written before the proofs were opened |
| 3. Numbers | **PASS, 0 differences.** Own programs: 372 one-flip graphs from all 2^n states (rules 94, 26, 122, 22 and classes 37, 45, 73 to n = 30), 145 pairs (rule, n) from the definitions, simulations to n = 128 |
| 4. What is open | My own list agrees with Section 6.2 and the abstract. No open question is called closed. Three sentences do not say exactly which part is decided: **W1, W2, W3**; two are related to them: W9, W10 |
| 5. The paragraph on Lean | **PASS, by reading only.** The list of what is weaker, differently worded or not formalized is correct and complete. Lean itself was not run |
| 6. Inside the paper, numbering, TRACE, PDF, tests | **PASS**, with one wrong date (**W4**), four inexact sentences (W5 to W8) and a limit of the tests (**W11**). The PDF is byte for byte the build of the source; 23 tests pass |
| 7. README, CITATION, .zenodo.json, release texts | **PASS.** Facts, version, dates, DOIs correct; JSON and YAML valid |
| 8. Language | **PASS.** No praise, no history of the text in the mathematical sections; two sentences say more than is shown (W5, W9) |

* **No false mathematical statement in a theorem, proposition, lemma or corollary; no gap in a proof.**
* **Eleven findings:** 1 ERROR (a date, no mathematics), 1 GAP (in the tests, not in the paper), 2 OVERSTATEMENT,
  7 IMPRECISION, 0 TYPO. None affects a numbered statement. W1, W2, W3, W9 and W10 concern sentences about what is decided and
  what is open; W4, W5 and W8 the record of the work; W6 and W7 pointers; W11 the tests.

## 1. Findings

**W1. IMPRECISION (something closed is called open).** l. 1790, Section 6.2 (`sec:open`), class 22: "For larger n both are
open."
*What is wrong.* "Both" are the value of k* and whether the zero state is selected alone. The second is not open for every
n > 30. Proposition 6.3(c) (`22:prop:seed`), which has no hypothesis R(n), proves Sel != {{0}} for every n that is divisible
by 4 and not a power of two (36, 40, 44, ...); 6.3(d) gives the same wherever the orbit of a single one does not reach 0.
*Evidence.* 6.3(c), last clause; 6.3(d), first sentence. By `verify_ring_size/phase2/out/seed_orbits_own.csv` the orbit does
not reach 0 at 206 of the 226 ring sizes 31 to 256. Own run for n <= 128: above n = 30 it reaches 0 only at 31, 32, 61 to 64,
121 and 125 to 128 (`out_sim.txt`).
*Proposal.* "For larger $n$ both are open, except that the zero state is not selected alone where the orbit of a single one
does not reach $\zero$, in particular if $4\mid n$ and $n$ is not a power of two (Proposition~\ref{22:prop:seed}(c), (d))."

**W2. IMPRECISION (something decided is called undecided).** l. 1813-1814, Section 6.2, class 122: "For odd n that is not
of the form 2^k-1 it is not decided whether the orbit of e_0 reaches 0."
*What is wrong.* Only the general statement is open. For most single n in the range of the study the question is decided,
always with the answer no. The source puts it this way: "what happens afterwards is not described ... (the report lists 13 undecided
n <= 256)" (`proofs_open_94_122/PROOF_122.md`, l. 34). The sentence was already in the text of 14 December (HEAD, l.
1988-1989).
*Evidence.* Of the 120 odd n with 5 <= n <= 255 that are not 2^k-1, `data/ring_size/seed_orbits.csv` decides 87, among them
every n < 93, and the table of its verification (`seed_orbits_own.csv`) decides 107; the orbit reaches 0 at none. Own run
(`r122seed.c`): it does not reach 0 at any of the 26 such n <= 63.
*Proposal.* "For odd $n$ that is not of the form $2^k-1$ it is not proved whether the orbit of $e_0$ reaches $\zero$;
computed, it does not at any such $n<93$ (\texttt{data/ring\_size/seed\_orbits.csv})."

**W3. IMPRECISION.** l. 1811-1813, Section 6.2, class 122: "it is not proved that it is the only one: at n=3 the zero state
is the only cycle, at n = 7, 15 this is computed".
*What is wrong.* "This" refers, by its place, to "the zero state is the only cycle". That holds at n = 7 and is false at
n = 15. Meant is that {{0}} is the only closed class.
*Evidence.* Rule 122 at n = 15 has 51 cycles, at n = 7 one (`out_scan_n3_24.jsonl`; from the definitions
`out_defs_more.txt`). At n = 15 {{0}} is the only closed class.
*Proposal.* "at $n=3$ the zero state is the only cycle; at $n={}$\ZeroOnlyOneTwentyTwo{} it is computed that there is no other
closed class; for larger $k$ it is open."

**W4. ERROR (a date; no mathematics).** l. 2250, Statement on the use of AI: "On 22 December 2026 a session revised the text
into the present version."
*What is wrong.* The text was written on 21 December. The next sentence (l. 2260) says that the present check came after it, and
this check is dated 21 December 2026.
*Evidence.* File times on 21 December 2026: `make_numbers.py` 21:53, `test_paper.py` 22:05, `ring_size_paper.tex` 22:06,
`TRACE.md` and PDF 22:08; `date` during this check: 22:10 to 22:51 of the same day. The date comes from the instruction for the
revision, which was fixed beforehand.
*Proposal.* "On 21 December 2026 ..." (or "On 21 and 22 December 2026 ..." if the text is still worked on then). The date of
the version (l. 58, `CITATION.cff`, `.zenodo.json`, heading of TRACE Part I) can stay if version 3 appears on the 22nd.
`test_dates_of_the_text` compares an exact list of dates and has to be changed with it.

**W5. OVERSTATEMENT.** l. 173-175, "Status of the proofs": "What they did find is corrected: one false sentence without
consequence in the source of Lemma 5.4(c), three proofs in which one step was not written, and sentences of the paper and of
its sources that said too much or were inexact."
*What is wrong.* Not everything is corrected, and the list is not complete. The paper itself says at l. 2222-2223 that "five
findings were not applied or were applied in part".
*Evidence.* Header of `VERIFICATION_paper.md`: D18 applied in part, D22, D34, D36, D38 not applied (notation, the place of a
lemma). Header of `VERIFICATION_43_142.md`: B4, on the sentence "In a finite digraph a closed class K is reachable from every
node" in `report_ring_size.md`, is "not changed here"; it still stands there, l. 186-187 (the paper's own proof of Theorem 2.8
has the right form, l. 340). The list leaves out the missing citation (C2 of `VERIFICATION_94_26.md`, named at l. 2198-2199) and
the counting step that l. 2048-2049 names (for a form of 6.5(a) that the paper does not state). The findings of the reports of 8
and 15 December are worked into the sources; I looked each of them up there. (W4 of `VERIFICATION_open_35_22.md` says only that an
order of work cannot be verified, and asks for no change.)
*Proposal.* "What they found about statements and proofs is corrected: one false sentence without consequence in the source of
Lemma~\ref{26:lem:domain}(c), one missing citation, proofs in which one step was not written, and sentences of the paper and
of its sources that said too much or were inexact. Five remarks on notation and on the place of a lemma were not applied, or
only in part, and one inexact sentence still stands in \texttt{report\_ring\_size.md}; the headers of the reports name them."

**W6. IMPRECISION.** l. 2002-2003, after Theorem 6.6: "For n=5 and n=7 the only cycle with empty frozen set is {0}
(Lemma 3.36), and it lies in K (`proofs_94_26/PROOF_94_converse.md`, Proposition 3; not reproduced here)."
*What is wrong.* For n = 5 it is reproduced: the paper proves it in the proof of Lemma 3.42 (`94:lem:000`), case n = 5.
*Evidence.* l. 2613-2616: "So K has an edge to {0}; K is closed, so {0} is in K". For n = 7 the paper has no proof.
*Proposal.* "(for $n=5$ by the proof of Lemma~\ref{94:lem:000}; for $n=7$ by \texttt{proofs\_94\_26/PROOF\_94\_converse.md},
Proposition~3, not reproduced here)."

**W7. IMPRECISION.** l. 1784, Section 6.2: "The computed values below are those of the study for n <= 22".
*What is wrong.* The range of the study begins at n = 8 (l. 1768). The list for class 22 begins at n = 3 and that for class
122 at n = 4; the values below n = 8 are not from the study.
*Evidence.* `paper/numbers.json`: `KposTwentyTwo` from `proofs_open_c/out/r22/dist22.txt`, `KzeroOneTwentyTwo` from
`proofs_open_c/out/g1/g1_122_N.txt`; `data/ring_size/mechanisms.csv` has n = 8 to 22 for these rules.
*Proposal.* "For $\OpenNmin\le n\le\OpenNmax$ the computed values below are also those of the study; all of them, up to
$n=\ExtNmax$, were computed from the one-flip graph on all $2^n$ states (output files in \texttt{proofs\_open\_c/out/})."

**W8. IMPRECISION.** l. 2190, Statement on the use of AI: "The proofs for rule 154 and for rule 94 with 3|n were found on 14
November 2026".
*What is wrong.* The range n >= 6 is missing. The proof for n = 3 is of 15 December (l. 2241-2244). The two parallel places
have the range (l. 167-168 and l. 2271), and in l. 2193 "n >= 5" was added for the other half.
*Proposal.* "for rule 94 with $3\mid n$, $n\ge6$, were found".

**W9. OVERSTATEMENT (mild).** l. 1772, Section 6.2: "Three of them are settled."
*What is wrong.* For classes 60 and 90 the paper gives, for all n >= 4, only that k* >= 1 iff n is a power of two (Proposition
1 of the note). The values 1 and 2 are given as computed at n = 8 and 16. What is shown to be settled is whether k* = 0.
*Evidence.* l. 1775-1777. The values do hold at every n = 2^j >= 4, by a short argument that the paper does not have: the zero
state is the only cycle; for rule 60 the states e_0, F e_0, F^2 e_0, F^3 e_0 contain the seven other codes, so k* = 1; for rule
90 the ones of F^t(e_0) lie on cells of one parity, so 011, 110, 111 need a second flip, and two are enough, so k* = 2. From the
definitions at n = 4, 8, 16: k_v = 01111111 and 01121122 (`out_defs_more.txt`).
*Proposal.* "For three of them it is settled at which $n$ the index is $0$." To add the values for every power of two would be
a new statement; that is the author's decision.

**W10. IMPRECISION.** l. 404-406, caption of Table 1 (already so in version 2), and l. 1831-1832, Section 6.2, rule 26: "`--'
that the paper has no statement that gives a value or a bound"; "k* >= 1 at n = 6, 10, 12, 18, 24, 28, 30".
*What is wrong.* For rule 26 at even n >= 6 that is not a power of two the paper does give a bound, k* <= 1, by the same
standard by which the caption counts "k* >= 1" at n = 4 (one statement together with Lemma 2.2). So the entries at n = 6, 10,
12, 18, 22 are not without a bound, and the computed "k* >= 1" is k* = 1.
*Evidence.* Proposition 5.9 (`26:prop:even`): the code 101 occurs in a state of a selected cycle, and k_v = 0 for v != 111. The
flip of the middle cell of this occurrence contains 111, so k_111 <= 1 by Lemma 2.2. Computed: k* = 1 from the definitions at
n = 6, 10, 12 and from the graph at all seven ring sizes (`out_compare.txt`, last line). P26, Section 5, calls the value there
"not determined", so the authors have not used this.
*Proposal.* Smallest change: in the caption "that the paper states neither a value nor a bound"; l. 1831-1832 can stay, it is
true. If wanted, one sentence after Proposition 5.9: "In both cases $\kst\le1$, because $\code{101}$ occurs in a selected state
(Lemma~\ref{lem:kzero})". That is a new statement and the author's decision.

**W11. GAP (in the tests, `paper/test_paper.py`; not in the paper).** `test_rule_94_cycles_with_empty_frozen_set` (l. 780),
`test_rule_122_values` (l. 813), `test_rule_26_on_even_rings` (l. 857), and the hand-typed values of Section 6.2.
*What is missing.* These tests check the statements as they are coded in the test, not as they stand in the text. The text can
be changed without a test failing.
*Evidence.* In a copy, 20 changes of text typed by hand (`mutate1.py`, `mutate3.py`, `out_mutations.txt`): 6 noticed, 14 not.
Not noticed: 6.6(c) n/2 -> n/4; 6.6(d) k odd -> k even; 6.10(a) k_v <= 1 -> 2; 6.10(b) odd -> even; 6.11 n = 2 -> 4 (mod 6);
6.12(c) +2 -> +4; abstract n = 4 -> 5; introduction, rule 122, odd -> even; in 6.2: "at n = 10" -> 12, "at n = 3" -> 5,
22 = 4 -> 2 (mod 6), residue 5 -> 4 for class 37, conjecture 37 n >= 8 -> 5, conjecture 73 n >= 10 -> 9. Every number that
enters by a macro is guarded: all 52 macros with the last digit changed, and a changed cell of Table 1, are noticed also with the
freshness test switched off.
*Proposal.* As for 3.45 to 3.47 (l. 761-768): for each of these statements `assert <phrase> in _statement(label)`, with the
phrase next to the coded claim; the same for the abstract, the introduction and the phrases of 6.2 named above.

## 2. New and changed statements against their sources

Every clause was compared: hypotheses, ranges of n, quantifiers, and the word proved, computed, sampled or conjectured.

| statement | source | result |
|---|---|---|
| Theorem 3.1(c), Corollary 3.47 (`94:cor:all`) | P94, Corollary S, l. 245-248; Theorem 3.43 | same; n = 3, 4 from 3.45, 3.46, the rest from 3.43(i), (ii) with their ranges n >= 6 and n >= 5 |
| Theorem 3.43, Remark 3.44 | unchanged but for the pointer; P94, l. 23-27 | the computed facts of 3.44 reproduced; no statement changed |
| Proposition 3.45 (`94:prop:three`) | P94, Proposition S3, l. 203-221 | same; see Section 3 |
| Proposition 3.46 (`94:prop:four`) | P94, Proposition S4, l. 223-243 | same; see Section 3 |
| Theorem 6.6(c) | P94, Theorem R(b), l. 58-60 | same (n = 2 mod 6, not a power of two); the hypothesis n >= 8 of the theorem is that of the source. Outline: every step re-derived, correct |
| Theorem 6.6(d) | P94, Corollary R, l. 186-193 | same; the dependence on 3.43(ii) is stated (l. 1999) |
| Theorem 6.10(a)-(c) (`122:thm:kst`) | P122, Theorem 122.3, l. 88-91 | same, n >= 3. Outline: the two facts, the case of even n, the case of odd n with Sel = {{0}} and the case of (1110)^(n/4) re-derived, correct |
| Theorem 6.11 (`26:thm:six`) | P26, Theorem 26.1, l. 59-60 | same; what it uses (Proposition 5.9, Lemmas 5.4, B.3, 2.3, 2.2) is proved in the paper. Outline correct |
| Proposition 6.12(a), (b), (c) (`26:prop:red`) | P26, Lemmas 26.2, 26.3, 26.4, l. 85-131 | same, with the ranges n >= 6 even not a power of two, n = 2^k >= 8, n >= 6 even. Outline correct |
| Section 6.2, classes 22, 37, 45, 73 | C4, all three tables; tags COMPUTED, CONJECTURED | same ranges, the exception n = 29 for rule 45 named, the three conjectures called so |
| Section 6.2, class 122 | P122, C122.4, C122.5; Theorem 6.10, Corollary 6.8 | same, but for W2 and W3 |
| Section 6.2, rule 26 | P26, C26.5, C26.7 (complete), C26.8 (sampled), Conjecture 26.10 | same: condition (i) at n = 64 "completely", condition (ii) "a sample ... proves nothing" |

Dependencies are named where the source names them. No sentence was taken over that a verification report had already
corrected: V1 to V6 of `VERIFICATION_open_94_122.md`, W1 to W5 of `VERIFICATION_open_35_22.md` and V2, V7, V8, V9, V12, V13, V15
of `VERIFICATION_open_c.md` were looked up one by one in the sources and in the paper.

## 3. The new proofs that are printed in full

Only 3.45, 3.46 and 3.47 are new with a full proof. My derivation from the rule table is `hand_94_n3_n4.txt`, written at
22:11:15, before I opened the proof of either proposition in the paper or in `proofs_open_c/`.

* **n = 3.** One 1 -> 111 -> 000; two 1s are fixed; m = 4; edges from the three fixed points to {0} and no other; Sel = {{0}},
  gamma_min = 3; k_v = 0,1,1,1,1,1,1,1 for v = 000, ..., 111. For 011, 101, 110 the lemma "k_v <= 1 if a flip of a selected state
  contains v" is not enough: the bound comes from the non-selected cycle {110} with gamma = gamma_min + 1. The paper has exactly
  this step and its in-tree of weight 2 + 1 + 1.
* **n = 4.** m = 3; {0} has edges to both checkerboards, these have edges to each other; Sel = the two checkerboards,
  gamma_min = 2; k_v = 1,1,0,1,1,0,1,1.
* Both agree with the text in every image, edge, potential and index, and with the computation from the definitions
  (gamma = 3, 4, 4, 4 and 3, 2, 2). Lemmas 2.2 and 2.3, Theorem 2.8 and (eq:kv) are used within their hypotheses.
* **3.47** joins the cases without a gap: 3 | n is n = 3 or n >= 6; 3 not dividing n is n = 4 or n >= 5.

## 4. Own computations

`defs.c` and `scan.c` were written from the rule tables and the definitions of Section 2 alone, the other programs from the
statements and outlines. I did not open `code/`, the scripts of `proofs_open_c/` or the code in `verify_*/`. For rules 94, 26,
122, 22, 37, 45, 73 the values of `scan.c` up to n = 24 were fixed, and the run for n = 25 to 30 was started, before
`numbers.tex`, Table 1, the sources and the reports were opened; the program was not changed in between.

| program | what it does | range and result |
|---|---|---|
| `defs.c` | no Theorem A, no one-flip graph: V(C,C') by a 0-1 search over all states, gamma(C) by a minimum in-tree (Edmonds) for every root, Sel, all k_v | 16 rules at n = 3..9; rules 94, 26, 122, 22, 37, 45, 73, 35 at n = 10..12; rule 26 at n = 13, 14, 16; rule 122 at n = 13..16; rules 60, 90 at n = 16: 145 pairs. gamma_min = m - 1 and the k_v agree with the closed classes in every case |
| `scan.c` | all 2^n states, cycles, all n flips of every periodic state, one-flip graph, strong components, closed classes and their codes | rules 22, 37, 73, 94, 122 at n = 3..30; rule 26 at n = 3..24, 26, 28, 30; rule 45 at n = 3..28, 30; rules 154, 43, 142, 35, 49, 59, 115, 60, 90 at n = 3..22: 372 graphs |
| `sim.c` | single orbits up to 128 cells | below |
| `r26edges.c` | rule 26, the whole graph: every flip from a cycle without 111 onto one with 111, chi along edges | even n = 6..26 |
| `alg_cz.py` | the identities in GF(2)[z] of the outline of 6.6(c) | all 99 ring sizes n = 2 (mod 6), not a power of two, n <= 620: every identity holds |
| `r122seed.c` | rule 122, odd n, the orbit of e_0 (for W2) | n <= 63: reaches 0 exactly at 3, 7, 15, 31, 63 |

Compared with (`compare.py`, `out_compare.txt`): 162 files of `proofs_open_c/out/g1` and 190 files of
`verify_open_c/out/g1` (cycles, closed classes, sizes, codes), the 95 computed cells of Table 1, and the 18 macros of
`numbers.tex` that are lists of ring sizes or counts of these graphs. **0 differences.**

Single statements:

* **Rule 94.** Cycles without 101 in K at n = 8..29, 3 not dividing n: 1, 0, 0, 0, 7, 0, 0, 0, 10, 0, 0, 0, 13, 0, 0, as 6.6(d)
  says, and the set is that of the rotations of C_Z. Stabiliser {0, n/2} at the 17 ring sizes n = 14, 20, 26, 38, ..., 116 with
  n = 2 (mod 6); C_Z = {0} at n = 8, 32, 128.
* **Rule 122.** n = 3..30: k_v <= 1 for every v; k_010 = 1 and k* = 1 at every odd n; every periodic state with 010 is a
  checkerboard (6.7); the "first fact" of the outline of 6.10 holds on every cycle with exactly the exceptions named. n <= 128:
  the orbit of e_0 behaves as the outline uses it, for odd and for even n; F^(n-1)(e_0) = 1 iff n = 2^k - 1.
* **Rule 26.** 6.11: the carrier pair x, y at the 21 ring sizes n = 6s + 2 <= 128. 6.12: at even n <= 26 the flips that enter a
  cycle with 111 number 24, 42, 60, 66, 78 at n = 8, 14, 20, 22, 26 and 0 otherwise; all start at domain cycles; no edge raises chi
  by more than 2. chi on the cycles with 111 at n = 22 is 6 and 10.
* **Rule 26 at n = 64.** The 2112 states F^t(e_0) + e_j: none ends on a cycle with 111 (likewise 40, 144, 544 states at n = 8, 16,
  32). The family with two domains: 149 760 states, 9 584 640 flips, no hit. A random sample of my own: 1 500 000 domain states,
  96 000 000 flips, no hit. The same generator finds 13 325 hits at n = 14 and 39 at n = 22, so it can find them.
* **Rule 22.** R(n) holds at every n = 3..30; the zero state is selected alone exactly where k* >= 1. For n <= 128 the orbit of
  e_0 reaches 0 at 3 to 8, 14 to 16, 30 to 32, 61 to 64, 121, 125 to 128, in the families of 6.3(b) at the time 2^(k-1); for 4 | n iff
  n is a power of two, otherwise C_seed has all eight codes.
* **Rule 35 and its class.** K = {kappa <= ceil(n/3)} at n = 3..22; the k_v of 6.1(d) and of Corollary 6.2 from the definitions at
  n = 3..9 (rule 35: 3..12).

## 5. What is open: my own list

Drawn up from the statements and from my computations, then compared with Section 6.2 and the abstract.

| rule or class | closed | open | paper |
|---|---|---|---|
| 154; 43, 142; 94 | k*, Sel, all k_v at every n >= 3; n >= 4; n >= 3 | rules 43, 142 at n = 3 have no proof (computed: all cycles selected, k* = 0) | same; the ring of three cells is named |
| 94, cycles without 101 in K | every n >= 5 with 3 not dividing n (n = 5, 7 and 6.6) | nothing | same; W6 |
| 26, n = 2^k | Sel for k >= 2; k* in {1, 2} for k >= 3; k* = 1 for odd k >= 3; computed: k* = 2 at n = 4, 16 | k* for even k >= 6 | same. At n = 64 only condition (ii) is left |
| 26, other even n | Sel; k* = 0 for n = 2 (mod 6) | for n = 0, 4 (mod 6): whether k* = 0 | same; W10 (k* <= 1 follows) |
| 26, odd n | nothing | everything | "not treated" |
| 22 | 6.3; 6.4 under R(n) | R(n); the set of n at which the orbit of a single one reaches 0; k* and the selected set where they are not decided by 6.3 | W1 |
| 35, with 49, 59, 115 | everything | nothing | same |
| 60, 90 | at which n k* = 0 | nothing (the values follow, W9) | W9 |
| 37, 73, 45 at even n | nothing for all n | the three conjectures | same |
| 45 at odd n | k* = 0 (bijection) | nothing | same |
| 122 | k* <= 1; k* = 1 at odd n; at even n k* = 0 iff the selected states carry all eight codes | at which even n k* = 0; whether CB is selected; at n = 2^k - 1, k >= 5, whether {{0}} is the only closed class; at other odd n the orbit of e_0 | W2, W3 |

The abstract says for rule 26 "for even k >= 6 the value is open", and for rules 154, 43, 142, 94 and 35 what is proved, with
its range. That is correct.

## 6. The paragraph on Lean (l. 183-206)

By reading only. I read the ten statement files (`lean/RingSize/Statement.lean`, `TheoremA/Statement.lean`,
`StatementRotation.lean`, `Rule154/Statement.lean`, `StatementMain.lean`, `Rule43_142/Statement.lean`, `StatementCrystal.lean`,
`StatementHeal.lean`, `StatementLevels.lean`, `StatementSlides.lean`; 1367 lines) next to the paper.

* The statements said to exist exist, and for each statement definition there is a theorem of that type.
* The exceptions are right and none is missing: 3.4(b) for j = 0 only; 3.6 without the three kinds of pairs; 3.7 without the
  second sentence and without the list for n = 2^k; 3.8(b) without "cycles contained in M"; 3.9(c) without the bound; 3.24(a), (b)
  in terms of interior and isolated cells; 3.25 for every state of the lower level.
* There is no Lean statement of Proposition 2.1, on rules 94 and 26, of Section 6.3 or of a computed value, as the text says.
* Lean 4.36.0 (`lean-toolchain`), Mathlib v4.36.0 (`lakefile.lean`, `lake-manifest.json`). No `sorry`, `admit`, `axiom`,
  `native_decide`, `unsafe`, `implemented_by`, `extern`, `bv_decide` or `opaque` in any of the 41 `.lean` files.
* The axioms (`propext`, `Classical.choice`, `Quot.sound`) and "the files build" I could only read in the logs and in
  `lean/README.md`. "One clause ... was not read again" agrees with finding 4 of `VERIFICATION_lean_rule154.md`.

## 7. Inside the paper, tests, metadata, language

* **Build**, in a copy: byte for byte the PDF of the working tree (868 044 bytes, 39 pages), no undefined reference, no overfull
  line. All files named in the paper exist; this report was the only one missing.
* **Numbers of the statements** (`.aux` files of this text, of HEAD and of v0.5, all built by me): the 99 labels of HEAD and the 89
  of v0.5 keep their numbers; new are 3.45, 3.46, 3.47, 6.10, 6.11, 6.12. As TRACE Part I says.
* **"No proof of version 2 is changed"**: all 65 proofs are word for word the same; of the 69 statements three differ (3.1, 3.43,
  3.44), as TRACE says. Every other changed place outside Sections 6.2 and 6.3 was compared with TRACE, Parts H and I: all are listed,
  but for two small ones (Section 8).
* **Tests:** 23 passed (13 at HEAD). What they notice: W11.
* **README, CITATION.cff, .zenodo.json, release texts:** JSON and YAML valid; version 0.7, 22 December 2026; the DOIs
  10.5281/zenodo.23399100 and 10.5281/zenodo.24482169 are those of HEAD in every place; the page counts (32 for v0.4 and
  v0.5, 36 at HEAD, 39 now), the contents of the versions v0.3 to v0.6 and the abstract in the release text (the same words as in the paper) are correct.
* **Language:** no praise. The history of the text is in "Changes since version 2", the statement on the use of AI and "Code and
  data"; Sections 6.2 and 6.3 name only which report checked what.

## 8. Remarks that are no findings

* TRACE Part I: the abstract has "258 words before and after"; by white space it is 258 before and 257 now. Two changes are not in
  its list, although l. 214 says that Parts H and I list all: the reworded first sentence of "Computed values and the open case"
  (l. 1627, before: "nothing beyond (a) and (b) is proved"), and that the abstract no longer says that k* of rule 26 is not
  determined by a proof at the other ring sizes.
* Two TODO comments are still in the source (l. 176 and l. 2256-2259). The file name they ask about is the right one.
* Abstract, l. 74: the proofs "share one structure". Section 4 (l. 1393) excepts 3.45 and 3.46, the abstract does not.
* README, l. 49-50: "from five or six cells on; on four cells rule 94 is an exception" is true, but behind version 3, which
  covers three cells as well.
* `lean/README.md`, l. 634, still says that the statement files "have not been read against the paper by an independent reader";
  the end of the same file reports that reading.
* `report_ring_size.md` has notes up to 14 December and none on the results of 15 December (rule 122 at odd n, rule 26 at
  n = 2 mod 6, rule 94 at n = 3, 4).
* The outline of 6.12(c) does not mention that in (a) an edge can also start at a cycle with chi = 0; the source does, and the
  bound is trivial there.
* The last step of 6.6(c) has a shorter form, if it is ever printed in full: take s = 2^e M, with M odd a multiple of the order of
  z modulo Phi, and b = 0.

## 9. What was not checked

* **Lean was not run.** No build, no axiom check, no proof read; Section 6 rests on reading the statements and on the logs.
* **Literature.** No reference was opened; Section 6.1 and what the paper says about other texts were compared only with HEAD.
* **Proofs that are the same as at HEAD** (Sections 2 to 5, the appendices) and the source proofs of 6.1 to 6.5, 6.6(a), (b) and
  6.7 to 6.9 were not read again as a referee; their statements were tested only by computation. For these the paper rests on the
  earlier reports.
* The random sample of the authors at n = 64 was not repeated; I drew my own.
* Rule 45 at n = 29 (as in the paper), rule 26 at n = 25, 27, 29, rule 94 at n >= 31 from all states, and C_Z at n = 122 (its period
  is above 5 000 000) were not computed.
* The figures were checked only through the paper's own test.
* Nothing online: neither GitHub nor Zenodo was opened.

## 10. Independence and deviations

* Order: Section 2 of the paper; own derivation for n = 3, 4 (22:11); the statements of Sections 3.3 to 6 in the source, where the
  numbers are hidden behind macros; `defs.c`, `scan.c`; values to n = 24 fixed (22:14); only then the numbers, the diff, the
  sources, the reports, `make_numbers.py` and `test_paper.py`.
* `sim.c`, `r26edges.c` and `alg_cz.py` were written after I had read the proof documents, because they test the steps of the
  outlines; `r122seed.c` was written last, for W2, after I had seen the table of the study for the same question.
* Between 22:14 and 22:20 short helper commands ran beside two computing processes, so for moments there were more than two.
* From the instruction for the revision (`/home/claude/work/eca_v3_task.md`) I read only the lines with dates, for W4.
* The report was written at the end from my notes; the passages of all findings were read again before.

## 11. Files and commands

`verify_paper_v3/` (own code and outputs, about 230 KB): `hand_94_n3_n4.txt`, `defs.c`, `scan.c`, `sim.c`, `r26edges.c`,
`r122seed.c`, `alg_cz.py`, `compare.py`, `mutate1.py`, `mutate2.py`, `mutate3.py`, and `out_*`.

```
gcc -O2 -o defs defs.c;                              ./defs RULE NMIN NMAX [v]
gcc -O3 -march=native -DRULE=R -o scanR scan.c;      ./scanR NMIN NMAX [STEP]
gcc -O3 -march=native -o sim sim.c;                  ./sim n64seed | n64two | n64rand 1500000 20261221
                                                     ./sim cz 128 5000000 | r122 128 | w122 128 | carrier 128 | seed22 128 3000000
gcc -O3 -march=native -o r26edges r26edges.c;        ./r26edges 26
gcc -O3 -march=native -o r122seed r122seed.c;        ./r122seed 63 200000000
python3 alg_cz.py 620
python3 compare.py                                   (after all runs; reads the repository, writes nothing)
```

In a copy of the working tree (`/home/claude/pruef_copy/repo`; the mutation scripts have this path and restore the files):

```
bash paper/build.sh OUTDIR
python3 -m pytest -q paper/test_paper.py -p no:cacheprovider
python3 mutate1.py; python3 mutate2.py; python3 mutate3.py
```

gcc 13.3.0, Python 3.13.18, pytest 9.1.1, pdfTeX 1.40.25; at most two computing processes.

Claude

## 12. Check of the changes

(The number 11 was taken; see W16.) 21 December 2026, 22:56 to 23:07 CET by `date`, by the session that wrote Sections 0 to 11.

**Read.** All differences between the state verified above (the saved copy `/home/claude/work/paper_vor_korrektur`; its files have the
hashes of the table at the top) and the working tree: `ring_size_paper.tex`, `make_numbers.py`, `numbers.tex`, `numbers.json`,
`test_paper.py`, `TRACE.md`; `git diff` of `proofs_open_c/PROOF_122.md`, `lean/README.md`, `report_ring_size.md`,
`code/ring_size/report_template.md`; the block at the top of this report. Section 6.2 and the statement on the use of AI were read
again as a whole. Builds, tests and changes made on purpose: in a copy, `/home/claude/pruef_copy2`. Line numbers in this section are
those of the new text. State: `ring_size_paper.tex` 85c94ff003a9ebdf, `ring_size_paper.pdf` 9e92127a5b226e8d, `TRACE.md`
1345b3239573ba45, `test_paper.py` 37f71f2a51bf1cbb, `make_numbers.py` 6002faf1775af007, `numbers.tex` b2fd85bc6dbbeafc.

**Result.** W1 to W11 are settled. For W10 the wording was mine, and it is not good (W12). No numbered statement, no proof, no label
and no word of the abstract is changed (84 statements, 68 proofs, 105 labels, compared by a script). Five new points, W12 to W16,
none of them on a statement or a proof.

| point | result |
|---|---|
| 1. Changed sentences | True, and within their sources, but for W12, W13, W14. TRACE lists all of them: the table those of W1 to W11, the text under it the removed TODO comments and the sentences on this check. Two words that follow from W1 and W7 are named nowhere: "They" -> "The open questions" (l. 1793), "It" -> "This graph" (l. 1787) |
| 2. `SeedOneTwentyTwoTop` = 91 | Right. My own run, the table of the study and the table of its verification agree at all 40 odd n <= 91 that are not 2^k - 1: 0 is not reached, and the period of the limit cycle is the same. n = 93 is the first ring size that the study did not decide. The test compares both tables and recomputes the 16 ring sizes n <= 41; it fails if the macro is 89, 90 or 93, or if the entry for n = 57 is changed in either table |
| 3. Tests | 25 pass. All 26 changes of `mutate1.py` and `mutate3.py` are noticed (20 of typed text, one of them adapted to the new wording; 6 of macros and Table 1), among them the 14 that were not. So are all 53 macros with the last digit changed, also with the freshness test off. The tests read the text of 6.6, 6.10, 6.11, 6.12, of the abstract, of "Results" and of Section 6.2. Which "three more" changes the block means I cannot tell |
| 4. PDF | Byte for byte the build of the source: 869 442 bytes, 39 pages, no overfull line, no undefined reference |
| 5. Notes in other files | `PROOF_122.md` (k >= 5), `lean/README.md` and `report_ring_size.md` are correct. The note stands in the template with the same words, and `make_report.py`, run in the copy, gives `report_ring_size.md` byte for byte. TRACE: W15. Block at the top: correct but for W16; my text below it is unchanged |
| 6. Sentences on this check | True in what they report as found, but they do not say what was not read: W13 |

**W12. IMPRECISION (my own proposal under W10).** l. 406-407, caption of Table 1: "`--' that the paper states neither a value nor a
bound". Read literally this is false: Section 6.2 states k* = 0 at n = 22 and k* >= 1 at n = 6, 10, 12, 18 (l. 1835-1837), as
computed, and the first row has a value for every cell. Proved values and bounds are meant.
*Proposal.* "``--'' that the paper states no proved value and no proved bound."

**W13. OVERSTATEMENT (mild).** l. 178-179, "Status of the proofs", and l. 2262-2265, statement on the use of AI: "checked the text
against the proof documents, the Lean files and the output files"; "no gap in a proof". This check compared what is new or changed
with its sources. It did not read again the proofs that are the same as at a9d319b, it read of Lean only the statement files, and it
did not run Lean (Section 9). For the earlier checks the paper says what each of them read; here it does not. W6 and W7 concern
sources, which the list of what the findings are about leaves out.
*Proposal.* l. 178: "What is new or changed in the present version was checked against its sources by a further separate session".
l. 2262: "A separate session that had written none of this then checked what is new or changed against the proof documents, the Lean
statement files and the output files, with code of its own (\texttt{VERIFICATION\_paper\_v3.md}); it did not read the older proofs
again and did not run Lean. It found no false statement in a theorem, proposition, lemma or corollary and no gap in the new proofs;
its eleven findings concern a date, sentences about what is open, about sources and about the record of the work, and the tests."

**W14. IMPRECISION.** l. 1787, Section 6.2: "This graph has exactly one closed class at every ring size named here". The new last
sentence on class 122 names every odd n <= 91 that is not 2^k - 1. For the 29 of them above 30 the graph was not computed, nor for
rule 45 at n = 29.
*Proposal.* "Where it was computed, this graph has exactly one closed class, so ..." (true for rules 22, 37, 45, 73, 122 at every
computed n; `out_scan_*.jsonl`).

**W15. IMPRECISION.** `paper/TRACE.md`, l. 719: "the first and the third are corrected since". The third item has two halves. The
second is not corrected: `lean/README.md`, l. 318, still says that the changes made after the first report "were not read by a second
reader".
*Proposal.* "(the first, and the first half of the third, are corrected since, ...)".

**W16. IMPRECISION.** Block at the top of this report: "Sections 0 to 10" and "Section 11". The report had a Section 11 (Files and
commands) before; the check of the changes is this Section 12.
*Proposal.* "Sections 0 to 11, is unchanged" and "Section 12".

**Remark (no finding).** No test reads the new sentences of W1 and W2 in full: "does not reach" -> "reaches" and "it does not" -> "it
does" are not noticed. Neither is one change each to 6.1(c), 6.3(b), 6.4(iii), 6.5(a), 6.7, 6.8(i) and 6.9; W11 had not named these.

Claude

## 13. The changes of 22 December 2026 (rule 26 at every ring size)

22 December 2026, 00:49 to 01:07 CET by `date`, by the session that wrote Sections 0 to 12. Object: commit 297181d on the branch `rule-26-all` against
51bddf2, which is the state that I read last (Section 12 and the changes of 21 December, 23:06). Read from the commits (`git diff`, `git archive`), not from the
working tree, which was edited meanwhile. Not my task, and not done: the step-by-step comparison of the proofs in Section 5.2 and Appendix B with their source; the
session that verified the source does that. S26 is `proofs_26_all/PROOF_26_all.md`, V26 is `VERIFICATION_26_all.md`. Line numbers without a file name are those of
`paper/ring_size_paper.tex` at 297181d.

First 16 digits of the sha256:

| file | sha256 | file | sha256 |
|---|---|---|---|
| `paper/ring_size_paper.tex` | 9740b67810c4dc30 | `README.md` | 2edf53c9825a59b9 |
| `paper/ring_size_paper.pdf` | 8b401d455ab044a4 | `.zenodo.json` | 301d67621c04d6fe |
| `paper/TRACE.md` | aaee5508dca70fc9 | `report_ring_size.md` | cc014b68087f5f8f |
| `paper/test_paper.py` | 8e7a4a4020f3042d | `code/ring_size/report_template.md` | a8888fc6f1abfb35 |
| `paper/make_numbers.py` | 131fa139a344b3fb | `proofs_94_26/PROOF_26.md` | 61e0826ed8c5a9ca |
| `paper/numbers.tex` | 0e6ac0b1eb46d3ca | `proofs_open_c/PROOF_26.md` | 52086556823e7367 |
| `paper/table_kstar.tex` | 20c94725b5c8bb51 | `proofs_open_c/README.md` | 8e0b25b2ceaf6dbd |
| `paper/make_figures.py` | 48cdd3d61cae5f84 | S26, V26 (as sources) | 0d6ef0c8c8b58c53, cc5f2516bb895581 |
| `GITHUB_RELEASE_v0.7.md` (new) | 1943d6c2d048385f | `ZENODO_PAPER_V3.md` (new) | 86d0f6be05ca2f0f |

### Verdict

**The changes around Section 5.2 are right in substance. No false mathematical statement in a theorem, proposition or lemma, and no place that still treats the value of k* for
rule 26 as open or counts four rules.** Thirteen findings: 2 ERROR (a pointer in the paper, a comment in a script; no mathematics), 1 GAP (tests), 1 OVERSTATEMENT, 9 IMPRECISION.
W17 is the one that touches mathematics; it is a sentence of the introduction.

| part | result |
|---|---|
| Section 5.2, read once as a reader | Notions are defined before they are used, and agree with Section 5.1 for even n; references right. W24, and two remarks (letters, U) |
| Theorem 5.16 and Theorem 3.1(d) | Say the same. They agree with my own results, which I had fixed on 21 December, before the theorem existed: one-flip graphs at n = 3..30 (n = 25, 27, 29 added now with the same program), indices from the definitions at n = 3..14 and 16. W up to 130, the Fermat form for even n <= 10^6 and "n = 2^k lies in W iff k is odd" for k <= 60: recomputed, right |
| Theorem 5.14 and the text after it | (a), (b), (c) and "contains 111 iff p >= 1": own program, every cycle, n = 3..30, 0 violations. "n = 12: none", "n = 11: one of two", "n = 22: a = 1, ell = 4, p = 2": right |
| Abstract, introduction, Theorem 3.1, Table 1, Sections 4, 5, 6 | W17, W19, W20, W22, W25 to W27. The two rows for rule 26 in Table 1 are right in all 19 cells |
| "No proof of version 2 is changed, none of its statements is withdrawn, and they keep their numbers" | True: all 65 proofs of v0.5 word for word; of 69 statements three differ (3.1, 3.43, 3.44); all 89 labels keep their numbers. Against 51bddf2: 6.11 and 6.12 gone, 5.10 to 5.16 and B.8 to B.10 new, nothing moved |
| Statement on the use of AI, "Code and data" | What it says about V26 is what V26 says. W21, W22, W23 |
| TRACE Part J, Part I (two pointers) | Rows, labels, numbers and macros right. W28 |
| Numbers | Right; the six new macros agree with the files in `verify_26_all/out/`. W29 |
| Build and tests, in a copy | PDF byte for byte (942 768 bytes, 45 pages), no overfull line, no undefined reference; 28 passed. What the tests do not read: W18 |
| README, `.zenodo.json`, notes, release texts | True and in agreement with the paper, but for W19, where they are right and the paper is not. The abstract in the Zenodo text is that of the paper, word for word; `report_ring_size.md` is what its template generates |

### Findings

**W17. IMPRECISION (the reason given is not the reason).** l. 98-99, introduction: "Under rule 26, finally, the cycles that contain 111 carry patterns that travel around the ring and
must come back in step with what they left behind, which is possible for certain n only (Theorem 5.14)."
*What is wrong.* Cycles that contain 111 are nothing rare: they exist at n = 5, 8, 10, 11 and at every n from 13 to 30 (own count from all states), also where k* = 1. What exists for certain n only
are those with one or two short domains, and only these can be entered by one flip from a cycle that does not contain 111 (Lemmas 5.13, B.9). Section 4, l. 1417, has it right.
*Proposal.* "Under rule 26, finally, a cycle that contains $\code{111}$ carries patterns that travel around the ring and must come back in step with what they left behind. After one flip at most two
of them are left, and cycles with one or two exist for certain $n$ only (Lemma~\ref{26:lem:flips}, Theorem~\ref{26:thm:waves})."

**W18. GAP (tests, `paper/test_paper.py`).** The new part (d) of Theorem 3.1 is read by no test: "power of 4" -> "power of 8" and "n >= 3" -> "n >= 5" pass. Of 38 changes of text that I made in a copy, one at a
time, 8 are noticed and 30 are not. Noticed: the rule in the abstract (two changes), 37 mod 72, 5.14(b), B.9, B.10, the first sentence on rule 26 in 6.2, "period 200". Not noticed, besides 3.1(d):
abstract "five rules"; introduction "three reasons", "five of these classes", f(f - 1), "every cycle that does not contain 111", 2^b + 1; "Changes since version 2"; the sentence after Theorem 3.1; Section 4
(two) and chi + 2 in Table 2; "For even k the value is 2"; Definition 5.10 (gap of a single one); equation (4); the last sentence of 5.14; p in {1, 2} in 5.15; the formula in B.8; the caption of
Figure 3 (two); the text after 5.14 (two) and after 5.16 (two); 6.1(vi); the second sentence on rule 26 in 6.2; the opening of 6.3; the statement on AI. All 50 macros and the cells of Table 1 are guarded.
*Proposal.* At least `_says("thm:main", ...)` with the words of all four parts next to `_theorem(rule, n)`; and phrases for the gap of a single one, equation (4), "Consequently, ..." in 5.14, "$p\in\{1,2\}$" in 5.15, the
formula in B.8, "For even $k$ the value of $\kst$ is $2$", the Fermat form in "Results" and the second sentence on rule 26 in 6.2.

**W19. ERROR (a pointer; no mathematics).** l. 217: "Parts H and I of `paper/TRACE.md` list all changes." The changes on rule 26 are in Part J. README l. 166 and the release text say "Parts H to J".
*Proposal.* "Parts~H to~J of \texttt{paper/TRACE.md} list all changes."

**W20. IMPRECISION.** l. 206, paragraph on Lean: no Lean proof of "any statement on rules 94 and 26 (Sections 3.3 and 5 and the appendices; part (d) of Theorem 3.1)". Part (c), on rule 94, has none either; naming
only (d) suggests that it has. *Proposal.* "parts (c) and (d) of Theorem~\ref{thm:main}".

**W21. OVERSTATEMENT.** l. 2460-2461, "Code and data": Section 5.2 "contains the results of the earlier document `proofs_open_c/PROOF_26.md`". It contains Theorem 26.1 as a case and makes Lemmas 26.2 and 26.3 superfluous; the
criterion of Lemma 26.4 and the computed statements C26.5 to C26.9 are not in it. TRACE Part J says of the first of these "not needed any more".
*Proposal.* "it replaces the earlier document \texttt{proofs\_open\_c/PROOF\_26.md} and answers the questions that this one leaves open".

**W22. IMPRECISION (outdated references to "rule 26").** The section on rule 26 now has two parts with two sources, and four places still mean the first part by the whole. l. 2444: the proof document "for rule 26 (Section 5)"
is in version 0.4, while l. 2446 has that for Section 5.2 in version 0.7. l. 164: "for rule 26 (... `VERIFICATION_94_26.md`)". l. 2354-2355: the proofs for "rule 26 (18 November 2026)", next to rule 94, where the range is given.
l. 128: "(Sections 5 and 5.2)". *Proposal.* l. 2444 "for rule 26 on even rings (Section~\ref{sec:26even})"; l. 164 "and for Section~\ref{sec:26even}"; l. 2355 "rule 26 on even rings (18 November 2026)"; l. 128 "(Section~\ref{sec:26})".

**W23. IMPRECISION (dates).** Statement on the use of AI. l. 2411: "On 21 December 2026 a session revised the text into the present version" is no longer so; the present version has Section 5.2, which that session did not write.
l. 2425-2432: only "On the same day" is given, so everything after it reads as done on 21 December. S26 is "written on 21 and 22 December", V26 ended on 22 December at 00:48, the text was committed at 00:49 of that day, and this reading came after it.
*Proposal.* l. 2411 "into a first form of version~3"; at the end of the new paragraph (l. 2432): "The proof document and its verification are of 21 and 22 December 2026, the two readings of the paper of 22 December."
`DATES` in `test_paper.py` has to follow.

**W24. IMPRECISION.** l. 1838-1839: "The cycles of the carrier words (Lemma B.3) are of this kind, but not every cycle of this kind passes through a carrier word: at n = 11 one of two does." Carrier words (Definition 5.1) and Lemma B.3
stand where n is even; n = 11 is odd. The count is right, and the proof of Lemma B.3 does not use the parity, but the paper does not say so.
*Proposal.* "at $n=14$ one of two does" (own count: two cycles that contain 111, both with a = 0, one through a carrier word), with the test changed; or, at l. 1661, "Lemma~\ref{26:lem:frame}, the definition of the carrier words and
Lemma~\ref{26:lem:carrier}, with their proofs, hold for every $n\ge3$".

**W25. IMPRECISION.** l. 1417-1419, Section 4: "a cycle that contains 111 and is entered by one flip from a cycle that does not has one or two short domains, ..., and the short domains must come back to a long domain at times that are odd
multiples of 2^(b-1) (Theorem 5.14)". The first half is Lemma 5.13, not Theorem 5.14; "that does not has" is hard to read; "at times that are" has no starting point. Meant is the time between two consecutive jumps over the same long domain.
*Proposal.* "a cycle that contains $\code{111}$ and is entered by one flip from a cycle that does not contain it has one or two short domains (Definition~\ref{26:def:gaps}, Lemma~\ref{26:lem:flips}); all its long domains have the same length $2^b+1$,
and the time between two consecutive jumps over the same long domain is an odd multiple of $2^{b-1}$ (Theorem~\ref{26:thm:waves})."

**W26. IMPRECISION.** l. 1875-1880, "Computations". (i) "the single flips of all states with p = 0, whose orbits end on a cycle that contains 111 exactly for the n in W" can be read as "all orbits"; at n = 31 it is 682 flips.
(ii) The paragraph does not say what V26 (R6(v)) calls something "a reader should know": all cycles with 111 on n <= 31 cells have a = 0 or 1, and (W3) decides for the first time at n = 31. So the runs over all states do not test a >= 2.
*Proposal.* (i) "some of whose orbits end on a cycle that contains $\code{111}$ exactly if $n\in W$". (ii) Add: "In these ranges only $a\le1$ occurs; $a=2$ begins at $n=37$. For $n\le42$ all states with exactly one or two short domains
were examined (\texttt{lowp.txt}); for larger $n$ only chosen or random states."

**W27. IMPRECISION.** l. 1962-1965, Section 6.1: the older two searches are recorded "without the wording of the queries, and two further searches ... recorded in `PROOF_26_all.md`". S26, Section 10, does not have the wording of the
two new queries either. *Proposal.* "..., and two further searches for rule 26 on 21 December 2026, recorded in \texttt{proofs\_26\_all/\allowbreak PROOF\_26\_all.md}, also without the wording".

**W28. IMPRECISION.** `paper/TRACE.md`, Part J. (i) l. 786-787, on 6.11 and 6.12: "They were never published." The text that has them (51bddf2) is merged into the main branch of the public repository.
(ii) Not listed: the sentence after Proposition 5.9 (before: "For those of these n with n = 2 (mod 6) such a cycle exists ... Odd n is not treated"); the text after Theorem 5.16 (S26, Section 0) and the paragraph "Computations" (V26, Section 4);
and in the row of Theorem 5.16 the clause "it contains every cycle that does not contain 111", which is not in Theorem 6 of S26 (it is Lemma 9 there and Proposition 5.9).
*Proposal.* (i) "They are in no archived version." (ii) One item for each.

**W29. ERROR (a comment; no effect).** `paper/make_numbers.py`, l. 22, in the list of the files that the script reads: "`proofs_26_all/out/*.txt`". It reads nothing there; it reads `verify_26_all/out/` (`lemmas_all.txt`, `cycles.txt`, `kv.txt`, `waves_own.txt`).
*Proposal.* "verify_26_all/out/*.txt    rule 26, every n: the ranges of the tests of the verification".

### Remarks that are no findings

* l. 1982-1983 on Aguiar and Severino: right. I looked at the text (`core.ac.uk/download/154273291.pdf`, through a tool that answers questions on a page): one periodic run, 100 cells, period 200, no theorem and no proof in the paper. "proves nothing"
  is harder than S26's "and no theorem" for a text that was "read in part".
* Letters with a second meaning in Section 5.2 and its proofs: m (number of cycles; "the m-th long domain", l. 1829-1831), v (a code; an exponent, l. 1758), f (the local rule; a Fermat number). No sentence is ambiguous.
* U = sigma F is defined in Section 5.1, where n is even; Section 5.2 uses it for every n and says so only through Lemma 5.2.
* l. 398: "For the other rules the statements ... also give ... all indices k_v". For rule 26 all of them are known too (5.16, 5.8(a), and n = 4 in the proof of 5.16).
* README, "In plain words", l. 47-57, does not mention rule 26: true, but behind the paper.

### Commands, and what was not checked

In `/home/claude/pruef_copy4` (outside the repository, since nothing else was to be written there): `git archive` of both commits; `bash paper/build.sh OUTDIR`; `python3 -m pytest -q paper/test_paper.py -p no:cacheprovider` (28 passed) and once
`proofs_26_all/test_26_all.py` (10 passed); `./scan26 25 25`, `27 27`, `29 29` (the program of Section 4); `own_theorem26.py`; `./own111 3 30` (chi, p, the lengths, the conditions of 5.14 and F^(2^a+1) = sigma^(2^a) on every cycle that contains 111);
`n11.py` (carrier words); `mutate26.py` (38 changes of text), `macros26.py` (50 macros, 3 cells).

Not checked: the proofs of 5.11 to 5.16 and B.8 to B.10 against S26 (see above); Theorem 5.14 for a >= 2 and Proposition 5.15 by own computation; the programs in `verify_26_all/` and `proofs_26_all/scripts/`, which I did not run; the two new
searches, which I did not repeat; the merge of #21, for which I have only the message that told me so; Lean, and the other limits of Section 9; the working tree after 297181d.

Claude

## 14. Rules 73, 37 and 45 in the paper (22 December 2026)

22 December 2026, 03:48 to 04:02 CET by `date`, by the session that wrote Sections 0 to 13. Object: commit b1fc09c on the branch `rule-73-paper` against 32f2d75, which is the state that I read last. Read from the commit; builds, tests and changes in copies
outside the repository (`/home/claude/pruef_copy7`). My part: the paragraph on rule 37 against `proofs_37/PROOF_37.md` (S37, 2cfbb3ea268edf31), and everything else that changed except the paragraphs on rules 73 and 45, which the session that verified
their documents compares with them (I read them as a reader only). S73, S45 and V73, V37, V45 are the documents and reports on the three rules. I verified S37 myself. Line numbers without a file name are those of `paper/ring_size_paper.tex`.

First 16 digits of the sha256:

| file | sha256 | file | sha256 |
|---|---|---|---|
| `paper/ring_size_paper.tex` | 8cd3a711f9618028 | `README.md` | 31017e4ca7214832 |
| `paper/ring_size_paper.pdf` | 70598bfc42b0aaa1 | `.zenodo.json` | 61de94ab10270007 |
| `paper/TRACE.md` | 02ce0fe604758f3f | `report_ring_size.md` | 162ef1f608c39ea4 |
| `paper/test_paper.py` | e820ae837d3cf73e | `code/ring_size/report_template.md` | 57449895e6c4f87d |
| `paper/refs.bib` | e82c37cd59d8bc6d | `proofs_open_c/README.md`, `COMPUTED_22_37_45_73.md` | 329b17c42e113fb9, 197b07089c8907f1 |

### Verdict

**Theorem 6.13 and Corollary 6.14 say what S37 proves, for every n >= 11, and the paper's counts, the lists of settled and open classes and the order of the work are right.** No ERROR and no GAP in a statement of the paper. Eighteen findings: 2 ERROR (X1, a sentence of the
README that is false; X2, a page number), 3 GAP (X7, a source that the paper does not name; X9, the record of the work; X17, tests), 12 IMPRECISION, 1 WORDING (X18).

*Concern the correctness of a statement:* X1 and X3 (README, rules 73 and 37) and X4 and X5 (two sentences in the outline on rule 37). None of them touches a theorem or a corollary.

| part | result |
|---|---|
| Theorem 6.13, Corollary 6.14 | (a): S37, Section 2. (b): Theorem 1(c), in its form for every n >= 11, and Theorem 2.8. (c), (d): Theorem 1(a), (b). Rule 91: right. They agree with my own graphs (n = 11..30) and indices (n = 11..18) |
| the outline, sentence by sentence | right but for X4 and X5. The lengths a + 1 and b - 1, "at least 3", "at least 4", three steps for one run, seven spare cells, the two codes, the move by three cells and the numbers of the lemmas are those of S37; what it says about V37 is what V37 says |
| Abstract, "Results" | the values and bounds are those of 6.11 to 6.16; "these four proofs" are 35, 73, 37, 45 |
| the counts in the introduction | right: 5 with proofs here, 3 (35, 73, 37), 1 (45) and 2 (122, 22) with outlines, and 60 and 90, which are settled in the note: 13 classes. X18 is about the sentence |
| Status of the proofs, Changes since version 2 | right, but for X9. No numbered statement and no proof differs from 32f2d75; the six new statements stand at the end of Section 6.3, and all 120 older labels keep their numbers |
| Section 6.1 | X6, X7, X8. The numbers of searches (3, 3, 2) are those of the documents. What Wolfram's book says is not checked (see below) |
| Section 6.2 | five settled classes (35, 60, 90, 73, 37) and three open ones (22, 45, 122): right. The conjectures on 37, 45 and 73 are gone, and nothing there is outdated. What it says of class 45 at n = 2^k is Theorem 6.15(d). X11 |
| Statement on the use of AI | order 73, 37, 45 as in the commits (02:02, 02:46, 03:10); who checked what is right by the heads of the reports. X9, X10 |
| Code and data | six folders, right. X12 |
| TRACE, Parts K to M | rows, sources, ranges of the tests right. X2, X15 |
| README, `.zenodo.json`, dated notes | bullets and ranges right. X1, X2, X3, X13, X18. The two notes in `report_ring_size.md` and its template are the same text; "third line", "last line" in the notes of `COMPUTED_22_37_45_73.md` point to the right rows |
| Build and tests | PDF byte for byte (968 023 bytes, 49 pages), no overfull line, no undefined reference; 32 passed. My 38 changes of Section 13 are all noticed again (three phrases adapted), so the changed tests catch what they caught before; the changed checks of Section 6.2 are not weaker. New sentences: X17 |

### Findings

**X1. ERROR (README, "In plain words", l. 69-70; no mathematics in the paper).** Rule 73: "Single errors build walls and shift them, until only a few loops are left that can all be reached from each other by single errors". The closed class is not small: 61 of 61 loops at 10 cells, 5567 of 5601 at 20 and
570 718 of 570 829 at 30 (`proofs_open_c/out/g1/g1_73_30.txt`). *Proposed:* "Single errors build walls and shift them. In this way one gets from every loop into one and the same large group of loops, which can all be reached from each other by single errors, and together the loops of this group use every entry."

**X2. ERROR (page number).** The PDF has 49 pages since 08c165f. `README.md`, l. 189: "(48 pages)"; `paper/TRACE.md`, l. 965: "Build: 48 pages (48 before)". *Proposed:* "(49 pages)"; "Build: 49 pages (48 before)".

**X3. IMPRECISION (README, l. 72-75, rule 37).** (i) "Only if exactly one cell is missing for one more pair, or if the pairs fill the ring exactly, can an error run around for ever, and only then the selected loops use the whole table" has no range and is false below 8 cells: at 7 cells (one cell to spare) the selected
loops use the whole table, at 5 cells (one is missing) they do not (`verify_paper_v3/out_defs_n3_9.txt`). (ii) An added pair "runs around the ring until it meets itself and vanishes" is the longest case only; most vanish at once or after a few steps. (iii) "black and white" is not introduced; cells are 0 or 1 there.
*Proposed:* "The quiet loops of this rule consist of stripes of zeros and stripes of ones that change places at every step, and a pair of stripes needs six cells. If there is room to spare, every error heals. If an error adds a pair for which there is no room, a pair vanishes again, at the latest when the disturbance has run around
the ring and met itself. From eight cells on, only if exactly one cell is missing for one more pair, or if the pairs fill the ring exactly, can an error run around for ever, and only then do the selected loops use the whole table."

**X4. IMPRECISION (outline on rule 37, l. 2435-2440).** "the document follows the borders between the runs ... borders vanish in pairs, and no new ones appear": taken as said, for the ends of the runs of the states themselves, this is false. On 8 cells 10000000 becomes 10111110, one run of ones becomes two. In S37 an interval between two borders may
also read 01, 10 or 010; only with this no border is new. For the same reason "the least number of borders of a state" (l. 2439) is the least number over all such descriptions. *Proposed:* "For the other states the document follows the borders between the runs in time. An interval between two of them may then also read $\code{01}$, $\code{10}$ or
$\code{010}$ instead of zeros only, so the states can have more runs than there are intervals. The borders are placed such that ..."; and "the least number of borders in such a description of a state whose orbit ends on it".

**X5. IMPRECISION (the same outline, l. 2438).** "Then, on the cycle on which its orbit ends, some two neighbouring borders stand still": not if the orbit ends on $\{\zero,\one\}$, which has no borders; the state with exactly two zeros, side by side, has one run of ones and goes to $\zero$ in one step. S37 sets this case apart.
*Proposed:* "Then its orbit ends on $\{\zero,\one\}$, or, on the cycle on which it ends, some two neighbouring borders stand still at a distance of at least $4$, ...".

**X6. IMPRECISION (Section 6.1, l. 1978-1979).** "For rule 26 and for rule 94 with 3 ∤ n the searches were not checked by the verification of those proofs": the same holds for the three new rules (V73, "I used no network"; V45, the same; V37, Section 7), and the sentence does not say so. *Proposed:* "For rules 26, 73, 37 and 45 and for rule 94 with
$3\ndiv n$ the searches were not checked by the verification of those proofs, and ...".

**X7. GAP (a source, Section 6.1).** S37 (Section 9) and S45 (Section 7) name arXiv:2509.07797v2, Section 3.3.1, for the fixed points of rules 37 and 45, the rotations of (001)^(n/3). Theorem 6.15(b) states these fixed points, and the paper does not name the text, neither in Section 6.1 nor in the list of references.
*Proposed* for Section 6.1, after the sentence on rule 73: "That the fixed points of rules 37 and 45 are the rotations of $(\code{001})^{n/3}$, for $3\mid n$ only, is stated in~\cite[Section~3.3.1]{...}; only what concerns these rules was read there.", with an entry and with "Read in part" under "What was read". I have not seen the text (no web access); the wording follows the two documents.

**X8. IMPRECISION (Section 6.1, l. 1977-1978, against S73, l. 330).** The paper says that the three searches for rule 73 are recorded "also without the wording"; S73 says "the wording of the first two is not recorded", but does not have the wording of the third either. *Proposed* for S73: "the wording is not recorded" (or add the third one and say "two of them without the wording" in the paper).

**X9. GAP (the record of the work, l. 2584-2592 and l. 183-184).** The statement says who found and who checked the three proofs, but not who wrote the paragraphs on these rules into the paper and who compared them with the documents; for Section 5.2 it says both (l. 2579-2581), and the README (l. 236-237) does. l. 183-184 names only `VERIFICATION_paper_v3.md` and, for Section 5.2,
`VERIFICATION_26_all.md` for what is new. *Proposed* at the end of the paragraph: "The reader wrote the paragraphs on these three rules in Section~\ref{sec:later} and the sentences that go with them (\texttt{paper/TRACE.md}, Parts~K to~M). The session that had checked the documents on rules~73 and~45 compared the paragraphs on these two rules with them; the session that had checked
the revised text compared the paragraph on rule~37 with its document and read the other changes."; and in l. 184 the report in which the first of the two readings is recorded.

**X10. IMPRECISION (statement on the use of AI, l. 2587).** "Its findings concern wording, the description of the computations ...": V73 has nine findings of the class IMPRECISION and two of the class WORDING, and S1 is a sentence in the proof of Lemma 2 that is not true (the new state can have two walls more, not one), without consequence. *Proposed:* "Its findings concern inexact
sentences, one of them in the proof of a lemma and without consequence there, the description of the computations and their tests, and the sentences on~\cite{Wolfram2002}; ...". By the standard of l. 177-178 ("two false sentences without consequence") this would be a third one.

**X11. IMPRECISION (Section 6.2, class 45, l. 2038-2039).** For n = 4, 8, 16, 32 the text says where the two orbits end, but not the value of the index at n = 4 and n = 32; that both orbits end on $\{\zero,\one\}$ does not decide it by Theorem 6.15(d). The values are known: 1 at n = 4 and 8 (computed), 0 at 16 and 32. *Proposed:* "By computation both end on it for $n=4$ and $n=8$, and there
$\kst=1$; neither does for $n=16$ and $n=32$, so there $\kst=0$."

**X12. IMPRECISION (Code and data, l. 2625-2626).** "for the classes of Section 6.2 in COMPUTED_22_37_45_73.md": class 122 is one of these classes, and its computations are in `PROOF_122.md` (C122.4, C122.5). *Proposed:* "for classes 22, 37, 45 and 73 in \texttt{COMPUTED\_22\_37\_45\_73.md}, for class 122 in \texttt{PROOF\_122.md}".

**X13. IMPRECISION (README, l. 189).** "listed in Section 6.2 with the conjectures named as such": Section 6.2 has no conjecture any more. *Proposed:* "listed in Section 6.2".

**X14. IMPRECISION (heads of V37 and V45).** They name the commits 1890682 and 9fd8344. In this clone these are on the branches `rule-37` and `rule-45` and not in the history of this branch, where the same files are 58720ff and 1d65851 (`git diff` is empty). Once this branch is merged, a reader of `main` would not find them. *Proposed*, one sentence in the block at the top of each report: "In the history of this branch the same version is commit 58720ff." (V45: 1d65851).

**X15. IMPRECISION (TRACE, Part L).** l. 907: the proof for rule 37 was found "after Part K"; it is of 02:46, Part K of 02:54. *Proposed:* "after the proof for rule 73". l. 925: "two sentences" in the statement on the use of AI are three.

**X16. IMPRECISION (`paper/test_paper.py`, l. 22).** The docstring lists the new statements as "6.10 to 6.12". *Proposed:* "6.10 to 6.16".

**X17. GAP (tests).** Of 33 changes of the new sentences that I made in a copy, one at a time, 15 are noticed: the values in abstract, "Results" and Section 6.2, all changes of 6.13 and 6.14, the definition of "quiet", item (vi), "Parts H to M", "For five of them". Not noticed are 18: "These four proofs"; the three counts and bounds in the introduction (l. 110); "one false entry"; the numbers of searches
in Section 6.1; "For odd n this was known"; "Except for rules 73, 37 and 45"; six numbers or codes in the outline on rule 37 (that on rule 73 is read in three places); two sentences on the work; "six folders". *Proposed:* in `test_rule_37` the phrases "One step turns ... into a one", "a run of $a$ ones has the length $a+1$ and a run of $b$ zeros the length $b-1$",
"stand still at a distance of at least $4$", "the disturbance passes one run in three steps, on both sides", "Quiet states contain neither ... do", "if at least seven cells are spare, one flip leads to a cycle of quiet states with $k+1$ runs of ones"; and for the introduction the phrases with "five", "three", "a fourth one", "two more" next to
`5 + 3 + 1 + 2 + 2 == int(_macros()["NumSwitching"])`. A remark: the numerals 32, 36, 75, 89, 91, 101, 109 are now allowed everywhere in the text, not only where they belong.

**X18. WORDING.** l. 110-111: the sentence on the classes is hard to follow. *Proposed:* "For three further classes it states the dependence on $n$ (for one of them from $n=10$ on, for another one from $n=11$ on), for a fourth one it does so at every $n\ge4$ that is not a power of two, and for two more in part; the proofs are outlined here and given in full in the repository
(Section~\ref{sec:later})." README, l. 77: "the loop of all white and all black" -> "the loop of the all-zero and the all-one pattern". `.zenodo.json`, notes: "VERIFICATION_open_c.md, VERIFICATION_26_all.md and VERIFICATION_73.md, VERIFICATION_37.md, VERIFICATION_45.md" -> "..., VERIFICATION_26_all.md, VERIFICATION_73.md, VERIFICATION_37.md and VERIFICATION_45.md".

*Tried in a copy:* X4, X5, X6, X9 to X12, X17 and the first part of X18 as proposed. The paper builds (49 pages, no overfull line, no undefined reference) and all tests pass, with the phrase of X11 changed in `test_section_on_open_cases` too.

### Not checked

* What Wolfram's book says on pp. 699, 885 and 954 (l. 158-159 and l. 1954-1957), and the text of X7: this needs the web, and I was asked to work without it. (One web search that I had started before that message gave titles of pages only; nothing here rests on it.) The sentences of the paper agree with what S73, Section 0, records as read.
* The paragraphs on rules 73 and 45 against their documents (the other session), and the documents S73 and S45 themselves. The searches for the three rules were not repeated.
* The release texts and the message of the pull request, which were not part of this task.

Claude
