# Second reading of `proofs_30/PROOF_30.md` (rule 30)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session, and not the conversation in which the document
> was written. The report below is unchanged; its line numbers are those of commit 7d4f635. The programs and outputs of the reading session are in `second_reading_30/`, as it left them.
>
> * O1 is applied as proposed in the paper (Section 6.3, the paragraph after Corollary 6.18; `paper/TRACE.md`, Part O). The document is unchanged but for its new Section 10, which says this.
> * The report calls its reader a different model from the one that wrote and verified the document. The reading session did not find that out itself; it was told so when it was started.
>   Recorded is this much: the reading session ran as Claude Opus 5.6, and the conversation that started it as Claude Fable 5.2. Which model wrote the document and which verified it first,
>   the repository does not record.
> * A separate session read all changes afterwards (`SECOND_READINGS_CHECK.md`) and found no wrong mathematics in a changed place. Its points are handled as the head of that report says. What was changed after that was not read again.

Reader: Claude Opus 5.6, a different model from the author and from the first verifier. Night of 22 to 23 December 2026. Line numbers: `proofs_30/PROOF_30.md` ("doc") and `paper/ring_size_paper.tex` ("paper") as on `night-base`.

## 1. Verdicts

| statement | doc lines | verdict |
|---|---|---|
| (1), (2), codes and blocks; alternating states, Q, w | 31-51 | complete |
| Lemma 2, cases 001/100, 011/110, 010 | 57-61 | complete |
| Lemma 2, case 000, with (3) | 63-76 | complete |
| Lemma 2, case 111 | 78-82 | complete |
| Lemma 2, case 101, with (4), (5), the three excluded neighbours, (6) | 84-123 | complete |
| (7), the table of T, Lemma 3(a), Lemma 3(b) | 127-149 | complete |
| Single flips: p(x) < n implies p(x + e_j) = n; and w at n = 12 | 153-157 | complete |
| (8), (9), (10) | 159-165 | complete |
| Theorem 1(a) | 13, 167-170 | complete, given Lemmas 2.2, 2.3 and Theorem 2.8 of the paper |
| Theorem 1(b), (c) | 14-15, 172-176 | complete, given the same |
| Theorem 1(d) | 16, 182-195 | computed; every value confirmed with own programs |
| Rules 86, 135, 149 | 18, 180 | complete |
| Paper: theorem `30:thm:main`, corollary `30:cor:class`, item "Rule 30" in `sec:open`, abstract, introduction | paper 77, 140-141, 2069-2070, 2513-2525 | say what the document proves or computes, not more |
| Paper: paragraph after the corollary | paper 2527-2528 | one inexact sentence (O1) |

