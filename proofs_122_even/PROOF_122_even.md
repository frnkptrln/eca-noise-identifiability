# Rule 122 on even rings: the orbit of three adjacent ones is a doubled rule-90 orbit on n + 2 cells; for n >= 8 not of the form 2^k - 2, k* = 0 exactly if the checkerboard cycle is selected; the pattern 2^k ± 2 fails at n = 42

Written in the night of 22 to 23 December 2026 by Claude, on top of commit 7d4f635, which was then the head of the branch `rules-73-37-45-30`
(`night-base` in the reports). In the night nothing outside `proofs_122_even/` was changed; after the readings the author wrote the blocks "Handling of
the findings" that now stand at the heads of the reports, where the coordinator of the night placed them.
Two separate sessions have read the document as it stood at 02:53 on 23 December 2026 (sha256 bb5ec298c4d4dead...): a verification by a session that had
written neither the document nor its programs (`VERIFICATION_122_even.md`, its programs in `verify_122_even/`; findings V1 to V9), and a second reading by a
session of Claude Opus 5.6 (`SECOND_READING_122_even.md`, the reader's folder `second_reading_122_even/`; findings O1 to O5). Neither report names a wrong
numbered statement or a gap in a proof. Both found the title false as worded and one sentence outside the theorems that carried PROVED for more than is
proved. Both confirmed k* = 1 at n = 42, 50 and 66 with programs of their own. The findings are worked in; Sections 11 and 12 say how. A third separate
session, of Claude Opus 5.6 like the second reading, then read the changes of Sections 11 and 12 without verifying the unchanged proofs again
(`second_reading_122_even/check_of_changes/REPORT.md`; findings D1 to D9). Section 13 says how its findings were worked in; what was changed in that last
pass has been read by no separate session.

Starting point: `paper/ring_size_paper.tex`, Subsection `sec:open` [6.2], item "Class 122": for rule 122 on even rings it is open at which n the index k* is 0;
computed for the even n from 4 to 30, k* = 1 exactly at n = 4 and at the n of the form 2^k ± 2 with k >= 3. The task was to test the following three
statements and to prove what can be proved: (a) at n = 2^k - 2 the pair {{0}, CB} is the only closed class of G1; (b) at n = 2^k + 2 the checkerboard cycle
CB is not selected; (c) at every other even n >= 8, CB is selected and k* = 0.

Status words: **PROVED** (by hand; "given" names the results that are used), **COMPUTED** (range stated), **SAMPLED** (sample stated), **CONJECTURED**, **OPEN**.

## 0. Result in brief

Rule 122 on the ring of n = 2m cells, n even. CB is the cycle of the two checkerboard states, T = e_(-1) + e_0 + e_1 is the state with three adjacent ones,
D_n is a checkerboard state with one zero set to one, and Omega is the cycle on which the orbit of T ends. "Selected" means noise-selected.

| # | statement | status |
|---|---|---|
| Lemma 1 | On the states without the code 010, one step of rule 122 puts a one exactly on the first and the last cell of every run (it acts as rule 126); these states are mapped into themselves, and every periodic state other than the two checkerboard states is one of them. | **PROVED**, n >= 3, given Theorem `122:thm:checker` [6.7] for the last part |
| Theorem 2 | For every even n >= 4 and every t >= 0, the state F^t(T) on n cells is the doubled image of the state at time t + 1 of the rule-90 orbit of a single one on the ring of n + 2 cells (formula in Section 3). | **PROVED** |
| Corollary 3 | (a) F^(m-1)(D_n) = F^(m-1)(T): the orbit of the single defect in the checkerboard ends on Omega. (b) The orbit of T reaches the zero state iff n + 2 is a power of two. So {{0}, CB} is a closed class of G1 iff n = 2^k - 2. (c) With 2^a the largest power of two dividing n + 2: F^t(T) is periodic iff t >= 2^(a-1) - 1. (d) T is periodic iff 4 divides n. | **PROVED**, n >= 4 even; (a) given Lemma R3 of `PROOF_154.md`; the sentence on the closed class given Lemmas R1, R2, R3 (for n = 2^k - 2 it is Lemma R4) |
| Proposition 4 | (a) The orbit of a state ends on CB iff the state is not zero and all its ones lie on cells of one parity. (b) The only edge of G1 out of {0} goes to CB, the edges out of CB go to the rotations of Omega. (c) An edge of G1 into CB comes from {0}, or from a rotation of Omega, and the latter occurs iff 4 divides n. | **PROVED**, n >= 4 even; (b) given Lemmas R1, R2, R3 of `PROOF_154.md`; (c) given Theorem `122:thm:checker` [6.7] (through Lemma 1(c)), Lemma `lem:edge` [2.3] and, through (b), Lemma R1 |
| Proposition 5 | If n >= 8 is even and n + 2 is not a power of two, the states of Omega contain the seven codes other than 010. | **PROVED** |
| Theorem 6 | If n >= 8 is even and n + 2 is not a power of two: **k* = 0 iff CB is selected**; otherwise k* = 1. | **PROVED**, given Lemmas `lem:kzero` [2.2], `lem:closure` [2.6], Corollary `122:cor:k` [6.8](ii), Theorem `122:thm:kst` [6.10](a) and, through Proposition 4(b), Lemmas R2, R3 of `PROOF_154.md` |
| Theorem 7 | n >= 8 even. (a) If 4 divides n, then {0}, CB and the rotations of Omega lie in one strongly connected component of G1. (b) If n = 2 (mod 4), a closed class of G1 contains CB iff it contains {0}. (c) {0} is selected iff CB is selected. (d) If n = 2 (mod 4), n + 2 is not a power of two and no cycle other than {0} has an edge of G1 into {0}, then CB is not selected and **k* = 1**. (e) If every cycle has a directed path of G1 to {0}, then G1 has exactly one closed class; it is the set of selected cycles and contains {0} and CB; k* = 0 if n + 2 is not a power of two, and the selected cycles are {0} and CB and k* = 1 if n + 2 is a power of two. | **PROVED**, given Lemmas `lem:kzero` [2.2], `lem:edge` [2.3], `lem:closure` [2.6], `lem:inclosed` [2.7], Theorem `thm:A` [2.8], Theorem `122:thm:checker` [6.7] (through Proposition 4(c), in (a) to (d), and through Lemma 1(c) in (a)), Corollary `122:cor:k` [6.8](ii), Theorem `122:thm:kst` [6.10](a), and Lemmas R1 to R4 of `PROOF_154.md` (R1, R2, R3 through Proposition 4(b); R4 in (b) and (e)) |
| Proposition 9, Corollary 10 | If n = 6 (mod 8), the periodic state 00 (1111 0000)^k 1111 has a single flip whose orbit reaches **0**. So "no cycle other than {0} has an edge into {0}" (the hypothesis of Theorem 7(d)) can hold only for n = 2 (mod 8). | **PROVED**; Proposition 9 given Lemma `lem:edge` [2.3]; Corollary 10 given in addition what Theorem 7(a) uses |
| Corollary 13 | A cycle other than {0} and CB whose states have kappa runs of odd length gives a periodic state with even runs only on the ring of n + kappa cells. So if n + kappa is a power of two, no cycle has exactly kappa odd runs; for n = 2^k - 2 no cycle has exactly two. | **PROVED**, n >= 3, given Theorem `122:thm:checker` [6.7] (through Lemma 1(c)) |
| C1 | The one-flip graph of rule 122 for every even n from 4 to 44, by a program that keeps no array over the 2^n states (Section 8). At every such n there is exactly one closed class. k* = 1 at n = 4, 6, 10, 14, 18, 30, 34, 42, and k* = 0 at the other n. At n = 42 neither {0} nor CB is in the closed class, the code 010 is missing on it, and **k* = 1**. | **COMPUTED** by `scripts/q122.c`, even n = 4..44. The list of cycles is complete given Theorem `122:thm:checker` [6.7]; the values of k* are given Theorem `thm:A` [2.8], Lemma `lem:kzero` [2.2] and, for k* = 1, in addition Theorem `122:thm:kst` [6.10](a), and the edges of G1 are given Lemma `lem:edge` [2.3]. For n <= 30 the output agrees with the stored enumeration of all 2^n states. The verification computed the graphs again with programs of its own for every even n = 4..44, for n <= 36 without Theorem `122:thm:checker`, with the same numbers |
| C2 | At n = 10, 18, 34, 42, 50, 66 no periodic state other than **0** and the two checkerboard states lies at Hamming distance 1 from the basin of the zero state (`scripts/basinz122.c`: the basin enumerated backwards, every single flip of every state of it tested, except the flips with a code 010 and the flips that give a checkerboard state; at n = 10, 18, 34, 42, 50 also `scripts/basin122.c`). With Proposition 4(b) (CB has no edge into {0}, because n + 2 is not a power of two): no cycle other than {0} has an edge of G1 into {0} at these n. With Theorem 7(d): **k* = 1 at n = 50** and at n = 66. At n = 46, 54, 58, 62 an edge into {0} exists. | **COMPUTED**, given Lemma `lem:edge` [2.3] (an edge into {0} is a single flip of a periodic state whose orbit reaches **0**), Theorem `122:thm:checker` [6.7] (the flips with 010 are not tested) and Proposition 4(b) (the flips that give a checkerboard state are not tested); the conclusion k* = 1 given Theorem 7(d). Both readers repeated the backward search at n = 42, 50, 66 with programs of their own: the same numbers of classes and states, no hit. The verification's program counts a checkerboard state as a hit, and at n = 34, 42, 50 it tests every flip by its orbit, without Theorem `122:thm:checker` |
| Pattern | "For even n >= 6, k* = 1 exactly if n = 2^k ± 2" is **false**: k* = 1 at n = 42 and at n = 50. Statement (c) of the task fails at these two ring sizes. The description "k* = 1 exactly if n/2 is a palindrome in binary", which also fits the even n from 6 to 42, fails at n = 50. | **COMPUTED** (n = 42: C1, and C2 with Theorem 7(d); n = 50: C2 with Theorem 7(d); each under the conditions named in these rows) |
| Dichotomy | For every even n >= 8, either every cycle has a directed path of G1 to {0}, or no cycle other than {0} has an edge of G1 into {0}. | **CONJECTURED**; **COMPUTED** for even n = 4..44 (C1, under its conditions) |
| Z(n), n <= 66 | Among the even n from 8 to 66 the second case of the dichotomy, Z(n), holds exactly at n = 10, 18, 34, 42, 50, 66. | **COMPUTED** (C2) at these six n; the existence of an edge into {0} **COMPUTED** at n = 26 (C1; also the table of Section 7.3) and at n = 58 (C2); **PROVED** at the other n: at the multiples of 4, among them n = 64, by Theorem 7(a), and at the n = 6 (mod 8) by Proposition 9 |
| - | For which n = 2 (mod 8) beyond 66 the second case of the dichotomy holds. | **OPEN** |
| (a) | n = 2^k - 2: {{0}, CB} is the only closed class. | **OPEN** for k >= 6; **COMPUTED** for n = 6, 14, 30 (known); reduced by Theorem 7(e) to: every cycle has a path to {0}. **SAMPLED** at n = 62: of 2000 random states, 1623 end on {0}; the others end on 341 rotation classes of cycles, and each of these has a state with a single flip whose orbit reaches **0** (so each has an edge into {0}) |
| (b) | n = 2^k + 2: CB is not selected, k* = 1. | **OPEN** for k >= 7; **COMPUTED** for n = 10, 18 (known), n = 34 (C1, new) and n = 66 (C2 with Theorem 7(d), new); reduced by Theorem 7(d) to: no cycle other than {0} has an edge into {0} |

What follows from the proved part, without any computation: on an even ring of at least 8 cells whose size is not 2^k - 2, k* = 0 exactly if the zero state
is noise-selected, exactly if the checkerboard cycle is. For n divisible by 4 this is the whole remaining question: is {0} selected. For n = 2 (mod 4) the
pair {0}, CB can be entered from the other cycles only through an edge into {0}; where there is no such edge, k* = 1, and this can happen only for
n = 2 (mod 8).

## 1. Setting and what is used

Definitions of Section `sec:setting` [Section 2] of the paper. Rule 122 has f(a,b,c) = 0 exactly for abc in {000, 010, 111}; equivalently

    f(a,0,c) = a OR c,      f(a,1,c) = a XOR c.

So rule 122 differs from rule 90 (f = a XOR c) only on the code 101, and from rule 126 (f = 0 exactly on 000 and 111) only on the code 010.
Throughout, n = 2m is even and n >= 4. The cells are the elements of Z/n; in Sections 3 to 5 they are written as j in {-m+1, ..., m}, and |j| is the absolute
value of this representative (so |m| = m). c_odd and c_even are the checkerboard states (ones on the odd, on the even cells), CB = {c_odd, c_even},
P = {{0}, CB}. sigma is the rotation, rho the reflection j -> -j; F commutes with both.

* T = e_(-1) + e_0 + e_1.
* D_n = c_odd + e_0 (the checkerboard with the zero at the cell 0 set to one).
* N is the set of states that do not contain the code 010.
* A *run* of a state that is not constant is a maximal set of consecutive cells with the same value. A *wall* is a pair of neighbouring cells (i, i+1) with
  different values. A state that is not constant has at least two walls.
* For an even number N', L is rule 90 on the ring of N' cells: (L a)(i) = a(i-1) + a(i+1), sums mod 2, indices mod N'.
* R_s is the rule-90 orbit of a single one on Z: R_0 = e_0, R_(s+1)(i) = R_s(i-1) + R_s(i+1). R_s(i) is the coefficient of z^((s+i)/2) in (1+z)^s mod 2 for
  |i| <= s, i = s (mod 2), and 0 otherwise.
* Omega is the cycle on which the orbit of T ends.

Used from the paper: Lemma `lem:kzero` [2.2], Lemma `lem:edge` [2.3], Lemma `lem:closure` [2.6], Lemma `lem:inclosed` [2.7] (every selected cycle lies in a
closed class), Theorem `thm:A` [2.8] (the selected cycles form a union of closed classes; if there is one closed class, it is the set of selected cycles);
Theorem `122:thm:checker` [6.7] (a periodic state that contains 010 is a checkerboard state), Corollary `122:cor:k` [6.8](ii) (for even n, k_010 = 0 if CB
is selected and k_010 = 1 otherwise), Theorem `122:thm:kst` [6.10](a) (k_v <= 1 for every code v).

Used from `verify_ring_size/part2_154/PROOF_154.md`, Section 7.1 (proved there):
* Lemma R1: for even n >= 4 the orbit of e_0 reaches a checkerboard state at time n/2; the only edge of G1 out of {0} goes to CB.
* Lemma R2: flipping a one of a checkerboard state x gives a state with the same image as x; the edges of G1 out of CB go exactly to the rotations of the cycle
  on which the orbit of D_n ends, as far as they differ from CB.
* Lemma R3: for 0 <= t <= m - 1, F^t(D_n)_j = R_(t+1)(|j|) if |j| = t+1 (mod 2) and |j| <= t+1; = 1 if |j| = t+1 (mod 2) and |j| >= t+3; = R_(t+1)(|j|+1) if
  |j| = t (mod 2).
* Lemma R4: for n = 2^k - 2, k >= 3, {{0}, CB} is a closed class of G1.

Corollary R5 of that section is not used. Where this document concludes that the selected cycles are exactly {0} and CB, it does so from the fact that
there is one closed class only (Theorem `thm:A` [2.8]).

The numbers in brackets are those of version 3 of the paper, counted from the source (`\newtheorem` with one counter per section); there is no `.aux` file in the
repository to read them from.

## 2. One step on the states without 010

**Lemma 1. PROVED, n >= 3.**
(a) Let x be in N. Then (F x)_i = 0 iff x_(i-1) = x_i = x_(i+1). So if x is not constant, F x has its ones exactly on the first and the last cell of every run
of x (one cell, if the run has length 1), that is, on the cells next to a wall.
(b) F maps N into N.
(c) Every periodic state other than c_odd and c_even lies in N.
(d) For every state x, F x = L x + (the indicator of the cells with the code 101), with L rule 90 on the n cells. So F x = L x iff x has no code 101.

*Proof.* (a) f vanishes exactly on 000, 010 and 111, and 010 does not occur in x. (b) Let x be in N and suppose F x has the code 010 at the cell i:
(F x)_(i-1) = 0, (F x)_i = 1, (F x)_(i+1) = 0. By (a), x_(i-2) = x_(i-1) = x_i and x_i = x_(i+1) = x_(i+2), so x_(i-1) = x_i = x_(i+1) and (F x)_i = 0, a
contradiction. (c) is Theorem `122:thm:checker` [6.7]. (d) f(a,b,c) = a XOR c except at abc = 101, where f = 1 and a XOR c = 0. []

Consequences that are used below. A state x in N that is not constant has at least two walls, and two different walls have at least three cells next to
them; so F x has at least three ones. If x is in N and F x has its ones exactly on three consecutive cells a-1, a, a+1, then the walls of x are (a-1, a) and
(a, a+1) and no others, so x = e_a or x = **1** + e_a; e_a is not in N; hence x = **1** + e_a.

## 3. The orbit of T

**Theorem 2. PROVED.** Let n = 2m >= 4 be even, let L be rule 90 on the ring of n + 2 cells, and A_t = L^(t+1) e_0 for t >= 0. Then for every t >= 0 and
every cell j in {-m+1, ..., m}

    F^t(T)_j = A_t(|j|)        if |j| = t + 1 (mod 2),
    F^t(T)_j = A_t(|j| + 1)    if |j| = t (mod 2).

In words: for 1 <= i <= m with i = t + 1 (mod 2), the value A_t(i) stands on the two cells i - 1 and i and on their mirror images -i + 1 and -i. Around the
cell 0 the two pairs with i = 1 overlap in the cell 0 (t even), or the cell 0 stands alone and carries 0 (t odd); around the cell m the two pairs with i = m
overlap in the cell m (m = t + 1 mod 2), or the cell m stands alone and carries 0 (m = t mod 2).

*Proof.* Write Y(t) for the state defined by the right-hand side. Facts on A_t, with A_(-1) = e_0:
(i) A_t(-i) = A_t(i), because e_0 has this symmetry and L keeps it;
(ii) A_t(m+1+s) = A_t(m+1-s), because -(m+1+s) = m+1-s mod 2m+2, and by (i);
(iii) A_t(0) = A_(t-1)(-1) + A_(t-1)(1) = 0 by (i), and A_t(m+1) = A_(t-1)(m) + A_(t-1)(m+2) = 0 by (ii), for every t >= 0.
Y(t) is invariant under the reflection rho (it depends on |j| only; rho fixes the cells 0 and m). F commutes with rho, so F(Y(t)) is invariant too, and it
suffices to show (F Y(t))_j = Y(t+1)_j for 0 <= j <= m.

*t = 0.* A_0 = e_1 + e_(-1) on the ring of 2m + 2 >= 6 cells. For 0 <= j <= m: if j is odd, Y(0)_j = A_0(j) = 1 iff j = 1; if j is even,
Y(0)_j = A_0(j+1) = 1 iff j = 0 (the other one of A_0 is at the position 2m + 1 > m + 1). So Y(0) = T.

*Step.* Let a = A_t and a' = A_(t+1) = L a. For 0 <= j <= m, Y(t)_j = a(j) if j = t+1 (mod 2) and a(j+1) if j = t (mod 2). On the ring of n cells the
neighbours of a cell j with 1 <= j <= m-1 are j-1 and j+1; the neighbours of 0 are -1 and 1, with Y_(-1) = Y_1; the neighbours of m are m-1 and
m+1 = -(m-1), with Y_(-(m-1)) = Y_(m-1). From the two forms of f: f(u,v,v) = u + v, f(v,v,w) = v + w, f(u,u,u) = 0, f(u,0,u) = u.

1. 1 <= j <= m-1, j = t (mod 2). The triple is (Y_(j-1), Y_j, Y_(j+1)) = (a(j-1), a(j+1), a(j+1)), with image a(j-1) + a(j+1) = a'(j). At time t+1, j has
   the parity of (t+1) + 1, so Y(t+1)_j = a'(j).
2. 1 <= j <= m-1, j = t+1 (mod 2). The triple is (a(j), a(j), a(j+2)), with image a(j) + a(j+2) = a'(j+1). At time t+1, j has the parity of t+1, so
   Y(t+1)_j = a'(j+1).
3. j = 0, t even. The triple is (a(1), a(1), a(1)), with image 0. Y(t+1)_0 = a'(0) = 0 by (iii).
4. j = 0, t odd. The triple is (a(2), a(0), a(2)) with a(0) = 0 by (iii); the image is a(2). Y(t+1)_0 = a'(1) = a(0) + a(2) = a(2).
5. j = m, m = t (mod 2). The triple is (a(m-1), a(m+1), a(m-1)) with a(m+1) = 0 by (iii); the image is a(m-1). Y(t+1)_m = a'(m) = a(m-1) + a(m+1) = a(m-1).
6. j = m, m = t+1 (mod 2). The triple is (a(m), a(m), a(m)), with image 0. Y(t+1)_m = a'(m+1) = 0 by (iii).

In cases 1 and 2 the arguments of a lie between 0 and m+1. So F(Y(t)) = Y(t+1) for every t >= 0. []

**Corollary 3. PROVED, n = 2m >= 4 even.** Let n + 2 = 2^a q with q odd (a >= 1).
(a) F^(m-1)(D_n) = F^(m-1)(T). So the orbit of D_n ends on Omega, and the edges of G1 out of CB go exactly to the rotations of Omega (Lemma R2). Given Lemma R3.
(b) The orbit of T reaches the zero state iff q = 1, that is, iff n + 2 is a power of two. Then F^t(T) = **0** iff t >= m.
(c) F^t(T) is a periodic state iff t >= 2^(a-1) - 1.
(d) T is periodic iff a = 1, that is, iff 4 divides n. Omega is not CB.

*Proof.* (a) For s <= m and 0 <= i <= m+1, (L^s e_0)(i) = R_s(i): the orbit on the ring of 2m+2 cells is the orbit on Z folded mod 2m+2, R_s vanishes
outside [-s, s], and i + k(2m+2) lies outside [-m, m] for k != 0. With s = m: A_(m-1)(i) = R_m(i) for 0 <= i <= m+1. Lemma R3 at t = m - 1 gives
F^(m-1)(D_n)_j = R_m(|j|) if |j| = m (mod 2) and R_m(|j|+1) otherwise, for all cells (the case |j| >= t + 3 does not occur, since |j| <= m). This is the formula
of Theorem 2 at t = m - 1.

For (b) to (d), identify a state a on the ring of N' = n + 2 cells with the class of the polynomial sum a(i) z^i in R = GF(2)[z]/(z^N' - 1). z is a unit
of R, and L is the multiplication by z + z^(-1) = z^(-1) (1+z)^2. So A_t = z^(-(t+1)) (1+z)^(2(t+1)). Over GF(2), z^N' - 1 = (z^q - 1)^(2^a), and
z^q - 1 = (1+z) g(z) with g = 1 + z + ... + z^(q-1), g(1) = 1; so (1+z)^(2^a) and g^(2^a) are coprime and, by the Chinese remainder theorem,
R = R_1 x R_2 with R_1 = GF(2)[z]/((1+z)^(2^a)) and R_2 = GF(2)[z]/(g^(2^a)) (R_2 = 0 iff q = 1). In R_2 the classes of z and of 1 + z are units, so L
is a bijection of the finite set R_2 and the component of A_t in R_2 is a unit, in particular not 0 if q > 1. In R_1 the component of A_t is 0 iff
(1+z)^(2^a) divides (1+z)^(2(t+1)), that is, iff 2(t+1) >= 2^a. Hence:
* A_t = 0 iff q = 1 and t + 1 >= 2^(a-1);
* A_t is periodic under L iff its component in R_1 is 0 (if it is 0, the state lies in R_2, on which L is a bijection of a finite set; if L^p A_t = A_t
  with p >= 1, the component in R_1 equals its image under every power of L^p, and L is nilpotent on R_1), that is, iff t + 1 >= 2^(a-1).

