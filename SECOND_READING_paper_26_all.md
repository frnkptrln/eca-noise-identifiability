# Second reading: rule 26 for every ring size (Subsection 5.2 of the paper, with the second part of Appendix B)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session. The report below is unchanged; its line numbers are those of
> `paper/ring_size_paper.tex` at commit 177d1fb. `/home/claude/wt/r73` is this repository on the branch `rules-73-37-45-30`. The programs and outputs of the reading session are in `second_reading_paper_26_all/`, as it left them.
>
> * O1: applied as proposed: the remark after Theorem 5.14 says that a = 0, l = 2, p = 6 are the only values that satisfy (a) and (b) at n = 12 and that they violate p 2^a <= l (2^a + 1), which follows from equation (7).
>   The two other examples of the remark are left as they are.
> * "Not a finding, but to be kept in step": the statement on the use of AI, `README.md` and `paper/TRACE.md`, Part O, now name this reading.
> * A separate session then read the changes (`SECOND_READINGS_CHECK_paper.md`, second part).

* Date: 23 December 2026, 06:04 (Europe/Berlin).
* Reader: a session of Claude Opus 5.6 (this is what my system states).
* Object: `/home/claude/wt/r73`, commit 177d1fb (as given in the task), `paper/ring_size_paper.tex`, sha256 (first 16 digits) 58d4b33f5679bf55. Line numbers are those of this file; statement numbers are those of the PDF.

## Verdict

Every numbered statement of Subsection 5.2 and of the second part of Appendix B is correct for the whole range it claims, and every proof that the paper prints is complete.
There is one minor finding: the remark after Theorem 5.14 states a fact about n = 12 without its reason, which the proof document gives.
The abstract, the introduction, Theorem 3.1(d) and Section 4 say about rule 26 what Subsection 5.2 proves, and no more.

## Verdict per statement

All proofs are printed in the paper; none is only a reference to the document. "Tested" names my own programs; the ranges are in the section on computations.

| statement | label | claims | rests on | verdict | tested |
|---|---|---|---|---|---|
| Definition 5.10 and the text after it, (4) | `26:def:gaps`, `26:eq:parity` | n >= 3; lengths odd; chi = n mod 2 for x other than 0; agrees with Definition 5.1 for even n | - | complete | all states |
| Lemma 5.11 (a), (b), (c) | `26:lem:step` | every state with chi >= 1, n >= 3 | 5.2 | complete | all states |
| Lemma 5.12 | `26:lem:noincrease` | every state, n >= 3; the two cases of equality | 5.11; 5.6 for chi = 0 | complete | all states |
| Lemma 5.13 | `26:lem:flips` | every flip of every state with p = 0; p <= 1 for even n >= 4 and chi = 0 | 5.12 with its proof | complete | all flips |
| Theorem 5.14 (a), (b), (c), last sentence | `26:thm:waves` | every cycle with 111, n >= 3; necessary conditions only | 5.11, 5.12, Lucas | complete | all cycles; Steps 1, 3, 4, 5 followed domain by domain |
| Proposition 5.15 | `26:prop:exist` | every admissible (a, l, p) with p = 1, 2 | 5.11, 5.14, 2.3 | complete | 279 cases, n <= 600, a <= 4 |
| Theorem 5.16 | `26:thm:all` | k* for every n >= 3 | 2.2, 2.8, 5.6 to 5.9, 5.12 to 5.14, B.5, B.8 to B.10 | complete, given the results of 5.1 and Section 2 | k_v from the definitions, n = 3..16; stored data to n = 30 |
| Lemma B.8 | `26:lem:arith` | n >= 3; even n; n = 2^k, k >= 2 | - | complete | n <= 20000; 2^k, k <= 14 |
| Lemma B.9 | `26:lem:edges111` | both directions, n >= 3 | 2.3, 5.13, 5.14, 5.15, B.8 | complete | n = 3..24 |
| Lemma B.10 | `26:lem:odd` | odd n >= 3 | 2.3, 5.12, 5.13 (proof), 5.14 | complete | through k_v, odd n = 3..15, and the stored graphs, odd n = 9..29 |
| Remark after Theorem 5.14 (lines 1850 to 1852) | - | n = 12, 11, 22 | - | true; reason not given (O1) | yes |

### Boundary cases that I followed by hand

