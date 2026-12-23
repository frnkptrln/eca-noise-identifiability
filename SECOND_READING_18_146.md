# Reading of `proofs_18_146/PROOF_18_146.md` (rules 18 and 146)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the session that wrote the proof. The report below is unchanged; its line numbers are those of the document as it stood when it was read (sha256 717ee68c3c0e67fa...). The report itself names no digest, only the time (02:47) and the number of lines (378); the document was last written at 02:44:51 and had this digest from then until the changes below (checked at 04:06, before the first change).
>
> * O1: followed, in the first of the two ways proposed. `run_all.sh` now runs the second search for paths (`sample64.c`, third mode) also at n = 30, and `out/paths.txt` was written again: a path for every class under both rules, with the numbers that the reading found (rule 18: 260 classes, 259 with one edge and 1 with two; rule 146: 261 classes, 260 and 1). The fourteen blocks for the special n are unchanged. Section 8 and Section 9 name n = 30; the test `test_paths_second_program` reads the new numbers. The words "two programs" in the table of Section 0 are replaced by the programs and their ranges, as finding V2 of the verification asks: `big18.c` and `verify_18_146/necklace.c` for n = 4..32, `g1ring.c` for n = 4..29.
> * O2: followed, with other words than proposed, because the verification proposes another sentence for the same place (its V3): "A state of sample A reaches a cycle with the probability that the law of its density gives to the set of states whose orbits end on that cycle. For the density 1/2 this probability is proportional to the number of these states; for the densities 1/4, 1/8 and 3/4 the states are weighted by their numbers of ones."
> * O3: followed. "Up to rotation, and up to the step at which the orbit reaches **0**" is added, and a sentence says that the last step into **0** loses the kinks, so that Proposition 9 does not apply to it and Lemmas 5(b) and 6(b) do.
> * `python3 -m pytest proofs_18_146/test_18_146.py -q` after the changes: 25 passed. Section 11 of the document lists the changes. They were made by the session that wrote the proof. A separate session read them afterwards, without verifying the proofs again (`second_reading_18_146/check_of_changes/REPORT.md`). What was changed after that reading is listed in Section 12 of the document and was read by no separate session.
> * Added by Claude in the conversation that started the sessions of that night. `night-base` was the local name of commit 7d4f635, then the head of the branch `rules-73-37-45-30`. Paths that begin with `/home/claude/` are those of
>   the machine of that night: `/home/claude/eca-noise-identifiability` is this repository, `/home/claude/nacht/opus/new_18_146/` is now `second_reading_18_146/`, and its `REPORT.md` is `SECOND_READING_18_146.md`. The session that wrote the
>   proof and the session that verified it were started by that conversation without a choice of model; the conversation ran as Claude Fable 5.2. The second reading was started as a session of Claude Opus 5.6.

23 December 2026, 02:47 to 02:52 (Europe/Berlin). Reader: Claude, model Opus 5.6 (claude-opus-5-6). The object is the file as it stood at 02:47 (378 lines). `VERIFICATION_18_146.md` and `verify_18_146/` were not opened.

**Judgment.** The main theorem stands as PROVED for every n >= 4 and for both rules (and for 183 and 182): k* = 2 if n is a power of two or one less, and 1 otherwise, with all k_v at the special n and at n = 2^k - 2. Theorem 12 with Claim A, Claim B and its use of Proposition 7(b) is complete as written. I found no wrong statement among the numbered statements and no gap in a proof. There are three findings, all outside the proofs: one computed status that claims more than is stored (O1, closed below), one wrong side remark on a sample (O2), and one loose remark (O3).

## Verdict for each statement

| statement | verdict |
|---|---|
| Lemma 1 (a)-(d) | complete |
| Lemma 2 (a)-(c) | complete |
| Lemma 3 (i)-(iii) | complete |
| Lemma 4 | complete |
| Lemma 5 | complete |
| Lemma 6 | complete |
| Theorem 2 (a)-(e) | complete |
| Remark after Theorem 2 | complete |
| Proposition 7 | complete |
| Lemma 8 | complete |
| Proposition 9 | complete |
| Corollary 10, and (a) | complete |
| Proposition 11 | complete |
| Claim A | complete |
| Claim B | complete |
| Theorem 12 | complete |
| Corollary 13 (a)-(c) | complete |
| Corollary 3 (complements) | complete |
| Conjecture (table in Section 0) | correctly marked as CONJECTURED |