A_t vanishes at the positions that do not have the parity of t + 1 (L exchanges the two parity classes of the even ring, and e_0 lives on the even one),
it is symmetric, and A_t(0) = A_t(m+1) = 0. So A_t is determined by the values A_t(i), 1 <= i <= m, i = t+1 (mod 2), and these are the values of F^t(T) on
the cells j = i. Therefore: F^t(T) = **0** iff A_t = 0; and for two times s, t of the same parity, F^s(T) = F^t(T) iff A_s = A_t.

(b) follows; for q = 1, n + 2 = 2^a and 2^(a-1) - 1 = m. (c) If A_(t+p) = A_t with p >= 1, then A_(t+2p) = A_t and F^(t+2p)(T) = F^t(T). If
F^(t+p)(T) = F^t(T) with p >= 1, then F^(t+2p)(T) = F^t(T) and A_(t+2p) = A_t. (d) is (c) at t = 0. T lies in N, so by Lemma 1(b) every state of the orbit of T does, and Omega is not CB. []

By (a), (b), Lemma R1 and Lemma R2 (so given Lemmas R1, R2, R3): **{{0}, CB} is a closed class of G1 iff n = 2^k - 2.** For n = 2^k - 2 this is Lemma R4. For the other even n it was
computed up to n = 100 with three ring sizes undecided (`PROOF_154.md`, Section 7.1); it is now proved for every even n >= 4.

