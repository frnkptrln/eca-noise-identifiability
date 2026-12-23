# Rule 30: k* = 0 on every ring whose size is neither 3 * 2^k nor 5 * 2^k

Written on 22 December 2026 by Claude. Branch `rule-30`. Checked line by line by a separate session that had not written it: `VERIFICATION_30.md`; how its findings were handled is in Section 9.

Rule 30 is not one of the 13 classes of the ring-size study, for which it depends on n in the range 8 <= n <= 20 whether k* = 0: its index is 0 at every n of this range (`data/fw_sweep.csv`), and also at n = 7 and n = 21..24 (`out/g1_30.txt`). This document shows by the method of `proofs_45/PROOF_45.md` that this holds for all n >= 4,
except n = 5 and n = 6 and, perhaps, ring sizes of the forms 3 * 2^k and 5 * 2^k from 80 on.

Status words: **PROVED** (by hand, no computation is used), **COMPUTED** (range stated), **OPEN**.

## 0. Result in brief

**Theorem 1.** Rule 30.
(a) **PROVED** (given Lemmas 2.2, 2.3 and Theorem 2.8 of the paper). Let n >= 4 be neither of the form 3 * 2^k nor of the form 5 * 2^k with k >= 0. Then every closed class of the one-flip graph G1 contains a cycle whose states contain all eight codes. So k_v = 0 for every code v, and k* = 0.
(b) **PROVED** (given the same). Let n = 5 * 2^k with k >= 1. If the orbit of some flip of a state of Q (the cycle of the rotations of (11100)^(n/5)) does not end on Q, then k* = 0.
(c) **PROVED** (given the same). Let n = 3 * 2^k with k >= 2, and let w = (111110000100)^(n/12). If the orbit of e_0 ends neither on {**0**} nor on a cycle of rotations of w, and the orbit of some flip of w does not end on a cycle of rotations of w, then k* = 0.
(d) **COMPUTED**. k* = 0 at n = 10, 20, 40 and at n = 12, 24, 48, by (b) and (c). k* = 2 at n = 3, and k* = 1 at n = 5 and at n = 6.

The same holds for rules 86, 135 and 149, the mirror image of rule 30, its complement, and the complement of the mirror image, with the mirror images or complements of the states, cycles and codes named in it ({**1**} and **1** + e_0 for rules 135 and 149).

| # | statement | status |
|---|---|---|
| Lemma 2 | a cycle in which some code never occurs is {**0**}, an alternating state, Q, or one of the four cycles of rotations of w | **PROVED** |
| Lemma 3(a) | if F x is not constant, its least spatial period is that of x or half of it; F x = **1** only for the rotations of (001)^(n/3), F x = **0** only for x = **0** and x = **1** | **PROVED** |
| Lemma 3(b) | an alternating state has no other preimage than itself | **PROVED** |
| - | n = 3 * 2^k >= 96 and n = 5 * 2^k >= 80 | **OPEN** |

Why these ring sizes: a single flip of a state with a small period has the least period n. Along its orbit the period can only be halved, until the state is constant; and the only way to a constant state leads through period 3. The cycles in which a code is missing have the periods 1, 2, 5 and 12, and no orbit enters one of those with period 2.

## 1. Setting

Ring Z/nZ, n >= 3, states x in {0,1}^n, written from left to right in the order of the cells. e_j is the state with a single one at the cell j, sums mod 2, **0** and **1** are the constant states. Rule 30 has f = 1 exactly on 001, 010, 011 and 100, that is,

    (1)  (F x)_i = x_(i-1) + (x_i or x_(i+1))   (mod 2).

F **0** = **0** and F **1** = **0**. So an orbit that meets a constant state ends on {**0**}, and no state of another cycle is constant.

Used from the paper: Lemma `lem:kzero` [2.2] (k_v = 0 iff a selected cycle contains v), Lemma `lem:edge` [2.3] (for two different cycles, G1 has an edge C -> C' iff there are a state x of C and a cell j such that the orbit of x + e_j ends on C'), Theorem `thm:A` [2.8], first sentence (the set of selected cycles is a union of closed classes of G1; it is not empty).

*Blocks.* A state that is not constant is a cyclic sequence of blocks 1^a 0^b with a, b >= 1: a maximal run of ones and the run of zeros after it. By the codes one step gives, cell by cell,

    (2)  1^a -> 1 0^(a-1),      0 -> 0,      00 -> 11,      0^b -> 1 0^(b-2) 1  (b >= 3).

