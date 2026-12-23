# Verification of `proofs_open_94_122/`: rule 94 (the zero cycle and the cycles without 101 in K) and rule 122

> **Note of 23 December 2026**, added by Claude. The report below is unchanged; this note adds four lines before it. In Section 3, the paragraph "Checked and correct as labelled" says of
> "no edge into {0} at n = 6" that "it also follows from `94:thm:main`(i)". It does not: that theorem says that {0} lies in no closed class, and a cycle outside every closed class can still
> have incoming edges. The entry itself is right as labelled, COMPUTED ONLY. Found by the second reading of `proofs_open_94_122/PROOF_94_zero_8.md` (`SECOND_READING_94_zero_8.md`, finding O3).

Worktree `wt-open-b` (branch `open-cases-b`, base commit 18a4a6b), 8 December 2026, 14:10-14:45 CET by `date`.
Objects of the verification: `proofs_open_94_122/PROOF_94_zero_8.md` (cited as Z94), `proofs_open_94_122/PROOF_122.md`
(cited as P122), `proofs_open_94_122/CONJECTURE_94_dated.md`. Read as cited documents: `paper/ring_size_paper.tex`
(Section `sec:setting`, Subsection `sec:94`, Appendix `app:94`, Subsection `sec:open`), `proofs_94_26/PROOF_94_converse.md`
(Proposition 3, Lemma 16). Own code and outputs: `verify_open_94_122/`. No existing file was changed; nothing was
committed.

## 0. Verdict

| theorem | verdict |
|---|---|
| Z94 Theorem Z(a) (n >= 8: an edge of G1 enters {0} iff n = 2^m, m odd), with the precise form (the 4n pairs) | **PROVED** (one counting step of the precise form, distinctness of the 4n pairs, is not written out; closed in V2) |
| Z94 Theorem Z(b) (3 not dividing n, n >= 8: {0} in K iff n = 2^m, m odd) | **PROVED**, given Theorem `94:thm:main`(ii) |
| Z94 Theorem Z(c) (3 \| n, n >= 9: no edge enters {0}) | **PROVED** |
| Z94 Theorem D (cycles with empty frozen set in K) | **PROVED**, given Theorem `94:thm:main`(ii) |
| P122 Theorem C (periodic state with 010 is a checkerboard) | **PROVED** |
| P122 Corollary C5 (odd n: k_010 = 1, k* >= 1; even n: k_010 = 0 iff CB selected) | **PROVED**, given `lem:kzero` |
| P122 Lemma S / Proposition S (seed at n = 2^k - 1 dies after n steps; {0} is a closed class) | **PROVED** |

* **No ERROR.** Every lemma was read line by line against the rule tables and the paper's statements; every step
  holds in the stated range, including n = 8, 9, 16, 32, 3 \| n, n = 2 and 4 (mod 6), and the wrap-around cases.
* **One minor GAP** (V2: the number 4n in the precise form of Theorem Z needs the pairs to be distinct; one
  sentence, given below), and **seven wording/labelling points** (Section 3). None affects a result.
* **The paper's results are used as stated.** Lemma 4 of Z94 needs exactly what `94:lem:windows`(c) and
  `94:lem:live` say (Section 1.2); I also checked `94:lem:live` by brute force for every window width l <= 22.
