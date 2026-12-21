# Rule 26 on even rings: the cycles that contain 111 and the closed class

Date: 2026-12-15. Branch `open-cases-c`. Nothing outside `proofs_open_c/` was changed.

Note of 22 December 2026, added by Claude: `proofs_26_all/PROOF_26_all.md` answers what this document leaves open. Conjecture 26.10 holds, and k* is
determined for every n >= 3, even and odd; at n = 42, where the search of Table B found nothing, there is an edge into a cycle with 111. The text
below is unchanged.

Starting point: `paper/ring_size_paper.tex`, Subsection `sec:open` [6.2], paragraph "Rule 26": the value of k* for
n = 2^k with even k >= 6, and, for even n that is not a power of two, whether a cycle that contains 111 lies in the
closed class (Proposition `26:prop:even` [5.9]: k* = 0 iff it does). Odd n is not treated, as in the paper.

Status words: **PROVED**, **COMPUTED** (range stated), **SAMPLED** (a search that found nothing; evidence, not a
proof), **CONJECTURED**, **OPEN**. "Given X" lists the results of the paper that a proof uses; all of them are proved in the
paper (Proposition `26:prop:even` [5.9], for instance, in Appendix B), and none is an open hypothesis. (corrected after verification, VERIFICATION_open_c.md, finding V7)

Citations: results of the paper are named by their LaTeX labels, with the number in brackets that they carry in the paper update of the open pull request (branch `paper-open-cases-update`, commit a2a248e, `paper/ring_size_paper.pdf` built 14 December 2026 from its `ring_size_paper.tex`), e.g. Lemma `lem:edge` [2.3]. The labels of Subsection `sec:later` [6.3] (`22:prop:*`, `94:thm:zero`, `94:thm:emptyK`, `122:*`) exist only in that version, not yet on `main`.

## 0. Result in brief

| # | statement | status |
|---|---|---|
| Theorem 26.1 | Let n be even, n = 2 (mod 6), n not a power of two (n = 14, 20, 26, 38, 44, 50, ...). The cycle of the carrier word 11100 (100)^((n-5)/3) lies in the closed class K; hence **k* = 0** (and k_v = 0 for all eight codes). | **PROVED**, given Proposition `26:prop:even` [5.9] and Lemmas `26:lem:domain` [5.4], `26:lem:carrier` [B.3], `lem:edge` [2.3], `lem:kzero` [2.2] of the paper (corrected after verification, VERIFICATION_open_c.md, finding V7) |
| Lemma 26.2 | Even n >= 6, not a power of two: a cycle that contains 111 lies in K iff G1 has an edge from a cycle without 111 into a cycle with 111. | **PROVED**, given Proposition `26:prop:even` [5.9] |
| Lemma 26.3 | n = 2^k >= 8: k_111 = 1 iff (i) the orbit of some state F^t(e_0) + e_j (0 <= t <= n/2, j a cell) ends on a cycle with 111, or (ii) G1 has an edge from a domain cycle into a cycle with 111. | **PROVED**, given Theorem `26:thm:main` [5.7], Proposition `26:prop:indices` [5.8], Lemmas `26:lem:parity` [5.6], `26:lem:kinds` [B.2], `26:lem:domaingamma` [B.5] (corrected after verification, VERIFICATION_open_c.md, finding V7) |
| Lemma 26.4 | (chi criterion) If every cycle with 111 on the ring of n cells has chi > 2 floor(n/6) + 2, then no cycle with 111 lies in K (n not a power of two), resp. k_111 = 2 (n = 2^k >= 8). | **PROVED**, given Lemmas `26:lem:chi` [5.3], `26:lem:parity` [5.6], `26:lem:kinds` [B.2] and Lemmas 26.2, 26.3 (hence also Propositions `26:prop:indices` [5.8](b), `26:prop:even` [5.9] and the results used in Lemma 26.3) (corrected after verification, VERIFICATION_open_c.md, finding V7) |
| C26.5 | Even n <= 30 that are not powers of two: a cycle with 111 lies in K exactly at n = 14, 20, 22, 26; k* = 0 there and k* >= 1 at n = 6, 10, 12, 18, 24, 28, 30. Every edge from a cycle without 111 into a cycle with 111 starts at a domain cycle. | **COMPUTED** (all 2^n states, n = 6..30 even); n = 24, 26 agree with `PROOF_154.md`, Section 7.2 |
| C26.6 | The chi criterion of Lemma 26.4 holds at n = 6, 12 (no cycle with 111), 10, 16, 18, 28, 30, and fails at n = 24 (cycles with 111 and chi = 8 <= 10, none of them in K); at n = 8, 14, 20, 22, 26 cycles with 111 are reached | **COMPUTED** (chi of every cycle with 111, even n <= 30) |
| C26.7 | n = 64: condition (i) of Lemma 26.3 fails (all 2112 states F^t(e_0) + e_j, 0 <= t <= 32, end on cycles without 111). So k* = 1 at n = 64 iff some edge goes from a domain cycle into a cycle with 111. | (i): **COMPUTED** exactly (a finite check); the reduction: **PROVED** |
| C26.8 | n = 64: no edge from a domain cycle into a cycle with 111 was found: 256 000 000 flips of random domain states and all 9 584 640 flips of the two-domain states with at most three free ones end on cycles without 111; 400 000 random states never end on a cycle with 111. | **SAMPLED**; k* at n = 64 stays **OPEN** |
| C26.9 | n = 34, 36, 40, 42, 46: no edge from a domain cycle into a cycle with 111 in 6.8 to 9.2 million random flips each; at n = 32 and 38 the search finds the carrier cycles of Theorem 26.1 and Proposition `26:prop:indices` [5.8](c). | **SAMPLED** |
| Conj. 26.10 | k* = 2 for every n = 4^j, j >= 2 (n = 16 computed, n = 4 computed with k* = 2 too). | **CONJECTURED**; evidence C26.7, C26.8 |