So the image of a block begins with 1. A state that is not constant contains 001 iff it contains 100 iff some b >= 2; 011 iff 110 iff some a >= 2; 010 iff some a = 1; 101 iff some b = 1; 000 iff some b >= 3; 111 iff some a >= 3.

## 2. The cycles in which a code never occurs

*Alternating states.* If n is even, there are two states with x_(i+1) = 1 + x_i for all i. By (2) each of them is a fixed point.

*Q.* If 5 divides n, the block 11100 becomes 10011. So (11100)^(n/5) becomes its rotation by three cells, and its five rotations form one cycle Q of length 5.

*w.* If 12 divides n, let w = (111110000100)^(n/12). Its blocks 111110000 and 100 become 100001001 and 111. So w becomes its rotation by eight cells, and its twelve rotations form four cycles of length 3.

**Lemma 2. PROVED.** Let n >= 3, let C be a cycle of rule 30 and v a code that occurs in no state of C. Then C = {**0**}, or C consists of an alternating state, or C = Q, or C is one of the four cycles of rotations of w.

*Proof.* Let C be another cycle than {**0**}. Then no state of C is constant. In each case below let x be any state of C. What is shown for x holds for every state of C, in particular for F x; "not allowed" means: excluded for the states of C.

*v = 001 or 100.* All b = 1. The image of 1^a 0 is 1 0^a, so a = 1. All blocks are 10, and x is alternating.

*v = 011 or 110.* All a = 1. A block 100 becomes 111, and a block 1 0^b with b >= 3 becomes 1 1 0^(b-2) 1; two adjacent ones are not allowed. So all blocks are 10, and x is alternating.

*v = 010.* All a >= 2. The image of a block begins with 10. If the block before has b = 1, its image ends with 0, and F x contains 010. So all b >= 2, for every state of C. If b >= 3, the image 1 0^(a-1) 1 0^(b-2) 1 of the block contains 010. So all b = 2, for every state of C. The image of 1^a 00 is 1 0^(a-1) 11, so a - 1 = 2. All blocks are 11100, and x is in Q.

*v = 000.* All b <= 2. The image of 1^a 0 is 1 0^a, so a <= 2 if b = 1. The image of 1^a 00 is 1 0^(a-1) 11, so a <= 3 if b = 2. In every state of C, therefore,

    (3)  a run of ones has length at most 2 if a single zero follows, and at most 3 if two zeros follow.

The blocks are

    10 -> 10,      110 -> 100,      100 -> 111,      1100 -> 1011,      11100 -> 10011.

Suppose that x has a block B with two zeros, and let B' be the block after it (B' = B if there is only one block). The image of B ends with 11 and that of B' begins with 1; so F x has a run of at least three ones there. By (3) it has exactly three, and two zeros follow. If B were 100, the run would have at least four ones; so x has no block 100. The image of B' is followed by a one. If B' were 10
or 1100, its image 10 or 1011 would put a single zero after the run. So B' is 110 or 11100.

Suppose B' = 110. Then F x has the block 11100, made of the last two cells of the image of B and the image of B'. What we have shown for x holds for F x: the block of F x after this one is 110 or 11100. It begins with the image of the block of x after B', and this image begins with 11. But only the image of 100 begins with 11, and x has no block 100. So B' = 11100, a block with two zeros again. Going on from block to block, all blocks are 11100, and x is in Q.

So if some state of C has a block with two zeros, C = Q. Otherwise all b = 1 for every state of C, and we are in the case v = 001: x is alternating.

*v = 111.* All a <= 2. A block 100 becomes 111, and a block 1100 becomes 1011, after which a one follows; both are not allowed. So b = 2 does not occur in any state of C. The block 110 becomes 100, after which a one follows, a run of two zeros; so 110 is not allowed either. The remaining blocks are 10 and

    1 0^b -> 1 1 0^(b-2) 1,      1 1 0^b -> 1 0 1 0^(b-2) 1      (b >= 3).

Suppose that x has a block with b >= 3. Its image ends with 1, and the image of the next block B' begins with 1. If B' = 1 0^c with c >= 3, F x has three adjacent ones. If B' = 10 or B' = 1 1 0^c, the image of B', together with the one after it, begins with 101; so F x has the block 110. Neither is allowed. So all blocks are 10, and x is alternating.