* **Own computations** (from the definitions, no import of the author's `r94.py` or of `proofs_94_26/ring.py`):
  rule 94, all 2^n states and the full one-flip graph for n = 5..26; the basin of 0 by backward search and all its
  single flips at n = 26, 28, 32, 34, 38, 40, 44, 48, 56 (an attempt at n = 64 ran out of memory, Section 4.5); rule 122,
  Theorem C for n = 3..22 by brute force, and k_v, k* **from the definitions** (exact resistances, minimum
  in-arborescences, no Theorem A) for n = 3..16. All agree with the theorems. Numbers in Section 4.
* **Rerun of the author's scripts** (copies, into `verify_open_94_122/rerun_author/p/out/`): every output file equal to
  the saved one apart from timing fields; `tables_94.md` and `tables_122.md` byte-identical (Section 5).

## 1. What the paper provides, and how the proofs use it

### 1.1 "{0} lies in K"

Nodes of G1 are the cycles; C -> C' (C != C') is an edge iff V(C, C') = 1, iff (`lem:edge`) some state x of C and cell
j have an orbit of x + e_j ending on C'. A closed class is a strongly connected component of G1 that no edge leaves.
"{0} lies in K" means: the cycle {0} belongs to the unique closed class K of Theorem `94:thm:main`(ii).

`94:thm:main`(ii) (n >= 5, 3 not dividing n) provides: G1 has exactly one closed class K; K contains every cycle with
non-empty frozen set (in particular all block words); K is the set of cycles reachable in G1 from a block word; a
cycle outside K is {0} or (even n) a cycle of doubled words; with Theorem A, S = K. It does **not** say which cycles
with empty frozen set are in K. `94:thm:main`(i) (n >= 6, 3 \| n): the closed classes are exactly {A_1}, {A_2},
{A_3}, so {0} lies in no closed class.

Use in Z94: Theorem Z(b) and Theorem D use (ii) exactly as stated: "a cycle with non-empty frozen set is in K", "K is
closed", "K is strongly connected and contains a block word". Hypotheses n >= 5, 3 not dividing n are met (n >= 8,
3 not dividing n). Theorem Z(a), Z(c) and the precise form do not use the theorem. Since K is strongly connected and
contains a block word (which is not {0}), "{0} in K" is equivalent to "some edge of G1 enters {0} from a cycle of K";
the proof of Z(b) uses exactly this, correctly in both directions. CONFIRMED.

### 1.2 What Lemma 4 needs from the classification of live windows

Lemma 4 needs: if y is periodic and Occ(y) = {0}, then (with Fz(y) = {n-1, 0, 1}, one window {2, ..., n-2} of width
l = n - 3, both neighbours carrying 1) the window content is alpha_l or beta_l with l = 2 (mod 3), or l = 4 with
content 0000, 1001, 1111. The paper gives:

* `94:lem:windows`(c) (hypothesis: Fz(y) neither empty nor Z_n; true here for n >= 4): y periodic iff every
  window content is phi_l-periodic, and then every content is **live**;
* `94:lem:live`: the live phi_l-orbits are exactly {alpha_l, beta_l} for l = 2 (mod 3) and the 3-cycle for l = 4,
  none otherwise.

The padding of phi_l (u_0 = u_(l+1) = 1) matches the real neighbours (cells 1 and n-1 carry 1, they belong to the
occurrence 101). So the classification says precisely what Lemma 4 uses; nothing beyond it (in particular Lemma 4 does
not need the period or the count of periodic states). Z94 also cites `94:prop:periodic` for the converse (y_alpha,
y_beta are periodic); that is case 3 of the proposition and is in any case checked directly (F^2 y = y, Section 4.3).

Independent check of `94:lem:live` (all 2^l window words, l = 1..22, own window map): the live words are exactly
alpha_l, beta_l (one 2-cycle) for l = 2, 5, 8, 11, 14, 17, 20, the 3-cycle for l = 4, none otherwise. And the
consequence used by Lemma 4, directly on the ring: for n = 8..22 the periodic states with exactly one 101 are exactly
the rotations of y_alpha, y_beta when n = 2 (mod 3), and there are none otherwise (`v3`, test P). CONFIRMED.

## 2. Line-by-line check

### 2.1 Z94

| item | result | notes |
|---|---|---|
| Lemma 1 (odd runs) | CONFIRMED (n >= 3; brute force n = 3..16, 409603 cases) | (a): cells a-1, b+1 are 1, so F maps the run a..b to the run a+1..b-1 with the same middle and bounded again by ones; (b): one step gives a run of zeros of length L-2, then (a). Wrap-around L = n-1 (a-1 = b+1) is fine. Step count (L-1)/2 checked. |
| Lemma 2 (flips of even-run states) | CONFIRMED (even n >= 4; brute force even n <= 16) | All four cases of the proof re-derived; the case of a two-run ring (run before R = run after R) does not break the argument. |
| Lemma 3 | CONFIRMED (n >= 5; brute force n = 5..16, all (x, j)) | An occurrence avoiding cell j survives the flip; centre j needs x_j = 0, centres j +- 1 need x_j = 1. |
| Lemma 4 | CONFIRMED, with the minor GAP V2 for the count | See 2.2. Brute force n = 8..26: the set of entry pairs equals the list of Lemma 4 at every n (Section 4.1). |
| Lemma 5 | CONFIRMED (even n >= 4) | (a): f(a,b,b) = f(a,a,b) = a + b for rule 94, re-derived from the table; the index shift tau^(-1) for Delta_1 is right. (b): (1+tau)^(2^N) = 1 + tau^(2^N) over GF(2); gcd(2^N, h) = 2^e for N >= e. Checked on the ring (global map, not the linear map) for every v in {0,1}^h, h = 2..11, p = 0, 1: 0 violations; the mutated criterion (shift 2^(e-1)) fails 256 times, so the test discriminates. |
| Lemma 6 | CONFIRMED (n = 6k+2, k >= 1) | v1 = 1110(110)^(k-1) has length 3k+1 = h and one cyclic 111 (also for k = 1: 1110); v2 one cyclic 00. Hence least period h, and by Lemma 5(b) death iff h = 2^e iff n is a power of two. F(Z) = sigma Z' checked for k = 1..86. Fate of Z followed exactly to its cycle for n <= 68 (transient/period 4/1 at n = 8, 1/14, 2/12, 1/126, 16/1 at n = 32, 1/1022, 2/124, 1/2046 at n = 50, 4/56, 1/62, 2/60 at n = 68; these equal the author's Table 6 where it has the same n), bounded (4n steps) for n = 74..518: dies exactly at n = 8, 32, 128, 512. |
| Theorem Z | PROVED | See 2.3. |
| Theorem D | PROVED | See 2.4. |
| Remark (noise reading) | CONFIRMED as a consequence of Theorem A and `prop:order` | Checked from the definitions for n = 5..11 (Section 4.4): {0} selected exactly at n = 5, 7, 8. |