What this changes in the paper's paragraph on rule 26: for even n that is not a power of two, the question is now
answered for n = 2 (mod 6) (Theorem 26.1; the computed k* = 0 at n = 14, 20, 26 are instances) and computed for
n <= 30; at n = 22 a cycle with 111 of another kind lies in K (computed), so the residue of n modulo 6 does not decide
the question. For n = 2^k with even k >= 6 the question is reduced to one kind of edge (Lemma 26.3, C26.7), which
was searched for at n = 64 and not found.

## 1. Setting and what is used

Definitions of Section `sec:setting` [Section 2] and Section `sec:26` [Section 5] of the paper: n even; rule 26 has f = 1 exactly on 001,
011, 100; E, O, M; chi; groups, sources, domain states, domain cycles, free cells; carrier words (cyclic words over
the blocks 11100 and 100 with at least one 11100). Used, as stated in the paper:

* Lemma `lem:edge` [2.3] (edges of G1; in particular, two periodic states that differ in one cell and lie on different
  cycles give edges in both directions);
* Lemma `26:lem:chi` [5.3]: chi(Fx) <= chi(x), chi is constant on cycles, a flip changes chi by -2, 0 or 2;
* Lemma `26:lem:domain` [5.4](c): every domain state is periodic, F permutes the domain states, a domain state does not
  contain 111;
* Lemma `26:lem:parity` [5.6]: for x in E u O, F x is the rule-90 image; for n = 2^k, F^(n/2) x = 0 on E u O;
* Lemma `26:lem:carrier` [B.3]: every cyclic word over 11100 and 100 is periodic (F^2 w = sigma w);
* Lemma `26:lem:kinds` [B.2]: every cycle is contained in E u O, or is a domain cycle, or contains 111; for n = 2^k the only
  cycle contained in E u O is {0};
* Lemma `26:lem:domaingamma` [B.5]: for n = 2^k >= 8 every domain cycle has gamma = m;
* Theorem `26:thm:main` [5.7](b), (d) and Proposition `26:prop:indices` [5.8](b) (n = 2^k);
* Proposition `26:prop:even` [5.9]: for even n >= 6 that is not a power of two, G1 has exactly one closed class K; K contains
  every cycle contained in E u O and every domain cycle; every cycle outside K contains 111; k* = 0 iff some cycle
  that contains 111 lies in K.

## 2. Theorem 26.1

**Theorem 26.1. PROVED.** Let n be even, n = 2 (mod 6), n not a power of two (so n >= 14). Put r = (n - 5)/3 and
y = 11100 (100)^r. Then the cycle C_y of y contains 111 and lies in K. Hence k_v = 0 for every code v and k* = 0.

*Proof.* n = 6s + 2 with s >= 2 gives r = 2s - 1, an odd number >= 3, and the length of y is 5 + 3r = n. y is a
carrier word, so it is periodic (Lemma `26:lem:carrier` [B.3]) and C_y contains 111 (y itself does).