*v = 101.* All b >= 2. The blocks become

    1^a 00 -> 1 0^(a-1) 11,      1^a 0^b -> 1 0^(a-1) 1 0^(b-2) 1  (b >= 3).

So a = 2 and b = 3 do not occur in any state of C. Moreover

    (4)  in every state of C all a are odd and all b are even.

For if a state of C has a run of zeros of odd length b, then b >= 5, and the next state has one of length b - 2, which is odd again; after finitely many steps the length is 3. And if a state of C has a run of ones of even length a, then a >= 4, and the next state has a run of zeros of the odd length a - 1.

So there are four kinds of blocks, with a odd and b even:

| kind | block | image |
|---|---|---|
| P | 1 00 | 111 |
| U | 1 0^b, b >= 4 | 11 0^(b-2) 1 |
| R | 1^a 00, a >= 3 | 1 0^(a-1) 11 |
| S | 1^a 0^b, a >= 3, b >= 4 | 1 0^(a-1) 1 0^(b-2) 1 |

Every image begins and ends with 1. So a run of ones of length 1 in F x lies inside the image of a block S; the block of F x that begins with it is 1 0^(b-2), and the block of F x before that one ends with the zeros 0^(a-1) of the same image and begins with a run of ones that lies across the border of two images. This run has length at least 2, hence at least 3. As every state of C is the image of a state of C, this shows for every state x of C:

    (5)  the block before a block P or U is a block R or S.

In particular the block after a P or a U is an R or an S.

Now consider the runs of ones of F x that lie across the borders. The images of R end with exactly two ones, those of U and S with exactly one; those of R and S begin with exactly one, those of U with exactly two; that of P consists of three. By (4) the runs have odd lengths. So:

* no U: the block after a U is an R or an S, and the run across the border would have length 1 + 1 = 2;
* after an R comes an R or an S, not a P: by (5) an R or an S follows the P, and the run would have length 2 + 3 + 1 = 6;
* after an S comes a P and then an R or an S: if an R or an S came at once, the run would have length 1 + 1 = 2.

    (6)  The run of ones of F x that ends with the first cell of the image of an R or an S has length 3 if the block before is an R, and length 5 if it is a P.

This holds for every state of C. A block S with b >= 6 would give a U in F x; so all S have b = 4. Then its image gives a block P in F x, and the block of F x before that P is an S, because only an S is followed by a P. This block has a - 1 zeros; so a - 1 = 4, and

    all blocks S are 111110000, in every state of C.

Let Y be a block R or S of x with a >= 5. It gives in F x a block with a - 1 >= 4 zeros and at least three ones, an S. So a = 5, and the run of ones before these zeros has length 5; by (6) the block before Y is a P. In other words, a block R or S that follows an R is an R with a = 3, that is, 11100.

If x has a block R, the next one is therefore 11100, again an R, and so on around the ring: all blocks are 11100, and x is in Q. If x has no R, it has an S, because not all blocks are P (otherwise F x = **1**), and by the above the blocks are 111110000 and 100 in turn: x is a rotation of w. []

## 3. Periods

The *period* p(x) of a state is the least p >= 1 with x_(i+p) = x_i for all i in Z/nZ. It divides n.

For y in {0, 1} and a pair of bits (a, b) let T_y(a, b) = (y + (a or b), a) (mod 2 in the first place). By (1), if F x = z, then

    (7)  (x_(i-1), x_i) = T_(z_i) (x_i, x_(i+1)).

| | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| T_0 | 00 | 10 | 11 | 11 |
| T_1 | 10 | 00 | 01 | 01 |

**Lemma 3. PROVED.** Let n >= 3, x a state, z = F x.
(a) If z is not constant, then p(z) = p(x) or p(z) = p(x)/2. If z = **0**, then x = **0** or x = **1**. If z = **1**, then 3 divides n and x is a rotation of (001)^(n/3).
(b) Let n be even. The only preimage of an alternating state is this state itself.

