# Second reading of `proofs_26_all/PROOF_26_all.md` (rule 26, every n >= 3)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session, and not the conversation in which the document
> was written. The report below is unchanged; its line numbers are those of commit 7d4f635. The programs and outputs of the reading session are in `second_reading_26_all/`, as it left them.
>
> * O1 is applied as proposed (`proofs_26_all/PROOF_26_all.md`, proof of Lemma 7). Section 13 of the document lists it.
> * The report calls its reader a different model from the one that wrote and verified the document. The reading session did not find that out itself; it was told so when it was started.
>   Recorded is this much: the reading session ran as Claude Opus 5.6, and the conversation that started it as Claude Fable 5.2. Which model wrote the document and which verified it first,
>   the repository does not record.
> * A separate session read all changes afterwards (`SECOND_READINGS_CHECK.md`) and found no wrong mathematics in a changed place. Its points are handled as the head of that report says. What was changed after that was not read again.

23 December 2026. Reader: Claude Opus 5.6, a different model from the one that wrote and verified the document.
Object: working tree of branch `night-base` at 7d4f635. Line numbers are those of this version.
`VERIFICATION_26_all.md` was opened only after the line-by-line reading, the comparison with the paper and the writing of all programs except `readdata26.py` and the mutations; the runs of `check26` at n = 25, 26 and of `gth26` at n = 15, 16 ended after that.

## 1. Verdicts

| statement | verdict |
|---|---|
| Formula (1), consequence (2) of Lucas, formula (3), Section 2 | complete |
| Lemma 1 | complete |
| Corollary (domain states) | complete |
| Lemma 2 with (4) | complete |
| Lemma 3 (a), (b) | complete |
| Theorem 4: 111 iff p >= 1, (a), (b), (c), consequences, Steps 1 to 6 | complete |
| Remarks after (6) and at the end of Section 6 | correct |
| Proposition 5 (a), (b), (c), p = 1 and p = 2 | complete |
| Lemma 7 | complete, up to one half-sentence (O1, minor) |
| Lemma 8 | complete |
| Lemma 9 | complete |
| Theorem 6: n not a power of two; n = 2^k >= 8; n = 4 | complete, given the results of the paper that Section 1 names |
| Paper: `26:lem:step`, `26:lem:noincrease`, `26:lem:flips`, `26:thm:waves`, `26:prop:exist`, `26:lem:arith`, `26:lem:edges111`, `26:lem:odd`, `26:thm:all`, and `thm:main`(d) | say what the document proves, not more; the printed proofs are complete |

No statement is wrong. No proof has a gap that matters. No computed fact is used inside a proof.

## 2. Findings

