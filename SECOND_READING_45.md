# Second reading of `proofs_45/PROOF_45.md` (rule 45)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session, and not the conversation in which the document
> was written. The report below is unchanged; its line numbers are those of commit 7d4f635. The programs and outputs of the reading session are in `second_reading_45/`, as it left them; the subfolder `verify64r_check/` was added afterwards (see O2).
>
> * O1 is applied as proposed (`proofs_45/PROOF_45.md`, Section 5).
> * O2: handled in the second of the two ways that the finding proposes. All 2621 stretches were recomputed once more on 23 December 2026 (03:20 to 05:21 CET), in one start of `proofs_45/scripts/verify64r.c`: a version of `verify64.c` that differs only in
>   keeping a record of the finished stretches, so that an interrupted run can be continued. No stretch differs, and the link is verified again (run 3 in `proofs_45/out/n64/verify.txt`, record in `proofs_45/out/n64/record3.txt`). `verify64.c` itself was started
>   first and had recomputed 986 stretches without a difference when the machine was restarted; that start is not used. A further session of Claude Opus 5.6 read `verify64r.c` against `verify64.c` and tested it; its report and programs are in
>   `second_reading_45/verify64r_check/`, which is therefore not part of what the reading session left. Section 5 of the document now says that the first version is not kept. Section 11 of the document lists both.
> * The report calls its reader a different model from the one that wrote and verified the document. The reading session did not find that out itself; it was told so when it was started.
>   Recorded is this much: the reading session ran as Claude Opus 5.6, and the conversation that started it as Claude Fable 5.2. Which model wrote the document and which verified it first,
>   the repository does not record.
> * A separate session read all changes afterwards (`SECOND_READINGS_CHECK.md`) and found no wrong mathematics in a changed place. Its points are handled as the head of that report says. What was changed after that was not read again.

23 December 2026, by a session of a model other than the one that wrote and first verified the proof (Claude Opus 5.6). Branch `night-base`, commit 7d4f635. sha256 (first 16 digits): `PROOF_45.md` b7ee934dea8a5b72, `verify64.c` 0741a3b30719a13a, `out/n64/log.txt` 46da44736b113231, `paper/ring_size_paper.tex` 29d291844a7e061a.
Order: Section 2 of the paper, the proof document, its programs and outputs, my own programs, the paper's paragraphs, and only then `VERIFICATION_45.md`.

## 1. Verdict

I found no wrong statement and no gap in a proof. There are two minor findings; neither touches a theorem or a value of k*.

| statement | verdict |
|---|---|
| (1), (2), the list of codes and blocks (Section 1) | complete |
| Lemma 2, all six cases (Section 2) | complete |
| (4), the table of T; Lemma 3(a), 3(b) (Section 3) | complete |
| "Single flips": p(x + e_0) = n (Section 4) | complete |
| Theorem 1(a), n not a power of two | complete, given `lem:kzero` [2.2], `lem:edge` [2.3], `thm:A` [2.8] |
| Theorem 1(b), n = 2^k, k >= 2 | complete, given the same |
| the rules 101, 75, 89; the remark on n = 3 | complete |
| Section 5: when the period is halved; "k times" | complete, given `154:lem:collisions` [3.6] |
| k* at n = 4, 8 (1) and n = 16, 32 (0) | COMPUTED, right (own programs; n = 16 and 32 by Theorem 1(b) and the orbits) |
| k* = 0 at n = 64 | COMPUTED; the certificate is finite and valid (Section 3 below). I recomputed the link and 9 % of the steps, not all |
| paper: Theorem `45:thm:main` [6.15] (a) to (d), Corollary `45:cor:class` [6.16], outline, item "Class 45", introduction, abstract | say what is proved or computed, not more |

## 2. The places where I expected an error

* **Lemma 2.** Each case uses that a restriction on blocks holds for *every* state of C, so also for F x. I checked at each use that the restriction had been shown for all states of C, and not only for x. It had. The images of all seven blocks for v = 111 and all four for v = 000 are right, also when the ring has a single block (the block before is then the block itself). The case v = 010 may pass to the case v = 001, because that case uses only "all b = 1 in every state of C".
  Case v = 001: a run with 2j + 2 ones is also right if there is only one block 110. The eight codes are all covered.
* **Lemma 3(a).** The pairs s_k are periodic in k, because the ring closes; so they lie on a cycle of Phi. If z is not constant, then p >= 2, and the cells can be numbered so that T_1 T_0 is a factor of Phi that does not cross the end of the period. Its image has two elements, so l <= 2. If z is constant, the cycles of T_0 and T_1 have length 1 or 2. p | p(x) and p(x) | lp give p(x) = p or 2p.
* **Lemma 3(b).** Both maps Phi have one fixed point that attracts all four pairs. So every power has one fixed point, for every n/3.
* **Single flips.** n >= 6 for A and B, so 2n/3 >= 4 > 2. The smallest cases n = 4 and n = 6 are covered.
* **Theorem 1(a).** The period on C' is n/2^j. This can be 3 (n = 3 * 2^j), and then Lemma 3(b), not the period, excludes A and B. The document argues this way. C' differs from C, as `lem:edge` needs. No computation is used.
* **Theorem 1(b).** Only one direction is claimed for the two orbits, in the document and in the paper. k_v >= 1 for the six codes follows from the first part of `lem:kzero`, k_v <= 1 from its last part.
* **Odd n.** No separate argument is needed; the proof does not use that the rule is a bijection there.
* **Results used.** Lemmas 2.2 and 2.3, the first sentence of Theorem 2.8 and Lemma 3.6 say what is used. For Lemma 3.6 the passage from rule 154 to rule 45 is right: 154 mirrored is 210, and 255 - 210 = 45.