*Proof.* (a) Let p = p(z). F commutes with the rotations, so p divides p(x). Let Phi = T_(z_1) T_(z_2) ... T_(z_p), where T_(z_p) is applied first, and s_k = (x_(kp), x_(kp+1)) for k in Z (indices mod n). As z has period p, (7) gives Phi(s_k) = s_(k-1) for all k. The sequence s_k is periodic in k, so its members form a cycle of the map Phi on the four pairs; let l be its length. Then s_(k+l) = s_k.
By (7) all cells to the left of a pair are determined by the pair and by z; so x_(i+lp) = x_i for all i, and p(x) divides lp.

If z is not constant, there is a cell i with z_i = 1 and z_(i+1) = 0. We number the cells such that i and i + 1 are among 1, ..., p. Then T_1 T_0 is a factor of Phi. T_1 T_0 sends 00, 01, 10, 11 to 10, 01, 01, 01. So Phi has at most two values, l <= 2, and p(x) is p or 2p.

If z is constant, p = 1 and Phi is T_0 or T_1. The only cycles of T_0 are the fixed points 00 and 11; so x is constant. The only cycle of T_1 is 00 -> 10 -> 01 -> 00; so x has period 3, and among three adjacent cells there is exactly one 1.

(b) Number the cells such that z_1 z_2 = 01. Then p = 2 (n >= 4) and Phi = T_0 T_1 sends 00, 01, 10, 11 to 11, 00, 10, 10. All powers of Phi have exactly one fixed point, 10. By (7) a preimage of z is determined by its pair s_0, and Phi^(n/2)(s_0) = s_0. So there is at most one preimage, and z is one. []

## 4. Proof of Theorem 1

*Single flips.* Let x be a state with p(x) < n. Then p(x + e_j) = n for every cell j. For let p = p(x), suppose that y = x + e_j has the period q < n, and let x' be the rotation of x by q cells. Then x + x' = e_j + e_(j+q) has exactly two ones. But x + x' is not changed by the rotation by p cells, so the number of its ones is a
multiple of n/p >= 2. So n/p = 2, the two ones are p cells apart, q = p, and x' = x, a contradiction.

For n >= 4 this applies to **0**, to the alternating states, to the states of Q if n >= 10, and to the rotations of w if n >= 24. It also holds for the rotations x of w if n = 12: if x + e_j is equal to its rotation by q cells, 0 < q < 12, then x and its rotation by q cells differ in exactly two cells; but two
different rotations of w differ in 4, 6 or 8 cells.

*Where such an orbit can end.* Let y be a state with p(y) = n >= 4, and let C' be the cycle on which its orbit ends.

(8) C' does not consist of an alternating state. Otherwise y would be this state by Lemma 3(b), but p(y) >= 4.

(9) If C' = {**0**}, then n = 3 * 2^j for some j >= 0. Let t be the least number with F^t y constant; t >= 1. By Lemma 3(a) F^t y = **1**, because **0** has only constant preimages, and F^(t-1) y has period 3. By the same lemma, along y, F y, ..., F^(t-1) y the period stays the same or is halved at each step.

(10) If C' is another cycle, then no state of the orbit is constant, and by Lemma 3(a) the states of C' have the period n/2^j for some j >= 0. So if C' = Q, then n = 5 * 2^j; if C' consists of rotations of w, then n = 12 * 2^j.

(a) Let n be as in (a) and let K be a closed class of G1. Suppose that no cycle of K contains all eight codes, and let C be a cycle of K. By Lemma 2, C is {**0**}, or consists of an alternating state, or is Q (then n >= 15, because n = 5 and n = 10 are excluded), or consists of rotations of w. Let x be a state of C, y = x + e_0, and let C' be the cycle on which the orbit of y ends. As p(y) = n, (8), (9), (10) and Lemma 2 show that C' contains all eight codes. So C' is not C, and C -> C' is
an edge of G1 (Lemma `lem:edge` [2.3]). As K is closed, C' is in K. Contradiction.

So every closed class contains a cycle with all eight codes. The set S of selected cycles contains a closed class (Theorem `thm:A` [2.8]), and k_v = 0 for all v by Lemma `lem:kzero` [2.2].

(b), (c) Let n = 5 * 2^k with k >= 1, or n = 3 * 2^k with k >= 2. We show that every closed class K contains a cycle with all eight codes; then k* = 0 as before. Suppose that K does not. By Lemma 2 and the first two paragraphs all flips y of states of the cycles of K have p(y) = n. So by (8) no edge of G1 leads from a cycle of K to the cycle of an alternating state, and one leads away from that cycle. As K is closed and strongly connected, it does not contain the cycle of an alternating state.