Let x = y + e_1 = 10100 (100)^r. Its ones are the cells 0, 2 and 5, 8, ..., 5 + 3(r - 1) = n - 3. The cells 0 and 2 are
even; from the cell 5 on the ones alternate in parity (consecutive distance 3), the first, 5, being odd and the last,
n - 3, odd as well (n is even). So the cyclic sequence of ones splits into the groups {0, 2}, {5}, {8}, ..., {n - 3}:
consecutive groups have different parity, including the pair (n - 3, 0). The sources are 0, 5, 8, ..., n - 3, with the
cyclic distances 5, 3, ..., 3 and n - (n - 3) = 3, all odd and at least 3. In the domain of the source 0 (cells 0 to
4) the cells 1 and 3 carry 0 and the free cells 2, 4 carry 1, 0; in each domain of length 3 (source c, cells c, c + 1,
c + 2) the cell c + 1 carries 0 and the free cell c + 2 carries 0. So x is a domain state (Definition `26:def` [5.1]); it is
periodic, and its cycle C_x is a domain cycle (Lemma `26:lem:domain` [5.4](c)), which does not contain 111.

x and y = x + e_1 are periodic and lie on different cycles (C_y contains 111, C_x does not). By Lemma `lem:edge` [2.3],
C_x -> C_y is an edge of G1. C_x lies in K (Proposition `26:prop:even` [5.9]: K contains every domain cycle), and no edge
leaves the closed class K; so C_y lies in K. By Proposition `26:prop:even` [5.9], k_v = 0 for every v != 111, and
k_111 = 0 because C_y in K = Sel contains 111 (Lemma `lem:kzero` [2.2]). So k* = 0. []

For n = 2^k with k odd the same pair x, y is the proof of Proposition `26:prop:indices` [5.8](c); the theorem extends that
construction to the n = 2 (mod 6) that are not powers of two. The witnesses found by the computation for n = 14, 20,
26 (`out/r26/analyze26_n14.txt` etc.) include the flip of the cell 1 of x, the pair (x, 1), up to rotation (corrected after verification, VERIFICATION_open_c.md, finding V9).

## 3. Reductions

**Lemma 26.2. PROVED.** Let n >= 6 be even and not a power of two, and K the closed class of Proposition
`26:prop:even` [5.9]. Some cycle that contains 111 lies in K iff G1 has an edge C -> C' where C does not contain 111 and C'
does.

*Proof.* (<=) C does not contain 111, so C lies in K (every cycle outside K contains 111); no edge leaves K, so C' lies
in K. (=>) Let C' in K contain 111. {0} lies in K (it is contained in E u O) and K is strongly connected, so G1 has a
path from {0} to C'. Let D be the first cycle on it that contains 111, and C its predecessor on the path; C does not
contain 111. []

**Lemma 26.3. PROVED.** Let n = 2^k >= 8. Then k_111 = 1 iff (i) the orbit of some state F^t(e_0) + e_j with
0 <= t <= n/2 and j in Z_n ends on a cycle that contains 111, or (ii) G1 has an edge from a domain cycle into a cycle
that contains 111. Otherwise k_111 = 2.

*Proof.* By Proposition `26:prop:indices` [5.8](b), k_111 is 1 or 2, and k_111 = 1 iff some cycle that contains 111 has
gamma = m; by Theorem `26:thm:main` [5.7](d) this holds iff some cycle C that contains 111 is reachable in G1 from a cycle
C_1 with V({0}, C_1) = 2 (C = C_1 allowed).

*The cycles C_1 with V({0}, C_1) = 2.* V({0}, C_1) >= 2 for C_1 != {0} (Theorem `26:thm:main` [5.7](b)). A path of
resistance 2 that starts on {0} follows F (it stays at 0) up to its first step of positive resistance. If that step
has resistance 2, it goes to e_i + e_j. If it has resistance 1, it goes to e_i; the path then follows the orbit of e_i
up to a second step of resistance 1, to F^t(e_i) + e_j for some t >= 1, or it has no second such step and then stays
on the orbit of e_i, which lies in E u O and reaches 0 (Lemma `26:lem:parity` [5.6]), so it ends on no cycle other than
{0}. After the last flip the path follows F. Hence a cycle C_1 != {0} has V({0}, C_1) = 2 iff it is the cycle on
which the orbit of some F^t(e_i) + e_j (t >= 0) ends. By rotation i = 0, and F^t(e_0) = 0 for t >= n/2
(Lemma `26:lem:parity` [5.6]), so t <= n/2 suffices.

