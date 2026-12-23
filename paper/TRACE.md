# TRACE of `paper/ring_size_paper.tex`

Written on 20 November 2026 by the session that assembled the paper. Line numbers refer to the repository at branch
`paper-ring-size` after the two merges (commit d6c6299).

Updated on the same day by a later session (Claude), after the author's reader had read the PDF of commit 72cc2ad and
the author had decided the four open points of `REFEREE_NOTES.md`. That session added Appendix B (rule 26), the
classes 60 and 90 in Section 6.2, the report on Zhu and Richard, six entries of the list of references and the new
wording of the abstract, of "Status of the proofs" and of the statement on the use of AI. Its rows and items are
marked "(update)". It worked on `HEAD` dc5ac15; `proofs_94_26/PROOF_26.md` and `VERIFICATION_94_26.md` are
unchanged between d6c6299 and dc5ac15 (`git diff` is empty), so their line numbers hold for both. The statements and
proofs of Sections 2 and 3 and of Appendix A were not changed; their numbers in the PDF are the same as before.

Changed once more on the same day by Claude, the reader outside the sessions, after `VERIFICATION_paper.md`: the
findings of that report were worked into the paper (Part F), and its finding D46 on this file was applied (the rows
of Lemma 3.38, Theorem 3.43 and Theorem 5.7 are now the rows of the trace files, one per part; the rows of Theorems
3.9 and 3.10 and of Lemma B.2; "six entries" above). Unlike the two sessions before, this pass changed sentences in
proofs of Sections 2, 3 and 5 and of the appendices; Part F lists them.

How the paper was put together. Sections 1, 2, 3 (head), 4, 6 and the statements at the end were written by the
assembling session. Sections 3.1 (rule 154), 3.2 (rules 43 and 142), 3.3 with Appendix A (rule 94), 5 (rule 26) and
a draft of Section 6.1 with the bibliography were each written by a sub-session that had one source document as
its task, the instruction to add no mathematical step, and the duty to give for every step of every proof the line
range of the source that contains it. Those line-by-line records are kept in `paper/trace/` as they were delivered (one internal file link in
`trace_154.md` was replaced by the file name):

| file | covers |
|---|---|
| `trace/trace_154.md` | Section 3.1 |
| `trace/trace_43_142.md` | Section 3.2 |
| `trace/trace_94.md` | Section 3.3 and Appendix A |
| `trace/trace_26.md` | Section 5 |
| `trace/trace_refs.md`, `trace/attributions.md` | references and credits (written for a longer list of references than the paper has; see Part B) |

The files of `trace/` name statements by their LaTeX labels (first column of Part A) and were written before the
assembly; what was changed afterwards is listed in Part C. No sub-session reported a gap (a step that is not in the
source). Errors and inconsistencies found in sources are in Part D; none of them is a wrong mathematical step.

## Part A. Every theorem, proposition, lemma and corollary

Columns: number in the PDF; LaTeX label; source document, statement and lines; tag in the source; verdict of the
verification; changes of wording and notation. Rows of Sections 3.1, 3.2, 3.3, 5 and Appendix A are copied from the
tables of the files in `trace/`, where the abbreviations of the verification documents are explained.