## What I checked in the part the author calls weakest

**Lemma 8.** With a single long gap the "next long gap" is the same gap, and with a single one the only gap has length n - 1 >= 2, so it is long; both fit the proof. "Same parity" is claimed for case (b) only. In case (a) it can fail (n odd). The later uses (Corollary 10(a), Proposition 11) assume that the orbit does not reach **0**, so they are in case (b) at every step.

**Proposition 9.** If F x = **0**, the hypothesis forces kappa(x) = 0, so both sides are **0** on the same ring. Otherwise the two gap words agree entry by entry in the same cyclic order. The induction along an orbit uses only that G commutes with rotations.

**Claim A.** The cases u_j = 1 and u_j = 0 are exhaustive.
* u_j = 1: a single one, two ones, and the three parity patterns of the two gaps are right.
* u_j = 0: o is even and 2 <= o <= g' - 1, because g' is odd. So the cell m = p + o lies in the gap of y also when g is even and o = g.
* A code 111 in y + e_m needs o = g and a gap of length 0 after q. This cannot happen when y has a single one, because the gap after p has length g >= 2. With exactly two ones the replacement flip e_q leaves one gap of length g + 1 = n - 1, as claimed.
* If Phi(y) has a rotational symmetry, any order-preserving correspondence of the ones that respects the gaps can be chosen; the argument does not depend on the choice.

**Claim B.** Phi maps no state other than **0** to **0**, so G^t(w) != **0** for all t as long as no kink is lost. The state y' exists because every v of C is G^t(w) for arbitrarily large t.

**Use of the proof of Proposition 7(b).** That proof concerns only the linear map G on an even ring and the projection pi onto the periodic part. It uses no kink and no property of n. N = n + kappa is even and at least 4, u_0 is periodic (the factor N in G^(pN) removes the rotation), and **0** is periodic, so it applies on Z/N. It gives cells of the parity of the ones of x_(i-1), which is what Claim A needs.

**Induction in Theorem 12.** The quantity is kappa(D), a non-negative integer that is constant on a cycle. The path inside one level has length at most r and cannot reach x_r = **0** with kappa >= 1 kinks, so a flip that loses kinks occurs. Its target differs from D_(i-1), so Lemma 2.3 gives an edge. All flips used avoid 111, so the edges are edges for both rules. If x_i lies on the cycle of x_(i-1), D_i may equal D_(i-1); the text allows this.

**Other boundary cases followed by hand.** n = 3 in Lemmas 1, 5, 8 and Theorem 12; n = 4 in Lemmas 2, 3, 6 and Theorem 2(b) (path to 101); n = 7 in Lemma 5(c) (cells a-2, a-1, -(a-1), -(a-2) are distinct); n = 6 in Proposition 11, also with a single one in y and under rule 146 when z contains 111; L = 2 in Lemma 6; the state **1** in every statement for rule 146; E = {**0**} in Lemma 2(c). No computed fact is used inside a proof. Corollary 13 cites Corollary 3, which stands later; this is not circular.

## Findings

**O1. Lines 39 and 327 (table of Section 0; Section 8). Computed range does not cover its status, n = 30 only.** The row "for both rules and every n from 4 to 32 every cycle has a path to {**0**}" is marked "COMPUTED (two programs, Section 8)". The second programs cover n = 4..29 (`g1ring.c`, `out/g1ring/`) and n = 31, 32 (`sample64.c`, mode 2, `out/paths.txt`, special n only). For n = 30 the stored outputs hold the path statement from `big18.c` alone. The theorem does not depend on this.
*Closing.* I ran the author's `sample64.c` in mode 2 on `out/big18/classes_30.txt`: a path is found for every class, for both rules (rule 18: 260 classes, 259 with one edge and 1 with two; rule 146: 261 classes, 260 and 1). Output: `author_sample64_n30.txt` in this folder. *Correction:* add n = 30 to `out/paths.txt` and to the sentence in line 327, or write "two programs except at n = 30". As at n = 31 and 32, the second program starts from the class list of `big18.c`.