*(=>)* Let C contain 111 and be reachable from such a C_1. If C_1 contains 111, (i) holds (by rotation, with i = 0).
Otherwise C_1 is a domain cycle (Lemma `26:lem:kinds` [B.2]: C_1 != {0} lies in M). On a path from C_1 to C let D be the
first cycle that contains 111 and P its predecessor. P is not {0}, because no edge leaves {0} (Theorem
`26:thm:main` [5.7](b)), and P does not contain 111; so P is a domain cycle (Lemma `26:lem:kinds` [B.2]), and (ii) holds.
*(<=)* (i): the cycle with 111 is a C_1 with V({0}, C_1) = 2, so it has gamma = m. (ii): the domain cycle P has
gamma(P) = m (Lemma `26:lem:domaingamma` [B.5], n >= 8), so by Theorem `26:thm:main` [5.7](d) it is reachable from some C_1 with
V({0}, C_1) = 2; then so is the cycle with 111 that the edge enters, and it has gamma = m. []

**Lemma 26.4 (chi criterion). PROVED.** Let n >= 6 be even. If C -> C' is an edge of G1, then
chi(C') <= chi(C) + 2. Every domain cycle has chi <= 2 floor(n/6), every cycle contained in E u O has chi = 0, and the
cycle on which the orbit of F^t(e_0) + e_j ends has chi <= 2. Consequently, if every cycle that contains 111 has
chi > 2 floor(n/6) + 2, then: for n not a power of two, no cycle that contains 111 lies in K (and k* >= 1); for
n = 2^k >= 8, k_111 = 2 = k*.

*Proof.* By Lemma `lem:edge` [2.3] the edge comes from a state x of C and a cell j such that the orbit of x + e_j ends on C';
chi(x + e_j) <= chi(x) + 2 and chi does not increase along the orbit (Lemma `26:lem:chi` [5.3]). A domain state with 2g
domains has chi = 2g (each domain is one group), and its domains have odd lengths >= 3 summing to n, so 6g <= n.
F^t(e_0) lies in E u O (chi = 0), so F^t(e_0) + e_j has chi <= 2. Now combine with Lemma 26.2 (the sources of edges
into cycles with 111 are cycles without 111, i.e. contained in E u O or domain cycles, Lemma `26:lem:kinds` [B.2]) and with
Lemma 26.3 (both (i) and (ii) fail; 2 floor(n/6) + 2 >= 4 > 2). k* = k_111 at n = 2^k by Proposition
`26:prop:indices` [5.8](b). []

## 4. Computations

Own code: `scripts/g1ring.c` (all 2^n states; cycles, G1 by Lemma `lem:edge` [2.3], closed classes, a witness (y, j) for every
edge), `scripts/analyze26.py` (types of the cycles, chi, the edges from cycles without 111 into cycles with 111, each
witness replayed with a separate step function), `scripts/r26search.c` (rings up to 64 cells without enumeration:
orbits of chosen states followed with Brent's algorithm until periodic). Outputs in `out/r26/`.

### Table A. Even n = 6..30, exhaustive (`out/r26/analyze26_n*.txt`)

| n | n mod 6 | cycles | in E u O (with {0}) | domain cycles | cycles with 111 | chi on the cycles with 111 (chi: number) | of these in K | edges from cycles without 111 into cycles with 111 (source type) | bound 2 floor(n/6) + 2 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 7 | 4 | 3 | 0 | - | 0 | 0 | 4 |
| 8 = 2^3 | 2 | 10 | 1 | 8 | 1 | 4: 1 | (K = {{0}}) | 8 (domain) | 4 |
| 10 | 4 | 19 | 6 | 12 | 1 | 6: 1 | 0 | 0 | 4 |
| 12 | 0 | 64 | 10 | 54 | 0 | - | 0 | 0 | 6 |
| 14 | 2 | 76 | 10 | 64 | 2 | 6: 2 | 2 | 4 (domain) | 6 |
| 16 = 2^4 | 4 | 552 | 1 | 548 | 3 | 8: 3 | (K = {{0}}) | 0 | 6 |
| 18 | 0 | 567 | 40 | 526 | 1 | 10: 1 | 0 | 0 | 8 |
| 20 | 2 | 2816 | 46 | 2766 | 4 | 8: 3, 12: 1 | 3 | 8 (domain) | 8 |
| 22 | 4 | 3695 | 34 | 3648 | 13 | 6: 3, 10: 10 | 2 (chi = 6) | 4 (domain) | 8 |
| 24 | 0 | 33606 | 70 | 33524 | 12 | 8: 2, 12: 10 | 0 | 0 | 10 |
| 26 | 2 | 28748 | 66 | 28672 | 10 | 10: 5, 14: 5 | 4 | 4 (domain) | 10 |
| 28 | 4 | 164709 | 298 | 164388 | 23 | 12: 22, 16: 1 | 0 | 0 | 10 |
| 30 | 0 | 235767 | 1112 | 234612 | 43 | 14: 42, 18: 1 | 0 | 0 | 12 |

At every n of the table: every cycle is of one of the three kinds of Lemma `26:lem:kinds` [B.2] (no cycle of another
kind); for n not a power of two every cycle without 111 lies in K (as Proposition `26:prop:even` [5.9] says); G1 has one
closed class; every witness of an edge into a cycle with 111 was replayed (orbit of y + e_j followed to its cycle,
which contains 111). The numbers of cycles agree with `data/ring_size/mechanisms.csv` for n <= 22 and with
`verify_ring_size/part2_154/PROOF_154.md`, Section 7.2, for n = 24, 26 (33606 and 28748 cycles; 12 and 10 cycles with
111; none and 4 of them in K). n = 28 and 30 are new.

The witness at n = 22 (`out/r26/analyze26_n22.txt`): the domain state y = 0001010100100011010110 (cell 0 first) with
the cell 4 flipped, i.e. the zero between the ones 3 and 5 of one group filled, so that y + e_4 contains 111 at the
cells 3, 4, 5; its orbit ends on a cycle of F-period 33 and chi = 6 whose least rotation is 1101011000010100110000.
This cycle is not a carrier word. In every witness listed in `out/r26/analyze26_n{8,14,20,22,26}.txt` (checked by
hand) the flip creates the code 111 at once, in one of two ways: (A) the flipped cell is the zero between two
consecutive ones of one group (a source or free cell and the next free cell carrying 1), as in Theorem 26.1 and in
the n = 22 witness; (B) the flipped cell is the odd offset just before the last free cell of a domain, that free cell
carries 1, and the cell after it is the next source, so the flipped cell, the free cell and the next source carry
111.
This remark describes only the witnesses listed (one per edge), not all flips that enter a cycle with 111. According
to the verification, which counted all such flips, there is a third kind (C: the flipped cell is the odd offset right
after a source whose preceding free cell carries 1, so that 111 appears on the cells j - 2, j - 1, j), a third of the
entering flips at n = 8, 14, 20, 26, and at n = 22, 22 of the 66 entering flips create no 111 at once. These counts
are the verifier's and were not recomputed here; nothing in this file uses the remark (corrected after verification, VERIFICATION_open_c.md, finding V9).

### Table B. n = 64 and other ring sizes beyond enumeration (`out/r26/search*.txt`)

| n | search | flips followed | orbits ending on a cycle with 111 | status |
|---|---|---|---|---|
| 8, 16, 32, 64 | all states F^t(e_0) + e_j, 0 <= t <= n/2, all j (condition (i) of Lemma 26.3) | 40, 144, 544, 2112 | 0 | exact (finite) |
| 64 | 4 000 000 random domain states (random number of domains, random odd lengths >= 3, random free cells, random rotation), all 64 flips | 256 000 000 | 0 | sampled |
| 64 | all domain states with two domains, first source at the cell 0, at most 3 ones on free cells (149 760 states), all flips | 9 584 640 | 0 | exhaustive for this family |
| 64 | 400 000 random states (densities 3/16 and 1/2), the cycle their orbit ends on | - | 0 of 400 000 end on a cycle with 111 | sampled |
| 32 | 200 000 random domain states, all flips | 6 400 000 | 60 (one cycle: the carrier word 11100 (100)^9, chi = 12) | sampled; Proposition `26:prop:indices` [5.8](c) |
| 34, 36, 40, 42, 46 | 200 000 random domain states each, all flips | 6.8 to 9.2 million each | 0 | sampled |
| 38 | 200 000 random domain states, all flips | 7 600 000 | 8 (one cycle: the carrier 11100 (100)^11, chi = 14) | sampled; Theorem 26.1 |
| 14, 22, 28 | the same search, as a test against Table A | 280 000, 440 000, 560 000 | 939, 8, 0 (the cycles of Table A: carrier, chi-6 cycle, none) | agrees with Table A |

The search programs were tested against the exhaustive computation: at n = 14 and n = 22 they find the cycles with
111 of Table A that lie in K, at n = 28 nothing. At n = 22 the edge into the chi-6 cycle is rare (8 of 440 000 random
flips), so a sampled search can miss such edges; Table B is evidence, not a proof.

### Odd n (not treated in the paper; for completeness)

COMPUTED (`out/g1/g1_26_*.txt`): one closed class at n = 23, 25, 27, 29; the code 111 occurs on it at n = 23 and 29 and
not at n = 25 and 27. With Theorem `thm:A` [2.8]: k* = 0 at n = 23, 29 and k* >= 1 at n = 25, 27. (n = 5..21 are in
`PROOF_154.md`, Section 7.2.) This agrees with "k* = 0 iff n = 2 (mod 3)" for odd n <= 29.

## 5. What is open

* **n = 2^k with even k >= 6.** k* is 1 or 2, and by Lemma 26.3 and C26.7 it is 1 at n = 64 iff some edge goes from a
  domain cycle into a cycle that contains 111. No such edge was found (C26.8). A proof of k* = 2 would need either a
  lower bound on chi for the cycles with 111 at n = 4^j (Lemma 26.4; the computed spectra show that such a bound fails
  at other even n, e.g. chi = 6 at n = 22 and chi = 8 at n = 24) or a description of the flips of domain states whose
  orbits end on cycles with 111. **OPEN**; Conjecture 26.10.
* **Even n not a power of two, n = 0 or 4 (mod 6).** Computed for n <= 30 (k* >= 1 except at n = 22); sampled at
  n = 34, 36, 40, 42, 46 without a hit. No general statement is proved. The exception n = 22 shows that the residue
  of n modulo 6 does not decide the question. **OPEN.**
* Whether k* = 1 or 2 at the even n with k* >= 1 that are not powers of two was not determined (only k* >= 1).

## 6. Status table

| claim | status | depends on |
|---|---|---|
| Theorem 26.1 | PROVED (even n = 2 mod 6, not a power of two) | Proposition `26:prop:even` [5.9]; Lemmas `26:lem:domain` [5.4](c), `26:lem:carrier` [B.3], `lem:edge` [2.3], `lem:kzero` [2.2] |
| Lemma 26.2 | PROVED (even n >= 6, not a power of two) | Proposition `26:prop:even` [5.9] |
| Lemma 26.3 | PROVED (n = 2^k >= 8) | Theorem `26:thm:main` [5.7](b),(d); Proposition `26:prop:indices` [5.8](b); Lemmas `26:lem:parity` [5.6], `26:lem:kinds` [B.2], `26:lem:domaingamma` [B.5] |
| Lemma 26.4 | PROVED (even n >= 6) | Lemmas `26:lem:chi` [5.3], `26:lem:parity` [5.6], `26:lem:kinds` [B.2]; Lemmas 26.2, 26.3 (hence also Propositions `26:prop:indices` [5.8](b), `26:prop:even` [5.9] and the results used in Lemma 26.3) (corrected after verification, VERIFICATION_open_c.md, finding V7) |
| C26.5, C26.6 | COMPUTED, even n = 6..30 | `scripts/g1ring.c`, `scripts/analyze26.py` |
| C26.7 | COMPUTED exactly at n = 64 (and 8, 16, 32) | `scripts/r26search.c` (mode seed2) |
| C26.8, C26.9 | SAMPLED | `scripts/r26search.c` |
| Conjecture 26.10 | CONJECTURED | - |

## 7. Weakest steps (named by the author)

1. Theorem 26.1 rests entirely on Proposition `26:prop:even` [5.9] of the paper (that K is the unique closed class and
   contains every domain cycle); the new part is the explicit domain state x and its flip, which is a direct check of
   the definition of a domain state (done by hand above and, for n = 14, 20, 26, found independently by the
   exhaustive computation as a witness, up to rotation).
2. Lemma 26.3, the description of the cycles at resistance 2 from {0}: the case distinction on the first and second
   step of positive resistance. Checked indirectly: at n = 8 and 16 the exhaustive Table A and the finite search of
   Table B agree (no state F^t(e_0) + e_j ends on a cycle with 111).
3. The sampled searches at n >= 32 depend on the generator of random domain states; at n = 22 the relevant edges are
   rare. A negative result of a search is not evidence of a certain strength that could be quantified.

Claude