The cited results say what is used: `lem:kzero` [2.2] for any rule, `lem:edge` [2.3] for two different cycles (the text makes sure that C' is not C), `thm:A` [2.8], first sentence.

## 2. Findings

**O1. Minor (wording that claims slightly more than is proved).** `paper/ring_size_paper.tex`, line 2527: "For the ring sizes that (c) leaves out, the document reduces k* = 0 to one or two orbits that must not end on an exceptional cycle."
(c) also leaves out n = 5 and n = 6 (n >= 4 in the theorem), and for these the document has no such reduction: Theorem 1(b) assumes n = 5 * 2^k with k >= 1, and Theorem 1(c) assumes n = 3 * 2^k with k >= 2. The next sentence gives n = 3, 5, 6 as computed from the definitions, so no value is wrong.
*Proposed:* "For the ring sizes $n\ge10$ that (c) leaves out, the document reduces ...".
*Earlier verification:* new. `VERIFICATION_30.md`, line 206, lists this clause as "the same" as Theorem 1(b) to (d).

There is no other finding: no wrong statement, no gap, no computed range that fails to cover its use.

## 3. How the critical places were read

* **Small rings and wrap-around.** (2) and the block arguments hold also if the ring has one or two blocks, so that B' = B. A single block P (n = 3) is excluded because F x = **1**; also by (5).
* **Case 000, exclusion of B' = 110.** The run across the border has exactly three ones by (3) for F x, so the block of F x that ends with the image of B' is 11100. Every image has at least two cells, so "the next block of F x begins with 11" is a statement about one image. Only 100 has an image that begins with 11, and x has no block 100. (3) is used for x, F x and F F x, which all lie in C.
* **(5).** A run of length 1 in F x cannot contain the first or last cell of an image, because every image begins and ends with 1. So it is the middle one of the image of an S. The run before it lies across a border, has length at least 2, and is odd by (4). The passage from F x to every state of C is right, because each state of C is an image.
* **(6).** The three neighbour rules leave for a block R or S only an R before it (2 + 1 = 3) or a P. Before that P stands an S (1 + 3 + 1 = 5). That b = 4 for all S is used for F x when a - 1 = 4 is derived. This is allowed.
* **Lemma 3(a).** p divides p(x), and p(x) divides l p with l <= 2. The renumbering that puts "10" inside 1, ..., p is possible because p >= 2. For z = **1** the only cycle of T_1 has length 3, so 3 divides n.
* **(10).** On another cycle than {**0**} no state of the orbit is constant, so Lemma 3(a) applies at every step, and the period on C' is n/2^j. Period 5 gives n = 5 * 2^j, period 12 gives n = 12 * 2^j = 3 * 2^(j+2).
* **Which ring sizes escape.** The exceptional cycles have the spatial periods 1, 2, 5 and 12. Period 2 is excluded by Lemma 3(b) for every n. Period 1 is reached only through period 3 and **1**, so only for n = 3 * 2^j. Periods 5 and 12 need n = 5 * 2^j and n = 3 * 2^(j+2). So the argument fails for n = 3 * 2^k and n = 5 * 2^k only, and no other ring size escapes. At n = 5 it also fails at the first step, because Q has the period n there; n = 5 is excluded.
* **(b), (c).** The alternating states are removed from K by strong connection: an edge leaves such a cycle, none returns. In (c) it does no harm if some flip of w ends on {**0**}, because {**0**} has already been shown not to be in K.
* **Computed facts.** None is used in the proofs of (a), (b), (c). The distances 4, 6, 8 of the rotations of w are a check by hand (repeated by program).

## 4. Own programs (this folder; the commands are in `README_runs.txt`)

| what | range | result | output |
|---|---|---|---|
| Lemma 2 (cycles that lack a code, their number, their lengths), Lemma 3(a), (b), single flips for all x with p(x) < n, (8), (9), (10) for **all** y with p(y) = n (n >= 4), one-flip graph and closed classes | all states, n = 3..24 | no failure; one closed class for every n; it has a cycle with all codes except at n = 3, 5, 6; 42 of 49 cycles at n = 24 | `brute.txt`, `brute_21_24.txt` |
| (2) | all non-constant states, n = 3..14 | no failure | `local.txt` |
| (5) for F x, from (4) for x and F x only | all states with odd a, even b, n = 3..30: 8802 block sequences | no failure | `local.txt` |
| three neighbour rules and (6), from (4), (5) for x and (4) for F x | 1822 of these | no failure | `local.txt` |
| case 000 from (3) for x, F x, F F x | n = 3..22 | only 11100 repeated is left | `local.txt` |
| Lemma 2 for all n at once: finite graph of words, own code | every n | simple circuits only: 0, 1, 01, 001, 00001, 00111, 000010011111. The words 0, 01, 00111, 000010011111 are periodic; 1 and 001 become constant; 00001 becomes a state of Q | `local.txt` |
| k_v and k* from the definitions (potentials by the matrix-tree theorem, exact) | rule 30: n = 3..8; rules 86, 135, 149: n = 3..7 | the values of the document, with the codes complemented for 135 and 149 | `direct.txt`, `direct_class.txt` |
| orbits of Section 5 | n = 5, 6, 10, 12, 20, 24, 40, 48 | the table of Section 5 in every entry; at n = 48 all 13 orbits, ten flips of w on the long length and the cells 4 and 10 on 185 040 | `orbits.txt`, `orbits48.txt` |
| "13 classes", range 8..20, from `data/fw_sweep.csv` | - | right; the class of rule 30 is not among them | `sweep13.txt` |

**The places that no test reads.** (5), (6), (10): right, by hand and by program (rows above). Table of Section 6: every row agrees with the stored outputs in `proofs_30/out/` or with a range in the author's scripts. The word lengths 7, 9 and 13 suffice; for 001, 011, 100 and 110 already 5 is enough.
In my own finite-graph program a first version did not stop, because of an error in its search for circuits. It was corrected, and the output is from the corrected version.

The author's tests: 14 passed (with `proofs_30/test_30.py`, no file written). The numbers in Section 5 below the table (factor 23.06; more than 10^14; 2^(0.63 * 80) = 1.5 * 10^15) are right. The first verifier's estimate for n = 80 is quoted correctly and was not recomputed.

## 5. The earlier verification

The proof document was read and decided line by line before `VERIFICATION_30.md` was opened. The author's scripts, tests and outputs had been displayed before my own programs were written, so these are separate code, but not written blind. The report found V1 to V6 and Y1 to Y9. Those that concern the document and the paragraph on rule 30 are worked in correctly; the sentence of doc line 5, changed for Y2 and read by nobody since, is right. On the proof I come to the same result (no error, no gap), by my own reading and with my own programs. O1 is new.

## 6. Not read or not checked

* n = 3 * 2^k from 96 on and n = 5 * 2^k from 80 on: open, as stated.
* The literature statements (doc Section 7, paper Section 6.1): no network was used.
* The proofs of Lemmas 2.2, 2.3 and Theorem 2.8 were read as the basis of the citation, not refereed.
* The author's scripts were read once, not line by line; `run_all.sh` was not run. `proofs_open_c/` was not read.
* Of `paper/TRACE.md` and `README.md` only the passages on rule 30.
* Whether two orbits at n = 10 or n = 48 end on the same cycle.