**O2. Line 211. Wrong side remark (minor).** "Sample A reaches a cycle with a probability proportional to the number of states whose orbits end on it" is true only for the quarter of the sample drawn with density 1/2. Line 196 and `sample64.c` (line 137) use the densities 1/2, 1/4, 1/8 and 3/4 in turn, and for the last three the states are not equally likely. The conclusion (the sample says little about cycles on which few orbits end) is not affected in substance. *Correction:* "For the states drawn with density 1/2 the probability is proportional to the number of states whose orbits end on the cycle; for the other densities the states are weighted by their number of ones."

**O3. Line 266. Wording (minor).** "Lemma 5 and Lemma 6(b) are the cases of Proposition 9 for the orbits of e_0 and of e_0 + e_1" holds only as long as the kinks last, and only up to rotation. At n = 2^k - 1 (orbit of e_0) and n = 2^k - 2 (orbit of e_0 + e_1) the last step into **0** loses the kinks, so Proposition 9 does not apply to it, while Lemmas 5(b) and 6(b) do. Nothing rests on this sentence. *Correction:* add "up to rotation, and up to the step at which the orbit reaches **0**".

By seriousness: wrong numbered statement 0; gap in a proof 0; computed range does not cover its status 1 (O1, closed); wrong side remark 1 (O2); wording 1 (O3).

## Own computations (programs written here, not the author's)

* `kink.cpp`, outputs `kink.txt`, `kink_local.txt`. All states, n = 3..18: Lemma 8 (gap word, number of kinks, parity, the equality condition), Proposition 9, rule 146 = rule 18 without 111, and Claim A with exactly the flip that the text constructs, for every cell j. No failure (at n = 18: 616932 pairs (y, j), of which 36576 use the replacement flip e_q). All cycles, n = 3..18, both rules: constant kappa on every cycle, n + kappa never a power of two on a cycle other than {**0**}, a path of G1 to {**0**} from every cycle (Theorem 12), and the set reached from {**0**} with its codes. The numbers of cycles, the reached sets and the codes agree with the table of Section 8 for n = 4..18. At n = 6 and 14 the reached set is the set of cycles on one parity.
* `direct.cpp`, output `direct.txt`. V by breadth-first search over all noisy steps, gamma by minimum in-trees for every root, k_v from display (1), without G1 and without Theorem A; rules 18, 146, 183, 182, n = 3..15. All vectors agree with Corollary 13, with Corollary 3 and with the table; gamma_min = m - 1 throughout; gamma({**1**}) >= gamma_min + 2 for rule 146 at n = 4..15; the two values at n = 3 are as in line 368.
* `constr.py`, output `constr.txt`. Lemmas 5 and 6(b) for n <= 66 and 3n steps. The construction of Theorem 12 with the projections pi, from every state of one cycle of every rotation class with kinks, n = 4..17, both rules: a cycle with fewer kinks is always reached. (A first version reported 4 failures at n = 16. The cause was my filter, which let through flips with more kinks than y; after the correction there are none.)

## Status words

Every statement marked PROVED has a written proof that uses no computation. The results named as "given" (Lemmas 2.2, 2.3, 2.5, 2.6, Theorem 2.8 of the paper) are the ones used, and their numbers agree with a count in the source. The computed and sampled statements are marked as such, with the exception in O1. The conjecture about the seven codes at the other n is not used anywhere.

I compared these numbers with the stored outputs: the kink counts of lines 190 to 192, the sample table of lines 200 to 209, the counts in line 293, the comparison with samples in line 327, and the number of states without 111 at n = 32 and 64 (recomputed).

## Not read or not checked

* The author's programs were not read as programs, except `kinkpath.py`, `test_claim_a`, `test_paths_second_program` and the head of `sample64.c`. The test file and `run_all.sh` were not run.
* The table for n = 19..32 was not recomputed.
* Of the paper only Section 2 was read; its proofs were taken as given and read once without objection.
* The remarks on the literature (line 377) were not checked.