Two special cases, for orientation; they are not used below and are stated without a written proof (they follow from Theorem 2 with the rows R_s for
s = 2^j and s = 2^j - 1, and they are tested for k = 3, 4, 5 in `test_122_even.py`). If n = 2^k, then F^(m-1)(T) = sigma^m T, so T is periodic with a period
that divides n - 2. If n = 2^k + 2, then F^(m-3)(T) is the complement of sigma^m T, and F^(m-2)(T) = sigma^m F(T): F(T) is periodic, T is not.

## 4. The edges of G1 at {0} and at CB

**Proposition 4. PROVED, n >= 4 even.**
(a) The orbit of a state x ends on CB iff x is not **0** and all ones of x lie on even cells, or all on odd cells. There are 2^(m+1) - 2 such states.
(b) The only edge of G1 out of {0} goes to CB. The edges out of CB go exactly to the rotations of Omega. If n + 2 is a power of two, Omega = {0}; otherwise no
rotation of Omega is {0} or CB. Given Lemmas R1 and R2 and, through Corollary 3(a), Lemma R3.
(c) Let C be a cycle other than {0} and CB. Then C -> CB is an edge of G1 iff C contains a rotation of T. If 4 divides n, the cycles with an edge into CB are
{0} and the rotations of Omega. If n = 2 (mod 4), {0} is the only cycle with an edge into CB. Given Theorem `122:thm:checker` [6.7]
(through Lemma 1(c)), Lemma `lem:edge` [2.3] and, through (b), Lemma R1.

*Proof.* (a) Let S* be the set of the states that are not **0** and have all their ones on one parity class of cells.
"If": let x be in S* with its ones on the class E (the even or the odd cells). A cell of E has two neighbours that carry 0, so its code is 000 or 010 and its
image is 0. A cell i outside E carries 0 and has the image x_(i-1) OR x_(i+1). So F x has its ones exactly on the cells next to a one of x; it lies in S*.
After two steps the ones are the cells i, i - 2, i + 2 for the ones i of x. If x is not the checkerboard state on E, some one i of x has i + 2 or i - 2
outside the ones of x, so F^2 x has more ones than x, on the same class. After finitely many steps the state is a checkerboard state.
"Only if": by induction on the number of steps it suffices to show that F x in S* implies x in S*. Let y = F x be in S*, with its ones on the class E, and
let E' be the other class. Every cell i of E' has (F x)_i = 0, so its code in x is 000, 010 or 111. If some cell i of E' has the code 111, then
x_(i+1) = 1, the cell i + 2 of E' has a code that begins with 1, so its code is 111, and so on around the ring: x = **1** and F x = **0**, which is not in S*.
So every cell of E' has the code 000 or 010, both neighbours of every cell of E' carry 0, and x has no one on E. x is not **0**, because F **0** = **0**.
The number of states: 2 (2^m - 1).

(b) The first sentence is Lemma R1, the second is Lemma R2 with Corollary 3(a). The third is Corollary 3(b) and (d).

(c) By Lemma `lem:edge` [2.3], C -> CB is an edge iff there are a state x of C and a cell j with x + e_j in S* (by (a)). Let x be a state of C. Then x is
periodic, is not **0** and is not a checkerboard state, so x is in N (Lemma 1(c)) and x is not in S* (the orbit of a state of S* ends on CB). Suppose
s = x + e_j is in S*, with its ones on the class E. If j were in E, x = s + e_j would have all its ones on E and would be **0** or in S*. So j is not in E,
and the ones of x are the ones of s and the cell j. A one of s has both neighbours outside E; x has no isolated one, so every one of s is a neighbour of j.
s is not **0**. If s = e_(j-1) + e_(j+1), then x = sigma^j T. Otherwise x consists of two adjacent ones. This case does not occur: the state y of C with
F y = x is periodic and not a checkerboard state, so it is in N, and it is not constant (F **0** = F **1** = **0**), so x = F y has at least three ones
(Section 2). Conversely, if
sigma^j T lies on C, then sigma^j T + e_j = e_(j-1) + e_(j+1) is in S*, and C -> CB is an edge.
A cycle contains a rotation of T iff T is periodic and the cycle is a rotation of the cycle of T, which is Omega. By Corollary 3(d) this happens iff 4
divides n. {0} -> CB is an edge by (b). []

## 5. The codes on Omega

**Proposition 5. PROVED.** Let n >= 8 be even and n + 2 not a power of two. Then the states of Omega contain the codes 000, 001, 011, 100, 101, 110, 111, and
not 010.

*Proof.* The states of Omega are states of the orbit of T. T has no code 010, so no state of its orbit has one (Lemma 1(b)), and 010 does not occur.

*4 divides n.* T lies on Omega (Corollary 3(d)). T has a run of three ones and a run of n - 3 >= 5 zeros, so it contains 000, 001, 011, 111, 110, 100.
F T = e_(-2) + e_(-1) + e_1 + e_2 (Lemma 1(a)) lies on Omega and has the code 101 at the cell 0.

*n = 2 (mod 4).* Then a >= 2 and q >= 3 in n + 2 = 2^a q, and m + 1 = 2^(a-1) q.
First state: t_1 = 2^a - 2. Since t_1 + 1 = 2^a - 1 <= 3 * 2^(a-1) - 1 <= m, the proof of Corollary 3(a) gives A_(t_1)(i) = R_(2^a - 1)(i) for 0 <= i <= m+1, and
R_(2^a - 1)(i) = 1 iff i is odd and |i| <= 2^a - 1, because (1+z)^(2^a - 1) = 1 + z + ... + z^(2^a - 1). t_1 is even. By Theorem 2 an odd cell j carries
A(|j|), which is 1 iff |j| <= 2^a - 1, and an even cell j carries A(|j|+1), which is 1 iff |j| <= 2^a - 2. So F^(t_1)(T) has its ones exactly on the cells
|j| <= 2^a - 1: a run of 2^(a+1) - 1 >= 7 ones, and n - 2^(a+1) + 1 = 2^a (q - 2) - 1 >= 3 zeros. It contains 000, 001, 011, 111, 110, 100. It is periodic,
because t_1 >= 2^(a-1) - 1 (Corollary 3(c)), so it lies on Omega.
Second state: t_2 = 2^(a+1) - 3, which is odd and at least 2^(a-1) - 1; so F^(t_2)(T) lies on Omega. By Theorem 2 its cell 0 carries A(0) = 0 and its cells
1 and -1 carry A(2), with A = A_(t_2) = L^s e_0, s = 2^(a+1) - 2. On Z, (1+z)^s = ((1+z)^(2^a - 1))^2 = 1 + z^2 + z^4 + ... + z^s, so R_s(x) = 1 iff
|x| <= s and (s+x)/2 is even, that is (s = 2 mod 4), iff |x| <= s and x = 2 (mod 4). Folding mod n + 2: A(2) is the sum of R_s(2 + k(n+2)) over k. For
k = 0 the term is R_s(2) = 1. For k != 0, |2 + k(n+2)| >= n = 2^a q - 2 >= 3 * 2^a - 2 > s, and the term is 0. So A(2) = 1, and F^(t_2)(T) has the code 101
at the cell 0. []

## 6. k* and the checkerboard

**Theorem 6. PROVED.** Let n >= 8 be even and n + 2 not a power of two. Then k* = 0 iff CB is noise-selected. If CB is not selected, k* = 1.
Given Lemmas `lem:kzero` [2.2], `lem:closure` [2.6], Corollary `122:cor:k` [6.8](ii), Theorem `122:thm:kst` [6.10](a), and, through Proposition 4(b),
Lemmas R2 and R3.

*Proof.* If k* = 0, CB is selected (Corollary `122:cor:k` [6.8](ii)). Let CB be selected. CB -> Omega is an edge of G1 (Proposition 4(b); Omega is not CB), so
Omega is selected (Lemma `lem:closure` [2.6]). The states of CB contain 010, those of Omega the seven other codes (Proposition 5). By Lemma `lem:kzero` [2.2],
k_v = 0 for every code v. If CB is not selected, k_010 = 1 (Corollary `122:cor:k` [6.8](ii)) and k_v <= 1 for every v. []

For n = 2^k - 2 the proof does not apply, because Omega = {0} there. At n = 6, 14, 30 the cycle CB is selected and k* = 1 (COMPUTED), so the statement fails
at these three n. For n = 2^k - 2 with k >= 6 it is OPEN whether CB can be selected with k* = 0: that would need a second selected closed class whose states
contain 001, 011, 100, 110, 111, and nothing proved here excludes it. It is excluded if H(n) of Section 7 holds (Theorem 7(e)).

**Theorem 7. PROVED.** Let n >= 8 be even.
(a) If 4 divides n: {0}, CB and all rotations of Omega lie in one strongly connected component of G1. Every rotation of Omega has an edge into {0} and an edge
into CB.
(b) If n = 2 (mod 4): a closed class of G1 contains CB iff it contains {0}.
(c) {0} is noise-selected iff CB is noise-selected.
(d) Source criterion. If n = 2 (mod 4), n + 2 is not a power of two, and no cycle other than {0} has an edge of G1 into {0}, then neither {0} nor CB lies in a
closed class of G1; they are not selected, k_010 = 1 and k* = 1.
(e) Path criterion. If every cycle has a directed path of G1 to {0}, then G1 has exactly one closed class K; K is the set of selected cycles and contains {0}
and CB. If n + 2 is not a power of two, k* = 0. If n + 2 is a power of two, K = {{0}, CB} and k* = 1.
Given Lemmas `lem:kzero` [2.2], `lem:edge` [2.3], `lem:closure` [2.6], `lem:inclosed` [2.7], Theorem `thm:A` [2.8], Theorem `122:thm:checker` [6.7] (through
Proposition 4(c), in (a) to (d), and through Lemma 1(c) in (a)), Corollary `122:cor:k` [6.8](ii), Theorem `122:thm:kst` [6.10](a), and Lemmas R1, R2, R3 (through Proposition 4(b)) and R4
(in (b) and (e)) of `PROOF_154.md`.

*Proof.* (a) Edges: {0} -> CB and CB -> sigma^b Omega for every b (Proposition 4(b)); sigma^b Omega -> CB (Proposition 4(c): sigma^b T lies on
sigma^b Omega). It remains to find an edge sigma^b Omega -> {0}. sigma^b T is periodic and lies on sigma^b Omega; let y be the state of this cycle with
F y = sigma^b T. y is periodic and not a checkerboard state, so y is in N, and F y has its ones exactly on the cells b-1, b, b+1. By Section 2,
y = **1** + e_b. Then y + e_b = **1** and F **1** = **0**: the orbit of y + e_b ends on {0}, and sigma^b Omega -> {0} is an edge (Lemma `lem:edge` [2.3]; Omega
is not {0}, since n + 2 = 2 (mod 4) is not a power of two).

(b) If n + 2 is a power of two, {{0}, CB} is a closed class (Lemma R4), and closed classes are disjoint. Let n + 2 not be a power of two. If a closed class K
contains {0}, it contains CB, because {0} -> CB is an edge. Let K contain CB. Then K contains Omega (edge CB -> Omega), and since K is strongly connected
there is a directed path in K from Omega to CB. Its last edge enters CB from a cycle with an edge into CB; by Proposition 4(c) this cycle is {0}. So {0} is in K.

(c) If {0} is selected, so is CB (Lemma `lem:closure` [2.6]). Let CB be selected. If 4 divides n, apply Lemma `lem:closure` [2.6] along the edges
CB -> Omega -> {0} of (a). If n = 2 (mod 4), CB lies in a closed class K that consists of selected cycles (Theorem `thm:A` [2.8]), and {0} is in K by (b).

(d) Suppose {0} lies in a closed class K. Then CB and Omega are in K, and there is a directed path in K from Omega to {0}; Omega is not {0}
(Proposition 4(b)), so the last edge of the path enters {0} from another cycle, against the hypothesis. So {0} lies in no closed class, and by (b) neither
does CB. By Lemma `lem:inclosed` [2.7] they are not selected. Theorem 6 gives k* = 1 and k_010 = 1.