Let n = 5 * 2^k. The cycles of K are {**0**} or Q. The orbit of e_0 does not end on {**0**} by (9). If {**0**} is in K, then Q is in K, too, and there is a path from Q to {**0**}. Its last edge comes from Q, because no other cycle is there; so the orbit of a flip of a state of Q ends on {**0**}. This contradicts (9). So K = {Q}, and the orbits of all flips of the states of Q end on Q, against the assumption of (b).

Let n = 3 * 2^k. The cycles of K are {**0**} or consist of rotations of w. By the assumption of (c) the orbit of e_0 ends on another cycle; so {**0**} is not in K. So K has a cycle of rotations of w, and the orbits of all flips of its states end on cycles of this kind. By rotation the same holds for the flips of w, against the assumption.

(d) See Section 5.

*The other rules.* The mirror image and the complement map cycles to cycles and preserve the Hamming distance and so all resistances; and they map the codes to their mirror images and complements. So k_v goes over to the corresponding code, and k* is the same. []

## 5. The exceptions

For n = 10, 20 and 40 one orbit is enough by (b), for n = 12, 24 and 48 two are by (c). The program `scripts/orbit30.c` computes all of them (output `out/orbit30.txt`):

| n | orbit of e_0 | orbits of the flips of (11100)^(n/5) or of w |
|---|---|---|
| 10 | - | for the cells 0, 2 and 3 they end on cycles of length 15 with all eight codes; for the cells 1 and 4 on Q |
| 20 | - | all end on cycles of length 3 420 or 6 150 with all eight codes |
| 40 | - | all end on cycles of length 59 742, 19 211 080 or 131 664 120 with all eight codes |
| 12 | ends on a cycle of length 102 with all eight codes | all end on cycles of length 102 with all eight codes |
| 24 | ends on a cycle of length 185 040 with all eight codes | all end on cycles of length 185 040 with all eight codes |
| 48 | ends on a cycle of length 3 035 918 676 with all eight codes | ten end on cycles of this length, two on cycles of length 185 040, all with all eight codes |

For n = 3, 5 and 6 the values are computed from the definitions with `proofs_open_c/scripts/direct.py` (output `out/direct30.txt`). At n = 3 the zero state is the only cycle; k* = 2. At n = 5 there are two cycles, {**0**} and Q; only Q is selected, and k_v = 1 for the codes 000, 010 and 101 that do not occur on it. At n = 6 the orbit of e_0 returns to **0**; {**0**} is the only selected cycle, and k_v = 1 for all codes other than 000.

For n = 80 and n = 96 the orbits were not computed. From n = 40 to n = 48 the longest cycle found grows by a factor of 23; at this rate an orbit on 80 cells would have more than 10^14 states. This is an extrapolation from two values; the growth 2^(0.63 n) of the longest cycle that Wolfram gives (Section 7) leads to about 10^15 at n = 80. The whole orbit is not needed: once an orbit meets a rotation of an earlier state, it is decided where it ends. By the estimate of the verifying session, a rough extrapolation, this takes 10^13 to 4 * 10^13 steps at n = 80. The document gives no reason why the orbits should not end on Q or on cycles of rotations of w for some larger n of these forms.

## 6. Computations

They test the statements; no proof uses them, except that (d), with the table and the values of Section 5, is computed. The rule enters by its number, in `orbit30.c` by formula (1), which is compared with the number on 100 000 random states for each n. Files: `scripts/rule30.py`, `scripts/orbit30.c`, `test_30.py`; outputs in `out/`.

| test | range | file |
|---|---|---|
| (1) and (2), all states | n = 3..14 | `rule30.txt` |
| Lemma 2: the cycles in which a code never occurs | all cycles, n = 3..20 | `rule30.txt` |
| Lemma 2 for all n at once: the finite graphs of the words of length 7 (for 000 and 111: 9, for 101: 13) in whose triangle of images the code does not occur have no closed paths other than simple circles, and these are the words 0, 1, 01, 001, 00001, 00111, 000010011111 and their rotations; of the states made of them those of Lemma 2 are periodic, and the others become constant or a state of Q | - | `rule30.txt` |
| Lemma 3 and the number of preimages, all states | n = 3..16 | `rule30.txt` |
| p(x + e_j) = n, for all states with p(x) < n | n = 3..16 | `rule30.txt` |
| the same for the states of the cycles of Lemma 2 | n = 4..60 | `rule30.txt` |
| Theorem 1: the whole one-flip graph | n = 3..20 | `rule30.txt` |
| the same with an older program, `proofs_open_c/scripts/g1ring.c` | n = 3..24 | `g1_30.txt` |
| the orbits of Section 5 | n = 3, 5, 6, 10, 12, 20, 24, 40, 48 | `orbit30.txt` |
| k_v and k* from the definitions | n = 3..8 | `direct30.txt` |