### 2.2 Lemma 4 in detail

*Reduction.* An entry pair (y, j) has y + e_j free of 101, so by Lemma 3 Occ(y) is {j-1, j+1} or a single centre in
{j-1, j, j+1} (Occ(y) is non-empty by definition of an entry pair). Two centres force 10101 on j-2..j+2; the flip gives
the maximal run 000 (cells j-2, j+2 are 1), and Lemma 1 gives a 101 one step later. Correct. For one centre (rotated
to 0) the window has width l = n - 3 >= 5 for n >= 8, so l = 4 is excluded and l = 2 (mod 3) with content alpha_l or
beta_l (Section 1.2). The values at cells 1 and n-1 are alpha(0) = beta(0) = 1 and alpha(l+1) = beta(l+1) = 1 because
l + 1 = 0 (mod 3) and alpha(i), beta(i) are 1 at i = 0, 3 (mod 6). So y = y_alpha or y_beta, as stated.

*"At most six candidates per centre".* The cell j must be in {n-1, 0, 1}; j = 0 is the centre (y_0 = 0, allowed by
Lemma 3 as "centre j"); j = 1 and j = n-1 have y_j = 1 (allowed as "centre j-1" and "centre j+1"). Two states times
three cells: six pairs. Complete.

*The twelve words.* I re-derived by hand all six words for n = 6k+5 and all six for n = 6k+2 from y_alpha = 0
(111100)^k 1111 / 0 (111100)^k 1 and y_beta = 0 (100111)^k 1001 / 0 (100111)^k 1, including the witnesses: for
n = 6k+5 the run of nine ones n-4..4 (cell 5 and cell n-5 are 0), the runs of three ones n-1,0,1 / 2,3,4 / n-4..n-2,
and for (beta, 1) and (beta, n-1) the run of five ones in F z (the seven values of F z listed in Z94 are right; for
k = 1, n = 11, the two blocks 1111 are the cells 4..7 as Z94 says). For n = 6k+2: rows (alpha, 0), (beta, 0),
(beta, 1), (alpha, n-1) have only even runs (a rotation of Z resp. Z'; for k = 1: 11111100 rotated, 00001111),
rows (alpha, 1), (beta, n-1) contain a maximal run 111. All correct. Independently, for k = 1..100 and both residues
(1200 flips) the orbit of every z was followed until a 101 appeared or z was shown to have only even runs: exactly the
four listed pairs at n = 6k+2 avoid 101 for ever, all others reach a 101 (`v3`, test L4w: 0 violations).

*Doubled words never show 101* (a 101 contains a run of length 1, and F maps doubled words to doubled words by
Lemma 5(a)): correct.

*Residues.* n not = 2 (mod 3) (n = 0, 1 (mod 3), e.g. n = 9, 10, 16, 64): no live window of width n - 3, no entry
pair. n = 5 (mod 6): six flips, all reach 101. n = 2 (mod 6): exactly four entry pairs per centre. Correct, and the
brute force agrees at every n = 8..26 (Section 4.1; at n = 14, 20, 26 there are 56, 80, 104 = 4n entry pairs, none at
the other n).

### 2.3 Theorem Z; where "m odd" comes from

The proof: an edge C -> {0} needs y periodic, y != 0, and j with the orbit of y + e_j ending in 0, so free of 101 for
ever. If Fz(y) is empty, y = Delta_p(v) with v != 0 periodic (`94:lem:empty`), v non-constant (1^h maps to 0), so all
runs of y are even and Lemma 2 gives a 101: impossible. Otherwise (y, j) is an entry pair; Lemma 4 forces n = 6k+2 and
y + e_j a rotation of Z or Z'; Lemma 6(b) gives death iff n is a power of two. Correct.

The parity of m enters through **Lemma 4, not Lemma 5**: entry pairs exist only for n = 2 (mod 3), and 2^m = 2 (mod 3)
iff m is odd. Lemma 5 contributes "n is a power of two" (a doubled word whose half word has least period h dies iff
h is a power of two). So:
* n = 16 = 2^4 and n = 64 = 2^6: n = 1 (mod 3), the window width n - 3 = 13 resp. 61 is 1 (mod 3), no periodic state
  with a single 101 exists, no entry pair, no edge into {0} (although every doubled word at these n dies);
* n = 32 = 2^5 and n = 128 = 2^7: n = 2 (mod 6), Z exists, its half word v1 has least period h = 2^(m-1) = 2^e
  (n = 2^(e+1)), so Z dies (after 16 resp. 64 steps);
* n = 2 (mod 6) not a power of two (14, 20, 26, ...): Z exists but h = 2^e q with q > 1 odd, v1 is not 2^e-periodic,
  Z never dies.

Z94 Section 0 says "The power of two enters only there [Lemma 5]", which is accurate; the task description's
expectation that "m odd" comes from Lemma 5 does not match the proof, and the proof is right.

Theorem Z(b): if n = 2^m, m odd, the cycle of y_alpha has a non-empty frozen set, lies in K, and has an edge to {0};
K is closed, so {0} in K. Otherwise no edge enters {0}, and a strongly connected K containing a block word and {0}
would need such an edge. Correct. Z(c): 3 \| n excludes n = 2 (mod 3). Correct (n = 9 is new compared with
Proposition 3 of `PROOF_94_converse.md`, which starts at n = 10; Z94 says so).

### 2.4 Theorem D and the cycle C_Z

If C0 has empty frozen set and lies in K, some edge C -> C0 with C != C0 exists (K strongly connected, contains a
block word != C0). C is not {0} (F^2 e_j has a 101, `94:lem:growth`, n >= 5) and not a doubled-word cycle (Lemma 2);
so (y, j) is an entry pair, n = 6k+2, and y + e_j is a rotation of Z or of Z'. Since F(sigma^(i-1) Z) = sigma^i Z', the
orbit of a rotation of Z' ends on a rotation of C_Z. Conversely every sigma^i Z is a flip of a state with non-empty
frozen set, whose cycle is in K, and K is closed. C_Z has empty frozen set (no state of the orbit of Z contains 101),
so it is in E, and C_Z = {0} iff n is a power of two (Lemma 6(b)). Correct. "a cycle of E lies in K iff it is
sigma^i C_Z" makes no claim on the number of distinct rotations; the count n/2 is correctly tagged COMPUTED ONLY.
Brute force: the cycles without 101 in K are exactly the cycles reached by the rotations of Z, at n = 14 (7 cycles),
20 (10), 26 (13); none at n = 10, 16, 22 and at odd n; {0} only at n = 8 (Section 4.1). (n = 26 was not computed by
the author; there 13 = n/2 as well.)

### 2.5 P122

| item | result | notes |
|---|---|---|
| (I1)-(I5) | CONFIRMED | rule 122 = 01111010 in binary: f = 1 on 001, 011, 100, 101, 110. |
| Lemma C1 | CONFIRMED (n >= 3) | (b): x_(i-1) = 0 and x_(i+1) = 0 give y_(i-2) = y_i = y_(i+2); y_i = 1 would make the code at i 111; x_i = 1 excludes 000. (c) via (I2). Small n (n = 3, 4, where j+3 = j or j-1) consistent. |
| chain structure, ch(A) | CONFIRMED | candidates j0-1, ..., j1+1 distinct (for odd n a chain has m <= (n-1)/2; for even n a wrapping chain is a checkerboard); inner candidates are children because j+3 is a zero neighbour of the isolated one j+2; candidates of different chains are different. |
| Lemma C2 | CONFIRMED | (c): surjection from the chains with children onto the chains of x; equality of counts forces all chains to have children and the map to be a bijection, and with (a) each chain of x equals one ch(A). |
| Lemma C3 | CONFIRMED | j0-1 is a candidate of A only, so it is not in I(x); x_(j0-2) = f(1, ., 0) = 1 by (I1). |
| Lemma C4 (corrected) | CONFIRMED (n >= 3; brute force n = 3..18) | The old statement fails exactly at n = 3, for the three states 100, 010, 001, as P122 says (`v4`, test C4). |
| Theorem C | PROVED | Step 1: c is non-increasing around a cycle, hence constant. Step 2: l, r are non-increasing (C3) and periodic along the successor sequence, hence constant; the sizes are periodic, so l + r = 1; reflection gives r = 1 WLOG. Step 3: the induction P(s-1), P(s) => P(s+1) is over all t >= 0 (not modular time), so the fact that the successor sequence has period pT, not T, causes no problem; P(n) contradicts x_t(b_t) = 1. Brute force n = 3..22 (all states): the periodic states with 010 are the two checkerboards at even n, none at odd n. |
| Corollary C5 | PROVED | uses Theorem C, C4 (corrected form: "contains 010 or has a flip that contains 010", applied to a periodic state without 010, and 1^n is not periodic), `lem:kzero`. From the definitions (no Theorem A), n = 3..16: k_010 = 1 at every odd n, and at even n k_010 = 0 iff the checkerboard cycle is selected (it is at 4, 6, 8, 12, 14, 16, not at 10). |
| Lemma S | CONFIRMED (odd n >= 3) | the hand proof read step by step (the exterior's two ends, the single last exterior cell at s = t0 - 1, the coincidence of block 0 and block s at s = t0); explicit form checked at every step t <= n-1 for all odd n = 3..301 (`v4`, test S_odd: 0 violations). |
| Proposition S | PROVED | B_(t0) = 1 for t0 = 2^(k-1) - 1; F(1^n) = 0. Checked by simulation for n = 3, 7, ..., 8191 (k = 2..13); for odd n <= 301 F^(n-1)(e_0) = 1^n exactly at n = 2^k - 1. |
| Converse for even n (cited from `PROOF_154.md`, Lemma R1) | not re-proved here; computed | own check: the orbit of e_0 ends on the checkerboard 2-cycle for every even n = 4..200. |

## 3. Gaps, wording and labelling

| # | location | point | kind |
|---|---|---|---|
| V1 | Z94 Section 0, the boxed summary "a cycle of doubled words lies in K iff n = 2 (mod 6) and it is a rotation of C_Z" | For n = 2^m, m odd, C_Z = {0}, which the paper (`94:lem:empty`) does not count as a cycle of doubled words. Read literally, the "iff" then fails for the cycle {0}. Theorem D itself is stated correctly (for the set E, which includes {0}). Suggested: "... iff n = 2 (mod 6), n is not a power of two, and it is a rotation of C_Z", or state it for E. | wording |
| V2 | Z94 Lemma 4(ii) / Theorem Z precise form, "exactly the 4n pairs" | Distinctness of the 4n pairs is not argued. Closing argument: y_P^c has Occ = {c}, so c is determined by y; y_alpha^c != y_beta^c (they differ at cell c+2: alpha(1) = 1, beta(1) = 0); for each y the two listed cells differ (c and c-1, resp. c and c+1). Hence 4n distinct pairs on 2n distinct states (the author's and my counts at n = 8, 14, 20, 26, 32: 4n pairs, 2n states). | GAP, minor, closed here |
| V3 | Z94 Section 2, "Nothing else was changed" | Besides the range n >= 10 -> n >= 8 and k >= 2 -> k >= 1, the theorems add: Theorem D(a) for odd n, the converse "C_Z = {0} only if n is a power of two", the precise form (4n pairs), and Z(c) now covers n = 9 (the conjecture said n >= 12 for 3 \| n). These are additions, not changes of conjectured statements, and none contradicts the conjecture; the sentence understates them. The dated file is reproduced verbatim in Section 2 (checked by diff) and its timestamp (13:31:29) precedes every script (13:35 onwards). | wording |
| V4 | Z94 Section 6 (2) and Table 1, row L4w, "each word and each witness is tested" | The author's test L4w checks that z equals the stated word, that z (or F z) has some odd run, and in two rows a run of five ones in F z; it does not check the cell positions of the witnesses. I checked the positions by hand (2.2). | labelling |
| V5 | Z94 Table 3, column "levels of the backward search" | counts level 0 (e.g. 6 at n = 8, 18 at n = 32); my backward search, counting only new levels, gives 5 and 17. Same basins (sizes equal at every n compared). | convention, no error |
| V6 | P122 Section 0 and Section 4a remark (ii), "{0} the only closed class at n = 2^k - 1: n = 7, 15" | also true at n = 3 (k = 2), where {0} is the only cycle. | wording |
| V7 | Task framing vs Z94 | "m odd" comes from Lemma 4 (n = 2 (mod 3)), not from Lemma 5 (Section 2.3). Z94 says this correctly. | note |

Checked and correct as labelled: every PROVED tag in Z94 Section 6 and P122 Section 5; COMPUTED ONLY for the count n/2
of rotations of C_Z (Z94; my brute force adds n = 26), for "no edge into {0} at n = 6" (true: it also follows from
`94:thm:main`(i), but Z94 does not claim a proof), for k* = 1 at odd n (P122; k_v <= 1 for the other codes is indeed not
proved), for the selection of CB at even n, for the uniqueness of the closed class at n = 2^k - 1 beyond n = 15; OPEN
for n = 3, 4 (rule 94) and for the seed at odd n not of the form 2^k - 1. The corrected Lemma C4 is the only form used
downstream (only Corollary C5 uses it, in the corrected form); the old form appears only in the parenthetical history
and in the test docstring.

The dated conjecture's range change (n >= 10 -> n >= 8) is mathematically justified: the proof needs l = n - 3 >= 5
(to exclude the width-4 window, n = 7) and `94:thm:main`(ii) needs n >= 5; at n = 8 (power of two, 8 = 2 (mod 6)) and
n = 9 (3 \| n) the statements are proved by the same argument and agree with the brute force.

## 4. Independent computations (`verify_open_94_122/`)

Own module `eca.py` (global map from the rule number, checked cell by cell against a reference implementation on
random states for n up to 100); no file of the author or of `proofs_94_26/` imported.

### 4.1 Rule 94, all states, n = 5..26 (`v1_rule94_bruteforce.py`)

Method: F on all 2^n states; periodic states = image of F^(2^(n+1)); cycles labelled by their least state; fate of
every state; G1 from all single flips of all periodic states; SCCs (own iterative Tarjan) and closed classes; entry
pairs computed by following orbits ("some state of the orbit contains 101", by doubling), **not** via the freezing
lemma; comparison with the list of Lemma 4, Theorem Z and Theorem D.

| n | periodic states | cycles | closed classes | cycles with an edge into {0} | pairs (y,j), y periodic != 0, flip ends in 0 | entry pairs | = Lemma 4 list | {0} in K | cycles without 101 in K | = Theorem D |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 16 | 11 | 1 | 5 | 5 | 5 | - | yes | 1 | - |
| 6 | 12 | 9 | 3 | 0 | 0 | 0 | - | - | - | - |
| 7 | 43 | 22 | 1 | 7 | 21 | 21 | - | yes | 1 | - |
| 8 | 43 | 27 | 1 | 8 | 32 | 32 | yes | yes | 1 | yes |
| 9 | 58 | 31 | 3 | 0 | 0 | 0 | yes | - | - | - |
| 10 | 158 | 73 | 1 | 0 | 0 | 0 | yes | no | 0 | yes |
| 11 | 144 | 78 | 1 | 0 | 0 | 0 | yes | no | 0 | yes |
| 12 | 348 | 147 | 3 | 0 | 0 | 0 | yes | - | - | - |
| 13 | 404 | 209 | 1 | 0 | 0 | 0 | yes | no | 0 | yes |
| 14 | 871 | 320 | 1 | 0 | 0 | 56 | yes | no | 7 | yes |
| 15 | 1189 | 509 | 3 | 0 | 0 | 0 | yes | - | - | - |
| 16 | 1723 | 747 | 1 | 0 | 0 | 0 | yes | no | 0 | yes |
| 17 | 3112 | 1191 | 1 | 0 | 0 | 0 | yes | no | 0 | yes |
| 18 | 4998 | 1881 | 3 | 0 | 0 | 0 | yes | - | - | - |
| 19 | 7677 | 2832 | 1 | 0 | 0 | 0 | yes | no | 0 | yes |
| 20 | 12498 | 4513 | 1 | 0 | 0 | 80 | yes | no | 10 | yes |
| 21 | 18988 | 6927 | 3 | 0 | 0 | 0 | yes | - | - | - |
| 22 | 33388 | 10827 | 1 | 0 | 0 | 0 | yes | no | 0 | yes |
| 23 | 48301 | 16952 | 1 | 0 | 0 | 0 | yes | no | 0 | yes |
| 24 | 80116 | 26475 | 3 | 0 | 0 | 0 | yes | - | - | - |
| 25 | 125191 | 41336 | 1 | 0 | 0 | 0 | yes | no | 0 | yes |
| 26 | 209264 | 65029 | 1 | 0 | 0 | 104 | yes | no | 13 | yes |

At 3 \| n the three closed classes are singletons carrying 101 (the crystal phases), so {0} is in no closed class.
Also: no cycle mixes states with and without 101 (n = 5..26). The cycle counts agree with the author's Table 2
(n = 5..24).

### 4.2 Rule 94, basin of 0 by backward search (`v2_rule94_basin_backward.py`)

Method: B = least set containing 0 and closed under preimages; all cyclic preimages of a level enumerated bit by bit
(vectorised); closure checked (F(B) in B, and F^(levels+1)(B) = {0}). Candidates y = z + e_j, z in B, y not in B (a
state of B other than 0 is not periodic). y is declared periodic if F^t y = y for some t <= TMAX. **What this covers:**
all pairs (y, j) with the orbit of y + e_j ending in 0 and y periodic with period <= TMAX; a periodic y of larger
period would be missed (the paper's `94:prop:periodic` bounds periods of states with a 101 by 6, but that is not used
here). It decides "edge into {0}", not "entry pair" in general (entry pairs ending on other cycles without 101 are
not seen; at n = 32 there are none by `94:lem:empty` + Lemma 5, which this search does not test).

| n | basin of 0 | new levels | candidate y | TMAX | pairs | distinct y | = precise form of Theorem Z |
|---|---|---|---|---|---|---|---|
| 32 | 409846 | 17 | 6489024 | 720 | **128** | **64** | yes (exactly the 4n pairs of Lemma 4; every y has exactly one 101) |
| 26, 28, 34, 38 | 171, 279, 886, 1978 | 2 | - | 120 | 0 | 0 | yes |
| 40, 44, 48, 56 | 3008, 6463, 23689, 71263 | 5, 2, 9, 5 | - | 120 | 0 | 0 | yes |
| 5, 7, 8, 10, 14, 16, 20, 24 | 2, 9, 38, 12, 23, 886, 56, 185 | | | 60 | 5, 21, 32, 0, ... 0 | | yes (n >= 8); basin sizes equal to the brute-force counts at n = 8, 16, 20, 24 |

The basin sizes equal the author's Table 3 wherever both exist. n = 64: see Section 4.5.

### 4.3 Rule 94, the paper's lemmas and Lemmas 1-6 (`v3_rule94_windows_and_lemmas.py`, `v6_rule94_lemmas123.py`)

* `94:lem:live`, l = 1..22, all window words: as stated (Section 1.2).
* `94:lem:empty` (periodic states without 101 are 0 or have all runs even), n = 3..22: 0 violations.
* periodic states with exactly one 101 = rotations of y_alpha, y_beta iff n = 2 (mod 3), else none: n = 8..22.
* Lemmas 1, 2, 3: brute force n = 3..16 (409603, 14056, 275994 cases), 0 violations.
* L4w: 1200 flips (k = 1..100), 0 violations. L5: all v, h = 2..11, 0 violations. L6: k = 1..86.
* Mutations (`v7_mutations.py`): the entry-pair comparison rejects the list with (beta, c-1) in place of (beta, c+1)
  at n = 8, 14; Lemma 5(b) with the shift 2^(e-1) gives 256 violations.

### 4.4 k_v, k*, S from the definitions (`v4_rule122.py`)

Method: R(C -> A) by exact shortest paths in the resistance graph (a step x -> y costs H(Fx, y): relaxation "apply F,
then a Hamming distance transform" to a fixed point); V(C, C'); gamma(C) as a minimum in-arborescence (Edmonds,
networkx) on the cycles; k_v by eq. (kv). Theorem A is not used.

Rule 122, n = 3..16: k_010 = 1 at every odd n (3, 5, ..., 15) and k* >= 1 there; at even n, k_010 = 0 iff CB is
selected (CB selected at 4, 6, 8, 12, 14, 16; not at 10). At n = 3, 7, 15 the closed class is {0} alone and
k = (0,1,1,1,1,1,1,1). gamma_min = m - 1 at every n. Theorem C by brute force n = 3..22 (periodic-state counts equal
the author's Table 2).

Rule 94, n = 5..11 (Theorem Z(b) in the noise reading): {0} is selected at n = 5, 7, 8 and not at 6, 9, 10, 11; k = 0
for all codes at n = 5, 7, 8, 10, 11; k = (1,1,1,0,1,0,0,1) at n = 6, 9.

### 4.5 n = 64

The backward search at n = 64 (`v2_basin_n64.jsonl`) was killed by the out-of-memory handler (exit 137) after about
seven minutes: the basin of 0 at n = 64 is far larger than at n = 32 (409846 states) and does not fit the 7 GB of this
machine with the vectorised preimage enumeration. So n = 64 is **not** covered by an independent computation; the
statement "no edge into {0} at n = 64" rests on the proof (n = 64 = 1 (mod 3), no live window of width 61, hence no
entry pair) and on the check of the same mechanism at n = 16 (brute force and backward search) and of
`94:lem:live` for l <= 22.

## 5. Rerun of the author's scripts

The nine scripts were copied unchanged (diff: identical) to `verify_open_94_122/rerun_author/p/scripts/` and run with the
commands of `proofs_open_94_122/README.md` (`rerun_author/run.sh`; two symlinks there point to the repository's
`proofs_94_26/` and `data/`, which scripts 01 and 06 read). Result: every JSON/JSONL output equal to the saved one after
removing timing fields (8 files), all logs equal up to timing lines, and `tables_94.md`, `tables_122.md`
byte-identical to the saved ones (and hence to Section 8 of Z94 and Section 6 of P122). Wall time about 5 minutes.

## 6. Independence

I read Z94 and P122 in full before writing code, including their table sections (verbatim copies of the author's
outputs); the expected values in my tests are taken from the statements, never from the tables. The author's scripts
were not opened before my tests v1-v3 had run; afterwards I looked only at their output paths (to rerun them) and, after
all own tests, at the test L4w (for point V4). Nothing of the author's code or of `proofs_94_26/` is imported by my
scripts.

## 7. Files

`verify_open_94_122/`: `eca.py` (helpers), `v1_rule94_bruteforce.py`, `v2_rule94_basin_backward.py`,
`v3_rule94_windows_and_lemmas.py`, `v4_rule122.py`, `v5_rule122_even_seed.py`, `v6_rule94_lemmas123.py`, `v7_mutations.py`; outputs in `out/`
(`v1_rule94_bruteforce.jsonl`, `v1_rule94_bruteforce_25_26.jsonl`, `v1_table.md`, `v2_basin_n32.jsonl`,
`v2_basin_other_n.jsonl`, `v2_basin_n64.jsonl`, `v3_windows_and_lemmas.json`, `.log`, `v4_rule122.json`, `.log`,
`v5_122_even_seed.txt`, `v6_rule94_lemmas123.json`, `v7_mutations.json`); `rerun_author/` (copy of the author's
scripts, `run.sh`, `run.log`, outputs in `p/out/`).

Commands (one process each, from `verify_open_94_122/`):
```
python3 v1_rule94_bruteforce.py 5 24 > out/v1_rule94_bruteforce.jsonl          # ~20 s
python3 v1_rule94_bruteforce.py 25 26 > out/v1_rule94_bruteforce_25_26.jsonl   # ~40 s, < 3 GB
python3 v2_rule94_basin_backward.py 720 32 > out/v2_basin_n32.jsonl            # ~3 min
python3 v2_rule94_basin_backward.py 120 26 28 34 38 40 44 48 56 > out/v2_basin_other_n.jsonl
python3 v3_rule94_windows_and_lemmas.py 22 22 100 11 86 > out/v3_windows_and_lemmas.log
python3 v4_rule122.py 22 18 16 11 13 301 > out/v4_rule122.log                  # a few minutes
python3 v6_rule94_lemmas123.py 16 > out/v6_rule94_lemmas123.json
python3 v7_mutations.py > out/v7_mutations.json
PYTHONDONTWRITEBYTECODE=1 ./rerun_author/run.sh > rerun_author/run.log 2>&1
```
python3 v5_rule122_even_seed.py > out/v5_122_even_seed.txt   # rule 122, even n: seed ends on CB