(e) Let K' be a closed class and C a cycle of K'. The path from C to {0} stays in K', so {0} is in K'. Closed classes are disjoint, so there is exactly one,
K, and it is the set of selected cycles (Theorem `thm:A` [2.8]). CB is in K because {0} -> CB is an edge. If n + 2 is not a power of two, k* = 0 by
Theorem 6. If n + 2 is a power of two, {{0}, CB} is a closed class (Lemma R4), so K = {{0}, CB}; its states contain only the codes 000, 010 and 101, so
k* >= 1 (Lemma `lem:kzero` [2.2]) and k* = 1 (Theorem `122:thm:kst` [6.10](a)). []

Remarks.
1. By Theorem 6 and Theorem 7(c): for even n >= 8 with n + 2 not a power of two, k* = 0 iff {0} is selected iff CB is selected.
2. For n divisible by 4 the hypothesis of (d) never holds (by (a)); what is missing for k* = 0 is that the strongly connected component of (a) is selected.
3. The condition of the paper, "for k* = 0 it is necessary that CB is selected", is therefore also sufficient if n >= 8 is not of the form 2^k - 2
   (PROVED). At n = 14 and 30 it is not sufficient (COMPUTED). For n = 2^k - 2 with k >= 6 this is OPEN.

The hypothesis of Theorem 7(d) can hold only for n = 2 (mod 8). This needs the states all of whose runs are even.

**Lemma 8 (even runs). PROVED, n = 2m >= 4 even.** For y in {0,1}^(Z/m) let D(y) be the state on n cells with D(y)_(2i) = D(y)_(2i+1) = y_i, and let
(Lambda y)_i = y_i + y_(i+1). Then F(D(y)) = sigma D(Lambda y), and F^t(D(y)) = sigma^t D(Lambda^t y) for every t >= 0. If m is odd and y has an even number
of ones, D(y) is periodic.

*Proof.* The cell 2i of D(y) has the code (y_(i-1), y_i, y_i), with image y_(i-1) + y_i, and the cell 2i+1 has the code (y_i, y_i, y_(i+1)), with image
y_i + y_(i+1) (f(u,v,v) = u + v and f(v,v,w) = v + w). So F(D(y)) carries the value (Lambda y)_i on the cells 2i+1 and 2i+2; this is the state
sigma D(Lambda y). F commutes with sigma, which gives the formula for F^t. Lambda is linear over GF(2) with kernel {**0**, **1**}, and every Lambda y has an even
number of ones; so the image of Lambda is the set E of the 2^(m-1) vectors with an even number of ones. If m is odd, **1** is not in E, so Lambda is
injective on E and maps E onto E. Then for y in E there is p >= 1 with Lambda^p y = y, and F^(pn)(D(y)) = sigma^(pn) D(Lambda^(pn) y) = D(y). []

**Proposition 9. PROVED, given Lemma `lem:edge` [2.3].** Let n = 8k + 6 with k >= 0. Let x be the state 00 (1111 0000)^k 1111, written from the cell 0 to the cell n - 1, and b = x + e_2.
Then x is periodic, x is neither **0** nor a checkerboard state, F^2(b) = **1** and F^3(b) = **0**. So the cycle of x is a cycle other than {0} and CB with an
edge of G1 into {0}.

*Proof.* x = D(y) with y = 0 (1 1 0 0)^k 1 1, a word of m = 4k + 3 letters with 2k + 2 ones. m is odd and 2k + 2 is even, so x is periodic (Lemma 8).
The cell 2 of x carries a one. b is the state 000 111 followed, if k >= 1, by 0000 (1111 0000)^(k-1) 1111; the cell n - 1 carries a one, so the runs of b
are a run of three zeros, a run of three ones and, if k >= 1, 2k runs of length 4. b has no isolated one. By Lemma 1(a), F b has its ones on the first and
the last cell of every run of b: a run of length 3 becomes 101, a run of length 4 becomes 1001. So the ones of F b come in pairs (the last cell of a run and
the first cell of the next), separated by one or two zeros. F b has no isolated one, and no cell of F b has the same value as both its neighbours. By
Lemma 1(a), F^2(b) = **1**, and F **1** = **0**. The orbit of b = x + e_2 ends on {0}; with Lemma `lem:edge` [2.3] this is an edge from the cycle of x into {0}. []

**Corollary 10. PROVED, given what Theorem 7(a) and Proposition 9 use.** Let n >= 8 be even. If no cycle other than {0} has an edge of G1 into {0}, then n = 2 (mod 8).

*Proof.* If 4 divides n, the rotations of Omega have such an edge (Theorem 7(a)). If n = 6 (mod 8), Proposition 9 gives one. []

## 7. The three statements of the task

Two properties of the one-flip graph are used as names in this section:

* **H(n)**: every cycle has a directed path of G1 to {0}.
* **Z(n)**: no cycle other than {0} has an edge of G1 into {0}.

They exclude each other (for n >= 6 the cycle CB exists), and by Theorem 7: H(n) implies that {0} and CB are selected, and k* = 0 unless n = 2^k - 2
(then k* = 1 with {0} and CB the only selected cycles); for n = 2 (mod 4) with n + 2 not a power of two, Z(n) implies that CB is not selected and k* = 1.
Z(n) is impossible if 4 divides n (Theorem 7(a)), if n = 6 (mod 8) (Proposition 9), and in particular if n = 2^k - 2 (there CB -> {0} is an edge as well).

### 7.1 The statements against the stored outputs, n <= 30

**COMPUTED** (stored files `proofs_open_c/out/g1/g1_122_N.txt` and `proofs_open_c/out/summary_g1.md`, even N = 4..30, read again; recomputed with the
program of this folder, `out/compare_g1.txt`: all numbers agree). At every even n from 4 to 30 the graph G1 has exactly one closed class K. K = {{0}, CB} at
n = 6, 14, 30. K contains neither {0} nor CB at n = 10, 18, and misses only the code 010. K contains {0} and CB and all eight codes at n = 8, 12, 16, 20, 22,
24, 26, 28. At n = 4, K is the set of all four cycles and misses 001 and 100. So the statements (a), (b), (c) of the task hold for the even n from 6 to 30.

The stored summaries do not show the following, which the graphs do (columns "in-degree of {0}" and "cycles with a path to {0}" of the table in 7.2): at
n = 6, 14, 30 every cycle other than {0} has an edge into {0}, not only a path; at n = 10, 18 the property Z(n) holds; at every other even n <= 30 the
property H(n) holds.

### 7.2 Beyond n = 30: the one-flip graph for even n up to 44

**COMPUTED**, even n = 4..44, by `scripts/q122.c` (method and checks in Section 8); "k*" is derived with Theorem `thm:A` [2.8], Lemma `lem:kzero` [2.2] and, for k* = 1, in addition Theorem `122:thm:kst` [6.10](a), and the edges of G1 are given Lemma `lem:edge` [2.3]; the list of cycles is complete given Theorem `122:thm:checker` [6.7].
The last two columns are two descriptions of the set of the n with k* = 1 that fit the range up to n = 30.

| n | cycles | closed classes | size of K | {0} in K | CB in K | in-degree of {0} | cycles with a path to {0} | in-degree of CB | codes missing on K | k* | n = 2^k +- 2 or n = 4 | n/2 binary palindrome |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 4 | 1 | 4 | yes | yes | 2 | 4 | 3 | 001, 100 | 1 | yes | no |
| 6 | 5 | 1 | 2 | yes | yes | 4 | 5 | 1 | 001, 011, 100, 110, 111 | 1 | yes | yes |
| 8 | 8 | 1 | 8 | yes | yes | 4 | 8 | 5 | none | 0 | no | no |
| 10 | 27 | 1 | 25 | no | no | 0 | 1 | 1 | 010 | 1 | yes | yes |
| 12 | 21 | 1 | 19 | yes | yes | 10 | 21 | 7 | none | 0 | no | no |
| 14 | 46 | 1 | 2 | yes | yes | 45 | 46 | 1 | 001, 011, 100, 110, 111 | 1 | yes | yes |
| 16 | 80 | 1 | 38 | yes | yes | 76 | 80 | 9 | none | 0 | no | no |
| 18 | 167 | 1 | 99 | no | no | 0 | 1 | 1 | 010 | 1 | yes | yes |
| 20 | 289 | 1 | 287 | yes | yes | 10 | 289 | 11 | none | 0 | no | no |
| 22 | 466 | 1 | 365 | yes | yes | 11 | 466 | 1 | none | 0 | no | no |
| 24 | 641 | 1 | 132 | yes | yes | 12 | 641 | 13 | none | 0 | no | no |
| 26 | 1506 | 1 | 1363 | yes | yes | 338 | 1506 | 1 | none | 0 | no | no |
| 28 | 3682 | 1 | 2371 | yes | yes | 3369 | 3682 | 15 | none | 0 | no | no |
| 30 | 5198 | 1 | 2 | yes | yes | 5197 | 5198 | 1 | 001, 011, 100, 110, 111 | 1 | yes | yes |
| 32 | 17186 | 1 | 14892 | yes | yes | 17110 | 17186 | 17 | none | 0 | no | no |
| 34 | 25724 | 1 | 17866 | no | no | 0 | 1 | 1 | 010 | 1 | yes | yes |
| 36 | 22303 | 1 | 10461 | yes | yes | 18 | 22303 | 19 | none | 0 | no | no |
| 38 | 44056 | 1 | 21997 | yes | yes | 19 | 44056 | 1 | none | 0 | no | no |
| 40 | 58331 | 1 | 18695 | yes | yes | 20 | 58331 | 21 | none | 0 | no | no |
| 42 | 111193 | 1 | 32380 | no | no | 0 | 1 | 1 | 010 | 1 | no | yes |
| 44 | 210768 | 1 | 92217 | yes | yes | 22 | 210768 | 23 | none | 0 | no | no |

k* = 1 at n = 4, 6, 10, 14, 18, 30, 34, 42 (even n = 4..44).

At n = 32 and n = 34, the first ring sizes outside the range in which the pattern was found, it holds: k* = 0 at n = 32, and at n = 34 = 2^5 + 2 the cycle CB
is not selected and k* = 1. It holds at n = 36, 38, 40, 44. **It fails at n = 42**: the closed class has 32380 of the 111193 cycles, it contains neither {0} nor
CB, the code 010 is missing on it, and k* = 1; no cycle has an edge into {0} (Z(42)), and {0} is the only cycle with an edge into CB. The number 42 is not of
the form 2^k ± 2.

At n = 42 the result does not rest on `q122` alone. The program `scripts/basinz122.c` enumerates the basin of the zero state backwards (32500492 states in
774615 rotation classes at n = 42) and tests the single flips of every state of it, except the flips with a code 010 and the flips that give a checkerboard state; no tested flip is a
periodic state. With Lemma `lem:edge` [2.3], Theorem `122:thm:checker` [6.7], Proposition 4(b) and Theorem 7(d) this gives k* = 1 at n = 42 without the enumeration of the cycles. The program `scripts/basin122.c`, which goes through all states of the basin of {0} and CB
without the reduction by rotations (36694794 states, of which 4194302 = 2^22 - 2 in the basin of CB), finds the same (`out/basin122_42.txt`). The verification computed the whole one-flip graph at n = 42 with a program of its own and found the same
numbers: 111193 cycles, one closed class of 32380 cycles, without {0}, without CB and without the code 010 (`VERIFICATION_122_even.md`, Section 4).

### 7.3 The property Z(n) for n = 2 (mod 4) up to n = 66

**COMPUTED** by `scripts/basinz122.c`: the basin of the zero state, one representative per rotation class, the single flips of every representative tested
for being a periodic state other than **0** and the checkerboard states (which flips are not tested is said below). "No cycle other than {0} has an edge into {0}" is the property Z(n); it is decided
only by a complete enumeration (column "stopped at the first hit" = no). For the even n <= 44 the verdicts agree with the column "in-degree of {0}" of the
table in 7.2.

What the program does not test (finding V3 of the verification): the flips that contain the code 010, which are not periodic by Theorem `122:thm:checker`
[6.7] unless they are checkerboard states, and the flips that give a checkerboard state. So its verdict concerns the cycles other than {0} and CB, given
Theorem `122:thm:checker`. That CB has no edge into {0} is Proposition 4(b), which applies at every n = 2 (mod 8) (n + 2 is not a power of two); with it
the verdict is Z(n). At n = 6, 14, 30, 62 a skipped flip is the edge CB -> {0}; there the program finds other edges into {0}. For n = 64 (row added on
23 December after the reports) the edge exists by Theorem 7(a), as for every multiple of 4.