**O1. Minor (one direction not said).** `PROOF_26_all.md`, lines 329 and 333-334, Lemma 7, last sentence of the statement ("For even n it holds iff n - 2 is a
positive multiple of f (f - 1)"). The proof shows that f (f - 1) divides 2^b (2^b + 1), so n in W implies the Fermat condition, and then says "which gives the last sentence".
The converse needs that f (f - 1) is itself one of the numbers 2^b (2^b + 1), namely with b = 2^e. This is immediate, and the paper says it (proof of `26:lem:arith`,
"and conversely f(f-1) is of this form"). Theorem 6 does not use the Fermat form.
*Proposed:* after "divides 2^b (2^b + 1)" add "and conversely f (f - 1) is the number 2^b (2^b + 1) with b = 2^e".
*Earlier verification:* not there (it calls Lemma 7 correct). New.

There is no other finding.

## 3. Places where I expected an error, and why there is none

* *Lemma 2, one non-empty A_i.* The count of steps is then c, a full turn, and c = n (mod 2); the parity argument holds.
* *Lemma 2, c = 1 and c = 2.* For c = 1 the only domain has length n >= 3, so there is no short domain and no kill. For c = 2 the domains D_(i-1) and D_(i+1) coincide; the two ways to
  assign D_i still exclude each other, by whether s_(i+1) is killed.
* *Lemma 3, c = 1, 2 and p(y) = 3.* Deleting a source without further ones gives 0 for c = 1 and chi = 0 for c = 2. Three short domains at once need d_i = 3; the injection of Lemma 2 then misses {t_2}. n = 3 (101 -> 111 -> 000) is included.
* *Step 1, M = 1 or c = 2.* The source after the long domain can be the source of the jumping short domain itself; it is not killed.
* *Step 3.* X may be jumped over by another short domain before S jumps again, but by (4) and (5) not before T + r. So (5) covers the cell s - 1 for all t <= r, which is all that is used.
* *Step 4.* Suppose a short domain jumps over X^+ strictly between T + r + 1 and T' + r + 1. Its previous jump exists (periodic extension in t). It was over the long domain before X^+, which is X (also for M = 1), r + 1 steps earlier,
  strictly between T and T'. This contradicts the choice of T'. The r in "r + 1 steps earlier" is that of X, so equal lengths are not assumed.
* *Step 5.* The p numbers L belong to consecutive jumps over one X, so the sum does not need that L_S is the same in every lap.
* *Step 6.* The interval has exactly r + 1 steps, so each short domain jumps once in it. The m-th long domain to the left of S was last jumped over by S.
* *Proposition 5, M = 1.* This is only n = 5 (a = 0, p = 2). There d + 2 is the cell 0 and -1 is d + 1; both sentences of the proof stay true. For p = 1, M >= 2^a >= 2.
* *Theorem 6, n = 2^k.* For two flips in the same step w = e_i; otherwise w lies on the orbit of e_i or is 0. The gap of a single one is n, which is even, so chi(w) = 0. Lemma 3(b) gives p <= 1, and p is even, so p = 0 on C_1. Both directions of Theorem 5.7(d) are used as stated, and B.5 is used for n >= 8 only.
* *Theorem 6, k_111 <= 1.* The state x is a domain state also at n = 3 (gaps 2 and 1) and at n = 6 (lengths 3 and 3).

Cited results: I compared 2.2, 2.3, 2.8, 5.2, 5.6, 5.7, 5.8(a), (b), 5.9 and B.5 with their use. Each says what is used, within its hypotheses. 5.2 is stated for even n, but its proof uses no parity.

## 4. The paper

Read: Sections 2 and 5, Appendix B, Theorem 3.1 with the text after it, and the passages on rule 26 in the introduction, in Section 4 (with the table) and in `sec:open`.
The statements agree with the document (ell for M). Lemma `26:lem:flips` says "p <= 1 on this cycle", which follows from p(y) <= 1. The sentence on what Definition 5.1 and Lemmas 5.2 and B.3 give for odd n is right.
`26:thm:all` adds that the closed class contains every cycle without 111; Lemma 9 and Proposition 5.9 give this.
"chi + 2" for the flip of `26:prop:exist` in the table is right for that flip (p = 1: from M - 1 to M + 1; p = 2: from M to M + 2).
The paragraph "Computations" names the ranges of `verify_26_all/`; they agree with what `VERIFICATION_26_all.md` reports.

## 5. Own programs (all in this folder; no code of the author or of the verifier used)

| program, output | what | result |
|---|---|---|
| `check26.c`, `check26.txt` (n = 3..20), `check26_big.txt` (n = 21..26) | all 2^n states: Lemma 1 cell by cell; Corollary; Lemma 2 with equality case and (4); (3); Lemma 3 for every flip; on every cycle with p >= 1, Theorem 4 (a), (b), (c) and Steps 1 to 5 by following each short domain (jump interval r + 1, 2-part of each L, order S, S', lap, (6)); Lemma 8 from the final cycle of every flip; the flip in Lemma 9. Cycles are counted under U here, so their numbers differ from those of the document. | 0 violations |
| `low26.c`, `low26.txt` | all states with p = 1, 2, 3 short domains and long domains of any lengths, n = 21, 22, 24, 26..31; with M = 4 long domains of length 9 (a = 2): n = 37 (p = 1), 39 (p = 3), 41 (p = 5), and n = 38, 40, where Theorem 4 excludes them | 0 violations of Theorem 4 (c included); periodic states exist at 37, 39, 41 and not at 38, 40 |
| `other26.py`, `other26.txt` | Proposition 5 (a) and (b), 326 cases, n < 700; Lemma 7 for n < 700 and 2^k, k < 40; the graph G1 for n = 3..16: closed class, codes, k*, and for 2^k the cycles with gamma = m by Theorem 5.7(d); the carrier-word remark at n = 11 and 16 | 0 failures; one of two, two of three |
| `gth26.c`, `gth26.txt` | k_v without cycles, trees or resistances: the stationary law of the noisy chain at eps = 10^-5 and 10^-6, n = 3..16; the slope of log nu_v | tends to the k_v of Theorem 6, all codes; n = 4: 0, 1, 1, 2, 1, 1, 2, 2; n = 16: 1.99 for 111 |
| `readdata26.py`, `readdata26.txt` | stored one-flip graphs, n = 8..30, and `data/fw_sweep.csv`, n = 4..20, against Theorem 6 | agree |
| `mutations.txt` | `check26` with rule 58, 90 or 18, with r + 2 for r + 1, and with a wrong W | violations are reported each time (the wrong W at n = 14) |

The author's tests (`test_26_all.py`, in a copy): 10 passed.

## 6. Comparison with `VERIFICATION_26_all.md`

O1 is new. R1 to R17 of that report are worked into the document as its Section 12 says, and I agree with the changed places; in particular the lines that close R2 (Step 4) and R3 (periodic extension) are correct.
R18 to R23 concern the paper; the places that I read (R18 to R23) are in order now. I found nothing that contradicts that report.
Its formula for the number of periodic states is not claimed by the document, and I did not check it.

## 7. Not read or not checked

* The proofs of the cited results (Theorem 5.7, Propositions 5.8 and 5.9, Lemma B.5, Theorem 2.8) were read once, not refereed.
* Literature statements (Section 10 of the document) and the content of Aguiar and Severino.
* `proofs_94_26/` and `proofs_open_c/PROOF_26.md`, except the lines of the latter that the document quotes (Table A, Table B, the odd n, Conjecture 26.10).
* The outputs in `proofs_26_all/out/` were read, not produced again. The verifier's programs were not read or run.
* The PDF of the paper, the figure, and `paper/numbers.tex` beyond the numbers of Section 5.2.
* Exhaustive runs over all states beyond n = 26. For a >= 2 my tests of Theorem 4 cover only the cases named above.