* n = 3: the domain states have one domain of three cells; the cells j - 2, j - 1, j are distinct, so Lemma 5.2 applies. The flip 101 -> 111 has p = 3 and goes to 000. In Theorem 5.16, e_0 + e_2 has the gaps 2 and 1 and is a domain state.
* n = 4: no domain state and no cycle with p >= 1; the k_v of the proof are 0, 1, 1, 2, 1, 1, 2, 2, as computed.
* n = 5: the only case with l = 1 in Proposition 5.15 (a = 0, p = 2). There -1 = d + 1 and d + 2 = 0; both sentences of the proof hold.
* n = 6: x = e_0 + e_2 + e_3 has the lengths 3 and 3. n = 7: not in W. n = 8: in W and a power of two, k* = 1.
* One domain (c = 1, odd n): its length is n >= 3, so nothing is killed and no short domain exists. Two domains: D_(i-1) = D_(i+1); the two ways to assign a short domain in Lemma 5.12 still exclude each other, by whether s_(i+1) is killed.
* Only one non-empty A_i in Lemma 5.12: the number of steps is c, a full turn, and the parity argument holds.
* Long domains of length 3 (r = 1): in Step 3 the values are 0 at T and 1 at T + 1, so the next jump is at T + 2 = T + r + 1. In Lemma 5.13 this is the only length that gives three short domains at once.
* Step 4 with l = 1 (X^+ = X) or p = 1 (S' = S), and with a jump of S' already at T + r: the argument holds. It uses the r of X only, so equal lengths are not assumed.
* Powers of two: n in W for odd k only through (W1); at n = 2^k with even k >= 4 no cycle with 111 has gamma = m. If both flips of a path from {0} fall in one step, w = e_i, and chi(w) = 0 because the gap n is even.
* Residue classes: 2 mod 20 and 2 mod 72 start at 22 and 74, since n = 2 is excluded; 11 and 37 are the first elements of (W3). The introduction leaves out 2 mod 72, which lies in 2 mod 3.

## Findings

By seriousness: wrong statement 0; gap in a proof 0; status or range that claims more than is shown 0; wording 0; minor 1.

### O1. The remark after Theorem 5.14 gives no reason for n = 12 (minor)

Place: line 1850. "The conditions in (a) and (b) are necessary, not sufficient: a = 0, l = 2, p = 6 satisfy them at n = 12, where no cycle contains 111."

The sentence is true. The paper does not say whether its last clause is proved or computed. It follows from equation (7) (`26:eq:lap`), which stands in the proof just before: each of the p numbers L_Q is at least 2^a, so p 2^a <= l (2^a + 1), and here 6 > 4. The triple (0, 2, 6) is the only one that (a) and (b) allow at n = 12. The document has this reason (in brackets after its formula (6)); the paper dropped it. No proof uses the remark.

Proposed: "The conditions in (a) and (b) are necessary, not sufficient: $a=0$, $\ell=2$, $p=6$ are the only values that satisfy them at $n=12$, but~\eqref{26:eq:lap} also gives $p\,2^a\le\ell(2^a+1)$, which they violate; so no cycle contains $\code{111}$ there."

If wanted, the two other examples can carry their source as well: the cycles at n = 22 exist by Proposition 5.15, and "one of two" at n = 11 is a computed count.

Earlier reports: `VERIFICATION_26_all.md`, R11, asked for this inequality in the document, where it was added. Neither report says that the paper lacks it.

### Not a finding, but to be kept in step

Lines 2672 to 2673 say that Section 5.2 with the rest of Appendix B "had been read in its proof document". This is true of commit 177d1fb. If this report is filed, the sentence and the count "two further sessions" need the present reading.

## Abstract, introduction, Section 3, Section 4

* Abstract (lines 71 to 73) and introduction (lines 122 to 127), Theorem 3.1(d): the three cases of k*, the residue classes and the short form for even n are those of Theorem 5.16 and Lemma B.8. "The first of which are" and "further ones with larger moduli" cover (W2) and (W3).
* Lines 99 to 101: "only if the latter carries one or two of these patterns" is Lemma 5.13 with Theorem 5.14.
* Lines 126 to 130: the selected cycles with 111 are said not to be determined; the common length 2^b + 1 is that of Theorem 5.14 with b = a + 1.
* Section 4 (lines 1426 to 1430) and the row for rule 26 in Table 2: "odd multiple of 2^(b-1)" is Step 4. "chi + 2" is right for both cases of Proposition 5.15 (p = 1: l - 1 to l + 1; p = 2: l to l + 2).

## The paper against the document

The statements are the same (l for M). Differences that I saw: Lemma 5.13 speaks of the cycle that is reached, the document of p(U y) and p(y); Theorem 5.16 adds that the closed class contains every cycle without 111, which Lemma B.10 and Proposition 5.9 give; the inequality of O1 is only in the document. Only O1 matters, and only for a reader of the remark.

## Own computations

Programs written from the definitions in the paper. No program of the repository was opened.

| program | output | content | result |
|---|---|---|---|
| `ex.c` | `out_ex_3_18.txt`, `out_ex_19_24.txt` | all 2^n states: (4); 5.11 cell by cell; 5.12 with both cases of equality; 5.13 for every flip; 5.14 (a), (b), (c), last sentence, "111 iff p >= 1" on every cycle; B.9 | n = 3..24, no failure; only a = 0, 1 occur |
| `kv.c` | `out_kv.txt`, `out_kv_16.txt` | resistances by 0-1 search, potentials for every root by Edmonds' algorithm, k_v and k* from the definition, without Theorem A | n = 3..16; k* = 1 2 0 1 1 1 1 1 0 1 1 0 1 2, as Theorem 5.16 says; k_v = 0 for v other than 111 if n is not a power of two |
| `arith.py` | `out_arith.txt` | W against the parameters (a, l, p); the short form; 2^k; the list up to 130; Proposition 5.15 with the domain lengths named in its proof; the stored data | no failure |
| `steps.py` (with `waves_lib.py`) | `out_steps.txt` | Steps 1, 3, 4, 5 domain by domain, on all cycles with 111 for n <= 15 and on constructed states up to n = 111 with a <= 2; the flips of 0 and of the orbit of e_0 for n = 8..128; the states x of the proof of k_111 <= 1 | no failure |
| `waves.py` | `out_waves.txt` | sampled fillings for a <= 2, l <= 16, p <= 6; 400 random states at each of eight n from 29 to 46 | every periodic filling satisfies (a), (b); all random states end with p = 0, so they do not test Theorem 5.14 |
| inline | `out_n11.txt` | n = 11 | two cycles with a = 0, one through a carrier word |
| `ex.c`, changed | `out_mutations.txt` | W without (W2) and (W3); killing without "short"; rotation by r + 1; p <= 1 in 5.13 | each error is noticed |

Comparison with the repository: `data/fw_sweep.csv` agrees with Theorem 5.16 for n = 4..20. The files `proofs_open_c/out/g1/g1_26_N.txt` have one closed class for each n = 8..30, with all eight codes exactly where the theorem gives k* = 0. The list `WNotTwoModThree` in `paper/numbers.tex` agrees with mine.

## The earlier reports

* `VERIFICATION_26_all.md`: R18 to R23 concern the paper. The lines that they asked for stand in the text now: the validity of the moving frame and of Lemma B.3 for every n (line 1673), the extension of u(t) to all integers, and the reason in Step 4. I agree with each.
* `SECOND_READING_26_all.md` has one finding, the converse in the arithmetic lemma of the document. The paper has that converse (line 3325).
* I found nothing that contradicts either report.

## Order of reading

1. The rules; Section 2; Subsections 5.1 and 5.2; Appendix B; the abstract and introduction; the head of the stored graph for n = 14, the names of the data files and the numbers for rule 26. Statements and printed proofs came on the screen together, so I did not see the statements alone first.
2. `ex.c`, `kv.c`, `arith.py`, and their runs. Then the proofs line by line, with `waves.py` and the count at n = 11.
3. The sentences of Sections 3, 4 and 6 and of the statement on the use of AI that name rule 26.
4. `PROOF_26_all.md`, `SECOND_READING_26_all.md`, `VERIFICATION_26_all.md`, `SECOND_READING_paper_26_even.md`. I had checked by hand that (7) excludes n = 12 before that; that the reason belongs in the text I decided after seeing it in the document.
5. The mutations, `kv.c` at n = 16 and `steps.py`.

## Not read or not checked

* The proofs of Section 2 (by instruction). Those of Subsection 5.1 and of the first part of Appendix B were seen, not verified; I used their statements.
* The ranges in the paragraph "Computations" (27, 31, 42, 19, 1300) were compared with what `VERIFICATION_26_all.md` reports, not with the output files, and those runs were not repeated.
* All states only up to n = 24. For a = 2 Theorem 5.14 was tested on constructed states only, for a >= 3 only through Proposition 5.15.
* Figure 3 was not redrawn; its caption was read against Proposition 5.15.
* Literature statements; `paper/TRACE.md`; the programs, tests and outputs of `proofs_26_all/`, `verify_26_all/` and `second_reading_26_all/`. The long lines of `VERIFICATION_26_all.md` were read up to 1200 characters in its Section 9.2 to 9.4.
* The PDF was used for the numbers of the statements only. The commit was not checked with git.