| n | n mod 8 | rotation classes visited | states in them | stopped at the first hit | verdict |
|---|---|---|---|---|---|
| 4 | 4 | 2 | 2 | yes | an edge into {0} exists |
| 6 | 6 | 5 | 14 | yes | an edge into {0} exists |
| 8 | 0 | 2 | 2 | yes | an edge into {0} exists |
| 10 | 2 | 6 | 42 | no | no cycle other than {0} has an edge into {0} |
| 12 | 4 | 2 | 2 | yes | an edge into {0} exists |
| 14 | 6 | 6 | 37 | yes | an edge into {0} exists |
| 16 | 0 | 2 | 2 | yes | an edge into {0} exists |
| 18 | 2 | 39 | 569 | no | no cycle other than {0} has an edge into {0} |
| 20 | 4 | 2 | 2 | yes | an edge into {0} exists |
| 22 | 6 | 200 | 4347 | yes | an edge into {0} exists |
| 24 | 0 | 2 | 2 | yes | an edge into {0} exists |
| 26 | 2 | 439 | 11234 | yes | an edge into {0} exists |
| 28 | 4 | 2 | 2 | yes | an edge into {0} exists |
| 30 | 6 | 10 | 137 | yes | an edge into {0} exists |
| 32 | 0 | 2 | 2 | yes | an edge into {0} exists |
| 34 | 2 | 9909 | 336568 | no | no cycle other than {0} has an edge into {0} |
| 36 | 4 | 2 | 2 | yes | an edge into {0} exists |
| 38 | 6 | 3752 | 142483 | yes | an edge into {0} exists |
| 40 | 0 | 2 | 2 | yes | an edge into {0} exists |
| 42 | 2 | 774615 | 32500492 | no | no cycle other than {0} has an edge into {0} |
| 44 | 4 | 2 | 2 | yes | an edge into {0} exists |
| 46 | 6 | 1157496 | 53242771 | yes | an edge into {0} exists |
| 48 | 0 | 2 | 2 | yes | an edge into {0} exists |
| 50 | 2 | 1045274 | 52250392 | no | no cycle other than {0} has an edge into {0} |
| 52 | 4 | 2 | 2 | yes | an edge into {0} exists |
| 54 | 6 | 6740070 | 363943847 | yes | an edge into {0} exists |
| 56 | 0 | 2 | 2 | yes | an edge into {0} exists |
| 58 | 2 | 11689933 | 678016000 | yes | an edge into {0} exists |
| 60 | 4 | 2 | 2 | yes | an edge into {0} exists |
| 62 | 6 | 18 | 529 | yes | an edge into {0} exists |
| 64 | 0 | 2 | 2 | yes | an edge into {0} exists |
| 66 | 2 | 201617175 | 13306501752 | no | no cycle other than {0} has an edge into {0} |
| 74 | 2 | - | - | - | not decided (time limit) |

So Z(n) holds at n = 10, 18, 34, 42, 50, 66. With Theorem 7(d): **k* = 1 at n = 50** and at n = 66 (COMPUTED by `basinz122`, given Lemma `lem:edge` [2.3], Theorem `122:thm:checker` [6.7], Proposition 4(b) and Theorem 7(d)). The number 50 is not of the form 2^k ± 2, and
50/2 = 25 = 11001 in binary is not a palindrome. At n = 50 the program `basin122`, which goes through the basins of {0} and CB without the reduction by
rotations (119359254 states, 5967962700 single flips), finds the same: no tested single flip is a periodic state outside {0} and CB (`out/basin122_50.txt`; the flips with a code 010 are not tested).
The verification and the second reading repeated the backward search at n = 42, 50 and 66 with programs of their own: the same numbers of rotation classes
and of states, and no periodic state next to the basin. The verification's program counts a checkerboard state next to the basin as a hit, and at n = 34, 42
and 50 it tests every flip by its orbit; so at these n the verdict depends neither on Theorem `122:thm:checker` nor on Proposition 4(b). At n = 66 the flips
with 010 were skipped in the author's program and in the verification's.
The complete enumeration at n = 66 took seven minutes. At n = 74 the run reached its time limit of 1300 seconds; until then no periodic state next to the
basin had been found (a hit would have ended the run), and nothing is decided there. The verification made an attempt of its own at n = 74: its search ran
for 1750 seconds, its time limit, without a hit and without reaching the end of the basin; nothing is decided at n = 74. Larger ring sizes were not run.
The run times named in this document are wall-clock times of the night; they are in no stored output.

### 7.4 What this means for (a), (b), (c)

* (c) "every other even n >= 8: CB is selected and k* = 0" is **false**: at n = 42 and at n = 50, CB is not selected and k* = 1 (COMPUTED: C1 at n = 42, C2 with Theorem 7(d) at n = 42 and 50, under the conditions named in Section 0). It holds at
  n = 8, 12, 16, 20, 22, 24, 26, 28, 32, 36, 38, 40, 44 (COMPUTED).
* (b) "n = 2^k + 2: CB is not selected" holds at n = 10, 18, 34 (COMPUTED, C1) and at n = 66 = 2^6 + 2 (COMPUTED, C2 with Theorem 7(d): Z(66) holds, so k* = 1). For k >= 7 it is **OPEN**. It is reduced to Z(n) (Theorem 7(d)); and by Theorem 6
  and Theorem 7(c), at these n: k* = 1 iff CB is not selected iff {0} is not selected. Proved for every n = 2^k + 2, k >= 3: T is not periodic, the only edge into
  CB comes from {0}, and Omega is the cycle of F(T) (Corollary 3, Proposition 4).
* (a) "n = 2^k - 2: {{0}, CB} is the only closed class" holds at n = 6, 14, 30 (COMPUTED, known). For k >= 6 it is **OPEN**. It follows from H(n)
  (Theorem 7(e)). **SAMPLED** at n = 62: of 2000 random states, 1623 end on {0}; the others end on 341 rotation classes of cycles, and each of these has a state with a single flip whose orbit reaches **0** (so each has an edge into {0}).
* The behaviour that the task expected only at n = 2^k + 2 (the pair {0}, CB is left by the edge CB -> Omega and never entered again) is the behaviour at every
  ring size with Z(n). In the computed range these are n = 10, 18, 34, 42, 50, 66.

### 7.5 Other descriptions of the data

**OPEN**: for which even n the property Z(n) holds. What the computed range shows:

* The description "k* = 1 iff n/2 is a palindrome in binary" fits every even n from 6 to 42 (last column of the table in 7.2; 21 = 10101). It predicts k* = 0 at
  n = 50, which is false.
* Z(n) can hold only for n = 2 (mod 8) (PROVED, Corollary 10). It holds at n = 10, 18, 34, 42, 50, 66. Among the n = 2 (mod 8) up to 66 it fails at n = 26 and at n = 58; these are the two n
  in the range with n + 6 a power of two, apart from n = 10, which has n + 6 = 16 and satisfies Z(10). At n = 26 the graph is known and k* = 0; at n = 58 only the
  existence of an edge into {0} is computed.
* A description that fits these verdicts: Z(n) holds iff n = 2 (mod 8) and (n = 10 or n + 6 is not a power of two). It rests on 8 ring sizes with
  n = 2 (mod 8) and is a fit, not a conjecture with a proof idea behind it. Section 9 names the mechanism that the fit would point at.