## 3. n = 64: what the certificate is

The output supports this statement: F^b(x_0) = s(F^a(x_0)), where x_0 = **1** + e_0, a = 113 385 433 745, b = 5 720 088 039 686, s is the rotation by 26 cells, and F^a(x_0) is not constant.
This is a finite certificate. F commutes with s, so F^(a + m(b-a))(x_0) = s^m(F^a(x_0)) for all m, and none of these states is constant. If the orbit ever reached **0** or **1**, it would stay in {**0**, **1**}, a contradiction. With Theorem 1(b), k* = 0.

It rests on two things: that the state recorded at each of the 2621 steps is right, and the link. `verify64.c` checks both, and it checks more than is needed (steps increasing, no recorded state or image constant). The mask tests, the hash table and the other chains of `ketten64.c` do not enter. An error there could only cause a missed link, not a false one. The orbit of e_0 is not decided, and both texts say so.

My own checks, without the author's code:

* `logcheck.py`, with the rule applied cell by cell: the start is **1** + e_0; the steps increase; all 16 237 recorded states vanish on a parity class; the link holds, only for 26 cells, and is not constant. There are 2620 such states where a random count gives about 2664.
  No two recorded states of any chain have images that are rotations of each other, apart from the links; so no link was missed when the earlier part was taken over, for e_0 either.
* `sample64.c`: 240 of the 2621 stretches, drawn at random (fixed seed), 512 072 873 375 steps, 8.95 % of all: 0 wrong.

## 4. Findings

**O1. Minor (inexact wording; no proof uses it).** `PROOF_45.md`, lines 135-136: "two different states can have the same image only if both vanish on all cells of one parity". The two alternating states have the same image **1**, and they vanish on *different* parity classes. The exact statement stands at line 148 and following.
Nothing follows wrongly from it: each alternating state vanishes on a parity class, so the programs would record it, and its image is constant. *Proposed:* "only if each of them vanishes on all cells of one parity".
Earlier verification: not there. **New.**

**O2. Minor (provenance).** `PROOF_45.md`, lines 144-146, and `out/n64/verify.txt`, run 1: the recomputation of all 2621 stretches was made with the first version of `verify64.c`. That version is not in the repository (the only commit of the file, 7d4f635, holds the corrected one), and the corrected one was run for the link only. The document says which run gave which part; it does not say that the first version is not archived.
The stretches do not depend on the corrected lines, according to `VERIFICATION_45.md`, Z1, and the code as archived is right by reading. *Proposed, before archiving:* one sentence, "The first version is not kept; it differs only in the choice of the partner of the link", if the author can confirm that; or one run of the archived program over all stretches (65 minutes on two cores by the stored output).
Earlier verification: it found the error in the first version (Z1) and was handled; that the version is missing is **new**.

## 5. Comparison with the earlier verification

Its findings Q1 to Q9, P5, P6, P8, P9 and Z1 to Z5, as far as they concern rule 45, are worked into the texts that I read, except that I did not check the rebuilt PDF (Z4) or `paper/TRACE.md` (Z5). I found none of them again as an error. Its verdict on Theorem 1 and mine agree. The changes made after its Section 10, which "were not read again", I have now read in `PROOF_45.md` and in the paper's item "Class 45"; they are right.

## 6. Own computations (this folder)

| program, output | what | range | result |
|---|---|---|---|
| `lemmas.py`, `lemmas.txt` | Lemma 2 as an equality of sets of cycles; Lemma 3(a), (b); halving, both directions; collisions (neighbouring pairs in each set of states with the same image; the three preimages of **1** for even n, namely **0** and the two alternating states, were checked by hand instead); p(x + e_j) = n for all j; no preimage of a state with a single zero (n even); closed classes of G1 | all states, n = 3..18 | all hold |
| `kv.py`, `kv.txt` | all k_v from the definition (minimum in-trees over V, resistances by search) | rule 45: n = 3..12; rules 101, 75, 89: n = 3..10 | k = 0,1,1,1,1,1,1,0 at n = 4 and 8, all 0 otherwise |
| `orb.c`, `orb.txt` | the orbits of the table in Section 5 | n = 4, 8, 16, 32 | all lengths and step counts agree |
| `logcheck.py`, `logcheck.txt` | records and link at n = 64 | the whole log | see Section 3 |
| `pick.py`, `sample64.c`, `sample64.txt` | stretches at n = 64 | 240 of 2621 | 0 wrong |

## 7. Not read or not checked

* The other 91 % of the steps at n = 64: for these I rely on the stored output of the author's run.
* That the two cycles at n = 32 are rotations of each other by one cell (only lengths and steps recomputed).
* The orbit of e_0 at n = 64 beyond the log; the place where `bahn64.c` handed over.
* G1 and k* for n > 18: only the stored results were looked at, and not all of them. No proof uses them.
* The proofs of the cited results, except that I read those of Lemmas 2.2, 2.3, 2.5 to 2.7, 3.6 and Theorem 2.8 in passing and saw nothing wrong.
* The literature statements; the PDF of the paper; the test file was read but not run.
* `VERIFICATION_45.md`, Section 9, only where it concerns rule 45; the programs in `verify_45/` were not read.

Claude