## 7. What this does not say

* The ring sizes 3 * 2^k from 96 on and 5 * 2^k from 80 on.
* Which cycles are selected. It is not always all of them; for example 42 of 49 are at n = 24 (`out/g1_30.txt`).
* Nothing about the constant a in rho ~ a eps^(k*) log(1/eps).
* Nothing about the questions that are usually asked about rule 30, the pattern that a single one leaves behind on the infinite line and its middle column.
* Literature: three web searches on 22 December 2026 (""rule 30" cellular automaton finite ring periodic boundary spatial period of preimage doubled cycle structure state transition diagram size N"; ""rule 30" small noise perturbation cycles finite ring stationary distribution random bit flips selected attractor";
  "Wolfram "Random sequence generation by cellular automata" rule 30 maximal cycle length finite size table evolution to homogeneous state size 6 12"). Only search excerpts were read. By them it is known that most states of a ring have exactly one predecessor under rule 30 and about 1.6956^n of them (the root of z^3 = z^2 + 2) none
  or two, and that the longest cycle grows roughly like 2^(0.63 n) (Wolfram, *A New Kind of Science*, note on p. 1087); which configurations of the infinite line repeat after a given number of steps (the note on p. 954); how the periods of the diagonals double that a single one leaves behind (Rowland 2006 and others). The number of
  cycles at one ring size and the effect of vanishing noise on the entropy are in Table 2 of Bagnoli, Baia and Matteuzzi (arXiv:2406.15408, in the references of the paper). No statement like Theorem 1 was found. Nothing is claimed about novelty.

## 8. Weakest steps (named by the author)

1. The case v = 101 in the proof of Lemma 2: that (5) and (6) hold for every state of the cycle, and the three excluded neighbours.
2. The case v = 000 there: the step from x to F x that excludes B' = 110.
3. (9) in Section 4: that an orbit reaches **0** only through **1** and a state of period 3.

## 9. After the verification (22 December 2026)

`VERIFICATION_30.md` found Theorem 1 proved as it stands, no error and no gap, and six points (V1 to V6). All are worked in:

| finding | change |
|---|---|
| V1 | Section 5, the row n = 10: "cycles", because the three flips end on two different ones |
| V2 | the second paragraph: the source of the values for n <= 20 |
| V3 | Section 0 and the end of Section 4: the states and codes for the three other rules |
| V4 | Section 7: the literature; three searches were made after the report |
| V5 | the tests read the row n = 10, the codes at n = 5, "42 of 49", "4, 6 or 8" and the words of Theorem 1(b) and (c); the docstring names what is read |
| V6 | the header of `orbit30.c`; the first line of Section 6 |
| remarks | the shorter and more general argument in "Single flips" (Section 4) is the one of the report; the estimate for n = 80 (Section 5) |

The line numbers in Sections 1 to 6 of the report refer to the version before these changes (commit 9bb639b, in the report bbb264d). The verifying session read the changes afterwards (Section 9 of the report); its findings Y2 and Y8 on this document are worked in, in the second paragraph and in Section 4, (b) and (c).

## 10. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, line by line, before it opened `VERIFICATION_30.md`, and tested it with programs of its own: `SECOND_READING_30.md`, with its programs and outputs in
`second_reading_30/`. It found no wrong statement and no gap in a proof. Its one finding is minor and concerns the paper:

| finding | place | change |
|---|---|---|
| O1 (a sentence that claims slightly more than is proved) | the paper, Section 6.3, the paragraph after Corollary 6.18 | "For the ring sizes n >= 10 that (c) leaves out": Theorem 1(b) and (c) give no reduction for n = 5 and 6, which the next sentence gives as computed; nothing changed in this document |

The changes were made by Claude in the conversation that started the reading, not by the reading session. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root); what was changed after that was not read again.

Claude