**CONJECTURED** (dichotomy): for every even n >= 8, H(n) or Z(n) holds. COMPUTED for even n = 4..44 (C1, under its conditions; table in 7.2: the column "cycles with a path to
{0}" equals the number of cycles or is 1, and it is 1 exactly where the in-degree of {0} is 0). If the dichotomy holds, then for every even n >= 8:
k* = 1 iff Z(n) holds or n = 2^k - 2; and k* = 0 for every n divisible by 4.

### 7.6 What the item "Class 122" of the paper could say now

Not a change to the paper; a list for whoever edits it, each point with its status here.

* "For this it is necessary that CB is selected ... so the condition is not sufficient": for even n >= 8 not of the form 2^k - 2 the condition is sufficient
  (PROVED, Theorem 6); at n = 14 and 30 it is not (COMPUTED); for n = 2^k - 2 with k >= 6 this is OPEN. For every even n >= 8, CB is selected iff {0} is (PROVED, Theorem 7(c)).
* "{{0}, CB} is a closed class of G1 exactly at n = 2^k - 2" is PROVED for every even n >= 4 (Corollary 3(a), (b) with Lemmas R1, R2, R3; for n = 2^k - 2 it is Lemma R4); before, the "only if" part was computed.
* The computed range for even n is now 4..44 for the one-flip graph, with k* = 1 at n = 4, 6, 10, 14, 18, 30, 34, 42 and k* = 0 at the other n; in addition k* = 1 at n = 50 and at n = 66
  (COMPUTED by `basinz122`, given Lemma `lem:edge` [2.3], Theorem `122:thm:checker` [6.7], Proposition 4(b) and Theorem 7(d)).
* "In this range k* = 1 exactly at n = 4 and at the n of the form 2^k ± 2" is true for the range up to 30 and must not be read as a rule: it fails at n = 42.

## 8. Computations

All programs are in `scripts/`, all outputs in `out/`; `run_all.sh` writes them again. Conventions as in `proofs_open_c/scripts/g1ring.c`: the cell i is the
bit i of the state word, (F x)_i = f(x_(i-1), x_i, x_(i+1)), the code v = 4a + 2b + c. The programs compute single flips of periodic states and the cycles
on which their orbits end; that these are the edges of G1 is Lemma `lem:edge` [2.3].

| program | what it does | range | output |
|---|---|---|---|
| `q122.c` | cycles, one-flip graph G1, strongly connected components, closed classes, codes; edges and paths into {0} and CB | even n = 4..44 | `q122_N.txt`, `q122_N.classes.txt` (one line per rotation class of cycles), `q122_N.witness.txt` (edges into {0} and CB) |
| `make_summary.py` | the table of Section 7.2 from these outputs | | `summary_122_even.md` |
| `compare_g1.py` | `q122` against the stored outputs of the enumeration of all 2^n states | n = 3..30, odd n included | `compare_g1.txt` |
| `basin122.c` | all states whose orbit ends on {0} or CB, backwards from **0**, c_odd, c_even; every single flip without a code 010 tested for a periodic state outside these three | even n = 4..26 and n = 34, 42, 50 | `basin122_N.txt` |
| `basinz122.c` | the basin of **0** with one representative per rotation class; every single flip tested, except those with a code 010 and those that give a checkerboard state; optional stop at the first hit | even n = 4..64, and n = 66, 74; without the stop for even n = 4..26 | `basinz122_N.txt`, `basinzfull122_N.txt` (without the stop), `basin_table.md` (by `make_tables.py`) |
| `ttest122.c` | Theorem 2 for t <= 8n, Corollary 3(a), Lemma R3, the transient and the period of the orbit of T, the codes of Proposition 5 | even n = 4..122 | `ttest122.txt` |
| `sample122.c` | cycles reached from random states, and single flips of their states that lead to **1** | n = 62, 2000 random states | `sample122_62.txt` |
| `kinks122.py` | Lemma 1 and Lemma 11 on every state without 010; states by number of odd runs and fate | even n = 4..18 | `kinks122.txt` |
| `kappa_cycles.py` | the cycles of the stored graphs by their number of odd runs | even n = 4..44 | `kappa_cycles.txt` |
| `mutate_doc.py` | a trial of the tests that read this document: every number of the phrases they compare is raised by one in a copy in memory, and the five tests are run on the copy | this document | `mutate_doc.txt` |

**How `q122` finds every cycle without an array over all states.** By Theorem `122:thm:checker` [6.7] every periodic state other than c_odd and c_even has no
code 010. The program enumerates, for every rotation class of states without 010, its numerically smallest state x (a depth-first search over the bits with the
condition "no 010", then a test for the smallest rotation), follows the orbit of x to its cycle, and stores the cycle and all its rotations in a hash table
(state -> cycle). If y is a periodic state without 010, its smallest rotation x = sigma^a y is enumerated and is periodic, so the cycle of x and all its
rotations, among them the cycle of y, are stored. CB is added for even n. The memory is that of the periodic states (5163517 at n = 42), not 2^n.
With the option D = 32 the search starts from the smallest rotation of F^32(x) and only if that state was not met before; this finds the same cycles (if x is
periodic, F^32(x) lies on the cycle of x) and makes n = 40, 42 and 44 feasible (n = 42 took four minutes, n = 44 fourteen, on the shared machine). For the edges, the orbit of y + e_j is followed for one cycle of every rotation
class, every state y of it and every cell j, until it meets a state of the table; the edges out of the rotated cycles are the rotated edges.

**Checks of `q122`.**
1. For n = 3..30 (28 ring sizes, both variants D = 0 and D = 32) the numbers of cycles, periodic states, edges, strongly connected components and closed classes
   and the size and codes of every closed class equal those of `proofs_open_c/out/g1/g1_122_N.txt`, which come from an enumeration of all 2^n states
   (`out/compare_g1.txt`, last line "all agree: yes").
2. An internal test at every n: the orbit of every single flip of every periodic state must end on a state of the table; otherwise the program stops with an
   error. It did not.
3. For every even n <= 44 the verdict of `basinz122` (a backward search that does not use the list of cycles) agrees with the in-degree of {0} in the graph
   (`test_122_even.py`).
4. Proposition 4(c), Theorem 6 and Theorem 7(b), (c) hold in every stored graph: the in-degree of CB is 1 for n = 2 (mod 4) and 1 plus the number of
   rotations of Omega for 4 | n; {0} is in the closed class iff CB is; all eight codes occur on the closed class iff CB is in it (n >= 8, n + 2 not a power of two).

**The text of `q122.c` and its outputs** (finding V6 of the verification). The stored outputs were written between 01:43 and 02:17; the program text was
changed once more at 02:19, in two comment lines of its header (the description of the witness file, and 12 instead of 16 bytes per slot). With the final
text the author reproduced the summary at n = 20 and all three output files at n = 8, 16, 30, 32, and the verification reproduced the three output files at
every even n from 4 to 42, byte for byte (`VERIFICATION_122_even.md`, V6). n = 44 was not run again with the final text; the verification's own program
gives the same numbers there.

**Checks of the basin programs.** `basin122` (all states of the basin, no reduction by rotation) and `basinz122` (rotation classes) give the same number of
states in the basin of **0** at n = 10, 18, 34, 42, 50, where both run to the end (stored outputs; tested in `test_122_even.py`). For n = 6, 8, 10, 12, 14 both
are tested against a brute-force enumeration of all states in `test_122_even.py`. For every even n = 4..26 the runs of `basinz122` without the stop are now stored (`out/basinzfull122_N.txt`, added after the verification, finding V7) and give the same number of states as `basin122` (`test_whole_basins_of_both_programs`). `basin122` finds 2^(m+1) - 2 states in the basin of CB at every n it was run on (Proposition 4(a)). Both programs use Theorem `122:thm:checker` [6.7] to skip flips that contain 010, and both skip the flips that give a checkerboard state; what follows for
the computed statement is said in Section 7.3. `test_basin_programs_small` counts, from all states for n = 6, 8, 10, 12, 14, the single flips of the two
checkerboard states that lie in the basin of **0**: there are some exactly if n + 2 is a power of two (n = 6, 14), as Proposition 4(b) says.

**Scratch files.** All stored outputs were written into `out/` by binaries that `run_all.sh` (or, for the last jobs, the same commands typed by hand) built
in a private temporary directory; only `basin122_50.txt` was written to `/tmp` first and copied after its content had been compared with the values printed
at the end of the run, and the empty file `basinz122_74.txt` was created by hand after the run at n = 74, whose output went to `/tmp`, had reached its
time limit. Before these runs, during the exploration, this session wrote and printed scratch files `/tmp/cls_N.txt` (N = 6, 12, 14, 16, 20, 22,
24, 26), `/tmp/wit_N.txt` and `/tmp/qq_N.txt` (N = 12, 16, 20, 22, 24, 26). Another session of the night used the names `/tmp/cls_N.txt` and
`/tmp/edg_N.txt` for N = 7, 8, 15, 16, 29, 30, 31, 32 and deleted them at its end. No stored output and no number of this document was computed through a
file with one of these names; the file `/tmp/cls_16.txt` of this session (written at 01:08) was not read again and is gone. Checked after the
coordinator's notice: the graphs at n = 8, 16, 30, 32 were computed again with the binary and all scratch files inside this folder, and the three output
files of each (summary, classes, witnesses) are identical byte for byte to the stored ones; the stored summaries at n = 8, 16, 30 agree with
`proofs_open_c/out/g1/g1_122_N.txt` (there is no such file for n = 32). The document was assembled from a template kept outside the repository; after the
last assembly it was compared line by line with the version before it. The changes of Sections 11 and 12 were made in the document itself. The outputs added on 23 December after the two reports (`basinz122_64.txt`, `basinzfull122_N.txt`) were written into `out/` by a binary built from the stored text in another private temporary directory.

**`ttest122.txt`** (even n = 4..122): Theorem 2 holds for t = 0..8n at every n; F^(m-1)(D_n) = F^(m-1)(T) and the formula of Lemma R3 hold at every n; where
the cycle of the orbit of T was found within 2^24 steps (56 of the 60 ring sizes; not at n = 92, 104, 116, 120), the number of steps before the orbit is periodic equals 2^(a-1) - 1, and the
orbit reaches **0** exactly for n + 2 a power of two; the states F^t(T) with 2^(a-1) - 1 <= t <= 2^(a-1) - 1 + 8n contain the seven codes other than 010 at
every n >= 8 with n + 2 not a power of two; the code 101 stands at the cell 0 at the time t_2 of Proposition 5 at every n = 2 (mod 4) of that kind.

**`sample122_62.txt`**: 2000 pseudo-random states at n = 62 (seed 1). 1623 orbits end on {0}. The other orbits end on 341 rotation classes of cycles (largest period met: 13454). For 341 of them a state of the cycle and a cell were found whose flip leads to **1** within 64 n steps; for 0 none was found. The classes have 0, 4 or 6 runs of odd length (116, 218 and 7 classes). This is a sample: a cycle with a small basin is unlikely to be met, and the sample says nothing about cycles that were not met. The program names a cycle by the smallest rotation over at most 4096 of its states, so a
rotation class of a longer cycle could be counted twice; the verification counted the classes of this sample exactly and found 341 as well (finding V8).

**What the tests read** (finding V9 of the verification; rewritten after the check of the changes, findings D1 and D6). `test_122_even.py` has 20 tests.
Ten of them test statements from the rule or run the C programs on small rings (one of them, `test_q122_against_stored_graphs`, against the stored graphs of
`proofs_open_c/`); they do not open the document. Five read stored outputs and not the document: `test_stored_graphs_and_statements`,
`test_stored_basin_outputs_agree_with_graphs`, `test_ttest_output`, `test_whole_basins_of_both_programs`, `test_corollary13_against_stored_cycles`. In these
five the expected values are either other stored files (`out/q122_N.txt` against the all-state outputs `proofs_open_c/out/g1/g1_122_N.txt` for n <= 30; the
verdicts of `out/basinz122_N.txt` against the in-degree of {0} in `out/q122_N.txt`; `out/basin122_N.txt` against `out/basinzfull122_N.txt`) or statements
of this document written into the test as constants and formulas (for instance the codes of Proposition 5, the closed class of size 2 at n = 2^k - 2, the
in-degree of CB of Proposition 4(c), n + kappa not a power of two).
Five tests open the document, through one function `document()`. `test_tables_of_the_document`: every row of the table of Section 7.2 against
`out/summary_122_even.md`, which `make_summary.py` writes from `out/q122_N.txt`, and every row of the table of Section 7.3 against `out/basin_table.md` and
against `make_tables.py` run on `out/basinz122_N.txt`. `test_numbers_of_the_document`: the lines of `out/kinks122.txt` and `out/kappa_cycles.txt`; from
`out/sample122_62.txt` the first sentences of the paragraph on the sample above (the numbers of start states, of orbits that end on {0}, of rotation
classes, the largest period, the number of classes with an edge) and the sentence on the sample in row (a) of Section 0 and in Section 7.4; from
`out/ttest122.txt` the parenthesis above with the number of ring sizes at which the cycle of T was found and the list of the others.
`test_prose_numbers_at_42` and `test_prose_numbers_at_50`: the numbers of the sentences on n = 42 and n = 50 in Sections 7.2, 7.3 and 8, from
`out/q122_42.txt`, `out/basinz122_42.txt`, `out/basin122_42.txt`, `out/basin122_50.txt`; the exponents of 2 in them are constants of the tests.
`test_lists_in_prose`: the list of the n with k* = 1 in row C1 from the last lines of `out/summary_122_even.md`; the list of the n with Z(n) in the sentence
after the table of Section 7.3 from `make_tables.py`; the list of ring sizes in the parenthesis on the cycle of T, once more, from `out/ttest122.txt`; the
numbers of classes by odd runs in the paragraph on the sample from `out/sample122_62.txt`.
Each of these comparisons, except those of table rows and of the lines of `out/kinks122.txt` and `out/kappa_cycles.txt`, takes a whole phrase and requires
that it stands in the document exactly once (the sentence of row (a) exactly twice). This paragraph therefore does not repeat the numbers. Before the check of the changes the
tests only asked whether a number stood anywhere in the document, so a second occurrence of the number, for instance in the first version of this
paragraph, made the comparison without effect (finding D1). `scripts/mutate_doc.py` raises every number of these phrases by one, one number at
a time, in a copy of the document in memory and runs the five tests on the copy; after every change a test fails (`out/mutate_doc.txt`). It does not change
table rows or lines of the two files named above: a changed row or line is no longer found by its test, but a second copy of it elsewhere in the document
would not be noticed.
No test reads: the other lists of ring sizes in prose (for instance the two exceptions among the n = 2 (mod 8), and the lists of Sections 0, 7.4, 7.5 and
7.6 other than the one of row C1), the sentences on the direct preimages of **1** and on the closed class by kappa in Section 9, the number of classes that the verification counted
exactly, the parameters named in the table of programs, the run times, the theorem numbers in brackets, and what is quoted from the reports. Theorem 6 and
Theorem 7(c), (d) are tested through Theorem `thm:A` (one closed class), never against a potential computed from the definition. The verification checked
the lists named in its finding V9 against the stored outputs and found them right; the check of the changes compared the list of Section 7.6 with
`out/summary_122_even.md` and with the table of Section 7.3 and found it right.

## 9. Odd runs as inserted cells: what is proved and what is not

Nothing in Sections 2 to 7 uses this section. Lemma 11, Proposition 12 and Corollary 13 are proved; the use of them for the property Z(n) is not.

**Lemma 11. PROVED, n >= 3.** For a state x in N that is not constant let kappa(x) be the number of its runs of odd length; kappa = 0 for the constant states.
Then kappa(F x) <= kappa(x).

*Proof.* Call a run long if it has at least three cells, short otherwise. By Lemma 1(a) the zeros of F x are the cells of the long runs of x that are not the
first or the last cell of the run; so the runs of zeros of F x are these inner parts, of length r - 2 for a long run of length r, with the parity of r. If x
has no long run, F x = **1**. Otherwise a run of ones of F x lies between two consecutive long runs of x (the same run, if there is only one): it consists of the
last cell of the first, the cells of the short runs between them, and the first cell of the second. Its length is 2 plus the lengths of these short runs; it
is odd iff an odd number of them have length 1. So kappa(F x) is the number of long runs of odd length plus the number of such gaps with an odd number of
runs of length 1, which is at most the number of long runs of odd length plus the number of runs of length 1, and this is kappa(x). []

Checked on every state without 010 for even n = 4..18 (`out/kinks122.txt`, column "Lemma 1 holds", which includes this inequality).

For a state x in N that is not constant let x^ be a state on n + kappa(x) cells that is obtained from x by inserting one more cell into every run of odd
length, with the value of the run. All runs of x^ are even. x^ is determined up to a rotation, because a state that is not constant is determined up to a
rotation by the cyclic sequence of its runs (lengths and values).

**Proposition 12. PROVED, n >= 3.** Let x be in N, not constant, with F x not constant and kappa(F x) = kappa(x). Then F(x^), computed on the ring of
n + kappa(x) cells, is a rotation of (F x)^.

*Proof.* By the proof of Lemma 11 the runs of F x are, in cyclic order: for every long run of x of length r a run of zeros of length r - 2, and between
two consecutive long runs, with the short runs of lengths s_1, ..., s_c between them (c >= 0), a run of ones of length 2 + s_1 + ... + s_c. (x has a long
run, because F x is not constant.) By the same proof, kappa(F x) = kappa(x) iff every such block of short runs contains at most one run of length 1.
In x^ a long run of length r has the length r if r is even and r + 1 if r is odd, and every short run has the length 2. So x^ has the same cyclic pattern
of long runs and blocks of short runs, x^ is in N, and the runs of F(x^) are: a run of zeros of length r - 2 (r even) or r - 1 (r odd) for every long run
of x, and a run of ones of length 2 + 2c for every block. The runs of (F x)^ are: for a long run of x of length r, r - 2 if this is even and r - 1
otherwise; for a block with u runs of length 1 (u = 0 or 1), the length 2 + 2c - u if this is even (u = 0) and 2 + 2c - u + 1 = 2 + 2c if it is odd
(u = 1). The two cyclic sequences of runs agree. []

**Corollary 13. PROVED, n >= 3, given Theorem `122:thm:checker` [6.7] (through Lemma 1(c): the states of C have no code 010).** Let C be a cycle other than {0} and CB, and kappa the number of odd runs of a state of C. Then kappa is the same for
all states of C, and the ring of n + kappa cells carries a periodic state that is not constant and has only even runs. If n + kappa is a power of two,
there is no such state. So: **if n + kappa is a power of two, no cycle other than {0} and CB has exactly kappa odd runs.** In particular, for n = 2^k - 2 no
cycle has exactly two odd runs, and for n = 2^k the zero state is the only cycle all of whose runs are even.

*Proof.* Let x be a state of C. The states F^t x are in N and not constant (**0** is not on C, **1** is not periodic). kappa does not grow along the orbit
(Lemma 11) and the orbit returns to x, so kappa(F^t x) = kappa for all t. By Proposition 12 and induction on t (F commutes with rotations), F^t(x^) is a
rotation of (F^t x)^. With p the period of x, F^p(x^) = sigma^c x^ for some c, hence F^(p(n+kappa))(x^) = x^: x^ is periodic. It is not constant and all
its runs are even. n + kappa is even (the number of runs is even and their lengths add up to n), say n + kappa = 2M, and x^ = D(y) or sigma D(y) for some
y in {0,1}^(Z/M) that is not constant (notation of Lemma 8). If M is a power of two, Lambda^M = 0 over GF(2), because Lambda = 1 + (the shift of Z/M) and
the M-th power of the shift is the identity; then F^M(D(y)) = sigma^M D(Lambda^M y) = **0** by Lemma 8, and a periodic state whose orbit reaches **0** is
**0**, a contradiction. []

Corollary 13 agrees with the table of cycles below: for instance no cycle with two odd runs at n = 6, 14, 30, none with four at n = 12 and 28, none with
six at n = 26, none with eight at n = 24, none with ten at n = 22, none with twenty at n = 44.

**Not proved.** On states with even runs only, rule 122 is the linear map of Lemma 8. Proposition 12 says that one step of F commutes with the insertion of
cells as long as kappa does not drop. Theorem 2 is the case kappa = 2 in which the reflection keeps the two odd runs at the cells 0 and m: the ring of the
rule-90 orbit has n + 2 cells. So the fate of a state with kappa odd runs is governed by the linear map on n + kappa cells until two odd runs meet, and the
power of two in n + kappa decides how many such states can reach **0** (the linear map is nilpotent exactly on the part of the state space that belongs to
the factor (1+z)^(2^a), as in the proof of Corollary 3). What is missing for a statement about Z(n) is a description of when two odd runs meet, and of
the single flips of periodic states in these terms. This is the mechanism that the fit of Section 7.5 points at
(n + 2 = 4 (mod 8) for n = 2 (mod 8); n + 6 a power of two at n = 26 and 58). The picture does not explain everything: at n = 50, n + 14 = 64 is a power of
two, states with 14 odd runs exist, and still no cycle has an edge into {0}. Counts that fit the picture, **COMPUTED** (`out/kinks122.txt`; states without
010, by kappa, "reach **0** / do not"):

    n; Lemma 1 holds on every state without 010; then kappa: dead/alive
    4 True 0: 4/0  2: 0/4
    6 True 0: 0/12  2: 15/0
    8 True 0: 28/0  2: 8/48  4: 0/4
    10 True 0: 0/60  2: 10/175  4: 0/30
    12 True 0: 4/120  2: 0/552  4: 75/96  6: 0/4
    14 True 0: 0/252  2: 1316/224  4: 546/238  6: 49/0
    16 True 0: 508/0  2: 1552/2544  4: 1608/1488  6: 112/272  8: 0/4
    18 True 0: 0/1020  2: 36/10476  4: 0/11034  6: 15/2259  8: 0/72

For instance at n = 10 and n = 18 (n + 2 = 12 and 20) the only states with two odd runs that reach **0** are the 10 and 36 direct preimages of **1**; at n = 18
no state with four odd runs reaches **0** (n + 4 = 22); at n = 6 and n = 14 (n + 2 a power of two) 15 of 15 and 1316 of 1540 states with two odd runs reach **0**.

The cycles by their number of odd runs, **COMPUTED** for even n = 4..44 from the stored graphs (`out/kappa_cycles.txt`, by `scripts/kappa_cycles.py`).
kappa is constant on a cycle other than CB (Lemma 11); {0} has kappa = 0, and the entry kappa = n is CB. Each line: n, the cycles by kappa, the cycles of the
closed class by kappa.

    n | cycles by kappa | cycles of the closed class by kappa
    4 | 0: 1  2: 2  4: 1 | 0: 1  2: 2  4: 1
    6 | 0: 4  6: 1 | 0: 1  6: 1
    8 | 0: 1  2: 4  4: 2  8: 1 | 0: 1  2: 4  4: 2  8: 1
    10 | 0: 6  2: 20  10: 1 | 0: 5  2: 20
    12 | 0: 10  2: 8  6: 2  12: 1 | 0: 10  2: 8  12: 1
    14 | 0: 10  4: 35  14: 1 | 0: 1  14: 1
    16 | 0: 1  2: 72  4: 4  8: 2  16: 1 | 0: 1  2: 32  4: 4  16: 1
    18 | 0: 40  2: 63  6: 63  18: 1 | 0: 36  2: 63
    20 | 0: 46  2: 30  4: 210  10: 2  20: 1 | 0: 46  2: 30  4: 210  20: 1
    22 | 0: 34  2: 330  6: 2  8: 99  22: 1 | 0: 34  2: 330  22: 1
    24 | 0: 70  2: 12  4: 48  6: 508  12: 2  24: 1 | 0: 67  2: 12  4: 48  6: 4  24: 1
    26 | 0: 66  2: 486  4: 810  10: 143  26: 1 | 0: 66  2: 486  4: 810  26: 1
    28 | 0: 298  2: 2198  6: 28  8: 1155  14: 2  28: 1 | 0: 298  2: 2072  28: 1
    30 | 0: 1112  4: 1395  6: 2495  12: 195  30: 1 | 0: 1  30: 1
    32 | 0: 1  2: 9482  4: 5408  8: 4  10: 2288  16: 2  32: 1 | 0: 1  2: 9482  4: 5408  32: 1
    34 | 0: 4404  2: 13463  6: 306  8: 7295  14: 255  34: 1 | 0: 4403  2: 13463
    36 | 0: 4708  2: 18  4: 5713  6: 7766  12: 4095  18: 2  36: 1 | 0: 4705  2: 18  4: 5713  6: 24  36: 1
    38 | 0: 514  2: 20935  4: 3264  10: 19019  16: 323  38: 1 | 0: 514  2: 20935  4: 547  38: 1
    40 | 0: 5486  2: 12978  4: 490  8: 32570  10: 4  14: 6800  20: 2  40: 1 | 0: 5486  2: 12718  4: 490  40: 1
    42 | 0: 16680  2: 15706  6: 34902  8: 189  12: 43316  18: 399  42: 1 | 0: 16674  2: 15706
    44 | 0: 16930  2: 24  4: 75262  6: 924  10: 106964  12: 2  16: 10659  22: 2  44: 1 | 0: 16930  2: 24  4: 75262  44: 1

Only few values of kappa occur at each n (at n = 42: 2, 6, 8, 12, 18, besides 0 and n). At n = 6, 14, 30 no cycle has two odd runs. At n = 16 and 32
the zero state is the only cycle without odd runs; this also follows from Lemma 8, because Lambda^m = 0 for m a power of two. Where Z(n) holds in this range
(n = 10, 18, 34, 42) the closed class consists of all cycles with two odd runs and of all but a few of the cycles without odd runs.

## 10. Status, weakest steps, what was not checked

| claim | status | depends on |
|---|---|---|
| Lemma 1 | PROVED (n >= 3) | Theorem `122:thm:checker` [6.7] for (c) |
| Theorem 2 | PROVED (even n >= 4, every t) | - |
| Corollary 3 | PROVED (even n >= 4) | Theorem 2; (a) and the sentence on closed classes: Lemmas R1, R2, R3 of `PROOF_154.md` |
| Proposition 4 | PROVED (even n >= 4) | Lemma 1, Corollary 3, Lemma `lem:edge` [2.3]; (b): Lemmas R1, R2, R3; (c): Theorem `122:thm:checker` [6.7] through Lemma 1(c), and Lemma R1 through (b) |
| Proposition 5 | PROVED (even n >= 8, n + 2 not a power of two) | Theorem 2, Corollary 3, Lemma 1(a), (b) |
| Theorem 6 | PROVED (same n) | Propositions 4(b), 5; Lemmas `lem:kzero` [2.2], `lem:closure` [2.6]; Corollary `122:cor:k` [6.8](ii); Theorem `122:thm:kst` [6.10](a); through Proposition 4(b): Lemmas R2, R3 |
| Theorem 7 | PROVED (even n >= 8) | Proposition 4, Theorem 6, Section 2; Lemmas `lem:kzero` [2.2], `lem:edge` [2.3], `lem:closure` [2.6], `lem:inclosed` [2.7]; Theorem `thm:A` [2.8]; Theorem `122:thm:checker` [6.7] (through Proposition 4(c), and through Lemma 1(c) in (a)); Corollary `122:cor:k` [6.8](ii); Theorem `122:thm:kst` [6.10](a); Lemmas R1 to R4 |
| Lemma 8, Proposition 9, Corollary 10 | PROVED (n = 6 mod 8 for Proposition 9) | Lemma 1, Lemma `lem:edge` [2.3]; Corollary 10: Theorem 7(a) and all that it uses |
| Lemma 11, Proposition 12, Corollary 13 | PROVED (n >= 3) | Lemma 1, Lemma 8; Corollary 13: Theorem `122:thm:checker` [6.7] through Lemma 1(c) |
| C1: G1, closed classes, k* for even n = 4..44; k* = 1 at n = 42 | COMPUTED | `q122`; Lemma `lem:edge` [2.3] (the edges of G1); Theorem `122:thm:checker` [6.7] (the list of cycles); Theorem `thm:A` [2.8], Lemma `lem:kzero` [2.2], Theorem `122:thm:kst` [6.10](a) (the values of k*). Recomputed by the verification with its own programs, for n <= 36 without Theorem `122:thm:checker` |
| C2: Z(n) at n = 10, 18, 34, 42, 50, 66; k* = 1 at n = 50 and at n = 66 | COMPUTED | `basinz122` (at n = 10, 18, 34, 42, 50 also `basin122`); Lemma `lem:edge` [2.3] (the edges into {0}); Theorem `122:thm:checker` [6.7] (flips with 010 are skipped); Proposition 4(b) (flips that give a checkerboard state are skipped); Theorem 7(d). Recomputed by both readers with their own programs |
| the pattern 2^k ± 2 | false at n = 42, 50 (COMPUTED) | C1, C2 |
| dichotomy H(n) or Z(n) | CONJECTURED; COMPUTED for even n = 4..44 | C1, under its conditions (recomputed by the verification, for n <= 36 without Theorem `122:thm:checker` [6.7]) |
| (a) for k >= 6, and with it whether CB can be selected with k* = 0 at n = 2^k - 2; (b) for k >= 7; the n = 2 (mod 8) beyond 66 with Z(n); whether {0} is selected for every n divisible by 4 (computed up to 44) | OPEN | - |

**Weakest steps, named by the author.**
1. Theorem 2 is an induction with six cases, two of them at the cells 0 and m where the ring closes. An error in the parity bookkeeping would break it. It is
   tested for every even n = 4..122 and every t <= 8n (`out/ttest122.txt`) and in `test_122_even.py`.
2. Corollary 3(b), (c) use the splitting of GF(2)[z]/(z^(n+2) - 1) into a part on which rule 90 is nilpotent and a part on which it is a bijection, and the
   remark that a state of the orbit of T and the parity of the time determine the rule-90 state. Tested where the cycle of T was found (56 ring sizes).
3. Theorem 7(b), (d) rest on Proposition 4(c): for n = 2 (mod 4) the only edge into CB comes from {0}. Its proof uses that a periodic state has no
   isolated one (Theorem `122:thm:checker` [6.7]) and the description of the basin of CB. In every stored graph with n = 2 (mod 4) the in-degree of CB is 1.
4. When this was written, the result at n = 42 rested on three programs of the same author (`q122`; `basinz122` and `basin122`, which share the backward
   search), the result at n = 50 on the two basin programs and the result at n = 66 on `basinz122` alone. Since then the verification and the second reading
   have repeated the backward search at n = 42, 50 and 66 with programs of their own, and the verification the whole graph at n = 42, with the same numbers.
   All of them rest on Theorem `122:thm:checker` [6.7], which Theorem 7(d) uses through Proposition 4(c); at n = 66 it is also used to skip the flips with 010.
5. The fit in Section 7.5 is a description of 8 data points. It should not be read as a conjecture of the same standing as the dichotomy.

**Not checked.**
* A separate session of Claude Opus 5.6 read the changes of Sections 11 and 12, without verifying the unchanged proofs again (`second_reading_122_even/check_of_changes/REPORT.md`). The changes made after that reading (Section 13) have been read by no separate session.
* `run_all.sh` as a whole was run once, in the night, in two parts; nobody has run it again. After that run the script was changed: on 23 December the ring size n = 64 and the runs of `basinz122` without the stop were added, and after the check of the changes the call of `scripts/mutate_doc.py`. These commands were run by hand; the rest was not run again.
* Lemmas R1 to R4 of `PROOF_154.md` and Theorem `122:thm:checker` [6.7] are used as given. (The coordinator reported during the night that a second reading found
  R1 to R4 and the proof of Theorem `122:thm:checker` complete, and the last sentence of Corollary R5 wrong as written; R5 is not used here.)
* The numbers in brackets for the paper's statements were counted from the LaTeX source, not read from a compiled file. The verification counted them again and found them right.
* Potentials were not computed from the definition. Theorem 6 and Theorem 7(c), (d) are compared with the graphs through Theorem `thm:A`; the verification compared them with the stored sweep `data/fw_sweep.csv` for n <= 20.
* Z(66) without Theorem `122:thm:checker` (every flip tested by its orbit) was not run by anyone.
* The one-flip graph beyond n = 44. The basin test at n = 74 did not end within its time limit, neither in the author's run (1300 seconds) nor in the verification's (1750 seconds; no hit in either), and n = 82 was not run; these two would be the next tests of the fit in Section 7.5 (n = 70 and 78 are covered by Proposition 9).
* Odd rings were not part of the task; `q122` was run on odd n only for the comparison with the stored graphs (n <= 29).
* Whether the selected cycles at n = 62 are {0} and CB only is not decided by the sample.
* No Lean formalisation.

## 11. After the verification (23 December 2026)

A session that had written neither this document nor its programs verified it as it stood at 02:53 on 23 December 2026 (sha256 bb5ec298c4d4dead...):
`VERIFICATION_122_even.md`, with its programs and outputs in `verify_122_even/`. Its verdict: no theorem falls; every numbered statement is proved as the
text stood, given the results that it cites; no error and no gap in a proof. It confirmed k* = 1 at n = 42, 50 and 66 and the one-flip graphs for every even
n from 4 to 44 with programs of its own. Its nine findings and what was done:

| finding | place | change |
|---|---|---|
| V1 (a status that claims more than is shown; first named by the second reading, O1) | Section 7.6, first point; Remark 3 after Theorem 7; the remark after Theorem 6; last row of the table of Section 10 | One text for V1 and O1, as both propose: for even n >= 8 not of the form 2^k - 2 the condition is sufficient (PROVED, Theorem 6); at n = 14 and 30 it is not (COMPUTED); for n = 2^k - 2 with k >= 6 this is OPEN. The remark after Theorem 6 no longer says that the theorem "does not hold" at n = 2^k - 2; it says where it is computed to fail and what is open |
| V2 (the title is false as worded; O2) | title | The clause now reads "for n >= 8 not of the form 2^k - 2, k* = 0 exactly if the checkerboard cycle is selected". The first clause was made exact as well: it states Theorem 2 instead of "the single defect is a rule-90 orbit" |
| V3 (both basin programs skip the flips that give a checkerboard state) | Section 0, row C2; Section 7.3; Section 8 (table of programs, checks of the basin programs); Section 10, row C2; header comments of `scripts/basinz122.c` and `scripts/basin122.c`; `test_122_even.py` | The programs were not changed: a change would require all stored basin runs again, among them n = 66. The document now says what the programs compute (no periodic state other than **0** and the checkerboard states next to the basin of **0**) and that "CB has no edge into {0}" is Proposition 4(b); "given Proposition 4(b)" stands in rows C2 and in Sections 7.2, 7.3 and 7.6; the other places refer to C2. `test_basin_programs_small` now counts the flips of the checkerboard states from all states (n = 6..14), so the test can notice |
| V4 ("given" names fewer results than are used; O3) | Section 0 (rows of Corollary 3, Proposition 4, Theorems 6, 7, Proposition 9 with Corollary 10, Corollary 13, C1, C2); the statements of Proposition 4, Theorems 6, 7, Proposition 9, Corollaries 10, 13; the sentence after Corollary 3; proof of Proposition 5; Section 7.2 (first paragraph); Section 7.6; Section 10 | "Given" completed in each place as V4 lists it. Proposition 5: the citation of Theorem `122:thm:checker` is replaced by Lemma 1(b), as V4 proposes, so the proposition needs no "given" |
| V5 (status word; no row for n = 64; O4) | Section 0; Section 7.3; `out/basinz122_64.txt`, `run_all.sh` | The row of Section 0 is split: the sentence on the even n <= 66 with the statuses of its parts, the question with OPEN. `basinz122` was run at n = 64 (a hit after 2 classes, a fraction of a second), the row is in the table of Section 7.3, and the text names Theorem 7(a) |
| V6 (the text of `q122.c` is newer than its outputs) | Section 8, new paragraph | It says what was changed at 02:19 (two comment lines) and which outputs were reproduced with the final text, by whom; n = 44 was not |
| V7 (statements that are in no stored output) | Section 7.3, Section 8; `out/basinzfull122_N.txt`, `run_all.sh`, `test_122_even.py` | The runs of `basinz122` without the stop for even n = 4..26 are now stored (run on 23 December, seconds) and tested against `basin122`. The run times are marked as wall-clock times that are in no stored output |
| V8 (comments in two programs; O5) | `scripts/basin122.c`, `scripts/sample122.c`; Section 8, paragraph on the sample | Comments corrected: "Theorem 7(d)"; a cycle is named by the smallest rotation over at most MAXSTATES of its states. No statement of a program was changed. Run again with the changed files, outputs identical to the stored ones: `sample122` at n = 62; `basin122` at even n = 4..26 and n = 34; `basinz122` (comment extended for V3) at n = 10, 18, 34, 42, 50. Not run again: `basin122` at n = 42 and 50, `basinz122` at n = 66 and at the ring sizes with a first hit |
| V9 (what no test reads) | Section 8, new paragraph "What the tests read"; `test_122_even.py` | The paragraph says which tests open the document, where the compared numbers come from, and what no test reads. New test `test_lists_in_prose` for four of the lists that V9 names; the others stay unread by any test. As first written, the comparisons of the numbers of the sample had no effect; this was corrected after the check of the changes (Section 13, D1) |

The verification's attempt at n = 74 (1750 seconds, no hit, the basin not finished) decides nothing; Section 7.3 and Section 10 say so.

The changes were made by the session that wrote the proof. A separate session of Claude Opus 5.6 then read them, without verifying the unchanged proofs again (`second_reading_122_even/check_of_changes/REPORT.md`; Section 13). What was changed after that reading was read by no separate session.

## 12. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, with programs of its own: `SECOND_READING_122_even.md`, with the reader's folder
`second_reading_122_even/`. Its verdict: Theorem 2, Theorem 6 and Theorem 7(a) to (e) stand as PROVED in its judgment, as do the other numbered statements,
given the cited results; no wrong theorem and no gap in a proof; one sentence outside the theorems carried PROVED for more than is proved (O1), and the title
was false as worded for n = 2^k - 2 (O2). Its own backward search gives the same counts and no hit at n = 42, 50 and 66. Its five findings and what was done:

| finding | place | change |
|---|---|---|
| O1 (status claims more than is shown) | Section 7.6, first point; Remark 3 after Theorem 7 | As proposed, in both places; one text with V1 of the verification (row V1 of Section 11) |
| O2 (title wrong as worded) | title | Of the two corrections proposed (add the exception, or leave the clause out) the first: "for n >= 8 not of the form 2^k - 2" (row V2 of Section 11) |
| O3 (dependencies named incompletely) | the places of row V4 of Section 11 | As listed in O3; in addition Corollary 13, which only the verification names. For Proposition 5 the citation was removed instead of adding a "given" (the proposal of V4), because Lemma 1(b) suffices |
| O4 (status and range in the row on Z(n)) | Section 0; Section 7.3 | As proposed (row V5 of Section 11); in addition n = 64 has its own row now |
| O5 (comment in `scripts/basin122.c`) | `scripts/basin122.c`, line 2 | "Theorem 7(d)" (row V8 of Section 11) |

The changes were made by the session that wrote the proof. A separate session of Claude Opus 5.6 then read them, without verifying the unchanged proofs again (`second_reading_122_even/check_of_changes/REPORT.md`; Section 13). What was changed after that reading was read by no separate session.

## 13. After the check of the changes (23 December 2026)

A separate session of Claude Opus 5.6 (the second reading was a session of the same model) read the changes of Sections 11 and 12 in the document as it
stood then (754 lines, sha256 a8efee743d3b7b34...): `second_reading_122_even/check_of_changes/REPORT.md`, with its programs beside it. It did not verify
the unchanged proofs again. Its verdict: all fourteen findings are handled in substance as stated; no numbered mathematical statement changed in substance;
no wrong mathematical statement and no gap in a proof in the changed places; one new statement about the tests was wrong (D1); its other eight findings are
wording (3) or minor (5). It reproduced the row for n = 64 and the twelve new output files byte for byte. Its nine findings and what was done:

| finding | place | change |
|---|---|---|
| D1 (wrong statement about the tests: numbers were only searched for anywhere in the document) | `test_122_even.py`; Section 8, "What the tests read"; `scripts/mutate_doc.py`, `out/mutate_doc.txt`, `run_all.sh` | As proposed: the tests compare whole phrases that must stand in the document exactly once (the sentence of row (a) twice); the paragraph no longer contains the numbers and says what was wrong before. Tried: every number of these phrases, raised by one in a copy of the document in memory, makes a test fail |
| D2 (wording: `lem:kzero` is needed for k* = 1 as well) | Section 0, row C1; Section 7.2, first paragraph | As proposed: "Lemma `lem:kzero` [2.2] and, for k* = 1, in addition Theorem `122:thm:kst` [6.10](a)" |
| D3 (wording: `lem:edge` not named for the computed edges) | Section 0, rows C1 and C2; Sections 7.2, 7.3, 7.6; Section 8, first paragraph; Section 10, rows C1 and C2 | Lemma `lem:edge` [2.3] named in each of these places, and one sentence at the start of Section 8 |
| D4 (wording: two paths of a "given") | Proposition 4(c) and Theorem 7: rows of Section 0, the statements, rows of Section 10 | As proposed: Theorem 7 "through Proposition 4(c), in (a) to (d), and through Lemma 1(c) in (a)"; Proposition 4(c) "and, through (b), Lemma R1" |
| D5 (row V3 said too much about the places) | Section 11, row V3 | As proposed |
| D6 (three imprecise sentences on the tests) | Section 8, "What the tests read" | (i) "only" is gone; (ii) the pair `out/basinz122_N.txt` against `out/q122_N.txt` is named; (iii) "the lists named in its finding V9", and the comparison that the check made for the list of Section 7.6 is named |
| D7 (C2 cited for n = 26; the dichotomy computed without its condition) | Section 0, rows "Dichotomy" and "Z(n), n <= 66"; Section 7.5; Section 10, row of the dichotomy | As proposed: "(C1; also the table of Section 7.3)" at n = 26, "(C2)" at n = 58; "COMPUTED for even n = 4..44 (C1, under its conditions)" |
| D8 (two sentences that were true for the night only) | head; Section 10, "Not checked" | One clause each: the blocks at the heads of the reports; `run_all.sh` was changed after its one run |
| D9 (no range) | Section 7.6, first point | "For every even n >= 8, CB is selected iff {0} is" |

The report adds in its Section 2: for n = 2^k - 2 with CB selected, k* = 0 iff some cycle other than {0} and CB is selected, because every such cycle has
the codes 001, 011, 100, 110, 111 when 4 does not divide n. This is a statement of the report with its proof there; it is not among the statements of this
document, and the document does not use it.

The changes of this section were made by the session that wrote the proof. They have been read by no separate session.

Claude