| no. | label | source | tag | verification | changes |
|---|---|---|---|---|---|
| Proposition 2.1 | `prop:order` | `note/note_v0.2.tex`, Theorem 1 (label `thm:order`, line 195), with its proof there | proved (note v0.2: "Proved for all n: ... Theorem 1") | `VERIFICATION_v02.md`, finding V11 and the paragraph "Proofs (task 4)": order formula and reduction to cycles "correct"; V11: "correct in outline, four steps asserted rather than shown", added to the proof in v0.2 (header of that file). No later verification. | Quoted, not proved in the paper. Only three statements are taken over: the order of pi(x), nu_v ~ a_v eps^(k_v), rho ~ a eps^(k*) log(1/eps). Code index c in 0..7 -> code word v; D_c -> calligraphic D_v; ord pi(x) -> "of exact order eps^(o(x))"; R(C -> x) -> R(C -> {x}). The paper uses it only for the interpretation of k_v. |
| Lemma 2.2 | `lem:kzero` | Not a numbered statement of a source. First two sentences: `note/note_v0.2.tex`, last lines of the proof of Theorem 1 ("Since a move of resistance 0 from a cycle state stays on its cycle, R(C -> x) = 0 iff x in C; hence ... k_c = 0 for every c iff the noise-selected cycles jointly contain all eight codes"). Third clause (k_v <= 1): the argument of `proofs_43_142/PROOF_43_142.md` l. 356-366 (Corollary 2), of `verify_ring_size/part2_94/PROOF_94.md` Corollary 2 and of `verify_ring_size/part2_154/PROOF_154.md` Theorem 1(f). | proved (inside the proofs named) | `VERIFICATION_v02.md` V11(a) (the step "R(C -> x) = 0 iff x in C" was asked for and added). `VERIFICATION_43_142.md` l. 63-64 (Corollary 2 "confirmed (given Theorem A) and the k_c formula"). | Stated once as a lemma about the integers k_v, so that the sections can cite it; the sources repeat the argument in each corollary. The tracks' sections cited `prop:order` for it; changed to this lemma at assembly. |
| Lemma 2.3 | `lem:edge` | `verify_ring_size/part2_154/PROOF_154.md`, Lemma 0, l. 48-54. Also `proofs_43_142/PROOF_43_142.md` l. 59-63. Last sentence ("a flip between periodic states"): `proofs_94_26/PROOF_94_converse.md` l. 41-42, `proofs_94_26/PROOF_26.md` l. 44-45. | [proved] | `VERIFICATION_ring_size.md` D2 (lead read every step of PROOF_154.md); `VERIFICATION_43_142.md` l. 50: "G1 = {V = 1}: confirmed". | Site -> cell; "enters C'" -> "ends on C'"; the "in particular" sentence is added from the two later documents and proved by applying the first statement twice. |
| Lemma 2.4 | `lem:sym` | `report_ring_size.md`, Section 4, last sentence of the proof of Lemma B (l. 212-213: "gamma is constant on a rotation orbit because F commutes with rotations") and l. 218-219 ("rotation symmetry gives S = A"). | [proved] (as part of Lemma B) | `VERIFICATION_ring_size.md` l. 334-342: Lemma B correct; "Theorem A then puts S inside A and rotation symmetry gives S = A". | Made a numbered lemma. The one-line reason of the source is written out (sigma maps cycles to cycles, preserves resistances, paths and in-trees). Stated for the rotation only. For the complement, Lemma 43:lem:Z proves what it needs in place, as its source does. |
| Lemma 2.5 | `lem:reroot` | `report_ring_size.md`, Section 4, paragraph "Re-rooting", l. 173-176. | [proved] | `VERIFICATION_ring_size.md` l. 334-335: "correct are the re-rooting statement, Lemma 1, Lemma 2, Theorem A including gamma_min = m - 1 and the k* consequence"; sweep without counterexample (l. 344-345). | Root R -> B (R is the path resistance in the paper). |
| Lemma 2.6 | `lem:closure` | `report_ring_size.md`, Section 4, Lemma 1 (closure), l. 178-179. | [proved] | as for Lemma 2.5 (`VERIFICATION_ring_size.md` l. 334-336, 344-345). | S -> calligraphic S. |
| Lemma 2.7 | `lem:inclosed` | `report_ring_size.md`, Section 4, Lemma 2, l. 181-191. | [proved] | `VERIFICATION_ring_size.md` l. 334-336 (correct). `VERIFICATION_43_142.md`, finding B4 (wording): "a closed class K is reachable from every node" must read "some closed class is reachable from every node"; the header of that file says B4 is not applied in the report (the file belongs to v0.3). | The corrected reading of finding B4 is used: "Some closed class K is reachable from C". This is the one place where the paper departs from the wording of a source because of a recorded finding; the source file is not changed. Nodes D_0..D_k -> C_0..C_k; the edge e* = (E -> X) -> (D -> D') (E and X have other meanings in the paper); "simple path" -> "path without repeated node". |
| Theorem 2.8 | `thm:A` | `report_ring_size.md`, Section 4, Theorem A, l. 193-199. | [proved] | `VERIFICATION_ring_size.md` l. 334-336 (correct, "including gamma_min = m - 1 and the k* consequence"); findings A20, A21 (attribution, provisional on the primary texts). | The third sentence of the source's statement ("Hence k* = 0 iff the selected closed classes jointly contain all eight codes") is not in the theorem; its special case for a unique closed class stands as a sentence after the proof, with Lemma 2.2. The attribution paragraph follows `report_ring_size.md` l. 163-171. |
| Theorem 3.1 | `thm:main` | Parts (a), (b), (c) are the theorems 154:thm:main, 43:thm:main, 94:thm:main of the paper (rows below). | - | see the three rows | Statement of the three results in one theorem, with the ranges of each part as in its section. (c) is written as two implications because the two directions have different ranges. |
| Lemma 3.2 | `154:lem:local` | P154 Lemma 1, l. 58-61 | [proved] | V-D2 l. 478-479: "the formula of Lemma 1" tested n = 3..16. R-5.7 (ii): no error found. | The rule is introduced by its table (f = 1 on 001, 011, 100, 111) instead of "bit (4a+2b+c) of 154" (NOTATION forbids the number of a code); the proof compares the eight values with that table instead of with the binary digits of 154. |
| Lemma 3.3 | `154:lem:rule90` | P154 Lemma 2, l. 63-69 | [proved] | V-D2: read; no separate test named for this lemma in D2. R-5.7 (ii): no error found. | "rule 90, L = sigma + sigma^(-1)" moved to the opening paragraph; site -> cell. |
| Lemma 3.4 | `154:lem:nilpotent` | P154 Lemma 3, l. 71-80 | [proved] | V-9426 l. 104: "correct". V-D2: read. R-5.7 (ii): no error found. | Exponent 2^j -> 2^s (j is a cell in the paper); e_i -> e_j. |
| Lemma 3.5 | `154:lem:invariant` | P154 Lemma 4, l. 84-91 | [proved] | V-D2 l. 480: "F(M) lies in M ... at every even n" (n <= 16). R-5.7 (ii): no error found. | site -> cell. |
| Lemma 3.6 | `154:lem:collisions` | P154 Lemma 5, l. 93-113 | [proved] | V-D2 l. 477-480: the lead "re-derived the four local cases of Lemma 5"; "all pairs of states with equal image (257 pairs at n = 16) are of the three kinds of Lemma 5". R-5.7 (ii): no error found. | x' -> y; (*) -> equation (1) of the section; site -> cell. |
| Lemma 3.7 | `154:lem:periodic` | P154 Lemma 6, l. 120-128 | [proved] | V-D2 l. 480-481: "every state of M is periodic at every even n; at n = 4, 8, 16 the periodic states are M and 0". R-5.7 (ii): no error found. | The count (2^(n/2) - 1)^2 + 1 is left out (Section 6); "periodic states of rule 90" -> "of L"; F^j(x) = x -> F^t(x) = x. |
| Lemma 3.8 | `154:lem:moves` | P154 Lemma 7 (a), (c), l. 130-141 | [proved] | V-D2: read; "symmetry of the edges between cycles in M, connectivity inside M" are tests of P154's own Section 5 (l. 226-228), not of the lead. R-5.7 (ii): no error found. | Part (b) of the source is left out (not used by the theorems); source (c) is (b) of the paper. Flipped cell i -> j. Proof of (a) uses the last sentence of `lem:edge` instead of two applications of Lemma 0. 1^n -> \one. |
| Theorem 3.9 | `154:thm:pow2` | P154 Theorem 1 (a)-(f), l. 145-183 | [proved] | V-D2 l. 453-455 (statement), l. 480-484: at n = 4, 8, 16 "{0} has no out-edge, every cycle reaches {0}, and the G1 distance never exceeds the bound of Theorem 1"; "The sealed sample shows the potentials of Theorem 1(e) at n = 8 and 16". R-5.7 (ii): potentials from the definitions at n = 4, 8; no error found. | Codes as words: k_0 -> k_000, "c = 1..7" -> "the seven codes v != 000"; S = {{0}}; G1 -> G_1; "enters/ends in" -> "ends on"; (b) is argued from the statement of `lem:edge` (orbit of 0 + e_j) instead of from the form of a path of resistance 1; the reference for k_000 = 0 is Lemma 2.2 (`lem:kzero`; Part C, item 2). |
| Theorem 3.10 | `154:thm:other` | P154 Theorem 2, l. 194-211 | [proved] | V-D2 l. 456 (statement), l. 482-484: "G1 is strongly connected at n = 6, 10, 12, 14"; "gamma = m - 1 for all cycles at n = 20 and 21" (sealed sample). R-5.7 (ii): potentials at n = 5, 6, 10; no error found. | "k_v = 0 for all eight codes v" moved from the last line of the source's proof into the statement; "The cube graph is connected" -> "Any two states are joined by a sequence of single flips"; states written as words 0^(n-2)11 etc. in \code; the reference for the last line is Lemma 2.2 (`lem:kzero`; Part C, item 2). |
| Theorem 3.11 | `154:thm:main` | P154 Corollary, l. 213-214, with the values of k_v from Theorem 1(f) (l. 152) and the last line of the proof of Theorem 2 (l. 211) | [proved] | V-D2 l. 457: "k* = 1 iff n is a power of two (n >= 4), for all n >= 3". R-5.7 l. 558-559. No separate check beyond those of the two theorems. | "The selected set is {0}" -> S = {{0}} (set of cycles); the values of k_v are added to the statement from the two theorems. Ranges as in the source: every n >= 3; "power of two (n >= 4)". |
| Lemma 3.12 | `43:lem:R` | Section 1, form (R); rule tables 44-45, form 47-52 | [proved: compare with the eight table entries] | V line 50: "Section 1: (R), D1 to D3, isolated/interior via P and Q, G1 = {V = 1}: confirmed", hand check "all eight table entries", own test n = 3..20 | made a numbered lemma; the two rule tables are printed as a table of values; codes as words, not numbers |
| Lemma 3.13 | `43:lem:wall` | Lemma 1; statement 143-148, proof 150-161 | [proved] | V line 51: confirmed with remarks (B3). B3 (V 91-93) is wording: the two constants 1 were dropped without comment. Applied in P line 159. Own test n = 3..20, all states | 1 - d written as 1 + d (sums mod 2, as in the proof of P); "rule 226", "rule 184" written as the local maps g_226, g_184 |
| Lemma 3.14 | `43:lem:cons` | Lemma 2 (163-166) and Lemma 5 (228-233), merged | [proved], [proved] | V lines 52, 55: both confirmed; n = 3..20 | merged into one lemma with parts (a), (b); "F C = C F" written F(cpl x) = cpl F(x); the parity statement (D2, line 74) is in the definition paragraph and recalled in (b) |
| Lemma 3.15 | `43:lem:flip` | Lemma 6, 235-237 | [proved] | V line 56: confirmed; all (state, cell), n = 3..20 | (D3) is equation (43:eq:flip) |
| Lemma 3.16 | `43:lem:pairs` | Lemma 3; statement 168-184, proof 186-207 | [proved] | V line 53: confirmed; hand check of the four bracket combinations for each equivalence, of n = 3 (cells i-1 and i+2 coincide), of P(rho d) = -P(d) - 1; n = 3..20 | A(d), A'(d) renamed N(d), N'(d) (the letter A is reserved for rule 94) |
| Lemma 3.17 | `43:lem:pww` | Lemma 4; statement 209-213, proof 215-226 | [proved] | V line 54: confirmed; c in {1..n}, c = n included; reflection; n = 3..20 | period T renamed t_0; the number c renamed g; the four implications of the display 212-213 written as one sentence |
| Lemma 3.18 | `43:lem:per` | Lemma 7; statement 239-252, proof 254-268 | [proved] | V line 57: confirmed; four formulas re-derived; (c) for r of either parity; n = 3..20 | "C sigma x" written cpl(sigma x); exponent r renamed s (r is the resistance in the paper); in (c) "F^t u = C^t sigma^t u" spelled out by the parity of t |
| Lemma 3.19 | `43:lem:half` | Lemma 8; statement 282-284, proof 286-290 | [proved] | V line 59: confirmed, n = 4 included; n = 3..20 | x0 renamed \hat x; the sentence "More generally, for even n ..." is put first; "they contain only the codes 001, 011, 110, 100" moved from the proof (P 289-290) into the statement, because Corollary 43:cor:div cites it |
| Theorem 3.20 | `43:thm:crystal` | Theorem 1; statement 104-111, proofs 294-311 | [proved] | V line 60: confirmed; n = 4: w in {0, 2, 4}; n = 4..20 with 4 dividing n | "r(X) >= 2" written "V(X, C') >= 2 for every cycle C' != X" (notation sheet); "returns to X" written "ends on X"; the "Consequently" sentence is item (3) |
| Corollary 3.21 | `43:cor:div` | Corollary 1 (123-124, proof 352-353) and Corollary 2 (126-127, proof 355-366), merged | [proved, given Theorem A] both | V lines 63-64: "confirmed (given Theorem A)", Corollary 2 also "and the k_c formula"; "without Theorem A confirmed by computation for n = 4, 8, 12"; y, y' and their codes checked at n = 4 | merged; k_c -> k_v with code words; S -> \Sel; D_c -> \Dc{v}; the definition of k_c is not repeated (prop:order of Section 2 is cited for "k_v = 0 iff v occurs in a state of a selected cycle"); the description of y, y' is written as lists of cell values |
| Proposition 3.22 | `43:prop:heal` | Proposition 2; statement 113-118, proof 313-332 | [proved] | V line 61: confirmed; "at n = 4 the window j-2..j+1 is the whole ring and t* = n/2 - 2 = 0, checked"; n = 4..20, all 4n flips | A, A' -> N, N'; "(For n = 4, n/2 - 1 = 1)" appears in the proof only |
| Lemma 3.23 | `43:lem:levels` | Lemma 9; statement 377-381, proof 383-390; setting 98-100, 373-375 | [proved] | V line 65: confirmed; bounds 2 <= w- < n/2 < w+ <= n-1 checked for n = 5, 6, 7 and each residue class; n = 5..19 | eps renamed \eta (\eps is taken in the paper); (b) "lower -> lower or upper; likewise for the upper level" written "a flip of a state of a cycle of K leads to a cycle of K" |
| Lemma 3.24 | `43:lem:slides` | Lemma 10; statement 392-400, proof 402-415 | [proved] | V line 66: confirmed; boundary cases w = 2 in (a), n - w >= 1 and 2w - n >= 1 in (b); procedures executed n = 3..20 | runs R_k renamed I_k and lengths r_k renamed \lambda_k (R, r are resistances in the paper); the first statement is proved by citing the last sentence of lem:edge, which is the argument of P 402-403 |
| Lemma 3.25 | `43:lem:Z` | Lemma 11; statement 417-422, proof 424-433 | [proved] | V line 67: confirmed; "The case Z = C Z occurs (rule 43, n odd ...) and is covered by the statement"; n = 5..19 | z0 -> z; y_s -> y^{(s)}; eps -> \eta; C Z -> cpl Z |
| Theorem 3.26 | `43:thm:levels` | Theorem 2; statement 129-131, proof 435-452 | [proved] | V line 68: confirmed; Steps 1 to 3; n = 5, 6, 7 written out; n = 3 and n = 5..19 by computation | x1 -> z^+; Z+ -> Z^+; D+ -> D^+; Z'+ -> Z''; K0 -> K_0; exponent r -> s |
| Corollary 3.27 | `43:cor:ndiv` | Corollary 3; statement 133-134, proof 454-458 | [proved, given Theorem A] | V line 69: "confirmed (given Theorem A); without Theorem A confirmed by computation for n = 5, 6, 7, 9, 10, 11, 13, 14"; codes of z0 also for w- = 2 | k_c -> k_v; S -> \Sel; "on a state" -> "in a state" |
| Theorem 3.28 | `43:thm:main` | Corollary 4; statement 136-137, proof 460 | [proved, given Theorem A] | V line 70: "confirmed (given Theorem A); without Theorem A confirmed by computation for n = 4..14" | called Theorem (task); added the sentence "In particular k* = 1 iff 4 divides n", which is the same statement because k* is 0 or 1 in the two cases |
| Lemma 3.29 | `94:lem:freeze` | P94 Lemma 1 (75-80), Corollary 1a (82-83), Corollary 1b (85-87) | [proved] each | V9426 line 85: re-checked, correct. VRS D1 436-437 (lead's test). REP 527-531 (second read). | three source statements merged into one lemma; W -> Fz; "by induction the same holds for F^t" moved into (i) |
| Lemma 3.30 | `94:lem:block` | P94 Lemma 2 (89-97) | [proved] | V9426 line 85; VRS D1 436-437; REP 527-531 | W -> Fz; 1^n -> \one |
| Lemma 3.31 | `94:lem:growth` | P94 Lemma 3 (99-129) and Corollary 3 (131-135) | [proved] each | V9426 line 85 (Lemma 3, Corollary 3: correct); VRS D1 437-438; REP 527-531 | Lemma 3 and Corollary 3 merged; the first "more precisely" bullet of Lemma 3 (W(y) contains W(x) and j) is not in the statement, only in the proof; the second bullet (x = 0) is kept |
| Lemma 3.32 | `94:lem:crystal` | P94 Lemma 6 (171-190); second sentence = proof part (b), lines 182-187, as used in Corollary 2 (229-233) | [proved] | **No independent verification of this statement is recorded in the repository** (V9426 line 259 excludes it). Inside the producing session: VRS D1 436-439 (lead read every step; Lemma 6 on 627 flips, n = 6..60). REP 527-531: second read of PROOF_94.md "step by step ... found no error (as reported by the author)". | the orbit y, Fy, F^2 y of the flip of part (b) is moved from the proof into the statement (the theorem needs it); tuples written as words |
| Lemma 3.33 | `94:lem:windows` | C94 Lemma 7 (98-110) | [proved] | V9426 70-72: "every step correct"; test L7ab (137); part (c) is exercised by test T1 (138) | w -> \ell; phi of width \\|I\\| written \varphi_{\\|I\\|} |
| Lemma 3.34 | `94:lem:cut` | C94 Lemma W (112-121) | [proved] | V9426 70-72; test LW (142) | w -> \ell |
| Lemma 3.35 | `94:lem:live` | C94 Lemma 8 (123-184) | [proved] | V9426 70-72: "In Lemma 8 the cases (1) to (7) were followed for an arbitrary orbit state, including the induction on m with c+ and the final condition 3 \\| w + 1. Nothing found."; test L8, w = 1..22 (136) | w -> \ell; A_w, B_w -> \alpha_\ell, \beta_\ell; infinite words A, B with letters A(i), B(i) -> \alpha, \beta with \alpha(i), \beta(i); "state" of the orbit -> "(padded) word"; runs R_1..R_r -> J_1..J_r; induction index m -> d; c+ -> c^{+} |
| Lemma 3.36 | `94:lem:empty` | C94 Lemma 9 (186-202) | [proved] | V9426 70-72 ("including the GF(2)[S] count ... and D_0(v) != D_1(v')"); test L9n (140) | D_p(v) -> \Delta_p(v); shift S -> \tau (S is the selected set in the paper); V_per -> P_h; 0 -> \zero, 1^n -> \one |
| Lemma 3.37 | `94:lem:refreeze` | C94 Lemma 10 (204-228) | [proved] | V9426 73-74: "correct apart from C2"; C2 (line 56) is corrected in C94 lines 226-227 and the correction is in the fragment; test L10 (141) | name "reversible freezing" -> "freezing flips between periodic states"; letters as in Lemma live |
| Lemma 3.38 (a) | `94:lem:swap` | C94 Lemma 11 (230-237). It contains P94 Lemma 4 (137-154): same conclusion {x} -> C2 -> {x'}, hypothesis n >= 5 instead of "at least three blocks" | [proved] (both) | C94 Lemma 11: V9426 75-76 ("recomputed by hand. Correct."), test L11 (143). P94 Lemma 4: not independently verified (V9426 259); VRS D1 438 | C2 -> D (cycle letters of the paper); tuples as words |
| Lemma 3.38 (b) | `94:lem:swap` | sorting argument: P94 proof of Theorem 1, stage 2, lines 205-210; C94 proof of Lemma 14 (i), lines 259-261 ("The swaps are edges in both directions") | part of [proved] statements, not a numbered statement in either source | as for Theorem 1 of P94 and Lemma 14 of C94 (rows below) | **numbered sub-statement made by taking an argument out of two proofs**; X_c -> X (statement), X_q (proof of Lemma component); positions k < k' -> i < i'; linear word w kept (w is no longer the window width) |
| Lemma 3.39 | `94:lem:merge` | C94 Lemma 12 (239-242) = P94 Lemma 5 (156-169) | [proved] (both) | C94 Lemma 12: V9426 75-76, test L12 (144). P94 Lemma 5: VRS D1 438-441 | statement in the form of P94 ("x'' is a block word", edge) with the clause "the next block starts at p+6" of C94 |
| Lemma 3.40 | `94:lem:split` | C94 Lemma 13 (244-253) | [proved] | V9426 75-76 ("including the five steps 00100 -> ... -> 01010"), test L13 (145) | C -> D |
| Lemma 3.41 | `94:lem:component` | C94 Lemma 14 (255-270) | [proved] | V9426 77-78 ("(i) sorting, X_c ~ X_(c+3), gcd(3, n) = 1; (ii) ...; (iii) b = 0. Correct."), test T2 (148) | X_c -> X_q; "class (a, b)" given one defining sentence |
| Lemma 3.42 | `94:lem:000` | C94 Lemma 15 (272-286) | [proved] | V9426 79-80 ("Lemma 15 (C5 only)"; orbit at n = 8 recomputed by hand); C5 (line 59) corrected in C94 275-277; test L15 (146) | A_2, B_5 -> \alpha_2, \beta_5 |
| Theorem 3.43 (i), closed classes and paths | `94:thm:main` | P94 Theorem 1 (57-63), proof 194-218 | [proved] | **No independent verification of the proof is recorded in the repository** (V9426 259). VRS D1 436-441 (lead; closed classes n = 6, 9, 12, 15). REP 527-531 (second read; closed classes n = 6..21). V9426 203-209: closed classes [1, 1, 1] recomputed at n = 6, 9, 12 (after the verification of the paper) `VERIFICATION_paper.md`: proof read line by line; potentials, selected set and k_v from the definitions at n = 6, 9, 12, 15, 18, 21 agree. | stage 2 uses `94:lem:swap` (b) instead of Lemma 4 of P94 plus the inversion count (same steps, see section 9) |
| Theorem 3.43 (i), S = A | `94:thm:main` | P94 Corollary 1 (65), proof 222-224 | [proved, given Theorem A] | V9426 203-209: S computed from the definitions at n = 6, 9, 12 agrees. Otherwise as the previous row (after the verification of the paper) `VERIFICATION_paper.md`: proof read line by line; potentials, selected set and k_v from the definitions at n = 6, 9, 12, 15, 18, 21 agree. | "resistances are invariant under rotation" -> `lem:sym`; Theorem A -> `thm:A` |
| Theorem 3.43 (i), k_v, k* = 1 | `94:thm:main` | P94 Corollary 2 (67-68), proof 226-233 | [proved, given Theorem A] | V9426 26-28, 203-209: k_c and k* computed from the definitions at n = 6, 9, 12 agree. Otherwise as above (after the verification of the paper) `VERIFICATION_paper.md`: proof read line by line; potentials, selected set and k_v from the definitions at n = 6, 9, 12, 15, 18, 21 agree. | codes 3, 5, 6 -> 011, 101, 110; 0, 1, 2, 4, 7 -> 000, 001, 010, 100, 111; D_c -> \Dc{v}; definition of k_c -> `prop:order` |
| Theorem 3.43 (ii), K | `94:thm:main` | C94 Theorem 2 (a), (b), (c), (d) (81-87), proof 313-327 | [proved] | V9426 81: "Theorem 2 (a) to (d) ... correct"; test T2 (148), n up to 20 | BW -> K from the start (the source sets K := BW in line 319) |
| Theorem 3.43 (ii), S = K, gamma_min, k_v, k* = 0 | `94:thm:main` | C94 Corollary 1 (89-90), proof 352-355 | [proved, given Theorem A] | V9426 81 ("Corollary 1: correct"); 202-208: potentials from the definitions at n = 5, 7, 8, 10, 11 agree | as above |
| Remark 3.44 | `94:rem:small` | P94 247-248 (n = 3 excluded, not examined); C94 356-357, 368-371 (n = 3 not covered; n = 4 [computed]); VRS A10, 212-213 and REP 330-331 (n = 3: one flip leaves the crystal, computed) | not a theorem; [computed for n = 4]; n = 3 computed | n = 4: V9426 test T2 includes n = 4 (line 148) | computed facts written as `\DATA` |
| Definition 5.1 | `26:def` | S section 1, L54-68 (moving frame L54-56, c L57-58, groups and sources L59-61, domain states L62-67, carrier words L68); "contained in E ∪ O" L48-49 | none (definitions) | V L89-90: "the definitions of c, groups, sources, domain states, carrier words. Correct." | c(x) -> chi(x). Added: the name "domain cycle" (a cycle that consists of domain states); the source uses the term (L86, L94, L184) without a definition; it rests on L129-131. Added: "a cycle contains a code if one of its states does" (the source's usage, e.g. L74, L95). "distance d = s' - s" written into the definition (source: L63-64). |
| Lemma 5.2 | `26:lem:frame` | S Lemma 1, statement L102-106, proof L108-109 | [proved] | V L91 (hand check, "all eight codes": correct); test M1, V L156 (n = 3..20, 0 violations). No finding. | u(j) -> u_j; U(u)(j) -> (Uu)_j. Range: the source has "every n >= 3"; the fragment states it inside the section's standing assumption (n even, n >= 4), i.e. for fewer n. The word "attacker" is introduced in the statement (the source uses it from L136 on without introducing it). |
| Lemma 5.3 | `26:lem:chi` | S Lemma 2, statement L111-112, proof L114-122; "constant on every cycle": S Theorem 1, L72, proof L209 (also row L14) | [proved] | V L91 ("the sets N(p), order and parity of the ones of u'; the flip remark": correct); tests M2, M2f, V L157-158 (even n = 4..20, 0 violations). No finding. | c -> chi; u'(p) -> u'_p. The sentence "chi is constant on every cycle" is moved from Theorem 1 of the source into this lemma. |
| Lemma 5.4 | `26:lem:domain` | S Lemma 3, statement L124-131, proof L133-145 | [proved] | V L91-92 ("(a), (b) (all cell types of a domain, with d >= 3 used where stated) and (c) (apart from C1)": correct). Finding C1 (V L55): the first sentence of (c) was false for F in the verified version; corrected in S (L129-131 now has the form the verification proposes; checked). Tests M3a, M3b, M3c, M3F, V L159-162 (even n = 4..18, 0 violations). | free-cell values c_k -> z_k (the letter c is not free in the paper); GF(2)^((d-1)/2) -> "{0,1}^((d-1)/2) over the field with two elements" (no \mathbb); "contains no 111" -> "does not contain the code 111"; "Flipping a free cell" -> "The flip of a free cell". |
| Lemma 5.5 | `26:lem:singleton` | S Lemma 5, statement L159-160, proof L162-164 | [proved] | V L93 (correct); test M5, V L163 (even n = 4..18, 0 violations). No finding. | c -> chi. |
| Lemma 5.6 | `26:lem:parity` | S Lemma 6, statement L166-169, proof L171-173, which refers to P154 Lemma 3 (P154 L71-75); the step F(E) in O is written out in P154 Lemma 2, L63-69 | [proved] (S); P154 Lemmas 2, 3: [proved] | V L93 (Lemma 6: correct); V L104: "Cited results of P154 used by C26 (Lemma 3, Lemma Q1, the conventions of Section 1): correct."; test M6, V L165. No finding. An independent verification of P154 as a whole was not looked up by this track. | "x in E or O" -> "x in E ∪ O"; 0 -> \zero. The algebraic step, which S gives in one line with "(as in P154, Lemma 3)", is written with the wording of P154 L74-75. See section 4 (credit) and section 8, Lemma parity, steps 2 to 4. |
| Theorem 5.7 (a) | `26:thm:main` | S Theorem 2, statement L77-79 (and row L16), proof L214-222 | [proved] | V L95 ("Theorem 2 (both cases, the induction)": correct); tests T2, T2ch, V L170, L173. No finding. | Statement restricted to what the task names (n = 2^k: every cycle other than {0} has a directed path to {0}). The source's statement for every even n >= 4 (path to a cycle contained in E ∪ O) is kept inside the proof, which is written for every even n as in the source. Not stated: the clause of the source on the number of drops of c ("c drops at most c(C)/2 times, ...", L78-79). c -> chi. |
| Theorem 5.7 (b) | `26:thm:main` | S Theorem 3(a), L82, proof L224 | [proved] ("Theorem A is not needed", L17) | V L95-96 (Theorem 3 (a) to (d): correct); test T3ab, V L171; potentials from the definitions at n = 4, 8 for every root (V L217-220) and at n = 16 for 16 of 552 roots (V L222); V L256: not checked for the other 536 roots at n = 16. No finding. | re-lettered: source 3(a) -> paper (b). |
| Theorem 5.7 (c) | `26:thm:main` | S Theorem 3(b), L83, proof L225 | [proved] | as (b) | re-lettered: source 3(b) -> paper (c). |
| Theorem 5.7 (d) | `26:thm:main` | S Theorem 3(c), L84-85, proof L226-232 | [proved] | as (b); V L95-96 names "the in-tree of weight m in (c)" as checked | re-lettered: source 3(c) -> paper (d); wording of the statement as in the source (S -> \Sel, G1 -> \Gone, 0 -> \zero). Theorem 3(d) of the source is NOT part of the theorem; (update) it is Lemma B.5 of Appendix B. |
| Proposition 5.8 | `26:prop:indices` | S Theorem 4, statement L88-91 (rows L18-20). Proof (update): Appendix B, "Proof of Proposition 5.8" = S section 5, L245-267: the formula for k_c L245-249, (a) L251-254, (b) L256-260, (c) L262-267 | [proved] | V L96-97 ("Theorem 4 (a), (b), (c) (the sources 0, 5, 8, ..., n - 3 of 10100(100)^q, q odd)": correct); test T34ch, V L174; k_c from the definitions at n = 8 and n = 16 (V L212, L222). No finding. Not excluded by V. | codes c = 0..7 -> code words; k_c -> k_v, k_7 -> k_{111}; k_0 -> k_{000}; "c = 1, ..., 6" -> the six words. (update) In the proof: D_c -> \Dc{v}; "k_1 = k_2 = k_4 = k_5 = 1" -> "k_v = 1 for v in {001, 010, 100, 101}"; "for c = 3, 6" -> "for v in {011, 110}"; Theorem 3(c) -> Theorem 5.7(d); Theorem 3(d) -> Lemma B.5; Lemma 4, 6, 7, 8 -> Lemma B.1, 5.6, B.3, B.4; The sentence after the statement that named the source's Lemmas 4, 7, 8, Theorem 3(d) and Theorem 1 is replaced by "(Proof in Appendix B.)". |
| Proposition 5.9 | `26:prop:even` | Statements before "Consequently": S Theorem 5, L93-95. Last sentence: S Corollary 5, L97-98. Proof (update): Appendix B, "Proof of Proposition 5.9" = S section 6: first paragraph L276-280, "Domain cycles" L281-292, "Outside K" L293, "Codes" L294-295, Corollary 5 L297-298 | Theorem 5: [proved]; Corollary 5: [proved, given Theorem A] | V L97-98 ("Theorem 5 (reduction to two domains, L >= 2^(e+1) + 1, y in the image of (1 + S)^(2^e)), Corollary 5: correct"); tests T5 (V L172) and T5ch (V L175), even n <= 20; potentials from the definitions, n = 6..14, agree (V L28, L211-215). Theorem A itself: "used as given", not re-proved by V (V L106-108, L257); in the paper it is Theorem 2.8, whose verdict is in its own row. Not excluded by V. | k_c = 0 for c = 0..6 -> k_v = 0 for every code v != 111; "Theorem A" -> `thm:A`; the step "k_c = 0 iff a state of a selected cycle contains c" -> `lem:kzero`. (update) In the proof: R90 -> calligraphic R (R is a resistance in the paper); the domain lengths L_1, L_2, L -> d_1, d_2, d (L is the map of rule 90 in the paper); the shift S -> \Sigma = sigma^2 (S is the selected set); Theorem 2 -> Lemma B.6; Lemma 9 -> Lemma B.7; Theorem 1 -> Lemma B.2; Lemma 8 -> Lemma B.4. The proof of Corollary 5 is the paragraph "The last sentence of the proposition"; nothing is added to its two clauses. |
| Lemma B.1 (update) | `26:lem:ancestors` | S Lemma 4, statement L147-149, proof L151-157 | [proved] | V L92-93 ("Lemma 4 (induction, the case p = j + 1)": correct); test M4, V L164 (even n = 4..16, 223330 cases, 0 violations). No finding. Not excluded by V. | u(j) -> u_j; U^r(u) -> U^r u; "Let n be even" is the standing assumption of the appendix; Lemma 1 -> Lemma 5.2; Lemma 3(a) -> Lemma 5.4(a); "the block 111" -> "the code 111"; last sentence: "the F-orbit of every state ... contains 111" -> "a state of its orbit under F contains 111". |
| Lemma B.2 (update) | `26:lem:kinds` | S Theorem 1, statement L72-75 (in the wording after finding C3), proof L209-212 | [proved] | V L95 ("Theorem 1 (C3 only)": correct; C3, V L57, is a wording point, applied in S L72-75); tests M5 of S and T1 of V (V L167, even n = 4..20, 0 violations). Not excluded by V. | Called a lemma. c -> chi. The first sentence of the source's statement ("c is constant on every cycle") is Lemma 5.3 of the paper and is not repeated; its last sentence ("F permutes the domain states, and no domain state contains 111") is Lemma 5.4(c) and is not repeated. The labels "kind (i), (ii), (iii)" are dropped. Added as a sentence of the statement, from the source's proof (L210-212: "the whole cycle lies in M ... If every state of the cycle is a domain state ... If not ... the cycle contains 111") and from the way Lemma 8 and Theorem 5 of the source cite Theorem 1 (L193, L293): "Hence every cycle is contained in E ∪ O, or is a domain cycle, or contains 111; for n = 2^k the only cycle contained in E ∪ O is {0}". No step is added; the sentence states for cycles what the proof shows. The proof cites Lemma 5.6 for the states with chi = 0 and for n = 2^k (citation added). |
| Lemma B.3 (update) | `26:lem:carrier` | S Lemma 7, statement L175-176, proof L178-182 | [proved] | V L93 ("Lemma 7 (both image steps block by block)": correct); test M7, V L166 (n = 5..31, 1444 cases, 0 violations). No finding. Not excluded by V. | "(n = 5p + 3q)" is left out and "if p >= 1" is written "if w is a carrier word" (Definition 5.1: at least one block 11100); the images are written with \code. |
| Lemma B.4 (update) | `26:lem:codes` | S Lemma 8, statement L184-185, proof L187-195 | [proved] | V L93-94 ("Lemma 8 (both values of c_1 and c_r; the run argument at 2^k)": correct); test L8 of V, V L168 (even n = 4..20, 0 violations). No finding. Not excluded by V. | Title "codes 011 and 110" -> "codes on the cycles". Free cells c_k -> z_k (as in Lemma 5.4); 1^n -> \one; Lemma 3(b) -> Lemma 5.4(b); Lemma 6 -> Lemma 5.6; Theorem 1 -> Lemma B.2; "(codes are invariant under rotation)" refers to Definition 5.1. |
| Lemma B.5 (update) | `26:lem:domaingamma` | S Theorem 3(d), statement L86, proof L233-241 | [proved] | V L95-96 ("Theorem 3 (a) to (d) (in particular ... the intermediate states of (d) for even and odd i)": correct); test T34ch, V L174 (n = 8..1024). No finding. Not excluded by V. | Made a lemma of its own (Theorem 5.7 of the paper has the parts (a) to (c) of the source's Theorem 3 and its Theorem 2). "(a)" -> Theorem 5.7(b); "(c)" -> Theorem 5.7(d); Lemma 3 -> Lemma 5.4(c); "equal or G1-adjacent cycles" -> "equal cycles or cycles joined by an edge of G_1 (Lemma 2.3)". |
| Lemma B.6 (update) | `26:lem:topar` | S Theorem 2, statement L77-79 (first sentence), proof L214-222 | [proved] | V L95 ("Theorem 2 (both cases, the induction)": correct); tests T2 and T2ch, V L170, L173. No finding. Not excluded by V. | The paper has the proof of S Theorem 2 inside the proof of Theorem 5.7(a), written there for every even n >= 4; the lemma states its conclusion for even n and refers to that proof. The second half of the source's statement (the number of drops of c) is not taken over. |
| Lemma B.7 (update) | `26:lem:oneparity` | S Lemma 9, statement L197-198, proof L200-205 | [proved] | V L94 ("Lemma 9 (the projection pi = F^T)": correct); test L9, V L169 (even n = 4..20, 0 violations). No finding. Not excluded by V. | P -> P_E (P(d) and P_h have other meanings in Section 3); pi -> theta (pi_eps is the stationary law); "is its G1 successor" -> "G_1 has an edge from the cycle of x to it (Lemma 2.3)"; Lemma 6 -> Lemma 5.6. |
| Proposition A.1 | `94:prop:periodic` | `proofs_94_26/PROOF_94_converse.md`, Theorem 1 (l. 73-79), proof l. 307-311 | [proved] | `VERIFICATION_94_26.md` l. 70-72; tests T1, T1p6 (l. 138-139), n = 3..20 (row "optional block" of `trace/trace_94.md`) | Called a proposition and placed at the end of Appendix A; notation as in Lemmas 94:lem:empty and 94:lem:live. The other two statements of the sub-session's optional block (basin of the zero state; Proposition 3 of the source) were not taken into the paper. |

Statements of the paper that have no proof in the paper: Proposition 2.1 (quoted from the note v0.2). (update)
Propositions `26:prop:indices` and `26:prop:even`, which were without proof in the PDF of commit 72cc2ad, are proved
in Appendix B. The verification `VERIFICATION_94_26.md` excluded no statement of Section 5 or of Appendix B; what it
did not check is listed in its section 5 (V L252-266) and concerns, for rule 26: the row n = 22 of the source's
Table 2 apart from one claim, the potentials at n = 16 for 536 of the 552 roots, Theorem A (used as given), and the
literature and process statements of the source. "Status of the proofs" in the paper says that Theorem A was not
re-proved by that verification.

Statements of the sources that the paper does not contain: Lemma B, Lemma Z, Lemma H, Lemma P of
`report_ring_size.md`; Proposition 3 (entry cost) and the paragraph "Description of the cycles" of
`PROOF_43_142.md`; Lemma 7(b) and the counts of Lemma 6 of `PROOF_154.md`, and its Section 7 (rules 122, 26);
Lemma 16 and Proposition 3 of `PROOF_94_converse.md` (quoted in Section 6.2 without proof); gamma_min for rule 94 at
3 | n (not stated in `PROOF_94.md`). (update) Of `PROOF_26.md` the paper now contains every lemma and theorem; not
taken over are the second half of the statement of its Theorem 2 (the number of drops of c) and its sections 7
(scope) and 8 (computations), which the paragraph "Computed values and the open case" quotes in part.

## Part B. Every reference: how it was seen

"Read" means that the text itself was opened and read in a session; knowledge from an abstract or from search
excerpts is named as such. The rows are taken from `trace/trace_refs.md`, Section 1, which also says where each
bibliographic field comes from (always a repository document; nothing was completed from memory, which is why some
entries have a family name only or lack pages). No reference was opened in the session that assembled the paper:
the sandbox had no network access to the literature (only package registries were reachable).

| key in `refs.bib` | how seen | repository lines that say so | missing fields, remarks |
|---|---|---|---|
| `BagnoliBaiaMatteuzzi2025` | read in full (arXiv v2, 30 April 2025, 16 pp.) by the literature session of v0.2, by the verification of v0.2 and by the ring-size study session; read in part (Table 2 and surrounding text) by the ring-size verification | `literature.md`:60, `VERIFICATION_v02.md`:70, `literature_ring_size.md`:109, `literature_ring_size.md`:110, `verify_ring_size/literature/literature_check.md`:41 | none |
| `BhattacharjeeDas2019` | read in part by the ring-size verification (abstract, Example 2, Table 3 row lists, theorem statements by keyword scan; text extraction); not read by the study | `verify_ring_size/literature/literature_check.md`:42, `verify_ring_size/literature/literature_check.md`:157, `literature_ring_size.md`:15 | none |
| `Boccara1993` | not obtained by any session; known through the credit in Fuks2005 and Fuks2005b (both print 1992); date and DOI seen on the publisher page by the verification | `literature_addendum.md`:257, `proofs_43_142/PROOF_43_142.md`:757, `literature_addendum.md`:304, `VERIFICATION_43_142.md`:187, `VERIFICATION_43_142.md`:188, `verify_43_142/literature/lit_check_43_142.md`:9 | (update) given name Nino: `literature_addendum.md`, "Bibliographic data seen on 20 November 2026" (result page of a web search, not the paper) |
| `Ellison2000` | read in part. Study session: author working paper of January 1999 (45 pp.): Def. 1, Sects. 2.2, 3.1-3.2, 4.1-4.2, 6.3. Ring-size verification: published version, journal pp. 17, 20, 22-26, 28-31, 36-39 (15 of 29), from page images; appendix lemmas not read | `literature_ring_size.md`:138, `literature_ring_size.md`:74, `literature_ring_size.md`:349, `verify_ring_size/literature/literature_check.md`:31, `verify_ring_size/literature/literature_check.md`:32, `literature_ring_size.md`:15, `verify_ring_size/literature/literature_check.md`:406, `VERIFICATION_ring_size.md`:382 | none. An earlier document gives the entry without DOI (`literature.md`:13; `literature.md`:88) |
| `Fedoriaka2025` | read in full (v1, text extraction) by the ring-size verification; search excerpt only in the study session | `verify_ring_size/literature/literature_check.md`:40, `verify_ring_size/literature/literature_check.md`:159, `literature_ring_size.md`:248 | none |
| `Fuks1997` | arXiv:comp-gas/9703001v1 read in full (5 pp.) by the session of proofs_43_142 and by the literature sub-task of its verification; journal version not compared | `literature_addendum.md`:258, `VERIFICATION_43_142.md`:168, `literature_addendum.md`:355 | (update) given name Henryk: `literature_addendum.md`, update of 20 November 2026 (author line of arXiv:nlin/0502037v1). Journal name in full, issue 3 and pages R2081-R2084: search S2 below (not the paper itself) |
| `Fuks2005` | read in full (publisher PDF) by the session of proofs_43_142; statements re-read page by page by the literature sub-task of its verification | `literature_addendum.md`:255, `proofs_43_142/PROOF_43_142.md`:757, `VERIFICATION_43_142.md`:159, `verify_43_142/literature/lit_check_43_142.md`:37 | (update) given name Henryk: as for `Fuks1997`. Still missing: issue number (present only inside the DOI string) |
| `Fuks2005b` | arXiv:nlin/0502037v1 read in full on 18 November 2026 by the reader outside both sessions; before that a search excerpt only (session of proofs_43_142); not reachable for the verification; journal version (2007, other title) not seen | `literature_addendum.md`:299, `literature_addendum.md`:295, `literature_addendum.md`:256, `proofs_43_142/PROOF_43_142.md`:760, `VERIFICATION_43_142.md`:3, `VERIFICATION_43_142.md`:255 | (update) given name Henryk: author line of this preprint (`literature_addendum.md`, update of 20 November 2026). The entry now says that the text was read by the reader outside the sessions, not by a session. KEY/YEAR: no document has a year 2006 for this paper (this key was `Fuks2006` in the sub-session's file) |
| `MartinOdlyzkoWolfram1984` | read in full (author copy, 40 pp.) by the ring-size verification; not read by the study session (known there second-hand through Powley and Stepney) | `verify_ring_size/literature/literature_check.md`:30, `literature_ring_size.md`:15, `literature_ring_size.md`:234, `VERIFICATION_ring_size.md`:260, `literature_ring_size.md`:210 | none. The note field of the repository's BibTeX block still says 'Not read' (see errors, item 1) |
| `Newton2018` | read (version of record) by the literature session of v0.2; a secondary source | `literature.md`:76, `literature.md`:77 | none |
| `NobeYura2004` | abstract only (study session, via the fetch tool; ring-size verification, publisher page in search results); Proposition 1 seen as a search excerpt only | `literature_ring_size.md`:243, `literature_ring_size.md`:244, `literature_ring_size.md`:245, `literature_ring_size.md`:246, `verify_ring_size/literature/literature_check.md`:43, `verify_ring_size/literature/literature_check.md`:402 | none; end page 5804 stands in the repository but was not checked |
| `NobeYura2007` | abstract and two search excerpts only (study session: abstract; session of proofs_43_142: abstract and excerpts); full text not reached by the verification | `literature_ring_size.md`:247, `literature_addendum.md`:130, `literature_addendum.md`:135, `VERIFICATION_43_142.md`:175 | none |
| `NoldekeSamuelson1993` | not obtained; known only through Ellison2000, pp. 36-38 (read by the verification) and secondary search fragments | `verify_ring_size/literature/literature_check.md`:45, `literature_ring_size.md`:26, `VERIFICATION_ring_size.md`:382, `verify_ring_size/literature/literature_check.md`:92 | issue number, DOI |
| `Nordahl1989` | read in part (publisher scan: pp. 68-74 and the reference list pp. 76-78) by the session of proofs_43_142; pp. 70, 73, 74 and the references re-read by the literature sub-task of its verification | `literature_addendum.md`:144, `literature_addendum.md`:145, `VERIFICATION_43_142.md`:171 | given names (initials only), issue, DOI |
| `OEIS` | entries and b-files read by the ring-size verification (oeis.org) | `verify_ring_size/literature/literature_check.md`:39, `verify_ring_size/literature/literature_check.md`:200, `verify_ring_size/literature/literature_check.md`:205 | a title of the database, an author, a year: the repository documents write 'OEIS' only |
| `PeterleinNote` | source document of the paper (note/note_v0.2.tex) | `note/note_v0.2.tex`:24, `note/note_v0.2.tex`:25, `note/note_v0.2.tex`:26 | The note itself does not contain its version DOI: `note/note_v0.2.tex`:227 gives the DOI of v0.1 and the DOI of all versions only (the links in note_v0.2.pdf are the same two). CITATION.cff describes version 0.3 (`CITATION.cff`:8). (update) Cited where the paper uses the note: the model, Proposition 2.1, the rate, k* = 0 for bijections, Proposition 1 of the note (classes 60 and 90) |
| `PitmanTang2018` | read in the version arXiv:1603.09017v3 (8 February 2018) by the literature session of v0.2 | `literature.md`:33, `literature.md`:34, `literature.md`:125 | (update) issue 3: `literature_addendum.md`, update of 20 November 2026 (address of the paper at Project Euclid, in a search result). Pages 1942-1972: search S1 below (not the paper itself) |
| `Samuelson1994` | abstract only, by the ring-size verification (ScienceDirect abstract as shown in search results); primary text not read by anyone | `verify_ring_size/literature/literature_check.md`:44, `literature_ring_size.md`:26, `VERIFICATION_ring_size.md`:382, `verify_ring_size/literature/literature_check.md`:400 | issue number, DOI |
| `Stricker2023` | read in part (publisher PDF: pp. 229-232; the remaining 19 PDF pages not read) by the session of proofs_43_142; pp. 230, 232 re-read by the verification | `literature_addendum.md`:207, `VERIFICATION_43_142.md`:171 | (update) pages 229-251: `literature_addendum.md`, update of 20 November 2026 (reference list of Zhu and Richard). Still missing: given name (initials only) |

Rows added by the update of 20 November 2026 (same columns):

| key in `refs.bib` | how seen | repository lines that say so | fields, remarks |
|---|---|---|---|
| `PeterleinStudy` | source documents of the paper: the repository at tag `v0.3` (commit 0849cd8), which contains `report_ring_size.md`, `data/ring_size/mechanisms.csv`, `data/fw_sweep.csv`, `data/ring_size/crystal_radius.csv`, `verify_ring_size/` (with `PROOF_154.md`, `PROOF_94.md` and `phase2/out/v154_n22.json`) and `VERIFICATION_ring_size.md` (checked with `git cat-file -e v0.3:<path>`); it does not contain `proofs_43_142/`, `proofs_94_26/`, `literature_addendum.md` or `paper/` | `CITATION.cff`:3 (title), :8 (version 0.3), :9 (date 2026-11-16) | The DOI 10.5281/zenodo.24275024 of version 0.3 was given by the author in the task of this session; no file of the branch contains it (`CITATION.cff` lists the DOIs of versions 0.1 and 0.2 and the DOI of all versions). Cited where the paper refers to the ring-size study, its report or its data files: introduction, caption of Table 1, Section 6.2, statement on the use of AI, "Code and data" |
| `Young1993` | not read by any session and not by the reader (title via the DOI only); the content is known from Newton2018 (read: stochastic potential, stochastically stable = least stochastic potential, with reference to Young 1993) and from Ellison2000 (pp. 22, 36) | `literature.md`:85, :77, :123; `verify_ring_size/literature/ellison2000_published_reading_notes.md`:70 | all fields: BibTeX block at `literature.md`:241 ff. Note in the entry: "Not read; cited after Newton (2018) and Ellison (2000)" |
| `FreidlinWentzell1984` | not read by any session and not by the reader | `verify_ring_size/literature/ellison2000_published_reading_notes.md`:62, :64 (Ellison, Section 6.3, refers the minimum-cost trees to Freidlin and Wentzell); `literature.md`:89 (chapter title of the third edition only) | The repository does not record which edition Ellison cites (`trace/trace_refs.md`, row RW:6). Year 1984, publisher Springer-Verlag, New York: search S4 below (Ellison's list of references as shown in search results). Given names: `literature.md`:264 (entry of the third edition, 2012, which the note v0.2 cites). Note in the entry: "Not read; cited after Ellison (2000), in the edition named in his list of references" |
| `HattoriTakesue1991` | not obtained; named in Fuks2005b (read by the reader outside the sessions) as the source of the conserved number of blocks 10 | `literature_addendum.md`:263, :307-308 | journal, volume, year, pages: `literature_addendum.md`:263. Title, given names, issue 3, DOI: search S3 below. Note in the entry: "Not read; cited after Fukś (2005), the preprint" |
| `ZhuRichard2026` | read in full (v1, 16 pages; the figures only as the text printed in them) on 20 November 2026 by Claude, the reader outside the sessions, through an arXiv reader that the sessions could not reach; before that, search excerpts only (session of proofs_43_142 and its verification). No session read it; this session did not open it | `literature_addendum.md`, section "Update of 20 November 2026 (A1 read in full)"; section A1 (`literature_addendum.md`:37 ff.) | authors, title, arXiv number, version: `literature_addendum.md`:37-39. What the paper says about the text is taken from the update and from section A1 only: the definition of the ratio (equation (4) and Proposition 2.2 there), unitarity at odd n cited from Nobe and Yura (2004), "below 0.01 for n in {13, ..., 27}", the two values printed in Figure 13, no explanation given, and what is not in the text. The numbers enter through `make_numbers.py` (macros `ZRBound`, `ZRNmin`, `ZRNmax`, `ZRValues`) |
| `Wolfram2002` | read in part by the ring-size study session: Section 6.4 (pp. 255-260) and the notes for Chapter 6 (pp. 947-965), from PDF excerpts; the note "Additive rules" (p. 963) checked by eye; not re-read by the verification of the study | `literature_ring_size.md`:77, :84-85, :100-104; `verify_ring_size/literature/literature_check.md`:38 | all fields: BibTeX block at `literature_ring_size.md`:309 ff. Cited once, for rule 60 in Section 6.2: p. 963 gives the fraction of states on cycles for rules 60 and 90; that only the zero state is left at n = 2^j is the study's inference (`literature_ring_size.md`:104, `report_ring_size.md`:116-118), and the paper says so |

Web searches of 20 November 2026 (update), made by this session with the web search tool; only result pages were
seen, no paper was opened. Each was made once.

| no. | query | what was seen, and where |
|---|---|---|
| S1 | `Pitman Tang "Tree formulas, mean first passage times and Kemeny's constant of a Markov chain" Bernoulli 24(3) pages` | "Bernoulli 24(3): 1942-1972 (August 2018)" on the page of the paper at projecteuclid.org; the same pages in three reference lists and on the home page of W. Tang |
| S2 | `Fukś "Solution of the density classification problem with two cellular automata rules" Phys. Rev. E 55 R2081 pages` | "Physical Review E, 55(3):R2081-R2084" in two reference lists (arXiv:1409.3588; LIPIcs.STACS.2011.284) and in the Wikidata record of the paper (volume 55, issue 3, pages R2081-R2084) |
| S3 | `Hattori Takesue 1991 Physica D 49 295-322 "Additive conserved quantities in discrete-time lattice dynamical systems"` | authors Tetsuya Hattori and Shinji Takesue, the title, "Physica D, Volume 49, Issue 3, Pages 295-322", doi 10.1016/0167-2789(91)90150-8 (ACM Digital Library record; record of Keio University) |
| S4 | `Ellison 2000 "Basins of Attraction, Long-Run Stochastic Stability" references Freidlin Wentzell 1984 "Random Perturbations of Dynamical Systems" Springer-Verlag` | in excerpts of the published paper (copy at dklevine.com) and of the working paper of January 1999 (web.mit.edu): the entry "Freidlin, M. and Wentzell, A. (1984) Random Perturbations of Dynamical Systems (New York: Springer Verlag)", and the phrase "Lemma 3.1 of Chapter 6 of Freidlin and Wentzell (1984)" |

Entries that are still incomplete after the update (no repository record, and not asked for): `OEIS` (no year);
`Nordahl1989` (initials only, no issue, no DOI); `NoldekeSamuelson1993` and `Samuelson1994` (no issue, no DOI);
`Stricker2023` (initials only); `Fuks2005` (no issue).

The author's list of credits against the documents. "Boccara 1993": not obtained by any session; cited after the
two papers of Fukś, with a note in the entry. "Fukś 2005, 2006": the documents have the Complex Systems paper
(2005) and the preprint arXiv:nlin/0502037v1 (2005; journal version 2007 under another title, not seen); there is
no paper of 2006. "Nobe, Yura 2004, 2007": abstracts and search excerpts only; cited with that statement in the text
and in the entries. "Samuelson 1994": abstract only. "Nöldeke and Samuelson 1993": not obtained; cited after
Ellison (2000). "Ellison 2000": read in part. "Martin, Odlyzko, Wolfram 1984": read in full by the ring-size
verification.

Named in the text of Section 6.1 without an entry in the list of references. (update) By the author's decision of
20 November 2026, Young (1993), Freidlin and Wentzell and Hattori and Takesue (1991) now have entries, each with the
note "Not read; cited after ..." that names the read source; Zhu and Richard has an entry as read in full by the
reader outside the sessions. Still named without an entry:

| text | how seen (rows `Bagnoli2024`, `AguiarSeverino` of `trace/trace_refs.md`) |
|---|---|
| Bagnoli, Baia, Matteuzzi, conference chapter (ACRI 2024) | the chapter was not read by any session; read was the extended arXiv version (BagnoliBaiaMatteuzzi2025) |
| Fukś, Fundamenta Informaticae 78 (2007), the journal version of Fuks2005b | not seen |
| Aguiar and Severino, Complex Systems 24 | abstract and a search excerpt only (session of proofs_94_26); the statement was not checked by the verification of those proofs |

Entries of the sub-session's bibliography that the paper does not use (their rows are in `trace/trace_refs.md`):
`Wolfram1983`, `LiPackard1990`, `VoorheesBeauchemin2004`, `Wuensche2024`, `WuenscheLesser1992`, `Ellison1993`, `BusicMairesseMarcovici2013`, `MarsanSablik2025`, `PowleyStepney2009`, `Krawczyk2015`, `ChuaEtAl2007`, `Jen1986`, `Jen1988`. `Wolfram1983` and `LiPackard1990` are cited by the note v0.2, but the
repository has no record that a session read them; the paper therefore defines rule numbers and classes without
citing them.

## Part C. Changes made at assembly, after the sub-sessions

1. Sections 3.1 to 3.3 are subsections of Section 3; Theorem 3.1 states the three results together.
2. The sub-sessions cited `prop:order` for "k_v = 0 iff v occurs in a state of a noise-selected cycle". In the paper
   this is Lemma 2.2 (`lem:kzero`); the eight references were changed. No argument changed.
3. Section 3.1, opening: "For even n recall the parity classes" -> "the parity classes are defined as follows"
   (they are not defined earlier). The sentence on the bijectivity of rule 154 on odd rings now cites
   Bhattacharjee and Das and Fedoriaka (read) and names Nobe and Yura (2004) as known from its abstract; source of
   the attribution: `report_ring_size.md` l. 252-254. Theorem 154:thm:other, odd n: "as in Lemma 154:lem:moves(a)"
   -> "by the last sentence of Lemma 2.3" (Lemma 154:lem:moves assumes n even; the argument, two periodic states that
   differ in one cell, is the same; `PROOF_154.md` l. 197-198 writes "as in Lemma 7(a)").
4. Section 3.2: key `Fuks2006` -> `Fuks2005b`; Figure 2 inserted before Proposition 43:prop:heal.
5. Section 3.3 and Appendix A: the block word called X by the sub-session is written x-tilde (X is the crystal cycle
   of Section 3.2). Remark 94:rem:small: the computed facts enter through macros of `numbers.tex`; the value of k* at
   n = 4 (file `data/fw_sweep.csv`) was added. Of the sub-session's optional block only the proposition on the
   periodic states was kept.
6. Section 5: the computed facts enter through macros of `numbers.tex`; "parity classes of Section 2" -> "of
   Section 3.1".
7. Section 6.1: the sub-session's draft cited twelve texts that no session read; the paper keeps the citations the
   author asked for and names the others in words (Part B). Counts of search queries and the ring size and number
   of classes of Bagnoli et al. were replaced by words, because they are numbers that do not come from a data file.
8. Lemma 2.7: wording of finding B4 (row `lem:inclosed` of Part A).
9. The statement on the use of AI is not the text of the note: that text describes how the note was made. The
   paper's statement has the same form and says how this paper was made; its dates are those of the git log and of
   the headers of the verification reports.
10. Layout: the paper is written for a TeX installation without amssymb, amsthm, natbib and booktabs (the only one
    available in the sandbox); "does not divide" is typeset with a slashed bar, Z/nZ in bold.

Changes of the update of 20 November 2026 (second session of that day):

11. Appendix B is new. It contains Lemmas B.1 to B.7 and the proofs of Propositions 5.8 and 5.9, from
    `proofs_94_26/PROOF_26.md` (rows of Part A). No mathematical step was added, and the session found no gap in
    the source that would have stopped the task. Three things are not literal: (i) Lemma B.6 has no proof text of
    its own; it refers to the proof of Theorem 5.7(a), which is the proof of the source's Theorem 2 and is written
    there for every even n. (ii) Lemma B.2 states for cycles what the source's proof of Theorem 1 shows for states
    (row of Part A). (iii) Letters: R90, L, S, P, pi of the source are calligraphic R, d, Sigma, P_E, theta, because
    R, L, S, P, pi have other meanings in the paper.
12. Section 5: the two paragraphs that said the proofs were not reproduced are replaced by "(Proof in Appendix B.)"
    inside the two propositions. The sentence "Odd n is not treated ..." is kept.
13. Abstract: "for four rules and all ring sizes" -> "for four rules, for every ring size from a small bound on";
    for rule 94 the abstract now says that n = 3 and n = 4 are not covered and that the computed value at n = 4
    (macro `KstarNinetyFourAtFour`, file `data/fw_sweep.csv`) does not follow the pattern; for rule 26 it gives the
    ranges of Theorem 5.7 and Proposition 5.8 (k >= 2; k >= 3; odd k >= 3) and says that for even k the value is
    computed for k = 2 and k = 4 only. Introduction, "Results": the same, with the two computed values as macros,
    and what Proposition 5.9 proves and leaves open; "for all n" -> "for every n from the bounds stated in Theorem
    3.1 on".
14. "Status of the proofs": says which proofs were verified by a separate session, that the verification of the
    proofs for rule 26 excluded no statement of Section 5 or Appendix B, found one false sentence in the source of
    Lemma 5.4(c) (finding C1, corrected) and did not re-prove Theorem A, and that the proofs for rule 154 and for
    rule 94 with 3 | n have not been verified by a separate session.
15. Section 6.1: Young, Freidlin and Wentzell, Hattori and Takesue are cited (entries with "Not read; cited after
    ..."). The report on Zhu and Richard is new (Part B, row `ZhuRichard2026`); the sentence after it states what
    Lemma 3.7 gives, with the count 2^(n/2+1) - 1 of the states of E ∪ O and a pointer to the table of section A1
    of `literature_addendum.md`; no other arithmetic was added. "What was read" is rewritten accordingly. The
    sentence on Aguiar and Severino keeps its wording; it had named two texts ("Two further texts ... were seen as
    search excerpts only"), so its subject and verb are now singular.
16. Section 6.2: the count of the other classes is the macro `NumOtherSwitching` (file `mechanisms.csv`), not a
    word; classes 60 and 90 are added with computed values (macros `KposSixty`, `KposNinety`, `KstarSixtyPos`,
    `KstarNinetyPos`, `CyclesSixtyNinetyPos`). No proof is given for either class. Cited: Martin, Odlyzko and
    Wolfram, Lemma 3.5, for rule 90; for rule 60 the note of Wolfram (2002), p. 963, which is the only text the
    repository records as read for it, with the remark that the conclusion for n = 2^j is the study's inference;
    Proposition 1 of the note v0.2 as the place of a proof for both classes (its proof is the one of finding V5 of
    `VERIFICATION_v02.md`; the header of that file says so).
17. Statement on the use of AI: the clause "as reported by the author, by a second reading outside the sessions"
    is replaced by sentences that name the reader (Claude, in the conversation in which the sessions were
    planned), the folder `reader_checks/` and the ranges of its README, and that say that this reader is not
    independent of the planning; the sentence that the two proofs have not been verified by a separate session;
    this session and its date. `test_paper.py` compares the quoted ranges with the README.
18. "Code and data" and five other places name version 0.3 of the repository (key `PeterleinStudy`).
19. References: 19 entries -> 25. With the six new entries the numbers in the PDF change: the note v0.2 is [18]
    (it was [16]), the study [19].

## Part D. Errors and inconsistencies found in sources (reported, not corrected)

No wrong mathematical step was found in a proof document. Found and left as they are:

1. `report_ring_size.md`, Section 4, proof of Lemma 2: "a closed class K is reachable from every node" should read
   "some closed class is reachable from every node". Already recorded as finding B4 of `VERIFICATION_43_142.md`,
   not applied there. The paper uses the corrected reading.
2. `verify_ring_size/part2_154/PROOF_154.md` l. 15 and l. 214 write the selected set as {0}; the set {{0}} of
   cycles is meant (l. 151 has it). Notation only.
3. `literature_ring_size.md` is inconsistent on how Nobe and Yura (2004) was seen (l. 35-38: bijectivity of rule 154
   "by its abstract"; l. 244-246: the abstract speaks of 16 reversible rules, Proposition 1 on rule 154 seen in a
   search excerpt only). Its BibTeX section has stale notes that its own update section contradicts (l. 417
   Martin-Odlyzko-Wolfram "Not read"; l. 483 Fedoriaka "Not read"; l. 349 Ellison "Published journal text not
   read"); the entry of Nobe and Yura (2007) has the first page only.
4. `literature_addendum.md` still has lines superseded by its update of 18 November 2026 (l. 256, l. 272-273,
   open item 4 at l. 351).
5. `report_ring_size.md` l. 94-96 (and `code/ring_size/literature_section.md` l. 30-32): the short description of
   the lemma that Ellison attributes to Samuelson and to Nöldeke and Samuelson omits its radius condition.
6. `note/note_v0.2.tex` cites texts that no session read (Young 1993; Freidlin and Wentzell) or for which there is
   no record of a reading (Wolfram 1983; Li and Packard 1990), and cites the conference chapter of Bagnoli et al.
   while the arXiv version was read.
7. `proofs_94_26/PROOF_94_converse.md` l. 365-367 writes "for 8 | n, n >= 24 this is not determined"; with 3 not
   dividing n the first such ring size is 32 (n = 16 is computed). Not wrong, but the bound reads as if n = 24 were
   a case.

Differences between the task and the repository:

8. The table was to take k* for n = 4..22 from `data/ring_size/mechanisms.csv`. That file has n = 8..22 and no
   record for rule 154 at n = 22. The script takes n = 4..7 from `data/fw_sweep.csv` and rule 154 at n = 22 from
   `verify_ring_size/phase2/out/v154_n22.json`; the caption of Table 1 says so.
9. "Fukś 2005, 2006": see Part B. The version DOI of the note v0.2 (10.5281/zenodo.24093547) is not in the note
   itself; it is taken from `CITATION.cff`, `README.md` and `report_ring_size.md`.
10. The task names "the single-mutation-chain lemma" as what Theorem A restates. The documents say: Lemmas 1, 2 and
    the first sentence of Theorem A correspond to the results on mutation-connected and locally stable components
    (finding A21); the chain lemma corresponds to Lemma B (finding A20). Section 2.5 and Section 6.1 follow the
    documents.
11. Length: the task asks for 12 to 16 pages; the paper has 27, because the complete proofs asked for do not fit
    (see `REFEREE_NOTES.md`). (update) The author decided that the length stays; with Appendix B the paper has 31
    pages.

Found by the update of 20 November 2026:

12. `proofs_94_26/PROOF_26.md`: no gap and no wrong step was found in Lemmas 4, 7, 8, 9, Theorems 1, 2, 3(d), 4, 5
    and Corollary 5 when they were written into Appendix B. Points of form only: Theorem 2 is titled "paths to the
    zero state" although its statement is about paths to a cycle contained in E ∪ O (the zero state for n = 2^k
    only); Theorem 3(d) is restricted to n >= 8 although at n = 4 there is no domain state (its Table 1), so the
    restriction excludes nothing; the proof of Theorem 5 writes the reduction to two domains for one group and
    leaves the repetition to the reader ("So we may assume ...").
13. `literature_addendum.md`, section A1, still says "Read. Nothing in full text" and "Not seen. The two values
    ..."; both are superseded by its update of 20 November 2026, which says so for open item 1 only. The update
    gives two dates for the text (arXiv stamp 7 October 2026, first page 9 October 2026). Its remark on rule 90 and
    Martin, Odlyzko and Wolfram is marked there as recalled and not looked up; the paper does not use it.
14. `literature_ring_size.md` l. 100-104 and `report_ring_size.md` l. 116-118: for rules 60 and 90 at n = 2^k the
    statement "only the null state lies on a cycle" is an inference of the study session from a formula read in
    Wolfram (2002), p. 963; the report words it as if the book gave it for both rules. For rule 60 no session read
    a text that states it (`verify_ring_size/literature/literature_check.md` l. 330: "yes for rule 90").
15. `CITATION.cff` describes version 0.3 but has no DOI of that version; the DOI used in the paper was given by the
    author.
16. `paper/trace/trace_refs.md`, row RW:6, had recorded that the edition of Freidlin and Wentzell in the
    sub-session's bibliography (third edition, 2012) is the one the note v0.2 cites, not one that Ellison cites.
    The paper now cites the edition of 1984 (search S4, Part B).
17. `reader_checks/README.md` and `literature_addendum.md` refer to statements of the paper by their numbers in the
    PDF of commit 72cc2ad (Lemma 3.7, Theorems 3.9 to 3.11, 3.20, 3.26, Proposition 3.22, Lemma 3.32, Theorem
    3.43(i), Remark 3.44). These numbers are unchanged; numbers of references in the PDF have changed (Part C, 19).

## Part E. Numbers

Every computed value in the text enters through a macro of `numbers.tex` or through `table_kstar.tex`; both are
written by `make_numbers.py`, and `numbers.json` lists for each value the data file, the record and the field.
`test_paper.py` recomputes every value with separate code and compares. Statements taken from data files without a
number ("claims" in `numbers.json`) are checked the same way. Numerals that are not data (rule numbers, ring sizes
in statements and in the simulated figures, numbers inside citations, dates of the sessions) are listed with their
reason in the allowlist of `test_paper.py`; the test fails if a numeral outside the macros and outside this list
appears in the text. (update) 42 macros and 11 claims. Three further tests: the numbers quoted from Zhu and Richard
against the record of the reading (`literature_addendum.md`, and `proofs_43_142/out/zhu_richard_154.json`; the
record is a document, not a data file, and is the only place where these numbers stand); the classes named in the
paragraph "Other classes that change with n" against the classes of `mechanisms.csv` minus the five treated ones;
the ring sizes that the statement on the use of AI quotes from `reader_checks/README.md` against that file. The figures are simulated by `make_figures.py` from the definition of the rules; the
statements of their panel titles are asserted in the script.

## Part F. After the verification of the paper (20 November 2026)

Written by Claude, the reader outside the sessions. `VERIFICATION_paper.md` (commit 9141d67) has the findings D1 to
D46; its header says for each finding what was done. This part lists what that pass changed in statements and
proofs, because the two sessions before it had left Sections 2 and 3 and Appendix A untouched. Every sentence added
to a proof is the correction proposed in the report, or a rewording of it; none was verified after it was written.

Sentences added to proofs (finding; place):

* D7; proof of Proposition 5.9: F^2 = Sigma^(-1)(1 + Sigma)^2 maps the image of (1 + Sigma)^(2^e) bijectively onto
  itself, hence its states are periodic under F; "y + e_b is periodic as a domain state". The clause on y + e_b is
  added beyond the proposal of the report (finding E7 of `VERIFICATION_corrections.md`); it rests on Lemma 5.4(c),
  which version 2 cites at that place.
* D8; proof of Lemma 5.4(c): the set of domain states is invariant under rotation, so F permutes it; the cycle of a
  domain state is a domain cycle.
* D9; proof of Lemma 3.32, parts (a) and (b): every cell outside I lies in an occurrence of x whose centre is not
  the centre removed by the flip, and these occurrences survive by (O2).
* D18; proof of Theorem 5.7(a), Case 2: the intermediate domain states have the same chi.
* D30; proof of Theorem 3.20(3): closing sentence (every closed class is {X}; a closed class exists).
* D31; proof of Lemma 3.23(b), (c): Lemma 2.3 cited for the passage from flips to edges.
* D32; proof of Theorem 3.26, Step 2: where the fact about the complement is shown (end of the proof of Lemma 3.25).
* D33; proof of Corollary 3.27: the upper level is not empty (Lemma 3.23(c)).
* D35; proof of Theorem 3.43(i), Step 6: "by (1), since A_i is selected".
* D25, D26, D27, D28; proofs of Lemmas 3.2, 3.4(b), 2.5, 2.4: one clause each (the values are those of f; the factor
  is not constant, so it has an irreducible factor, which is not z + 1; a circuit would consist of cycles that never
  reach N; the proof of Lemma 2.4 in two sentences).

Changes in statements (no change of content):

* D24; Theorem 3.9(d) and Theorem 5.7(c): "{0} is the only closed class" is written "{{0}} is the only closed
  class" (a closed class is a set of cycles), and the proof of 3.9(d) accordingly.
* D12; Lemma 3.24: "Let n >= 3 (whether or not 4 divides n)".
* D37; Definition 5.1: "a positive even number of sources".
* D29; Proposition 2.1: "(the leading power of eps in pi_eps(x) is eps^o(x))", which is what `note/note_v0.2.tex`
  defines as the order (l. 193, 196).
* D23; Section 2.2: the enumeration C_1, ..., C_m of the cycles is dropped; m is the number of cycles.
* D10; Remark 3.44: first sentence replaced (what is not proved at n = 3, 4, and why Step 3 of part (ii) fails at
  n = 4: 2a + 3b = 4 forces b = 0).
* A label `sec:g1` is added to Section 2.4.

Not applied: D22 (a letter with two meanings; no sentence is ambiguous, and the rate rho(eps) occurs in no proof),
D34, D38 (letters with two meanings; renaming symbols in verified proofs was judged the larger risk) and D36 (no
correction proposed). D18 in part: Lemma B.6 stays in Appendix B with its pointer into the proof
of Theorem 5.7(a), so that the numbers of Section 5 do not change.

Text outside statements and proofs (abstract, introduction, "Status of the proofs", captions, Sections 4 and 6, the
statement on the use of AI): D1 to D6, D11, D13 to D17, D19 to D21, D39 to D45, as proposed in the report or reworded;
the header of the report has the detail. One note field of `refs.bib` (Freidlin and Wentzell) was changed for D20.

Build. The PDF of this pass was built by `build.sh` with a full TeX installation and BibTeX (`plain.bst`), not with
`pybtex` as before; it has 32 pages. Page numbers in `VERIFICATION_paper.md` and in `REFEREE_NOTES.md` refer to the
31-page PDF of commit bdf477b. The two figures were written again by `make_figures.py` (same simulation, another
version of matplotlib). `test_paper.py`: 12 passed.

23 November 2026: the DOI of the paper's own record (10.5281/zenodo.24482170, reserved by the author) was added
under the date on the first page and under "Code and data", where the repository version that contains the folder
`paper/` is now named (0.4). No other change of the text; PDF rebuilt.

Claude

## Part G. Version 2 of the paper (24 November 2026)

Written by Claude, the reader outside the sessions. Two sessions of 24 November 2026 are the sources of this pass:
the verification of the corrections of Part F (`VERIFICATION_corrections.md`, findings E1 to E15) and the session
that read Young (1993) and looked for the other texts cited as not read (`literature_addendum.md`, "Update of
24 November 2026 (sources)"). Both wrote proposals and changed no existing file. The header of
`VERIFICATION_corrections.md` says how each finding was handled. This pass was not verified after it was made.

Statements and proofs. No statement changed. One citation was added in a proof and one remark was reworded:

* E7; proof of Proposition 5.9: "(Lemma 5.4(c))" after "y + e_b is periodic as a domain state".
* E5; Remark 3.44: "does not extend to n = 3 and n = 4" for "is not proved for"; Step 3 of part (ii) "gives only
  the codes 010 and 101, and Lemma 3.42 needs n >= 5". The sentence before said which codes Step 3 does not give;
  the remark then reports the computed values at n = 3 and n = 4, as before.

Sentences about the paper itself:

* E1, E4; "Status of the proofs": Lemma 2.3 is no longer called new (it is Lemma 0 of
  `verify_ring_size/part2_154/PROOF_154.md`, with its last sentence added); "with the lemmas it uses" added to
  part (i) of Theorem 3.43.
* E2; "Status of the proofs" and the statement on the use of AI: "every numbered statement except Proposition 2.1".
* E3; statement on the use of AI: what the pass of Part F changed is now named (the wording of six statements,
  additions to the proofs of eleven further statements, five findings not applied or applied in part), and the two
  sessions of 24 November and this pass are named.
* E8; caption of Table 2: "need not be constant on a cycle".
* E6: no change (the report proposes none).

Sources (proposals of the sources session; its reading of Young is attributed to that session, not to me):

* Introduction, opening of Section 2.5, Section 6.1: the first sentence of Theorem 2.8 "appears to restate" results
  of Samuelson and of Noldeke and Samuelson, "according to secondary descriptions"; their texts were not read. The
  comparison with the chain lemma now says "close to the chain lemma as Ellison words it, which also asks for a
  radius greater than 2".
* Section 6.1, "Stochastic stability": the stochastic potential is cited from Young (1993), p. 69, and the
  characterisation of the stochastically stable states from his Theorem 4, p. 78; Freidlin and Wentzell are cited
  after Young (Chapter 6, Lemma 3.1, on p. 79 of Young) and after Ellison.
* "What was read": Young (1993) leaves the list of texts not read; one sentence says when it was read and that the
  other seven texts were not reached.
* `refs.bib`: the note fields of Young (1993) and of Freidlin and Wentzell (1984).

First page and "Code and data": "Version 2, 24 November 2026"; the DOI printed there is the one that stands for all
versions of the paper's record (10.5281/zenodo.24482169, from the page of the record, given by the author), so the
text need not change with a new version. The DOI of version 0.3 of the repository is no longer printed in "Code and
data"; the entry of the list of references has it. Version 0.5 of the repository is named as the one that contains
this version. In `README.md`, `CITATION.cff` and `.zenodo.json` only the two DOIs for all versions remain (repository
and paper).

`README.md`, "In plain words": E11 to E15 as proposed in the report.

Build: `build.sh` with pdflatex and BibTeX, 32 pages; `test_paper.py`: 12 passed. The allowlist of numerals
in `test_paper.py` has new entries for the pages of Young (1993) and for the version number 0.5.

Claude

## Part H. Section 6.3, added on 14 December 2026

Written by Claude, in the session that made this change. Sources: the four proof documents merged on 14 December
2026 (`proofs_open_35_22/PROOF_35.md`, `proofs_open_35_22/PROOF_22.md`, `proofs_open_94_122/PROOF_94_zero_8.md`,
`proofs_open_94_122/PROOF_122.md`, all written on 8 December 2026) and the reports of their verification
(`VERIFICATION_open_35_22.md`, `VERIFICATION_open_94_122.md`). The instruction was to state only what these
documents state, with the same hypotheses, to give outlines and no proofs, and to add no mathematical step. A
separate session then read this pass (`VERIFICATION_paper_update.md`; see the end of this part). The version line of the first page ("Version 2, 24 November 2026"),
`CITATION.cff` and `.zenodo.json` were not changed; a new version is the author's decision.

No statement, proof, label or number of Sections 2 to 5 and of the appendices was changed. The new statements are
numbered 6.1 to 6.9 in a new Subsection 6.3 (`sec:later`); Section 6 had no numbered statement before, so no
existing number moved (the labels and numbers of the `.aux` file were compared before and after: 89 labels
unchanged, 10 added).

New statements. Columns as in Part A; "tag" is the status word of the source.

| no. | label | source | tag | verification | changes |
|---|---|---|---|---|---|
| Theorem 6.1 | `35:thm:main` | `PROOF_35.md`, Section 1, Theorem 35, parts 1 to 4 and the sentence after part 4; the sets S and W of its Section 0; "kappa is constant on every cycle" is the sentence after Lemma 1 | PROVED, all n >= 3 | `VERIFICATION_open_35_22.md`, Sections 0 and 2: "Theorem 35: PROVED"; every lemma re-derived by hand; Sel, gamma_min, all k_v from the definitions for n = 3..18 | Parts 1 to 4 -> (a) to (d). S and W are not named ("S" is the selected set in the paper): "the non-constant states that do not contain 101", "the states that have neither two adjacent ones nor three consecutive zeros" for "contain neither 11 nor 000". C_0 -> {0, 1}. "a0 in {0,1,2}" omitted. |
| Corollary 6.2 | `35:cor:class` | `PROOF_35.md`, Section 1, Corollary 35 | PROVED, all n >= 3 | same report: "Corollary 35 (rules 49, 59, 115): PROVED"; from the definitions n = 3..15 | none |
| Proposition 6.3 | `22:prop:seed` | `PROOF_22.md`, Section 2: (a) Lemma 22.1; (b) Proposition 22.4 and Corollary 22.7(c); (c) Proposition 22.5 (which is Proposition R22 of `report_ring_size.md`), Lemma 22.6, Corollary 22.7(b); (d) Corollary 22.7(a), Proposition 22.8 | PROVED (rows 22.1 to 22.8 of the table of Section 1) | `VERIFICATION_open_35_22.md`, Section 5: 22.1 to 22.8 CONFIRMED | "{0} is a closed class" -> "{{0}} is a closed class" (a closed class is a set of cycles, as in Theorem 3.9(d)); "the zero state is not selected alone" -> S != {{0}}. Lemmas 22.2 and 22.3 are not stated; the outline describes them. The explicit state e_p + e_(p+D) of Lemma 22.6 is in the outline only. Rule 151 (the last paragraph of Section 2 of the source, "not checked by a script") is not mentioned. |
| Proposition 6.4 | `22:prop:cond` | `PROOF_22.md`, Section 2, Theorem 22.9 (i) to (iv); R(n) as defined in its Section 0 | PROVED conditional on R(n) | same report: "CONFIRMED as a conditional statement" | none; the hypothesis R(n) is in the head of the proposition |
| Theorem 6.5 | `94:thm:zero` | `PROOF_94_zero_8.md`, Section 3, Theorem Z (a), (b), (c) | PROVED; (b) "given `94:thm:main`(ii)" | `VERIFICATION_open_94_122.md`, Section 0: Z(a), Z(b), Z(c) PROVED; n = 64 not recomputed (its Section 4.5) | "n = 2^m with m odd" -> "n = 2^k with k odd" (m is the number of cycles in the paper). The precise form (the 4n pairs) is not stated. |
| Theorem 6.6 | `94:thm:emptyK` | `PROOF_94_zero_8.md`, Section 3, Theorem D (a), (b); Z as in its Section 1 | PROVED, "given `94:thm:main`(ii)" | same report: Theorem D PROVED | The set E is not named (E is a parity class in the paper): "cycles with empty frozen set". "n = 6k + 2" -> "n = 2 (mod 6)", and the exponent k - 1 of Z -> (n - 8)/6. |
| Theorem 6.7 | `122:thm:checker` | `PROOF_122.md`, Section 3, Theorem C | PROVED, n >= 3 | `VERIFICATION_open_94_122.md`, Sections 0 and 2.5: PROVED; brute force n = 3..22 | "in particular n is even" is from the table of Section 0 of the source |
| Corollary 6.8 | `122:cor:k` | `PROOF_122.md`, Section 4, Corollary C5 (i), (ii) | PROVED, given `lem:kzero` | same report: PROVED; from the definitions n = 3..16 | none |
| Proposition 6.9 | `122:prop:seed` | `PROOF_122.md`, Section 4a, Proposition S | PROVED, n = 2^k - 1, k >= 2 | same report: PROVED; simulation k = 2..13 | "{0} is a closed class" -> "{{0}} is a closed class" |

Sentences that are not numbered statements:

* Section 6.3, rule 22, "Computed, and open": rows "R(n)", "22.10", "the set of all n at which the seed returns"
  and "k* for n >= 26" of the table of Section 1 of `PROOF_22.md`, and the paragraph "Computation of R(n) and
  Corollary 22.10" of its Section 2. "The verification recomputed a part of this range": n = 3..23
  (`VERIFICATION_open_35_22.md`, Section 5, rows R(n) and 22.10).
* Section 6.3, rule 94, "Computed only ... the number of distinct cycles": `PROOF_94_zero_8.md`, Section 0, row
  "number of rotations of C_Z", and Table 6. "At n = 64 ... rests on the proof": the header of that file and
  `VERIFICATION_open_94_122.md`, Section 4.5.
* Section 6.3, rule 122, "Open": `PROOF_122.md`, table of Section 0 and "What remains open for class 122" in
  Section 4a.
* Section 6.3, opening: "The proof documents record no search of the literature": none of the four files and
  neither report names a search. The list of the results of the paper that the proof documents use: Section 0 of
  `PROOF_35.md` and of `PROOF_22.md`, Section 1 of `PROOF_94_zero_8.md` and of `PROOF_122.md`, and the column
  "depends on" of their status tables. `lem:closure` is used in `PROOF_22.md` only for a remark after
  Theorem 22.9 that the paper does not state.
* Section 6.2, class 35, class 122, class 22: one or two sentences each that name the new statements; the computed
  values and their macros are unchanged. "It is computed for 3 <= n <= 25": row 22.10 of `PROOF_22.md`.
* Section 6.2, "Rule 94": rewritten. "{0} lies in K iff n = 2^k with k odd" is Theorem 6.5(b); "a cycle of
  doubled words lies in K iff n = 2 (mod 6), n is not a power of two, and the cycle is a rotation of C_Z" is the
  second line of the summary in Section 0 of `PROOF_94_zero_8.md`, in the form corrected after finding V1 of the
  verification; "for n = 5 and n = 7" is Proposition 3(i) of `proofs_94_26/PROOF_94_converse.md`, as before. The
  sentence "(the last of these values was not recomputed by the independent verification)" is replaced: the four
  values of the macro `\NinetyFourDoubledInK` (n = 10, 14, 20, 22) are in
  `verify_open_94_122/out/v1_rule94_bruteforce.jsonl` (fields `cycles_without_101` minus 1 and `E_in_K`), computed
  by the verification's own code. "Computed: not in K at n = 16" is now an instance of Theorem 6.5(b).
* Introduction, "Results": the clause on the cycles without 101 of rule 94, and four sentences that name
  Section 6.3. "Status of the proofs": two sentences on Section 6.3; "every computed value ... by a script" now
  excepts the values of Section 6.3. Statement on the use of AI: the sessions of 8 and 14 December 2026. "Code
  and data": the new proof documents; "the present version of this paper is in version 0.5" -> "version 2 of this
  paper is in version 0.5", with a sentence that Section 6.3 is in no archived version.
* The abstract, Theorem 3.1, Table 1 and Table 2 are unchanged.

Not taken into the paper: the Lean formalization of Section 3.2 (`lean/RingSize/Rule43_142/`,
`VERIFICATION_lean_43_142.md`). The paper has no sentence on the Lean files of Section 2 and of Section 3.1
either, so there was no place to add it; whether the paper should name them is left to the author. The two
observations of `lean/README.md` on Section 3.2 (the value of k* for 4 not dividing n needs neither
Lemma 3.25 nor the slides; Lemma 3.25 holds for every state of the lower level) are not corrections of a
statement and were not applied.

After the independent reading. A separate session compared the new text with the proof documents and recomputed
its numerical statements with code of its own (`VERIFICATION_paper_update.md`, 14 December 2026): no mathematical
error, one gap (G1) and six points of wording (W1 to W6). W1 to W3 concern `README.md` and two files of
`proofs_open_94_122/` and were corrected by that session. Worked in afterwards, by the session that wrote this
part, and not checked again:

* G1; `test_paper.py`: 15 and 25 are no longer in the allowlist of numerals. They may occur only inside four
  phrases of Sections 6.2 and 6.3 that are listed in the test file, and the new test
  `test_values_quoted_from_the_proof_documents` compares every value of these phrases with `PROOF_22.md` and
  `proofs_open_35_22/out/check22_graph.txt`, and with `PROOF_122.md` and `proofs_open_94_122/out/06_check_122.json`;
  it also recomputes the rule numbers 49, 59, 115 of Corollary 6.2 from rule 35. No existing check was changed
  otherwise.
* W4; Introduction: "For rule 35 (class 35 of Section 6.2, one of the other classes for which k* changes with n)"
  for "the smallest rule of one of the other classes".
* W5; Section 6.3, opening: the results of the paper that the proof documents use are listed for each rule, in
  place of "Lemmas 2.2 and 2.3 and Theorem 2.8 are used".
* W6; Theorem 6.1(b): the two kinds of states are named again in place of "the first of these two kinds".
* "Status of the proofs" and the statement on the use of AI no longer say that the new text was not verified; they
  name that reading and say that the changes made after it were not checked.

Build: `build.sh` with pdflatex and BibTeX, 36 pages (32 before); `test_paper.py`: 13 passed (12 before the new
test). The allowlist of numerals in `test_paper.py` has new entries for the rule numbers 49, 59 and 115 only.

Claude

## Part I. Version 3 (22 December 2026)

Written by Claude, in the session that made this change. The task: bring the paper up to date with the results of
15 December 2026 (`proofs_open_c/`, verified in `VERIFICATION_open_c.md`) and with the Lean files (`lean/`), give the
text a version line of its own, and rework Section 6.3, which had been added on 14 December as an insertion (Part H).
The instruction: state only what the documents state, with the same hypotheses and the same status; add no step, no
statement and no generalization. Until this version the PDF of the repository carried the version line of version 2,
although it differed from the archived version 2 by Section 6.3 and the sentences of Part H.

Sources, abbreviated here: P94 = `proofs_open_c/PROOF_94.md`, P26 = `proofs_open_c/PROOF_26.md`,
P122 = `proofs_open_c/PROOF_122.md`, C4 = `proofs_open_c/COMPUTED_22_37_45_73.md`, V = `VERIFICATION_open_c.md`,
LR = `lean/README.md`. Line numbers refer to these files as they are in this commit.

**Numbers of the statements.** No statement number moved. The labels and numbers of the `.aux` file were compared: with
the text of 14 December, 99 labels unchanged, 6 added; with version 2 (tag v0.5), 89 labels unchanged, 16 added. New are
3.45, 3.46, 3.47 at the end of Section 3 and 6.10, 6.11, 6.12 at the end of Section 6.3; Theorem 6.6 has two further
parts (c), (d). For this the results on three and four cells stand after Remark 3.44, and the new statement on
rule 122 and those on rule 26 after Proposition 6.9.

**Proofs.** The 65 proofs of version 2 were compared with those of this text by a script: all 65 are unchanged, word for
word. Of the 69 numbered statements of version 2, three are changed: Theorem 3.1(c), the last sentence of Theorem 3.43
and Remark 3.44 (rows below).

New and changed statements. Columns as in Part A; "tag" is the status word of the source.

| no. | label | source | tag | verification | changes |
|---|---|---|---|---|---|
| Theorem 3.1(c) | `thm:main` | P94, Section 3, Corollary S, l. 245-248 (and Theorem 3.43, as before) | PROVED | V, Section 0 and finding V4: "Corollary S ... PROVED" | "k* = 1 for every n >= 6 with 3 dividing n, and k* = 0 for every n >= 5 with 3 not dividing n" -> one statement for every n >= 3. The sentences after the theorem name the statements that give the selected set and the k_v, for n = 3, 4 too. |
| Theorem 3.43 | `94:thm:main` | - | - | - | Only the last sentence: "does not cover n = 3 and n = 4" gets the pointer to 3.45 and 3.46. |
| Remark 3.44 | `94:rem:small` | as before (Part A, Part F); P94, l. 23-27 (what is selected at n = 3 and n = 4) | - | as before; V4 | The computed values stay and are now said to agree with 3.45 and 3.46; one sentence says which cycles are selected on the two rings. |
| Proposition 3.45 | `94:prop:three` | P94, Section 3, Proposition S3, l. 203-205; proof l. 207-221 | PROVED (by hand) | V, Section 2.1, row S3: every image, edge and index re-derived; finding V4; Section 4.2 (k_v, gamma, V from the definitions, without Theorem A); Section 4.5, S94a (edges) | Full proof transferred, in the order of the source: images, edges, indices. Notation: the state 000 -> **0**, the state 111 -> **1**, {000} -> {**0**}. The three edges are named in words. The reason "011 + e_1 = 001, 101 + e_0 = 001 end on {000}" for two edges of the in-tree is replaced by "are edges of G_1", which the paragraph on edges has shown. |
| Proposition 3.46 | `94:prop:four` | P94, Section 3, Proposition S4, l. 223-226; proof l. 228-243 | PROVED (by hand) | V, Section 2.1, row S4; as for 3.45 | Full proof transferred, same order. Notation as in 3.45. |
| Corollary 3.47 | `94:cor:all` | P94, Section 3, Corollary S, l. 245-248 | PROVED | V, Section 2.1, row Corollary S; Section 4.2 (definitions, n = 3..11); Section 4.1 (own one-flip graphs, n = 3..30) | none |
| Theorem 6.6(c) | `94:thm:emptyK` | P94, Section 2, Theorem R(b), l. 58-60; proof l. 62-184 | PROVED; no result of the paper is used | V, Section 2.1 (Steps 1 to 6), finding V1; Section 4.3 (31 ring sizes by simulation, 162 by algebra) | Statement and outline only. "Stab = {0, n/2}" -> "sigma^i C_Z = C_Z iff n/2 divides i"; "n = 6k + 2" -> "n = 2 (mod 6)". Theorem R(a) (C_Z = {**0**} for a power of two) is contained in the last sentence of part (b), which was there before. The variable x of the polynomials is z in the outline (as in the proof of Lemma 3.4). |
| Theorem 6.6(d) | `94:thm:emptyK` | P94, Corollary R, l. 186-193 | PROVED, given Theorem D (= 6.6(a), (b)), which rests on Theorem 3.43(ii) | V, Section 2.1, finding V3; Section 4.1 (n = 8..29) | "2^m with m odd" -> "2^k with k odd" (m is the number of cycles). The sentence after the theorem says which parts rest on Theorem 3.43(ii). |
| Theorem 6.10 | `122:thm:kst` | P122, Section 3, Theorem 122.3, l. 88-91; proof l. 93-120, with Lemma 122.1 (l. 51-75) and Lemma 122.2 (l. 77-84) | PROVED, n >= 3 | V, Section 2.3, finding V11; Section 4.2 (definitions, n = 3..16); Section 4.1 (every cycle, n = 3..30) | Statement and outline only. Lemmas 122.1 and 122.2 are not numbered statements of the paper: the outline states them in the form in which it uses them, without the list of the four codes of the cycles of (1110)^(n/4). |
| Theorem 6.11 | `26:thm:six` | P26, Section 2, Theorem 26.1, l. 59-60; proof l. 62-77 | PROVED, given Proposition 5.9 and Lemmas 5.4, B.3, 2.3, 2.2 (all proved in the paper) | V, Section 1 and Section 2.2, finding V5; Section 4.4 (every n = 6s + 2 <= 62) | Statement and outline only. "n even" is contained in "n = 2 (mod 6)". Gone since Part J (a case of Theorem 5.16). |
| Proposition 6.12 | `26:prop:red` | P26, Section 3: (a) Lemma 26.2, l. 85-92; (b) Lemma 26.3, l. 94-117; (c) Lemma 26.4, the sentence "Consequently", l. 119-131 | PROVED, given results proved in the paper | V, Section 2.2, findings V6, V7 | Three lemmas -> one proposition with three parts, statements and outline only. The first two sentences of Lemma 26.4 (chi rises by at most 2 along an edge; the bounds for domain cycles and for the cycles of (i)) are in the outline. Gone since Part J. |

Sentences that are not numbered statements:

* Abstract. Rule 94 for every n >= 3 (3.47); rule 26: the clause on the computed values at k = 2 and k = 4 is dropped,
  "for even k >= 6 the value is open" is as in Section 5; dropped: that k* of rule 26 is not determined by a proof at the
  other ring sizes; rule 35 (6.1); one sentence on Lean. 258 words before, 257 now.
* Introduction, "The question" and "Results": brought into line with 3.1(c), 3.45 to 3.47, 6.6, 6.10, 6.11; the history of
  the text is taken out. "Computed for n <= 30": C26.5 of P26.
* Introduction, "Status of the proofs", first paragraph: rewritten. It says which proofs are printed in full, which report
  read which proof, and what the reports found. Dropped: that the verification of rule 26 did not re-prove Theorem 2.8,
  which lemmas were first stated as lemmas in the paper, and the sequence of the passes of November (these are in Parts A,
  C and F and in the statement on the use of AI). "Every computed value ... or checked by it": the values without a macro
  are the "claims" of `numbers.json`.
* Introduction, "Status of the proofs", the paragraph on Lean. Statements: LR, the tables "What is proved" (l. 320 ff.,
  442 ff., 535 ff., 649 ff.) and the statement files themselves (`lean/RingSize/TheoremA/Statement.lean`,
  `StatementRotation.lean`, `lean/RingSize/Rule154/Statement.lean`, `StatementMain.lean`,
  `lean/RingSize/Rule43_142/Statement*.lean`), which this session read next to the paper. Restrictions: LR, "Differences
  from the paper" of the section on rule 154 (items 1 to 4 and 6) and of the section on rules 43 and 142 (items 18, 19),
  and "Not formalized" of both. Not mentioned, because the Lean statement is equivalent or covers more: the form of
  in-trees and closed classes, the ring sizes n <= 2, the cycle {**0**} as a hypothesis. Axioms: LR, "Build and axioms"
  of each section, and `verify_lean_43_142/axiom_check.log`. "Checked by separate sessions ... in four reports": the
  four reports named; LR calls each reader "an independent session" or "a separate reader". The clause that was not read
  again: LR, l. 438-440 (the last clause of finding 4 of `VERIFICATION_lean_rule154.md`); the statements that were added
  after the first report were read by the second one (its header, "Checked"). No Lean proof: LR, "Not formalized". Lean
  was not run by this session.
* Introduction, "Changes since version 2": the only place of the paper that tells the history of the text, apart from the
  statement on the use of AI and "Code and data".
* Section 4, first sentence: Propositions 3.45 and 3.46 are excepted; they are finite case checks and do not have the
  three ingredients.
* Section 5, "Computed values and the open case": the first sentence is reworded (before: "nothing beyond (a) and (b) is
  proved"); two pointers to Proposition 6.12. Dropped: "the independent verification
  of that document recomputed only that a cycle with the smaller value exists" (on chi at n = 22). The reservation is
  obsolete: V, Section 4.1, recomputed chi on every cycle that contains 111 for even n <= 30, and n = 22 has 6 and 10.
  After Proposition 5.9: one sentence with the pointers to 6.11 and to Section 6.2.
* Section 6.1: the sentence on the reading of Young (1993) without "after the first version of this paper, which cited it
  as not read".
* Section 6.2, settled classes. Class 35: 6.1 and 6.2. Classes 60 and 90: the same facts as before, in another order.
  Dropped for class 35: that the selected cycles do not contain 101 at the multiples of 3 (contained in 6.1(d)).
* Section 6.2, class 22: C4, table "Class 22"; V, Section 4.1 and finding V14. "k* is known for 4 | n, n >= 8": 6.4(iii).
  R(n) and the set of the n at which the orbit of a single one reaches **0**: moved here from Section 6.3; "further ring
  sizes": `proofs_open_35_22/PROOF_22.md`, table of Section 1 (n = 5, 61, ...).
* Section 6.2, class 37, 45, 73: C4, the tables of the three classes; V14. The three conjectures are the rows tagged
  CONJECTURED. Rule 45 at n = 29: C4, "n = 29 was not computed"; at n = 25 and 27 the verification has no recomputation
  (n is odd, and there k* = 0 is proved).
* Section 6.2, class 122: Theorem 6.10, Corollary 6.8(ii); computed values: P122, C122.4 and C122.5; V, Section 4.1.
  "So the condition is not sufficient": CB is selected at n = 4, 6, 14 and 30, where k* = 1. The sentences on n = 2^k - 1
  and on the orbit of e_0 at other odd n were in Section 6.3 (Part H).
* Section 6.2, rule 26, first question: Lemma 26.3 (6.12(b)); C26.7 (condition (i) at n = 64, complete); C26.8 (condition
  (ii), SAMPLED); Conjecture 26.10. "The verification repeated it with code and a random sample of its own": V,
  Section 4.4. Second question: C26.5 and Section 5 of P26. The search on 400 000 random states at n = 64 is not
  mentioned.
* Section 6.2, "Rule 94": the paragraph is gone. Its questions are answered by 6.5, 6.6 and 3.45 to 3.47; its sentence on
  n = 5 and n = 7 and the computed numbers of cycles of doubled words stand after Theorem 6.6. P94, Section 5: "Nothing
  about the questions named in the paper's paragraph on rule 94 is left OPEN by this file".
* Section 6.2, "Rules 43 and 142": n = 3, as at the end of Section 3.2 (finding R9 of `REFEREE_NOTES.md`, whose part on
  rule 94 is settled by 3.45 and 3.46; that file is not changed).
* Section 6.3, opening: rewritten without the history. "They record no search of the literature": none of the seven proof
  documents and none of the three reports names a search for these statements. The results of the paper that the documents
  use are now named after each rule; for P94, P26 and P122 they are taken from Section 1 and the status table of each and
  from the table in Section 1 of V.
* Section 6.3, "Full proof and verification" for rules 94, 122 and 26: V, Sections 0, 2 and 4. The sentence on n = 64 for
  6.5(a) is unchanged. Dropped, because they are now proved: "Not treated: n = 3 and n = 4", "Computed only: the number of
  distinct cycles sigma^i C_Z", "the value k* = 1 for odd n is computed".
* Statement on the use of AI: a new paragraph on the Lean files (LR, the first lines of each section; headers of the four
  reports), the sessions of 15 and 22 December, the list of the statements that were proved on 8 and on 15 December. Of
  the older text only the references to "this paper" and "the present version" are changed, where they mean the first
  version or version 2, and "n >= 5" is added to "rule 94 with 3 not dividing n"; the text is divided into paragraphs.
* "Code and data": version 0.7, the folders `lean/` and `proofs_open_c/`.

Numbers. Every computed value enters through `make_numbers.py`, as a macro or, where the text has it in words or with a
ring size typed by hand (n = 10, 16, 22, 64), as a claim that the script checks; `numbers.json` names file and field for
both. New macros: `ExtNmax`,
`FortyFiveNotComputed`, `CheckerboardNotSelected`, `KoneOneTwentyTwo`, `ZeroOnlyOneTwentyTwo`, `SixtyFourSeedStates`,
`SixtyFourRandomFlips`, `SixtyFourTwoDomainFlips`, `LeanVersion`, `MathlibRelease`. Same name, longer range (now n <= 30):
`KposTwentyTwo` (from n = 3), `KzeroThirtySeven`, `KposFortyFive`, `KposSeventyThree`, `KzeroOneTwentyTwo` (from n = 4,
even n), `TwentySixEvenZero`, `TwentySixEvenPos` (from n = 6). Table 1: the second row for rule 94 has the value 1 at n = 4
(3.47), that for rule 26 the value 0 at n = 14 and n = 20 (6.11); `TableCompared` and `TableAgree` are 81 (78 before).

| values | read by `make_numbers.py` from | recomputed by `test_paper.py` from |
|---|---|---|
| closed classes and codes, n <= 30 (rules 22, 26, 37, 45, 73, 94, 122) | `proofs_open_c/out/g1/g1_R_N.txt`, `out/r22/dist22.txt`, `out/r26/analyze26_nN.txt`; compared with `data/ring_size/mechanisms.csv` for n = 8..22 | `verify_open_c/out/g1/g1v_R_N.txt` (code of the verification) |
| rule 26 at n = 64 | `proofs_open_c/out/r26/search64_seed2.txt`, `search64_domrand_s23.txt`, `search64_dom2_f3.txt` | `verify_open_c/out/r26big.txt` |
| versions of Lean and Mathlib | `lean/lean-toolchain`, `lean/lakefile.lean` | `lean/README.md`, `lean/lake-manifest.json` |

Claims without a number (`numbers.json`, "claims"): nine new ones; `94_n16_zero_outside_K` is gone with its sentence.

`test_paper.py`: 23 tests (13 before). New: the statements 3.45 and 3.46 from the definitions; 3.47 against the data files and
the verified graphs, n = 3..30; 6.6(c) by simulation for n <= 68 and 6.6(d) on the whole one-flip graph; 6.10; 6.11 and
6.12; the Lean paragraph against the files of `lean/`; the dates; the phrases that name statements of other documents; that
every numbered statement has a row in this file.
The day numbers and the numerals 15 and 25 have no entry in the allowlist any more: every date is compared with an exact
list. The numerals 26.1, 26.2, 26.4, 122.1, 122.2, 122.3 and 0.7 are admitted inside three phrases only. The test of the
values that Section 6.3 quoted from the documents of 8 December is replaced by one that compares the macros with the
output files of those documents.

Not taken into the paper: rule 26 on odd rings (P26, end of Section 4) and the searches at n = 34 to 46 (C26.9); that every
edge into a cycle with 111 starts at a domain cycle for n <= 30 (C26.5) and the spectrum of chi (C26.6); the values of
classes 45 and 73 at n = 4..7 and the codes missing on the closed classes (C4); the largest distance to {**0**} for rule 22;
the additional values of V, Section 4.2 (k* = 2 for rule 22 at n = 3, k* = 1 for rule 26 at n = 6, 10, 12); from LR, that
the value of k* for rules 43 and 142 with 4 not dividing n needs neither Lemma 3.24 nor Lemma 3.25.

Noticed in the sources and not used (the first and the third are corrected since, see "After the check" below):

* P122, Section 5, last row: "n = 2^k - 1, k >= 6: is {{0}} the only closed class: OPEN (n = 7, 15 computed ...)". The
  computations end at n = 30, so n = 31 (k = 5) is open too. The paper says "for larger k it is open".
* V, Section 0: "all 163 author files `proofs_open_c/out/g1/g1_R_N.txt`". The folder has 165; the two others are rule 45
  at n = 25 and n = 27, which the verification did not run.
* LR, section on rules 43 and 142, opens with "The statement files have not been read against the paper by an independent
  reader"; its last paragraph reports that reading. The section on Section 2 says that the changes made after the first
  report "were not read by a second reader"; the second report read them.
* `proofs_open_c/README.md`: "nothing is committed" describes the state before the merge.

Build: `build.sh` with pdflatex and BibTeX, 39 pages (36 before; 32 in version 2); no overfull line, no undefined
reference. The two figures are not changed: the PDF was built with the files of the repository (`build.sh` called with
an output folder); a call without one writes them again with the local Matplotlib, with the same pictures but other bytes.
`test_paper.py`: 23 passed.

Claude

### After the check of version 3 (21 December 2026)

Written by Claude, the reader outside the sessions. `VERIFICATION_paper_v3.md` compared the text above with its sources: no
false statement in a theorem, proposition, lemma or corollary, no gap in a proof, eleven findings W1 to W11. No numbered
statement and no proof was changed after it. Changed sentences, with the finding:

| finding | place | before | now |
|---|---|---|---|
| W1 | Section 6.2, class 22 | "For larger n both are open." | the exception that 6.3(c), (d) prove: {**0**} is not selected alone where the orbit of a single one does not reach **0**, in particular if 4 divides n and n is not a power of two |
| W2 | Section 6.2, class 122, last sentence | "it is not decided whether the orbit of e_0 reaches **0**" | "it is not proved ..."; at every such n <= 91 the orbit was computed, and it does not (`data/ring_size/seed_orbits.csv`; new macro `SeedOneTwentyTwoTop`; the test compares it with `verify_ring_size/phase2/out/seed_orbits_own.csv` at all 40 ring sizes and recomputes n <= 41) |
| W3 | the sentence before it | "at n = 3 the zero state is the only cycle, at n = 7, 15 this is computed" | at n = 7, 15 it is computed that there is no other closed class |
| W4 | statement on the use of AI | "On 22 December 2026 a session revised the text" | 21 December 2026. The date of the version stays 22 December 2026 |
| W5 | "Status of the proofs" | "What they did find is corrected: ..." | what they found about statements and proofs is corrected; five remarks not applied or in part (`VERIFICATION_paper.md`: D18, D22, D34, D36, D38), one inexact sentence that still stands in `report_ring_size.md` (`VERIFICATION_43_142.md`, B4) |
| W6 | after Theorem 6.6 | n = 5 and n = 7 "not reproduced here" | n = 5 is in the proof of Lemma 3.42; only n = 7 is not reproduced |
| W7 | Section 6.2, second paragraph | values "of the study for n <= 22" | the study has n = 8 to 22; all values come from the one-flip graphs of `proofs_open_c/` |
| W8 | statement on the use of AI | "rule 94 with 3 dividing n" | with n >= 6 |
| W9 | Section 6.2 | "Three of them are settled." | "For three of them it is settled at which n the index is 0." The values of k* for classes 60 and 90 at every power of two, which the report derives, are not added: that would be a new statement |
| W10, W12 | caption of Table 1 | "the paper has no statement that gives a value or a bound" | "the paper states no proved value and no proved bound" (after a first change that the check of the changes found inexact). The bound k* <= 1 for rule 26 at even n that is not a power of two, which the report derives from 5.9 and 2.2, is not added, for the same reason |
| W11 | `test_paper.py` | the tests of 6.6, 6.10, 6.11, 6.12 did not read the text of the statements | they do now; new tests for the results in the abstract and the introduction and for the ring sizes, residues and conjectures of Section 6.2. The 14 changes of the text that the report found unnoticed were repeated in a copy, with three more: all 17 are noticed. 25 tests |

The session that wrote the report then read the changed places (Section 12 of the report) and found five further points of
wording, W12 to W16, applied as it proposed: W12 above; W13, "Status of the proofs" and the statement on the use of AI say
that what is new or changed was checked, that the older proofs were not read again and that Lean was not run; W14, Section
6.2: "This graph has exactly one closed class at every ring size named here" -> "Where it was computed, ..."; W15, W16, this
file and the header of the report. "They are reduced in part" (class 22) became "The open questions are reduced in part"
with W1. The same session then read these last changes too and found them as proposed (hand-back of 21 December 2026, 23:08; it is
not part of the report).

The two comments marked `TODO` are gone. The statement on the use of AI now says what the check found and how its findings were
handled. Of the remarks in Section 8 of the report: the word count and the two missing entries of the list above are
corrected. The abstract still says that the proofs "share one structure", although Section 4 excepts the two finite cases
3.45 and 3.46.

Corrected in other files on the same day, each with a dated note: `proofs_open_c/PROOF_122.md`, Section 5, last row (k >= 5, not
k >= 6); `lean/README.md`, sections on Section 2 and on rules 43 and 142 (both readings have been done); `report_ring_size.md` and its template
`code/ring_size/report_template.md`, Section 7 (a note on the results of 15 December).

Build: 39 pages, no overfull line, no undefined reference. `test_paper.py`: 25 passed.

Claude

## Part J. Section 5.2: rule 26 at every ring size (22 December 2026)

Written by Claude, the reader outside the sessions, who also found the proofs (21 December 2026, after the check of version 3) and wrote the source
document. Source: S26 = `proofs_26_all/PROOF_26_all.md`, in the form that it has after its verification. Verification: V26 =
`VERIFICATION_26_all.md`, by a separate session that had not written the proofs. The numbers in S26 are its own (Lemma 1, ...); the table gives both.

**Numbers of the statements.** No statement of version 2 moved. New are 5.10 to 5.16 at the end of Section 5 and B.8 to B.10 at the end of Appendix B, four
numbered equations (4) to (7) and Figure 3. The two statements on rule 26 that Part I placed at the end of Section 6.3 (Theorem 6.11, Proposition 6.12) are gone:
6.11 is a case of 5.16; what 6.12 said is used, with proofs, in the proof of 5.16 and in B.9, and its part (c) is not needed any more. They were in the
repository (commit 51bddf2), but are in no archived version. Section 5 is divided into 5.1 (the text of version 2) and 5.2.

| no. | label | source | tag | verification | changes |
|---|---|---|---|---|---|
| Definition 5.10 | `26:def:gaps` | S26, Section 2 | none (definitions) | V26 | none |
| Lemma 5.11 | `26:lem:step` | S26, Lemma 1 and the corollary after it | PROVED | V26 | the corollary is part (c); "the state contains 111 when a source is killed", in S26 a remark after Lemma 1, stands in (b) |
| Lemma 5.12 | `26:lem:noincrease` | S26, Lemma 2 | PROVED | V26 | statement (4) of S26 is the last sentence of the lemma |
| Lemma 5.13 | `26:lem:flips` | S26, Lemma 3 | PROVED | V26 | stated for the cycle on which the orbit ends; the proof (Appendix B) shows p(Uy) <= 2 and p(y) <= 1 as in S26 |
| Theorem 5.14 | `26:thm:waves` | S26, Theorem 4 | PROVED | V26, findings R2, R3 | the number of long domains, M in S26, is written with the letter ell, because M is a set in Section 3.1 and in Section 5.1; so also below |
| Proposition 5.15 | `26:prop:exist` | S26, Proposition 5 | PROVED | V26 | (a), (b), (c) in one sentence; proof in Appendix B |
| Theorem 5.16 | `26:thm:all` | S26, Theorem 6 | PROVED | V26 | proof in Appendix B; the clause "it contains every cycle that does not contain 111" is from S26, Lemma 9 (odd n), and Proposition 5.9 (even n) |
| Lemma B.8 | `26:lem:arith` | S26, Lemma 7 | PROVED | V26, finding R12 | none |
| Lemma B.9 | `26:lem:edges111` | S26, Lemma 8 | PROVED | V26 | none |
| Lemma B.10 | `26:lem:odd` | S26, Lemma 9 | PROVED | V26 | "every cycle outside K contains 111" -> "K contains every cycle that does not contain 111" |
| Theorem 3.1(d) | `thm:main` | S26, Theorem 6 | PROVED | V26 | new part (d) |

Sentences that are not numbered statements:

* Abstract: "four rules" -> "five rules"; "and describe the selected cycles" -> "..., for rule 26 in part"; the sentence on rule 26 is new.
* Introduction: "for two reasons" -> "for three reasons", with two sentences on the third; "four of these classes ... and part of it for a fifth" -> "five of these classes"; the
  passage on rule 26 in "Results" is new; in "Status of the proofs" the report on S26, the false sentence in a remark of S26 (R1), the two sessions that checked the present version, and that
  there is no Lean proof of 3.1(d); one clause in "Changes since version 2".
* Section 3, the paragraph after Theorem 3.1: part (d), and that for rule 26 the selected set is not described completely.
* Table 1: the second row for rule 26 has a value in every cell, so the entries "1/2", ">= 1" and "--" and their explanation in the caption are gone.
* Section 4: one sentence on the second way in which the arithmetic of n enters for rule 26; the row for rule 26 of the table.
* Section 5, opening, and the paragraph "Computed values": before, "Computed values and the open case". Dropped, because the gap is closed: what is proved about the
  cycles that contain 111 at n = 2^k, the condition chi >= (n + 8)/3 and the values of chi at n = 22.
* After Proposition 5.9: one sentence with the pointer to 5.16; before, "For those of these n with n = 2 (mod 6) such a cycle exists ... Odd n is not treated: ...".
* Section 5.2, first paragraph: what of Section 5.1 holds for every n (S26, Section 1 and V26, finding R18).
* After Theorem 5.14: S26, the remark after formula (6) (the conditions are not sufficient, n = 12) and the last paragraph of Section 6 (carrier words; the example is n = 11,
  where version 2 had n = 16).
* After Theorem 5.16: the first moduli, the list to 130 and the Fermat form (S26, Section 0); "Computations" (V26, Section 4, and S26, Section 9).
* Section 6.1: item (v) of "What was not found"; the two searches of 21 December 2026 (recorded in S26, Section 10); the paper of Aguiar and Severino was read in part on that
  day, in a text extracted from the PDF.
* Section 6.2, "Rule 26": before, two open questions with the computations at n = 64. Dropped with them: the random and the exhaustive search at n = 64
  (`proofs_open_c/PROOF_26.md`, C26.7 and C26.8). They agree with Theorem 5.16, which says that there is nothing to find at n = 64.
* Section 6.3: the paragraph on rule 26 is gone.
* Statement on the use of AI: one paragraph; "Code and data"; Appendix B (opening).

Numbers. New macros: `WLemmaTop`, `WCycleTop`, `WDefTop`, `WWaveTop`, `WLowTop` (the ranges of the tests, from the output files of the verification, `verify_26_all/out/`; S26, Section 9, has the smaller
ranges of its own runs), `WListTop`, `WNotTwoModThree` (evaluated from (W2) and (W3)). Gone: `TwentySixSixteenCarrier`, `TwentySixTwentyTwoChi`, `TwentySixEvenZero`,
`TwentySixEvenPos`, `SixtyFourSeedStates`, `SixtyFourRandomFlips`, `SixtyFourTwoDomainFlips`, `TableCells`, `TableCompared`. `TableAgree` is 95: every cell of Table 1 has the value of a
theorem. New claim: `26_theorem_and_one_flip_graph` (n = 8..30, the graphs of 15 December); gone: four claims on rule 26.

`test_paper.py`: the test of 6.11 and 6.12 is replaced by five tests: the words of the statements 5.10 to 5.16 and B.8 to B.10; all of them on the whole state space for
n = 3..13, with the case of equality in 5.12, the remark on n = 12 and the count of the carrier words at n = 11; the states of 5.15 for all admissible n <= 130; the set W, computed from the
conditions of 5.15, against the congruences, the Fermat form, the data files (n = 4..22), the verified one-flip graphs (n = 3..30) and k_v from the definitions (n = 3, 4, 5, 7, 9); the sentences on rule 26 outside these statements.

Figure 3 is new (`make_figures.py`, function `fig_wave_26`); the files of the two older figures are not changed.

### After the check of Part J (22 December 2026)

Two separate sessions read the text of commit 297181d: the one that had verified S26 compared Section 5.2, Appendix B from the proof of 5.13 on, 3.1(d) and the passages on rule 26 with S26
(`VERIFICATION_26_all.md`, Section 9: R15 to R23); the one that had checked version 3 read everything else that had changed (`VERIFICATION_paper_v3.md`, Section 13: W17 to W29). Neither found a
false statement in a theorem, proposition or lemma. No numbered statement was changed after it. Changed places:

| finding | place | before | now |
|---|---|---|---|
| R18, W24 | Section 5.2, first paragraph | only "Lemma 5.2 and its proof hold for every n >= 3" | also what Definition 5.1 says about the moving frame and the carrier words, and Lemma B.3 (the one gap: Section 5.2 uses this for odd n) |
| R20, W17 | introduction, third reason | "which is possible for certain n only" | cycles that contain 111 exist for almost every n; for certain n only those with one or two short domains, the only ones that a single flip can enter from a cycle without 111 |
| R19 | Table 2, row 26, column (3) | "flips from domain states into cycles that contain 111: chi + 2" | the flip of Proposition 5.15 (others can leave chi as it is) |
| R21, W25 | Section 4 | "must come back to a long domain at times that are odd multiples of 2^(b-1) (Theorem 5.14)" | the time between two consecutive jumps over the same long domain; Lemma 5.13 named for "one or two" |
| R22 | Table 2, row 26, columns (1), (3) | chi only; "singleton group" | also p; "for odd n a short domain", Lemma B.10 |
| R23 | proof of 5.14 and the text after it | - | one reference (Step 1), the meaning of "a jump at time T" (Step 3), one half-sentence of the reason (Step 4), summation index Q (Step 5, (7)), "four long domains, of length 5" |
| W18 | `test_paper.py` | 30 of 38 changes of the text were not noticed | a fifth test for rule 26; the 38 changes were repeated in a copy: all are noticed |
| W19 | "Changes since version 2" | "Parts H and I" | "Parts H to J" |
| W20 | paragraph on Lean | "part (d) of Theorem 3.1" | "parts (c) and (d)" |
| W21 | "Code and data" | "contains the results of the earlier document" | "replaces the earlier document ... and answers the questions that the earlier one leaves open" |
| W22 | four places | "rule 26" or "Section 5" where only the first part is meant | "Section 5.1", "rule 26 on even rings"; "Sections 5 and 5.2" -> "Section 5.2" (introduction) |
| W23 | statement on the use of AI | "into the present version"; no date for what was done on 22 December | "into a first form of the present version, still without Section 5.2"; "All this was done on 21 and 22 December 2026" |
| W26 | "Computations" | "whose orbits end on a cycle that contains 111 exactly for the n in W" | "some of their orbits ... exactly if n is in W"; what the runs over all states do not reach (a >= 2), the run for one and two short domains (new macro `WLowTop`), and that only chosen or random states were examined beyond it |
| W27 | Section 6.1 | - | the wording of the two new queries is not recorded either |
| W28, W29 | this file; a comment in `make_numbers.py` | - | corrected above; corrected |
| remarks | Section 6.1; after Theorem 3.1; README | "proves nothing"; "For the other rules ... all indices k_v"; rule 26 not mentioned in "In plain words" | "states no theorem"; all k_v are determined for rule 26 too; one paragraph |

The session that wrote Section 13 read these changes too (hand-back of 22 December 2026, 01:26, not part of its report) and gave eight more points, all applied: two sentences of the paper (W26: "only" the states
of 5.15 beyond n = 42; W23: the order of the work), and wording in this file, in the tests, in S26 and in the README; the time between two jumps is now computed in `test_rule_26_on_all_states`.

R15 to R17 concern S26 (its Section 12). Of the remarks in Section 13 of the report, the letters with a second meaning (m, v, f) are not changed: no sentence is ambiguous.

Build: 45 pages (39 in the state of Part I), no overfull line, no undefined reference. `test_paper.py`: 29 passed.

## Part K. Rule 73 (22 December 2026)

Written by Claude, the reader outside the sessions, who also found the proof (in the night to 22 December 2026, after Part J). Source: S73 =
`proofs_73/PROOF_73.md`, in the form that it has after its verification. Verification: V73 = `VERIFICATION_73.md`, by a separate session that had not written the proof.

**Numbers of the statements.** No statement moved. New are 6.11 and 6.12 at the end of Section 6.3. (In Part I these two numbers belonged to statements on rule 26 that
Part J replaced; they are in no archived version.)

| no. | label | source | tag | verification | changes |
|---|---|---|---|---|---|
| Theorem 6.11 | `73:thm:main` | S73, formula (4) for (a), Theorem 1 for (b) | PROVED | V73 | "wall" is defined before the theorem; (b) adds S = K and gamma_min = m - 1 from Theorem 2.8 |
| Corollary 6.12 | `73:cor:class` | S73, the sentence after Theorem 1 | PROVED | V73 | as a corollary |

Sentences that are not numbered statements:

* Abstract: rule 73 in the sentence on rule 35; "this proof is" -> "these two proofs are".
* Introduction: "a sixth class" -> "two further classes", "for one of them from n = 10 on"; one sentence in "Results"; one clause in "What was known" (Wolfram's book, pp. 699, 954); the
  report V73 in "Status of the proofs"; "Parts H to K".
* Section 6.1: what Wolfram's book says about rule 73 (p. 699 and the notes on pp. 885 and 954, read on the web pages of the book on 22 December 2026; the note on p. 954 is among those read
  before, see Part B); item (vi) of "What was not found"; the three searches for rule 73.
* Section 6.2: class 73 moved from the open classes to the settled ones ("three" -> "four"); the conjecture is gone.
* Section 6.3, opening: rule 73; "Except for rule 73, they record no search of the literature".
* Section 6.3, the outline: S73, Section 2 (formulas (1a) to (4)), Lemmas 2 to 4, Proposition 5 with 6.1 to 6.6, Section 7. The numbers of steps are those of S73: "at most two" is Lemma 8(a), "at most
  five" Lemma 8(b) for odd M, "at most eight" the end of 6.6, "n/2 steps or more" formula (10).
* Statement on the use of AI: one paragraph; "Code and data"; the note of the entry `Wolfram2002` in `refs.bib`.

Numbers. No new macro; `KposSeventyThree` is now used for the range of the study.

`test_paper.py`: one new test, `test_rule_73`: the words of 6.11 and 6.12; walls on all states, one closed class with all codes that contains every cycle with at most one window of more than one cell, and an
edge from {**0**, **1**}, all n = 10..13 (walls n = 3..13); the verified graphs, n = 10..30; the numbers of steps in the outline on all states for n = 8, 10, 14, 16, 18, and for n = 36, 60, 84, 108, 132
from the output of S73. Changed: the lists of the settled and the open classes, the claims of the abstract and the introduction, the words of Section 6.2.

Dated notes were added to `proofs_open_c/README.md`, `proofs_open_c/COMPUTED_22_37_45_73.md` and `report_ring_size.md` (with its template).

Build: 46 pages (45 before), no overfull line, no undefined reference.

## Part L. Rule 37 (22 December 2026)

Written by Claude, the reader outside the sessions, who also found the proof (in the night to 22 December 2026, after the proof for rule 73). Source: S37 = `proofs_37/PROOF_37.md`, in the
form that it has after its verification. Verification: V37 = `VERIFICATION_37.md`, by a separate session that had not written the proof (the one that wrote `VERIFICATION_paper_v3.md`).

**Numbers of the statements.** No statement moved. New are 6.13 and 6.14 at the end of Section 6.3.

| no. | label | source | tag | verification | changes |
|---|---|---|---|---|---|
| Theorem 6.13 | `37:thm:main` | S37, Section 2 for (a), Theorem 1(c) for (b), Theorem 1(a), (b), (c) for (c) and (d) | PROVED | V37 | "quiet" is defined before the theorem; n >= 11 throughout; (b) adds gamma_min = m - 1 from Theorem 2.8 |
| Corollary 6.14 | `37:cor:class` | S37, the sentence after Theorem 1 | PROVED | V37 | as a corollary |

Sentences that are not numbered statements:

* Abstract: rule 37 in the sentence on rules 35 and 73; "these two proofs are" -> "These three proofs are".
* Introduction: "two further classes" -> "three further classes", "for two of them from n = 10 and n = 11 on"; one sentence in "Results"; the report V37 in "Status of the proofs"; "Parts H to L".
* Section 6.1: item (vi) of "What was not found"; the three searches for rule 37, which S37 records with their wording.
* Section 6.2: class 37 moved from the open classes to the settled ones ("four" -> "five"), with the computed values for n = 8, 9, 10; the conjecture is gone.
* Section 6.3, opening: rule 37; "Except for rules 73 and 37, they record no search of the literature".
* Section 6.3, the outline: S37, Section 2 (formula (1)), Section 3 (Lemmas 2 and 3), Lemma 4, Proposition 5 with Lemmas 6 to 8, Proposition 9, Section 7. "Borders" are the balls of S37; "in the longest case the disturbance passes one run in three steps" is Lemma 7.
* Statement on the use of AI: three sentences; "Code and data".

Numbers. No new macro; `KzeroThirtySeven` is now used among the settled classes.

`test_paper.py`: one new test, `test_rule_37`: the words of 6.13 and 6.14; part (a) and the first sentence of the outline on all states, n = 3..14; one closed class, its codes, the quiet states in it, n = 11..14; the verified graphs, n = 11..30. Changed: the lists of the settled and
the open classes, the claims of the abstract and the introduction, the words of Section 6.2.

Dated notes were added to `proofs_open_c/README.md`, `proofs_open_c/COMPUTED_22_37_45_73.md` and `report_ring_size.md` (with its template).

Build: 48 pages (46 before), no overfull line, no undefined reference.

## Part M. Rule 45 (22 December 2026)

Written by Claude, the reader outside the sessions, who also found the proof (in the night to 22 December 2026, after the proofs for rules 73 and 37). Source: S45 =
`proofs_45/PROOF_45.md`, in the form that it has after its verification. Verification: V45 = `VERIFICATION_45.md`, by a separate session that had not written the proof (the one that wrote V73).

**Numbers of the statements.** No statement moved. New are 6.15 and 6.16 at the end of Section 6.3.

| no. | label | source | tag | verification | changes |
|---|---|---|---|---|---|
| Theorem 6.15 | `45:thm:main` | S45, Lemma 3(a) for (a), Lemmas 2 and 3(b) for (b), Theorem 1 for (c) and (d) | PROVED | V45 | n >= 4 throughout; "period" is defined before the theorem; the sets A and B of S45 are written out |
| Corollary 6.16 | `45:cor:class` | S45, the sentence after Theorem 1 | PROVED | V45 | as a corollary, for (c) and (d) |

Sentences that are not numbered statements:

* Abstract: rule 45 in the sentence on rules 35, 73 and 37; "These three proofs are" -> "These four proofs are".
* Introduction: "for a fourth one for all n >= 4 except the powers of two"; one sentence in "Results"; the report V45 in "Status of the proofs"; "Parts H to M".
* Section 6.1: item (vi) of "What was not found"; the two searches for rule 45, which S45 records with their wording.
* Section 6.2, class 45: rewritten. The conjecture for even n is gone; what is said on n = 2^k is Theorem 6.15(d) and the table in Section 5 of S45 (n = 4, 8, 16, 32). It stays among the open classes because of n = 2^k >= 64.
* Section 6.3, opening: rule 45; "Except for rules 73, 37 and 45, they record no search of the literature".
* Section 6.3, the outline: S45, Section 3 for (a), Section 2 for (b), Section 4 for (c) and (d).
* Statement on the use of AI: three sentences; "Code and data".

Numbers. No new macro.

`test_paper.py`: one new test, `test_rule_45`: the words of 6.15 and 6.16; (a) and (b) on all states and cycles, n = 4..14; the closed classes, n = 4..13, and the verified graphs, n = 8..30 where they exist; the orbits of e_0 and **1** + e_0 for n = 4, 8, 16, and for n = 32 from the output of S45. Changed: the claims of the abstract and the
introduction, the words of Section 6.2.

Dated notes were added to `proofs_open_c/README.md`, `proofs_open_c/COMPUTED_22_37_45_73.md` and `report_ring_size.md` (with its template).

Build: 49 pages (48 before), no overfull line, no undefined reference.

Added on the morning of 22 December 2026, after all readings: in Section 6.2, class 45, the value at n = 64 (k* = 0, because the orbit of **1** + e_0 does not end on {**0**, **1**}), and "For $n=2^k\ge128$" instead of "For $n=2^k\ge64$"; one sentence at the end of the statement on the use of AI. Source: S45, Section 5 and Section 10, with the
programs and outputs in `proofs_45/`. `VERIFICATION_45.md`, Section 10, checks it (findings Z1 to Z5, all worked in; S45, Section 10). `test_paper.py`, `test_rule_45` and `test_section_on_open_cases`, read the new words and the output of the recomputation.

### After the reading of Parts K to M

The text of Parts K to M (commit b1fc09c) was read by the two sessions that had verified the documents: the paragraphs on rules 73 and 45 in `VERIFICATION_45.md`, Section 9 (findings P1 to P10), the paragraph on rule 37 and all other changes in
`VERIFICATION_paper_v3.md`, Section 14 (X1 to X18). No theorem and no corollary had to be changed. Changed places in the paper:

* 6.11, outline: "one with the mirror symmetry of e_0" -> "one that is fixed by the reflection i -> -i and whose runs of ones begin and end on even cells, like the states on the orbit of e_0" (P1; the old sentence was false); the cycles in question have walls (P2, twice); the
  states are described by the distances and by which neighbouring ones have a one between them (P3); "single flips" -> "paths of G1" (P4).
* 6.13, outline: an interval between two borders may also read 01, 10 or 010 (X4, twice); the case that the orbit ends on {**0**, **1**} (X5).
* 6.15, outline: one sentence on the second case of (d) (P9).
* Introduction: the sentence on the numbers of classes (X18); "Status of the proofs" names V45 for the paragraphs on rules 73 and 45 (P8).
* Section 6.1: the searches for rules 73, 37 and 45 were not checked either (P5, X6); a sentence on the fixed points of rules 37 and 45 with a new reference, `DonosoLeiva2025` (X7).
* Section 6.2, class 45: n = 29 was computed in the verification (P6); the values of k* at n = 4, 8, 16, 32 (X11).
* Statement on the use of AI: what V73 found (P7, X10); who wrote the paragraphs and who compared them (X9). "Code and data": where the computations for class 122 are (X12).

Other files: `README.md` (X1, X2, X3, X13, X18), `.zenodo.json` (X18), `proofs_73/PROOF_73.md`, Section 9 (X8), this file (X2, X15), the heads of `VERIFICATION_37.md` and `VERIFICATION_45.md` (X14). `test_paper.py`: the docstrings (P10, X16); the new words of the outlines for rules
73 and 37 and of the introduction (X17); an example on 36 cells that shows that the condition of P1 is needed; the line for n = 29 in `verify_45/out/graph45.txt`. The session that had written V73 and V45 read these changes afterwards (`VERIFICATION_30.md`, Section 9); see Part N.

Build: 49 pages, no overfull line, no undefined reference.

## Part N. Rule 30 (22 December 2026)

Written by Claude, the reader outside the sessions, who also found the proof (in the night to 22 December 2026, after Part M). Source: S30 = `proofs_30/PROOF_30.md`, in the form that it has after its verification. Verification: V30 =
`VERIFICATION_30.md`, by a separate session that had not written the proof (the one that wrote V73 and V45).

**Numbers of the statements.** No statement moved. New are 6.17 and 6.18 at the end of Section 6.3.

| no. | label | source | tag | verification | changes |
|---|---|---|---|---|---|
| Theorem 6.17 | `30:thm:main` | S30, Lemma 3(a) for (a), Lemmas 2 and 3(b) for (b), Theorem 1(a) for (c) | PROVED | V30 | n >= 4 throughout; "checkerboard state" for the alternating states of S30; the cycle Q and the rotations of w are written out |
| Corollary 6.18 | `30:cor:class` | S30, the sentence after Theorem 1 | PROVED | V30 | as a corollary, for (c) |

The paragraph after the corollary, on the ring sizes that (c) leaves out, is S30, Theorem 1(b), (c) (PROVED) with the values of (d) (COMPUTED: orbits for n = 10, 12, 20, 24, 40, 48; the definitions for n = 3, 5, 6).

Sentences that are not numbered statements:

* Abstract: rule 30 in the sentence on rules 35, 73, 37 and 45; "These four proofs are" -> "These five proofs are".
* Introduction: one sentence in "Results"; the report V30 in "Status of the proofs"; "Parts H to N". Rule 30 is not among the classes whose index changes with n in the range of the study, so the counts of classes do not change.
* Section 6.1: item (vi) of "What was not found"; the three searches for rule 30, which S30 records with their wording.
* Section 6.2: a paragraph "Rule 30" at the end; class 122: the sentence on the ring sizes 4 and 2^k +- 2 (a pattern of the computed values up to n = 30, not a statement on all n).
* Introduction and Section 6.2: "changes with n" -> "it depends on n whether k* = 0"; the old words were not exact, because k* also changes, between 1 and 2, for classes 18 and 146 (`data/fw_sweep.csv`); Section 6.2 names these two classes now. Found by the reader on 22 December 2026.
* Section 6.3, opening: rule 30; "Except for rules 73, 37, 45 and 30, they record no search of the literature".
* Section 6.3, the outline: S30, Section 3 for (a), Section 2 for (b), Section 4 for (c).
* Statement on the use of AI: two sentences on rule 30, and the last sentences of the paragraph for four rules instead of three; "Code and data".

Numbers. No new macro.

`test_paper.py`: one new test, `test_rule_30`: the words of 6.17 and 6.18; (a) and (b) on all states and cycles, n = 4..14; the closed classes, n = 4..13; from the outputs of S30 the graphs for n = 7..24, the orbits for n = 40 and 48, and k* at n = 3, 5, 6. Changed: the claims of the abstract and the introduction; the 13 classes and classes 18 and 146, from `data/fw_sweep.csv`; the sentence on class 122 in Section 6.2.

The session that wrote V30 compared the paragraph on rule 30 with S30 and read all changes since the reading of Parts K to M (V30, Section 9, findings Y1 to Y9; no theorem and no corollary had to be changed). Changed after that, and read by no separate session: the range in the sentence on the 13 classes of the study (Y1); "not one of
the classes of the study" in the statement on the use of AI (Y2); what the reports V45 and V30 decided by computation, in the last sentences on rules 45 and 30 (Y3); a sentence on two notes of Wolfram's book on rule 30 in Section 6.1 (Y4); who read what, in "Status of the proofs" and in the statement on the use of AI (Y5); the heads of V30,
V37 and V45 (Y6); one more phrase in `test_rule_37` (Y7); two places in S30 (Y2, Y8) and the docstring of its tests (Y9).

Build: 50 pages (49 before), no overfull line, no undefined reference.

## Part O. After the second readings (23 December 2026)

On 23 December 2026 five sessions of Claude Opus 5.6 read the five proof documents of 21 and 22 December a second time, one document each: `SECOND_READING_26_all.md`, `SECOND_READING_73.md`, `SECOND_READING_37.md`,
`SECOND_READING_45.md`, `SECOND_READING_30.md`, with their programs and outputs in `second_reading_26_all/`, `second_reading_73/`, `second_reading_37/`, `second_reading_45/`, `second_reading_30/`. Each read its document before it opened
the report of the verification, and compared the paragraphs of the paper on its rule with the document. None found a false statement in a theorem, proposition or lemma, or a gap in a proof; one sentence of the paper was false as it was written (rule 37, O1). They have eight findings, all minor; the heads of the five reports say how each was handled.

On the same day five further sessions of Claude Opus 5.6 read a second time six older proof documents, on which Section 6.3 and Propositions 3.45 and 3.46 rest: `SECOND_READING_35.md`
(`proofs_open_35_22/PROOF_35.md`), `SECOND_READING_22.md` (`proofs_open_35_22/PROOF_22.md`), `SECOND_READING_94_zero_8.md` (`proofs_open_94_122/PROOF_94_zero_8.md`), `SECOND_READING_open_c_94.md`
(`proofs_open_c/PROOF_94.md`) and `SECOND_READING_122.md` (`proofs_open_94_122/PROOF_122.md`, `proofs_open_c/PROOF_122.md` and Lemmas R1 to R4 in Section 7.1 of `verify_ring_size/part2_154/PROOF_154.md`),
with their programs and outputs in `second_reading_35/`, `second_reading_22/`, `second_reading_94_zero_8/`, `second_reading_open_c_94/`, `second_reading_122/`. Each compared the statements of the paper
on its subject with the documents; the reports say in which order the documents, the earlier reports and the programs were read. They have 22 findings (3, 5, 5, 3 and 6 in the order above). One is a
wrong statement: the last sentence of Corollary R5 of `PROOF_154.md`, which the paper and the documents on rule 122 do not use, claimed one direction of an equivalence that is not proved. One is a line
that was missing in the proof of Theorem C of `proofs_open_94_122/PROOF_122.md` (Theorem 6.7 of the paper), which the reading supplied. One is on the wording of a numbered statement of the paper,
Proposition 6.4(iii). The others concern remarks, summaries and status entries of the documents, pointers to an earlier form of the paper, a quotation, one sentence of `VERIFICATION_open_94_122.md`, and
the description of tests and scripts. The heads of the five reports say how each finding was handled; two arguments that readers added of their own (a supplement on rule 22, a proof for rule 94 at
n = 6) were not taken over.

Claude, in the conversation in which the readings were started, made the changes for the first set, and a copy of that conversation those for the second. One numbered statement of the paper was changed, Proposition 6.4(iii), in its wording (row below); no other. Changed places of the paper:

| finding | place | before | now |
|---|---|---|---|
| rule 37, O1 | Section 6.2, "Class 37" | "Computed up to n = 30, k* = 0 at n = ..." (no lower end; k* = 0 at n = 6 and 7 as well) | "Computed for 8 <= n <= 30, k* = 0 at n = ..." |
| rule 73, O2 | Section 6.3, the outline for rule 73 | "The cells between two consecutive walls, a window" | "(all cells outside the wall, if there is only one)" added, as in S73, Section 2 |
| rule 30, O1 | Section 6.3, the paragraph after Corollary 6.18 | "For the ring sizes that (c) leaves out" | "For the ring sizes n >= 10 that (c) leaves out": S30 has no such reduction for n = 5 and 6, which the next sentence gives as computed |
| class 22, O2 | Proposition 6.4(iii) | "If 4 \| n: k* = 1 if n is a power of two (n >= 8), and k* = 0 otherwise." Read literally, "otherwise" includes n = 4, where R(4) holds and k* = 1 (computed) | "If 4 \| n and n >= 8: k* = 1 if n is a power of two, and k* = 0 otherwise.", as Theorem 22.9(iii) of `PROOF_22.md` now has it. Part H, the row of Proposition 6.4, is unchanged |
| - | statement on the use of AI | "what was changed after that no one has read again" | "what was changed after that was read by no session before the second readings described below"; one new paragraph on the second readings of both sets of documents |
| - | title; introduction, "Changes since version 2" | "Version 3, 22 December 2026"; "Parts H to N" | "Version 3, 23 December 2026"; "Parts H to O" |

Changed in the documents, where their last sections list it: S26, proof of Lemma 7 (rule 26, O1); S73, proof of Lemma 4(a) and the table of Section 0 (rule 73, O1 and O2); S37, "Starting point" (rule 37, O2); S45, Section 5 (rule 45, O1 and O2).
Changed in the older documents: `proofs_open_35_22/PROOF_35.md` (Sections 1, 4, 5 and 7; class 35, O1 to O3) and `PROOF_22.md` (a dated note, the summary, Sections 1, 2 and 3; class 22, O1 to O5), with the `README.md` of
their folder; `proofs_open_94_122/PROOF_94_zero_8.md` (a dated note, Section 6; rule 94, O1, O2, O5 of its reading and O3 of the reading of `proofs_open_c/PROOF_94.md`) and `PROOF_122.md` (a dated note, Sections 0, 2
and 4a; rule 122, O2, O3, O5), with the `README.md` of their folder and the docstring of `scripts/07_doubled_cycles_in_K.py` (rule 94, O4); `proofs_open_c/PROOF_94.md` (a dated note, Section 4; O1, O2), with two
stored outputs in `out/r94/` and two calls in `scripts/run_all.sh`, and `proofs_open_c/PROOF_122.md` (Section 0; rule 122, O4); `verify_ring_size/part2_154/PROOF_154.md`, Section 7.1 (Corollary R5 and a dated note; rule 122,
O1, O5, O6). Each of the six proof documents has a last section that lists its changes; `PROOF_154.md` has the note only. `VERIFICATION_open_94_122.md` has a dated note under its title (rule 94, O3); its text is unchanged.
Rule 45, O2: all 2621 stretches of the orbit at n = 64 were recomputed once more (23 December 2026, 03:20 to 05:21 CET; no stretch differs, the link is verified again), with `proofs_45/scripts/verify64r.c` (new: `verify64.c` with a record of the
finished stretches). New or changed for this: `proofs_45/out/n64/verify.txt` (run 3 appended), `proofs_45/out/n64/record3.txt` (new), `proofs_45/PROOF_45.md` (Sections 5, 6 and 11), `proofs_45/test_45.py` (one new test, on the record and the final lines of
run 3), `SECOND_READING_45.md` (head), and `second_reading_45/verify64r_check/` (new: the report and the programs of a further session of Claude Opus 5.6, which read `verify64r.c` against `verify64.c` before the run had ended).
Other files: `paper/build.sh` (see "Build" below); `README.md` and `.zenodo.json` (the second readings of both sets; the date of version 3; "25 November to 23 December 2026"); `CITATION.cff` (`date-released`, which was the date of version 3 of the paper and is so again; the release itself is not made, and the date has to be looked at when it is).

Numbers. No new macro.

`test_paper.py`: the dates of the text (23 December 2026 twice, 22 December 2026 once now) and the phrase "Parts H to O". One new test, `test_sentences_changed_after_the_second_readings`: the new words of the four changed sentences (class 37, Proposition 6.4(iii), the outline for rule 73, the paragraph after Corollary 6.18), that the old words are gone, and from `data/fw_sweep.csv` the two values that made two of the old sentences false as written (k* = 0 for rule 37 at n = 6 and 7; k* = 1 for rule 22 at n = 4). The reading of the changes had found that no test read these sentences. The two new paragraphs of the statement on the use of AI are read by no test but for their dates.

A separate session of Claude Opus 5.6 that had made none of the changes then read all of them, finding by finding (`SECOND_READINGS_CHECK.md`; 23 December 2026, 02:22 to 02:32 CET by its own record). It found no wrong mathematics in a changed place,
28 of the 30 findings handled as the heads of the reports said, and twelve points of its own (C1 to C12) on the record, on unfinished places and on wording. The head of its report says how each was handled. What was changed after
it was read by no separate session: these twelve points, the texts on the run at n = 64 (the program of that run was read by a further session, see "Rule 45, O2" above), the two new tests, the change of `build.sh`, and this paragraph. Last of all, "line by line" became "statement by statement" in the new paragraph of the statement on the use of AI and in the last sections of S73, S37 and S45:
the reports on rules 26 and 30 say of themselves that they read line by line; the three others give a verdict for each statement and do not use these words.

Later on 23 December 2026, after the commit of all this (57aeb00), two further sessions of Claude Opus 5.6 read a second time two parts of the paper that are proved in its own text and are not formalized in Lean: Section 3.3 with
Appendix A (rule 94; `SECOND_READING_paper_94.md`, programs and outputs in `second_reading_paper_94/`), and Section 5.1 with Lemmas B.1 to B.7 of Appendix B (rule 26 on even rings; `SECOND_READING_paper_26_even.md`,
`second_reading_paper_26_even/`). The third such part, Section 5.2 with Lemmas B.8 to B.10 and the other proofs of Appendix B, had been read in its proof document (`SECOND_READING_26_all.md`). Each gave a verdict for every
numbered statement of its part (for rule 94: Lemma 3.29 to Theorem 3.43, Remark 3.44 and Proposition A.1; of Propositions 3.45 to 3.47 it read the statements only), tested the lemmas on all states of small rings with programs of its own, and compared the sentences on its rule in the abstract, the
introduction and Section 4 with what is proved. Neither found a false statement or a gap in a proof; the proof of Lemma 3.36 left two steps to the reader. They have six findings (4 and 2), all on wording or minor. No numbered
statement was changed but Definition 5.1, in its wording. Changed places of the paper:

| finding | place | before | now |
|---|---|---|---|
| rule 26, O1 | Section 4, after the list | "By Lemma 2.3 the moves of (3) are edges of G_1": Lemma 2.3 needs two different cycles, and a flip of a free cell of a domain state can stay on its cycle (n = 10, x = 1001000000: F^10 x = x + e_7) | "a flip of (3) that leads to another cycle gives an edge of G_1, in both directions when both states are periodic; a flip that leaves the quantity unchanged can also stay on its cycle. Swap and split of rule 94 consist of two such flips each, through a cycle of period 2." (the second sentence and "flip" for "move": point E3 of the reading of the changes) |
| rule 94, O2 | Section 4, the same paragraph | "so that it is selected by Theorem 2.8" | "(for rule 94, where it is the set of the block words with a = 0 and consists of three closed classes, together with Lemma 2.4)" added, as in Step 5 of the proof of Theorem 3.43 (the words on the block words: point E4) |
| rule 94, O1 | caption of Table 2 | the number a of short blocks was not named as a second quantity | one clause added: on the block words a second number takes over, the number a of short blocks, and for 3 \| n, n >= 6, the set that no single flip leaves consists of the block words with a = 0 |
| rule 94, O4 | Section 3.3, paragraph "Idea" | no range; two of its sentences are false at n = 3 | begins with "Let n >= 5." |
| rule 94, O3 | Appendix A, proof of Lemma 3.36 | two steps left to the reader | two clauses in brackets: why periodicity under the composed map is periodicity under 1 + tau, and why a state that is doubled for both p is constant |
| rule 26, O2 | Definition 5.1 | "the number of cyclically consecutive pairs of ones whose cells have different parity": for exactly two ones this could be read as 1 | "the number of ones of x whose next one in cyclic order lies on a cell of the other parity", with the case of exactly two ones named |
| point E1 of the reading of the changes | Table 2, row of rule 154 | "inside M every flip joins two cycles in both directions": such a flip can stay on its cycle (n = 4: 1100 and 1110), as Lemma 3.8(a) says | "inside M a flip stays on its cycle or joins two cycles in both directions" |
| - | statement on the use of AI | - | the sentences on these two readings, after the paragraph on the second readings of the documents |

Other files for this: `README.md` (an entry in the list of version 0.7, and a sentence in its statement on the use of AI), `.zenodo.json` (one clause), and `test_paper.py`: `test_sentences_changed_after_the_second_readings`
now also reads the new words at five of these places, that the old words are gone at four of them, and computes the examples at n = 10 (rule 26) and n = 4 (rule 154). Claude made the changes in the conversation that started the readings. A separate session of Claude Opus 5.6 then read these changes (`SECOND_READINGS_CHECK_paper.md`, programs in `second_readings_check_paper/`):
every changed place is right as mathematics, and the six findings are handled as the heads of the two reports say. It has seven points of its own: the entry of Table 2 for rule 154, which had the fault of the sentence of Section 4 that
had just been corrected (E1, row above); a sentence of the record that forgot Section 5.2 (E2); two on the wording of Section 4 (E3, E4); and three on the record (E5 to E7). The head of its report says how each was handled. What was
changed after it was read by no separate session.

Last on that day, after the commit of these changes (177d1fb), two further sessions of Claude Opus 5.6 read further parts of the paper in its own words, most of which had so far been read a second time in the documents. One read Section 5.2 with
the second part of Appendix B, that is, rule 26 for every ring size (`SECOND_READING_paper_26_all.md`, `second_reading_paper_26_all/`): every numbered statement from Definition 5.10 to Theorem 5.16 and Lemmas B.8 to B.10 is
right for its range, and every printed proof is complete. The other read Remark 3.44, Propositions 3.45 and 3.46 with their proofs, Corollary 3.47, Section 6.2 and the statements and outlines of Section 6.3
(`SECOND_READING_paper_rest.md`, `second_reading_paper_rest/`): the two proofs are complete, the corollary leaves out no n, every numbered statement of Section 6.3 is a statement that its document proves, with the same range
and the same hypotheses, and the computed values of Section 6.2 that it compared agree with the data (not compared: the value at n = 64; the report lists what else it did not check). They have three findings, all minor. Changed places of the paper:

| finding | place | before | now |
|---|---|---|---|
| Section 5.2, O1 | the remark after Theorem 5.14 | "a = 0, l = 2, p = 6 satisfy them at n = 12, where no cycle contains 111", without a reason | "are the only values that satisfy them at n = 12, but (7) also gives p 2^a <= l (2^a + 1), which they violate; so no cycle contains 111 there" (S26, in brackets after its formula (6)) |
| the rest, O1 | Section 6.3, outline for Theorem 6.13(b) | "So there is a cycle that can be reached from every cycle ...": the steps before it cover only the n that 6 does not divide | the two cases are separated; for n = 6m the two flips through the cycle of the explicit state, in each direction, as in the proof of Theorem 1(c) of S37 (computed again at n = 12, 18, 24). With points G2 and G3 of the reading of these changes: the flip of the zero state, "every quiet state with m runs", "a rotation of the explicit state", "a suitable quiet state with m - 1 runs" |
| the rest, O2 | Section 6.2, "Class 45" | no place named for the orbits at n = 4, 8, 16, 32, 64 | one bracket: the orbits are in `proofs_45/out/`; at n = 64 the orbit was followed until a state that is not constant recurred up to a rotation ("that is not constant": point G8) |
| - | statement on the use of AI | - | the sentences on these two readings |

No numbered statement was changed. Other files for this: `README.md` (the entry in the list of version 0.7 and the sentence in its statement on the use of AI), `.zenodo.json` (one clause), and `test_paper.py`
(`test_sentences_changed_after_the_second_readings` reads the new words of the three places, that the old words of the first two are gone, and computes the bound at n = 12). A separate session of Claude Opus 5.6 then read these changes (`SECOND_READINGS_CHECK_paper.md`, second part;
programs in `second_readings_check_paper/part2/`): the three changed places are right as mathematics, and the three findings are handled as the heads of the two reports say. It has eight points: a wrong sentence in the head of a
report (G1); two on the new sentences of the outline for Theorem 6.13(b) (G2, G3, row above); three on what the record says of these readings (G4 to G6); the docstring of the test and the build (G7); and the words "that is
not constant" (G8). The head of that part says how each was handled. What was changed after it was read by no separate session.

Build: 51 pages (50 before; the changes after the second readings of the paper's own text add the page), no overfull line, no undefined reference. `build.sh` now runs LaTeX once more as long as LaTeX asks for another run, at most three more times, and fails if it still asks: with the new text its three
passes left one page reference behind (point C11 of the reading of the changes). The PDF in `paper/` is from this build.

Claude
