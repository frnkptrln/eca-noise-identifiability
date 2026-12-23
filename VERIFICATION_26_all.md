# Verification of `proofs_26_all/PROOF_26_all.md`: rule 26 on every ring (the cycles that contain 111, k* for every n >= 3)

> **Handling of the findings.** Added on 22 December 2026 by Claude, who wrote the document (not the verifying session). The report below,
> Sections 0 to 9, is unchanged; line numbers in Sections 0 to 8 are those of the version that it read first, commit 4ecb8ea. `proofs_26_all/PROOF_26_all.md`, Section 12, lists the changed places.
>
> * Applied as proposed, or reworded to the same content: R1, R3 to R13. R14 needed no change: the final version is of 22 December.
> * R2: closed with another line than the proposed one (nobody jumps over X^+ between the two times, because the jump of the same short domain before that one would be over X
>   and between T and T').
> * R6: the case of equality in Lemma 2 has a test now (`proofs_26_all/test_26_all.py`, n = 3..13). The paper names the ranges of `verify_26_all/`, not those of the document.
> * The formula for the number of periodic states (end of Section 4) is mentioned in Section 10 of the document as computed, not proved.
> * The verifying session then read the changed document and compared the text of the paper with it (Section 9, state of commit 297181d). R15 to R23 are applied as proposed, or
>   reworded to the same content; R18 is the only gap, closed by the proposed line. `paper/TRACE.md`, Part J, lists the changed places of the paper.

Branch `rule-26-all`, 21 December 2026, 23:45, to 22 December 2026, 00:48 CET by `date`. Separate session; I have not written the proof.
I committed nothing and changed no existing file. Own code and outputs: `verify_26_all/`.

Files read, with the first 16 digits of their sha256:

| file | sha256 | |
|---|---|---|
| `proofs_26_all/PROOF_26_all.md` | d6a02c00c7484793 | the object, as in commit 4ecb8ea; line numbers below refer to this version |
| `proofs_26_all/scripts/states26.c`, `wave26.py`, `definitions26.py` | 172483296679c2de, 91f87afce9e611b6, 74ba46aec451e630 | opened between 00:02 and 00:04, see Section 4 |
| `proofs_26_all/test_26_all.py`, `run_all.sh` | 9cd8acf1848f8abc, 575deaadb771bbe6 | the same |
| `proofs_26_all/out/` `cycles.txt`, `definitions.txt`, `edges.txt`, `lemmas.txt`, `waves.txt` | b9e85972f7e8fbdf, 568a185ae873d085, 7c015ebf830eace4, e140b7160f4a5297, 251440ee97326638 | the same |
| `paper/ring_size_paper.tex` at commit 51bddf2 (read with `git show`) | dcb60539db82a13d | Sections 2, 4, 5, 6.1 (in part), 6.2, 6.3 (rule 26), Appendix B; numbers from the PDF of the same commit |
| `proofs_open_c/PROOF_26.md` | 1819c3bf7d70d3b2 | a note of 22 December was added while I worked (then 52086556823e7367); nothing else in it changed |

## 0. Result in brief

* **Theorem 6 is proved as it stands**, given the results of the paper that it uses (2.2, 2.3, 2.8, 5.2, 5.6 to 5.9, B.5). I re-derived every
  lemma and every step and found no false statement on the way to it.
* **ERROR: one, in a remark that no proof uses** (R1: the cycles with a = 0 are not only those of the carrier words; the paper itself says so
  at n = 16).
* **GAP: two, both in the proof of Theorem 4, each closed by one line** (R2 in Step 4, R3 in Step 6).
* IMPRECISION: four (R4 to R7). WORDING: seven (R8 to R14).
* Own computations, with code of my own written from the definitions (what was written before I saw the author's scripts: Section 4): no disagreement with any lemma or theorem; the numbers that are wrong or imprecise are in R4 and R6.
  In particular Theorem 4 with the internals of its proof on every cycle of every ring with 3 <= n <= 31, Lemma 8 for n <= 37, all cycles with
  p = 1 or 2 for n <= 42, and all k_v from the definitions for n <= 19.

| statement | verdict | finding |
|---|---|---|
| Section 1, formula (1), consequence (2) of Lucas | correct | R5 (list of used results) |
| Section 2, formula (3), sources and domains for all n >= 3 | correct | |
| Lemma 1 and the remark on 111 after it | correct | R8 |
| Corollary (domain states) | correct | |
| Lemma 2 with (4) | correct | |
| Lemma 3 (a), (b) | correct | |
| Theorem 4, "111 iff p >= 1", (a), (b), (c), consequences | correct; two one-line gaps in the proof | R2, R3 |
| last paragraph of Section 6 (carrier words; n = 22) | **first sentence wrong**, second imprecise | R1, R4 |
| Proposition 5 (a), (b), (c) | correct | |
| Lemma 7 | correct | R12 |
| Lemma 8 | correct | |
| Lemma 9 | correct | |
| Theorem 6, all cases (not a power of two, 2^k >= 8, n = 4) | **correct, proved** | |
| Section 9 (computations) | numbers and outputs correct; what the runs test is stated too widely | R6 |
| Section 10 | correct except for one sentence on the literature | R7 |

## 1. Findings

**R1. ERROR** (remark; no proof uses it). Section 6, lines 266-267: "For a = 0 the long domains have length 3 and (c) reads F^2 = sigma; these
are the cycles of the carrier words of the paper". The carrier words give cycles with a = 0, but not all of them. By hand, n = 11:
x = 11011100100 has the sources 0, 1, 4, 5, 8 and the lengths 1, 3, 1, 3, 3, so a = 0, M = 3, p = 2, and it contains 111. F x = 10010011011 = sigma^6 x,
so its cycle consists of rotations of x. In a cyclic word over 11100 and 100 every run of ones is followed by exactly two zeros; in x the run
11 is followed by one. So this cycle passes through no carrier word. The remark also contradicts the paper: at n = 16 all three cycles with 111
have a = 0, and Section 5 of the paper says that two of them pass through a carrier word. Computed (cycles with a = 0 / of these through a carrier word):
n = 11: 2/1, 14: 2/1, 16: 3/2, 17: 3/1, 19: 5/2, 20: 4/2, 21: 4/2, 22: 10/3.
*Proposed text:* "For a = 0 the long domains have length 3 and (c) reads F^2 = sigma. The cycles of the carrier words of the paper (Lemma `26:lem:carrier`
[B.3]) are of this kind, but not every cycle of this kind passes through a carrier word (n = 11: one of two; n = 16: two of three, as the paper says)."

**R2. GAP, closed by one line.** Section 6, Step 4, lines 240-242: "between these two times nobody jumps over X^+" has no reason. It is needed: only the time
between two *consecutive* jumps over X^+ is a number to which (5), (4) and (2) apply. The statement is true.
*Line to add:* "By the constant order the next jump over X^+ after T + r + 1 is made by S'. The jump of S' before it is over X and r + 1 steps
earlier (Step 3), hence after T; and T' is the first time after T at which X is jumped over. So it is made at the time T' + r + 1."
(It covers M = 1, where X^+ = X, and p = 1, where S' = S.)

**R3. GAP, closed by one line.** Section 6, Step 6, lines 257-262: u(t) is defined for t >= 0 only, but the argument uses "the last jump of S up to time t" and
"its m-th last jump", which need not exist for small t (at t = 0 there is no jump yet).
*Line to add* where u(t) is introduced (line 193): "u(t) is periodic in t; we extend it to all integers t. Then every short domain has jumps before every time."

**R4. IMPRECISION.** Line 267: "The cycle with chi = 6 at n = 22". There are three (`proofs_26_all/out/cycles.txt`: (2,6):3; Table A of `proofs_open_c/PROOF_26.md`: 6: 3). They form two
classes under rotation, with the numbers L = 2, 10 (two cycles, 1101011000010100110000) and L = 6, 6 (one cycle, 1010011000010100110000), all of period 33;
only the first two lie in K. *Proposed:* "The three cycles with chi = 6 at n = 22 have a = 1, M = 4, p = 2: four domains of length 5, and F^3 = sigma^2."

**R5. IMPRECISION.** Section 1, lines 62-66, the list "Used from the paper": Lemma `26:lem:parity` [5.6] is missing; the case n = 4 of Theorem 6 uses it. Table row
"PROVED, given the results of the paper named in Section 1" refers to this list. *Proposed:* add "For n = 4: Lemma `26:lem:parity` [5.6]."

**R6. IMPRECISION.** Section 9 says more about the runs than they do.
(i) "Lemma 2, formula (3): every state": `states26.c lemmas` tests the two inequalities. The case of equality (one source of U u in every domain, and (4)), which Section 11 names as
the weakest step, is tested nowhere, and (3) is not tested for states x other than 0 with chi(x) = 0 on odd rings.
(ii) "The rule enters by its number only": true for the two Python files. `states26.c` steps with the Boolean formula (~l & r) | (l & ~x & ~r); it is compared
with the rule number for n <= 16. (iii) "In the range n <= 30 ... the largest p directly after such a flip is 3, one step later it is 2": the author's run for
this is `lemmas`, n <= 24. (iv) "every state of every cycle": (c) is tested at one state of each cycle (enough, as F commutes with sigma); the flips are followed up to rotation.
(v) Not said, but a reader should know it: every cycle with 111 on n <= 30 cells has a = 0 or 1 (a = 2 needs n >= 37), and (W3) decides for the first time at n = 31. So the exhaustive
runs do not reach a >= 2 or a ring where (W3) matters; only Proposition 5 is tested there.
My runs close (i) to (v): all of Lemma 2 for n <= 27, exhaustive runs at n = 31, all cycles with p = 1 or 2 for n <= 42 (a = 2 at n = 37), all with 0 failures.
*Proposed:* "Lemma 1, the inequalities of Lemma 2, formula (3) for chi > 0"; "The rule enters by its number, in `states26.c` by a formula that is compared with it for n <= 16";
"for n <= 24 the largest p ..."; and the sentence "All these cycles have a <= 1; a = 2 begins at n = 37."

**R7. IMPRECISION.** Section 10, lines 399-400: "The only text found on rule 26 on finite rings is Aguiar and Severino". This can only mean the two searches of that day. Section 6.1 of
the paper names two more texts in which rule 26 or rule 154 on finite rings occurs: entry A334504 of OEIS (periods of a single cell under rule 26 on rings of n cells, see L7 of `verify_ring_size/literature/literature_check.md`) and Stricker (2023).
*Proposed:* "The only text on rule 26 on finite rings that these two searches found is ...; Section 6.1 of the paper names OEIS A334504 and Stricker 2023."

**R8. WORDING.** Lines 109-110: "iff D_i is short and D_(i-1) is short or carries a one on its last free cell" can be read as (A and B) or C. *Proposed:* "iff D_i is short and D_(i-1) either is short or carries a one on its last free cell".

**R9. WORDING.** Letters with two meanings. C is a cycle in Theorem 4 and C(t, k) a binomial coefficient in (2), (5) and Proposition 5. D_i is a domain, but D_v (line 367) is the paper's set of
the states that contain v. M is a number here; in the paper it is the set of the states with ones on both parity classes. *Proposed:* binom(t, k); "D_v as in the paper"; "M is a number here, not the paper's set M".

**R10. WORDING.** Section 0 uses "domain", "chi", "p", "domain state", "G1" and "closed class" before they are explained. *Proposed:* "(chi, p and domains: Section 2; G1, closed class, k_v: Section 2 of the paper)".

**R11. WORDING.** Line 8: "This document describes these cycles". Theorem 4 gives necessary conditions, and (a), (b) alone are not sufficient: (a, M, p) = (0, 2, 6) satisfies them at n = 12, where no cycle contains 111.
Formula (6) also gives p 2^a <= M (2^a + 1), which excludes it. *Proposed:* "describes these cycles as far as this is needed", and, if wanted, this inequality as a remark after (6).

**R12. WORDING.** Line 323: "n - 2 = 2 is no multiple of 6 or more". *Proposed:* "n - 2 = 2 is smaller than 6, the least of the numbers 2^b (2^b + 1)".

**R13. WORDING.** Heading of Section 7, "Waves": the word is not explained and does not occur in the text again. Step 1, "to the right": say once that this means towards larger cell numbers. Step 4, "half the length of X^+, rounded down": "the number r of X^+".

**R14. WORDING.** Line 3: "Written on 21 and 22 December 2026". The file that I read was last written on 21 December, 23:44. The sentence is right if the final version is of the 22nd.

## 2. Line by line

I read Sections 0 to 4 first and checked Lemmas 1 and 2 while reading them. Then, knowing the statements in Section 0 but before I read the proofs in Sections 5 to 8, I derived for myself: Lemma 3, the jump of a short domain over a long one,
the binomial pattern on a long domain, the condition r = 2^a, the equation M (2^a + 1) = sum of the L, F^(r+1) = sigma^r, and the states for p = 1 and p = 2. The result is that of the document. After that I read every sentence against it.

| place | result | notes |
|---|---|---|
| (1), (2) | correct | the eight values of f; for n = 3 the cells j - 2, j - 1, j are distinct, so the proof of 5.2 holds; (2): k < 2^a has a digit 1 below the place a |
| Section 2 | correct | distance from s_i to the last one of D_i even, gap of s_(i+1) odd; c = 1 included (n odd); for even n the chi, the sources and the domain states are those of the paper |
| Lemma 1 | correct | small rings: c = 1 has d = n >= 3, so no kill; for c = 2 the cell s_i - 1 is the last cell of the other domain; n = 3: the attacker of the odd offset is the cell s + 2, with the source in between |
| Corollary | correct | bijective on the states with given sources |
| Lemma 2, chi | correct | the count of steps also covers the case that only one A_i is not empty (then c steps, a full turn) |
| Lemma 2, p | correct | the two ways to assign D_i exclude each other (s_(i+1) killed or not), also when D_(i-1) = D_(i+1) (c = 2); for c = 1 neither u nor u' has a short domain |
| (4) | correct | its proof does not need chi(U u) = chi(u) |
| Lemma 3 | correct | free cell; source with and without a further one; odd offset with and without a later one; c = 1, 2, 3 separately; p(y) = 3 only for d_i = 3 with a one on the free cell; n = 3: 101 -> 111 -> 000; n = 4: no domain state, lengths 1 + 3 |
| Theorem 4, Step 1 | correct | the four cases (short or long, source killed or not) are complete; two jumps in one step use disjoint pairs; M = 1, p = 1: the right neighbour of the long domain is the short one itself, and its source is not killed |
| Step 2 | correct | needs r >= 1 only |
| Step 3 | correct | X may be jumped over before S jumps again, but not before T + r, and then the cell s - 1 carries a one in either case; S and the source s + 1 stay until the kill |
| Step 4 | correct | R2; M = 1, p = 1 would need r + 1 = r * odd, impossible, in agreement with (b) |
| Step 5 | correct | the sum of the p numbers L belongs to the same X |
| last sentence of the theorem | correct | with (3) |
| Step 6 | correct | R3; the direction and d - (r + 1) = r |
| Proposition 5, p = 1 | correct | X_1 = {1, ..., d}, the cell -1 ends X_M; v = a gives 0, ..., 0, 1 on the old free cells of X_1; X_i becomes the domain at 1 + i d |
| Proposition 5, p = 2 | correct | the jump 0 -> 1, then r further steps; the cell d carries C(t - 1, r) = 0 for t <= r; M = 1 only at n = 5, where the cell -1 is d + 1 and d + 2 is the cell 0 |
| Proposition 5 (b), (c) | correct | lengths d + 2 and 2d + 1; for p = 1, M >= 2^a >= 2 |
| Lemma 7 | correct | the three families; for even n the reduction b = 2^e o; for 2^k only b = 1 is possible |
| Lemma 8 | correct | Theorem 4, Lemma 3(a), Lemma 7, Proposition 5 |
| Lemma 9 | correct | n = 3 included; every cycle with p >= 1 has chi >= 3, and each step lowers chi by at least 2 |
| Theorem 6, n not a power of two | correct | 5.9 needs even n >= 6, which holds; K is strongly connected and contains {0}, so a cycle with 111 in K gives an edge from a cycle without 111 to one with 111; k_111 <= 1 by x + e_1 |
| Theorem 6, n = 2^k >= 8 | correct | w lies on the orbit of some e_i (or is 0), so chi(w) = 0; p <= 1 and p even give p = 0 on C_1; both directions of 5.7(d) are used as stated |
| Theorem 6, n = 4 | correct | {0} is the only cycle; k_v = 0, 1, 1, 2, 1, 1, 2, 2 |

## 3. What is used from the paper

All labels exist at commit 51bddf2 and carry the numbers that the document gives (checked in the PDF).

| result | says what is used? | hypotheses where it is used |
|---|---|---|
| 5.2 `26:lem:frame` | yes, formula (1) | stated for even n; the proof uses no parity |
| 2.2 `lem:kzero`, 2.3 `lem:edge`, 2.8 `thm:A` | yes | n >= 3, any rule |
| 5.9 `26:prop:even` | yes: one closed class K; {0} and the domain cycles in K; every cycle outside K contains 111; every other code occurs on K | even n >= 6, not a power of two |
| 5.7 `26:thm:main`(d) | yes: gamma(C) = m iff C is reachable from a C_1 with V({0}, C_1) = 2, for C other than {0} | n = 2^k |
| 5.8 `26:prop:indices`(a), (b) | yes: k* = k_111 is 1 or 2, and 1 iff a cycle with 111 has gamma = m | n = 2^k >= 8 |
| B.5 `26:lem:domaingamma` | yes: gamma = m for every domain cycle | n = 2^k >= 8 |
| 5.6 `26:lem:parity` | yes (n = 4) | n = 2^k; not in the list of Section 1 (R5) |
| B.3 `26:lem:carrier` | cited in the remark of R1 only | - |

I read the proofs of these results in the paper and found nothing against them; they have their own reports (`VERIFICATION_94_26.md`, `VERIFICATION_paper.md`). By computation: 5.9 at the even n <= 28 that are not powers of two and
5.7(c) at n = 4, 8, 16 (`out/graph.txt`); from the definitions, at n = 8 and 16, the values of 5.8 (`out/kv.txt`), 5.7(d) and B.5 (`out/gamma.txt`; the three cycles with 111 at n = 16 have gamma = m + 1).

## 4. Own computations (`verify_26_all/`)

*Order.* The programs for the lemmas, the cycles with Theorem 4, the flips, G1, k_v, the constructed cycles, Proposition 5 and the remarks were written, and the lemmas to n = 27, the cycles to n = 30, G1 to n = 27 and k_v to n = 19
were run, before I opened the author's scripts (between 00:02 and 00:04). Written after that: `lowp26.c` (it uses `theorem4.h`; the author has no such run) and `gamma26.py`, and `compare.py` and `mutate_tests.py`, which need the author's files; `flips26.c` got one more count for the comparison
with `edges.txt`, `remarks26.py` the rings n = 20..22.

The rule enters by its number. F, U, chi, p and "contains 111" of the C code agree with a naive second implementation on all states for n = 3..14 (`out/xcheck.txt`; there also formula (1) and, for even n, chi = the chi of the paper).

| what | range | result | file |
|---|---|---|---|
| Lemma 1 (step rebuilt from the domains), Corollary, (3), Lemma 2 with the case of equality and (4), Lemma 3 (a), (b) | all states, n = 3..27 | 0 failures; p after a flip at most 3, one step later at most 2 | `lemmas_all.txt` |
| the same (Lemma 3: on the random states with p = 0) | n = 28..63, 900 000 states each (100 000 random ones and 8 steps of each) | 0 failures | `lemmas_random.txt` |
| Theorem 4 on every state of every cycle; internals of the proof on every cycle with 111: jumps (1, d) -> (d, 1) and nothing else moves, r + 1 steps between two jumps of a short domain, formula (5), S' comes next, the numbers L (2^a times odd, the same for all long domains), lap M (r + 1), formula (6) | all 2^n states, n = 3..31 | 0 failures; 194 cycles with 111 for n <= 30 and 37 for n = 31 | `cycles.txt` |
| Lemma 8: every flip of every state with p = 0, looked up in the table of all states | n = 3..31 | a cycle with 111 is reached iff n lies in W; p there is 1 or 2 | `cycles.txt` |
| Lemma 8 without the table: one state for every class under rotation | n = 31..37 (up to 1.5 * 10^9 flips), and 15 smaller n as a test | the same; flips that end on a cycle with 111, up to rotation: 22 at n = 31 (p = 1), 3 at n = 32 and 35 (p = 2), 30 at n = 37 (p = 1, a = 2), none at n = 33, 34, 36 | `flips.txt` |
| all states with exactly p = 1 or p = 2 short domains and long domains of any lengths | n = 5..42 (up to 9.5 * 10^9 states, at n = 42) | the periodic ones are exactly those of Theorem 4: p = 1 only at n = 11, 31 (a = 1), 37 (a = 2); p = 2 only at n = 2 mod 3 (a = 0) and at n = 22, 42 (a = 1) | `lowp.txt` |
| cycles built from random numbers L_1, ..., L_p for every (a, M, p) that Theorem 4 and (6) allow, and cycles reached from them after 1 to 4 random flips | n = 5..63 | the built states are all periodic; 0 failures on all cycles; a = 0, 1, 2 occur | `random_all.txt` |
| 20 000 random states per n | n = 32..63 | all end on cycles with p = 0; no 111 in the next 100 steps | `random_rnd.txt` |
| G1: strongly connected components, closed classes, codes | n = 3..28 | one closed class; for n not a power of two it contains {0} and every cycle without 111, all codes but 111, and 111 iff n lies in W; for n = 2^k it is {0}, and a cycle with 111 is reachable from a C_1 with V({0}, C_1) = 2 at n = 8, not at n = 16 | `graph.txt` |
| all k_v from the definitions: resistances by 0-1 search, least in-trees for every root (own Edmonds) | n = 3..19 | k* = Theorem 6; k* = k_111; k_v = 0 for v other than 111 unless n is a power of two | `kv.txt` |
| test of that program: resistances from the full matrix H(F x, y), in-trees by exhaustive search | n = 3..7 | equal | `kv_small.txt` |
| no resistances and no trees: the exponents of the expected numbers of codes in the stationary law at eps = 10^-5, 10^-6 (elimination without subtraction) | n = 3..10 | equal to the k_v | `kv_small.txt` |
| Proposition 5 (a), (b), 111 on the cycle, F^(r+1) = sigma^r | all 608 admissible (n, a, p), n <= 1300 | 0 failures | `waves_own.txt` |
| Lemma 7 | n <= 300 000; 2^k for k < 200 | 0 differences, the Fermat form included | `waves_own.txt` |
| witnesses: y periodic with 111, x = y + e_(p-1) a domain state, periodic, no 111 on its cycle | n = 22, 31, 37, 42, 51, 62, 74, 82, 91, 109, 137, 274, 529, 1058 | all true; periods of y and x, e.g. n = 42: 63 and 84, n = 51: 153 and 408, n = 82: 123 and 164 | `waves_own.txt` |
| the remarks R1, R4 | n <= 22 | see there | `remarks.txt` |

*A stronger test of Theorem 4.* The steps of its proof suggest a complete description: with r = 2^a, a state is given by the cell of one short domain S_1, the time (0 to r) since its last jump, and the numbers L_1, ..., L_p, any odd multiples of r with sum M (r + 1); each state is counted p times.
Then the number of periodic states with given (a, M, p) is

    n (r + 1) / p * binom((M (r + 1)/r + p)/2 - 1, p - 1).

This is the enumerated number for every (a, M, p) at every n = 3..31. The document does not claim it, and I have not written out a proof that every sequence occurs (computed: n <= 63, `random_all.txt`).

## 5. The author's scripts, outputs and tests

The programs do what their comments say; the limits are in R6. In a copy: `lemmas` n = 3..24, `cycles` n = 3..27, `edges` n = 3..25, `wave26.py 1200` and `definitions26.py` n = 3..13 give the files of `out/` line by line. The other lines agree with my own numbers:
cycles, cycles with 111 and (p, chi) at n = 3..30, the counts of flips in `edges.txt` at n = 3..30, all k_v and the numbers of selected cycles at n = 3..15 (`out/compare.txt`).
`python3 -m pytest proofs_26_all/test_26_all.py -q`: 9 passed. The tests notice wrong statements: I made ten changes, one at a time (among them the other parity in Theorem 4(b), sigma for sigma^(2^a) in (c), W without (W1) or without (W3), k* = 1 at the powers of 4), and each made at least one test fail (`out/mutations.txt`). The case of equality of Lemma 2 has no test (R6).

## 6. Numbers, lists and historical claims

| claim | result |
|---|---|
| Section 0: moduli 20, 72, 272 with 11, 37, 137; the list 22, 31, 37, 42, 51, 82, 91, 102, 109, 111; the Fermat form | correct |
| the two open questions of the paper, the quotation on the gap, "Odd n is not treated there" | correct (paper, Section 5 and Section 6.2) |
| Conjecture 26.10; n = 22 as an exception; 8.4 million random flips at n = 42 (200 000 states with 42 flips each); the pattern for odd n <= 29 | correct (`proofs_open_c/PROOF_26.md`, C26.9, Table B, "Odd n") |
| Section 9: n = 5, 8, 11, 14, 17, 20, 22, 23, 26, 29; p at most 3, then 2; Table A for even n = 6..30, chi included; (3, 5) and (4, 7) at n = 13; the witnesses at n = 31, 37, 42 | correct |
| ranges in the table of Section 9 | as in `out/`; see R6 |
| Theorem 6 against `data/ring_size/mechanisms.csv` (n = 8..22) and `data/fw_sweep.csv` (n = 4..20) | equal |
| rules 82, 167, 181 | correct (reflection, complement, both) |
| "these are the cycles of the carrier words"; "The cycle with chi = 6 at n = 22"; the literature sentence | R1, R4, R7 |

## 7. Not checked

* The literature statement of Section 10 (searches, the summary of Aguiar and Severino): the network was not used.
* The proofs of the paper beyond a reading; the changes that another session made to the paper, the README and other files at the same time. (The README of the working tree already said "verified in `VERIFICATION_26_all.md`" while I was still at work.)
* The running time given in `run_all.sh`; `edges` for n = 26..30, `cycles` for n = 28..30 and `definitions26.py` for n = 14, 15 were compared with my numbers, not run again.
* Exhaustive enumeration beyond n = 31. For a >= 2 Theorem 4 was tested only on all cycles with p = 1 or 2 (n <= 42) and on constructed cycles.

## 8. Files

`verify_26_all/`: `rule26.h` (rule, sources, domains, W), `theorem4.h` (Theorem 4 and its internals on one cycle), `lemmas26.c`, `cycles26.c`, `flips26.c`, `lowp26.c`, `random26.c`, `graph26.c`, `kv26.c`, `kv_small.py`, `gamma26.py`, `waves_own.py`, `remarks26.py`, `dump26.c` with `xcheck26.py`,
`mutate_tests.py` (needs a copy of the author's folder), `compare.py`, `run_verify.sh` (short runs about 6 minutes of one core; with `all` about 90 minutes and 2 GB). Outputs in `out/`.

    cd verify_26_all && sh run_verify.sh all

The short part of this script ran once as a whole (22 December, 00:20). The long runs were started one by one with the same commands, and the script was edited afterwards (`gamma26.py`, the list of n for `flips26`, the comparison);
so `all` has not been run in one go. `out/gamma.txt`, `out/compare.txt` (with the argument 4ecb8ea) and `out/mutations.txt` were made by hand.

Claude

## 9. The changed document and the text of the paper

22 December 2026, 00:49 to 01:01 CET by `date`. The same session as above. Read with `git show`: commit 297181d, that is `proofs_26_all/PROOF_26_all.md` (sha256 0d6ef0c8c8b58c53, the same at 61989a1) and
`test_26_all.py` (c6860539f2ac63b6), both against commit 4ecb8ea; `paper/ring_size_paper.tex` (9740b67810c4dc30) and `ring_size_paper.pdf` (8b401d455ab044a4). Line numbers of the document and page numbers of the paper refer to these versions.

**Verdict.**

* *Document:* R1 to R14 are handled correctly. The changed and new sentences are true, except for small points in Section 9 (R17); the opening paragraph and one new phrase about the paper no longer fit the paper as it is now (R15). No ERROR, no GAP.
* *Paper:* every statement of Section 5.2 and of the second part of Appendix B, and Theorem 3.1(d), says the same as the document. Every printed step is justified by what is printed, and the references name the right lemmas, equations and
  parts, up to one GAP that one line closes (R18) and one missing reference (R23). Outside the proofs, three sentences are inexact (R19 to R21).
* Findings R15 to R23: ERROR none; GAP 1 (R18); IMPRECISION 4 (R15, R19, R20, R21); WORDING 4 (R16, R17, R22, R23).

### 9.1 The changed document

| place | result |
|---|---|
| Sections 0 and 1, "either is short or", binom(t, k), the notes on M and D_v, "to the right", k = 2 in Lemma 7, the heading of Section 7, "the number r of X^+" | R5, R8 to R13 are done |
| the statements of all lemmas, propositions and theorems | unchanged, except for binom instead of C and the note on M in Theorem 4 (compared by program) |
| u(t) for all integers t; the parenthesis in Step 2 | correct. For each time modulo the period and each of the p short domains the waiting time until the next jump is finite, so there is a largest one, say B; a short domain, followed back from the time t to t - B, jumps between these times. Place of the sentence: R16 |
| Step 4, why nobody jumps over X^+ between T + r + 1 and T' + r + 1 | correct, and simpler than the line that I had proposed, because it does not need to know which short domain jumps. A short domain that did so has an earlier jump (Step 2). That one is over the long domain before X^+, which is X (also if M = 1), and r + 1 steps earlier (Step 3), so strictly between T and T'; but T' is the time of the next jump over X after T |
| the remark after (6) | correct; (0, 2, 6) is the only triple that (a) and (b) allow at n = 12, and 6 > 2 * 2 |
| end of Section 6 | R1 and R4 are done; "as the paper says": R15 |
| Section 9 | R6 is done; R17 |
| Section 10 | R7 is done; the sentences on the number of states and on K are right |
| Section 12 | correct |
| `test_lemma_2_case_of_equality` | tests the statement: formula (3) for every x other than 0, chi = 0 on odd rings included; exactly one source of U u in every domain, the first one; (4) under its hypotheses; U from the number of the rule. It also makes sure that the cases occur (1471 killed sources at n <= 13). It notices a wrong statement: with the last one instead of the first, with the first free cell or a short domain in (4), with (4) without p(U u) = p(u), with one source per domain without chi(U u) = chi(u), with the other parity in (3), with gaps counted to the following one, and with rule 90 it fails. With rule 58 it passes, and rightly: Lemma 2 and its proof hold for rule 58 too |

All 10 tests pass at 297181d.

### 9.2 The paper against the document

The number M of the document is the letter ell in the paper.

| document | paper | statement | proof as printed |
|---|---|---|---|
| Section 2, formula (3) | Definition 5.10, (4) | the same; for even n the notions of Definition 5.1 | - |
| Lemma 1, the remark after it, Corollary | Lemma 5.11(a), (b), (c) and the remark | the same | complete; for (c) see R18 |
| Lemma 2 with (4) | Lemma 5.12 | the same | complete |
| Lemma 3 | Lemma 5.13 | the same, said of the cycle that is reached | complete |
| Theorem 4 | Theorem 5.14 | the same | complete, with what R2 and R3 asked for; R18, R23 |
| Proposition 5 | Proposition 5.15 | the same | complete, both cases and ell = 1 (n = 5) included; for "so y is periodic" see R18 |
| Theorem 6 | Theorem 5.16, Theorem 3.1(d) | the same; the paper also says that the closed class contains every cycle without 111, which Lemma B.10 and Proposition 5.9 give | complete, n = 4 included |
| Lemmas 7, 8, 9 | Lemmas B.8, B.9, B.10 | the same | complete |

*What Section 5.2 uses from Section 5.1.* Lemma 5.6 for even n with chi(u) = 0 and for n = 4; Proposition 5.9 for even n >= 6 that is not a power of two; Theorem 5.7(d), Proposition 5.8(a), (b) and Lemma B.5 for n = 2^k >= 8: all within their hypotheses.
Definition 5.1, Lemma 5.2 and Lemma B.3 are used for odd n as well (R18). The statements and proofs of all these results, and of 2.2, 2.3 and 2.8, are word for word those of commit 51bddf2, which I had read (compared by program).

*Figure 3 and its caption* are right. I read the 1050 + 589 cells off the figure file and compared them with a simulation of my own of the states y of Proposition 5.15: no difference. The outlined cell is the flipped cell p - 1, all long domains have length 5, every short domain jumps every three steps.

*Numbers.* Right: the list to 130; the moduli and residues; 6, 20, 272, 65 792; the ranges 27, 31, 19 and 1300 (they are those of `verify_26_all/out/`); the study, n = 8..22; the older one-flip graphs, n = 8..30 (one closed class each, with all eight codes exactly where k* = 0); the row of rule 26 in Table 1.
The passages on rule 26 in the abstract and in "Results" (values of k*, residue classes, selected cycles, long domains of the length 2^b + 1) are right.

### 9.3 Findings

**R15. IMPRECISION** (document, lines 6-9 and 276). "For rule 26 the paper leaves two questions open", the quotation "the cycles that contain 111 are not described" and "Odd n is not treated there" were true of the paper at commit 51bddf2. The paper at 297181d has Section 5.2 and none of this. In the same way "n = 16: two of three, as the
paper says": this sentence is no longer in the paper (the words "as the paper says" come from my proposed text in R1). *Proposed:* line 6: "Starting point: Section 5 and Section 6.2 of `paper/ring_size_paper.tex` as it was at commit 51bddf2. There two questions are open for rule 26: ... (Section 5.2 of the paper now contains the results of this document.)";
line 276: "(n = 11: one of two; n = 16: two of three)".

**R16. WORDING** (document, lines 220-221). The parenthesis in Step 2 uses that every short domain jumps again, and the sentences after it prove this. *Proposed:* put it at the end of Step 2, as the paper does.

**R17. WORDING** (document, Section 9). (i) Line 390, "Lemma 2 with the case of equality and (4)": the new test has the case of equality, not the two inequalities. *Proposed:* "the case of equality of Lemma 2, with (4); formula (3) for every state other than 0". (ii) Line 400, "All these cycles have a <= 1", stands after a sentence on n = 13.
*Proposed:* "All cycles with 111 at n <= 30 have a <= 1". (iii) Line 400, "There and beyond, these files test only Proposition 5": they also test the arithmetic of Lemma 7. *Proposed:* "For n >= 31 these files test only Proposition 5 and the arithmetic of Lemma 7."

**R18. GAP, closed by one line** (paper, Section 5.2, first paragraph, p. 22). "Lemma 5.2 and its proof hold for every n >= 3." The proofs of Lemma 5.11(c), Theorem 5.14 and Proposition 5.15 also use for odd n that U commutes with F and that a state is periodic under F iff it is periodic under U. This is said in Definition 5.1, where n is even.
The reason given there (sigma^n = 1) has nothing to do with parity, so it is true. In the same way the remark after Theorem 5.14 uses Lemma B.3 at n = 11, and the proof of that lemma has no parity in it. *Line to add:* "The moving frame U = sigma F with what Definition 5.1 says about it, Lemma 5.2 and Lemma B.3 hold for every n >= 3, with the same proofs."

**R19. IMPRECISION** (paper, Table 2, row 26, column (3), p. 20). "flips from domain states into cycles that contain 111: chi + 2 (Proposition 5.15)". This holds for the flips of Proposition 5.15, not for all such flips. By hand, n = 11: x = 10010110000 has the sources 0, 3, 6 and the lengths 3, 3, 5; x + e_1 = 11010110000 has the sources 0, 1, 6 and
the lengths 1, 5, 5 and is the state y of Proposition 5.15 for a = 1, ell = 2, p = 1. Both have chi = 3. Computed, up to rotation: chi on the cycle that is reached equals chi(x) for 6 of the 14 flips at n = 11 and for 6 of the 22 at n = 31, and is chi(x) + 2 for the others and at n = 5, 8, 14, 17, 20, 22, 23, 26, 29.
*Proposed:* "the flip of Proposition 5.15, from a domain state into a cycle that contains 111: chi + 2".

**R20. IMPRECISION** (paper, Introduction, "The question", p. 1). "... the cycles that contain 111 carry patterns that travel around the ring and must come back in step with what they left behind, which is possible for certain n only (Theorem 5.14)." Cycles that contain 111 exist on every ring except n = 3, 4, 6, 7, 9, 12: the carrier words need only n = 5x + 3y with x >= 1 (and for those six n Theorem 5.14(a), (b) with (7) leaves no values of a, ell and p). So this is
not the way in which the arithmetic of n enters. It enters for the cycles with one or two short domains, the only ones into which a single flip leads from a cycle without 111. *Proposed:* "... in step with what they left behind. A single flip leads from a cycle without 111 into such a cycle only if the latter carries one or two of these patterns, and cycles with one or two of them exist for certain n only (Lemma 5.13, Theorem 5.14, Lemma B.9)."

**R21. IMPRECISION** (paper, Section 4, p. 19). "the short domains must come back to a long domain at times that are odd multiples of 2^(b-1) (Theorem 5.14)". What is an odd multiple of 2^(b-1) is the time between two consecutive jumps over the same long domain. For p = 2 these jumps are made by different short domains, and the time after which the same one
comes back is a sum of two odd multiples, so an even one. Also, "one or two short domains" is Lemma 5.13, not Theorem 5.14. *Proposed:* "... has one or two short domains (Lemma 5.13); all its long domains have the same length 2^b + 1, and the time between two consecutive jumps of short domains over the same long domain is an odd multiple of 2^(b-1) (Theorem 5.14 and its proof)."

**R22. WORDING** (paper, Table 2, row 26, p. 20). Column (1) names chi only, but the proof of Theorem 5.16 rests on p, which cannot increase either (Lemma 5.12). Column (3): "singleton group" is defined for even n only; for odd n the move is the deletion of a short domain (Lemma B.10). *Proposed:* (1) "..., and the number p(x) of short domains; neither can increase
(Lemmas 5.3, 5.12)"; (3) "deleting a singleton group, for odd n a short domain: chi - 2 (Lemmas 5.5, B.10)".

**R23. WORDING** (paper, proof of Theorem 5.14 and the text after it, pp. 24, 25). (i) Step 1, "If s + 1 is killed, then D_(i+1)(t) is long; ... Its only one at time t + 1 is the last cell s + d": add "(Lemma 5.12)". (ii) Step 3, "Here "at time T" means in the step from T - 1 to T" stands against "'At time t' refers to u(t)", and the next sentences use "at time T" in the
other sense. *Proposed:* "A jump at time T is one that is made in the step from T - 1 to T." (iii) Step 4, "hence between T and T'": add ", but T' is the time of the next jump over X after T". (iv) S' is the neighbour of S in Step 4 and a summation index in Step 5 and (7). *Proposed:* sum over Q of L_Q. (v) "with chi = 6, four domains of length 5": "four long domains, of length 5" (there are six domains).

### 9.4 Not checked

* Everything else that changed in the paper, its tests, TRACE, README and the release texts (read by another session).
* What Section 10 of the document says was read of Aguiar and Severino; the network was not used.
* Section 5.1 and the first part of Appendix B were not read again, only compared as said in 9.2.
* The PDF was not built from the source. I read Section 5.2, the last part of Appendix B and the passages named above in both and saw no difference.
* The small programs for this section (changed versions of the new test, the change of chi, the reading of the figure) are not in the repository, because I was to change this file only. R19 and R20 can be checked by hand.

Claude
