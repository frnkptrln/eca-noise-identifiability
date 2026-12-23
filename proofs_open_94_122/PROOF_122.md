# Rule 122: a periodic state that contains 010 is a checkerboard; k* >= 1 on every odd ring; the single seed dies at n = 2^k - 1

Folder: `proofs_open_94_122/`. Written 8 December 2026 (second target, after `PROOF_94_zero_8.md`). Starting point:
`paper/ring_size_paper.tex`, Subsection `sec:open` ("Class 122: ... the outcome depends on whether the zero state and
the checkerboard cycle are selected"), `verify_ring_size/part2_154/PROOF_154.md`, Section 7.1 (Lemmas R1 to R4,
Corollary R5), and `report_ring_size.md`, Section 5.4, which records as **computed for n = 8..22** that the only cycle
carrying the code 010 is the checkerboard 2-cycle. This note proves that observation for every n.

Statement before proof: Theorem C is the report's computed observation (Section 5.4, n = 8..22), extended to all n;
Proposition S is the "if" half of the pattern that the report records as "[observed], not a result" (Section 5.3: the
single-seed orbit of rule 122 returns to 0 at n = 7, 15, 31, 63, 127, 255). No separate dated conjecture file was written
for rule 122; in this session both statements were fixed and proved by hand first and tested afterwards (8 December
2026). One statement had to be corrected after a failed test (Lemma C4, see there).

**Independent verification:** `VERIFICATION_open_94_122.md` in the repository root (8 December 2026; own code in
`verify_open_94_122/`). It confirms Theorem C, Corollary C5, Lemma S and Proposition S, found no error, and listed the
wording point V6, which is applied in this file. Not independently recomputed there: n = 64 for rule 94 (the verifier's
run was killed for memory; that case, in `PROOF_94_zero_8.md`, rests on the proof); nothing in this file depends on it.
The sentence "no reader other than the author has checked the proof" in Section 5 describes the state before that
verification.

Note of 23 December 2026, added by Claude: some entries below describe the state of 8 December 2026 and have since been
overtaken by `proofs_open_c/PROOF_122.md` of 15 December 2026. (1) "k* <= 1 is not proved for odd n" and "COMPUTED ONLY
(odd n = 9..21)" (Sections 0, 4a and 5): Theorem 122.3 there proves k_v <= 1 for every code and every n >= 3, and
k* = 1 for every odd n >= 3. (2) The selection of CB at even n and the uniqueness of the closed class are given here up
to n = 26 and n = 22; that file has both up to n = 30 (CB is selected at every even n <= 30 except n = 10 and 18; one
closed class at every n = 23..30). For general even n the selection of CB is still open.

Status tags: **PROVED**, **PROVED FOR n IN ...**, **COMPUTED ONLY** (range stated), **OPEN**. Numbers are from
`out/06_check_122.json`; Section 6 is a verbatim copy of `out/tables_122.md`.

## 0. Result in brief

| item | statement | status |
|---|---|---|
| Theorem C | for every n >= 3: a periodic state of rule 122 that contains the code 010 is a checkerboard state (0101...01 or 1010...10); in particular n is even | **PROVED** |
| Corollary C5(i) | for every odd n >= 3: k_010 = 1, hence k* >= 1 | **PROVED**, given Lemma `lem:kzero` of the paper (proved there; Theorem A is not used) |
| Corollary C5(ii) | for every even n >= 4: k_010 = 0 iff the checkerboard cycle CB is noise-selected, and k_010 = 1 otherwise; so k* = 0 implies that CB is selected | **PROVED**, given `lem:kzero` |
| Lemma S | for every odd n >= 3: explicit form of F^t(e_0) for 0 <= t <= n - 1 (a growing checkerboard for t <= (n-1)/2, then rows of Pascal's triangle mod 2 with every entry doubled) | **PROVED** |
| Proposition S | for n = 2^k - 1, k >= 2: F^(n-1)(e_j) = 1^n and F^n(e_j) = 0 for every j; hence no G1 edge leaves {0}, and {0} is a closed class of G1 | **PROVED** (the report records the return of the seed at 2^k - 1 as "[observed], not a result") |
| converse of Proposition S | the orbit of e_0 does not return to 0 at the other n: for even n it ends on the checkerboard cycle (Lemma R1 of `PROOF_154.md`, proved there); for odd n not of the form 2^k - 1, F^(n-1)(e_0) is not 1^n (Lemma S), but what happens afterwards is not described | even n: proved in `PROOF_154.md`; odd n: **OPEN** (the report lists 13 undecided n <= 256) |
| {0} the only closed class at n = 2^k - 1 | holds trivially at n = 3 (k = 2), where {0} is the only cycle; true at n = 7, 15 | n = 3: trivial (see Section 4a, remark (ii)); **COMPUTED ONLY** (n = 7, 15; Table 3); **OPEN** for n = 31, 63, ... |
| k* = 1 at every odd n | k* = 1 at n = 9, 11, ..., 21 (`data/ring_size/mechanisms.csv`) | **COMPUTED ONLY** (odd n = 9..21); k* <= 1 is not proved for odd n |
| even n: is CB selected? | selected at n = 4, 6, 8, 12, 14, 16, 20, 22, 24, 26, not at n = 10, 18 (`PROOF_154.md`, table of Section 7.1; n <= 22 recomputed here, Table 3) | **COMPUTED ONLY** (even n = 4..26); **OPEN** for general even n |
| even n: CB selected implies k* = 0? | false in general: at n = 4, 6, 14 CB is in the closed class and codes other than 010 are missing on it | **COMPUTED ONLY** (n = 6, 14: Table 3; n = 4: table of `PROOF_154.md`, Section 7.1) |

What this changes in the paper's sentence on class 122: for odd n the outcome no longer "depends" on anything; k* >= 1 is
proved for all odd n. For even n the code 010 is carried by the checkerboard cycle and by no other cycle (proved), so
"k* = 0" requires the checkerboard to be selected; whether it is selected remains open, as in `PROOF_154.md`, Section 7.1.

Scope: the statements are for rule 122 itself. The paper names a class by its smallest rule number; that k* is the same
for the rules of a class (here rule 122, which is its own mirror image, and its complement) is the paper's convention and
is not re-derived here.

## 1. Setting

Ring of n >= 3 cells, indices mod n. Rule 122: f(a,b,c) = 0 iff abc is 000, 010 or 111; f = 1 on 001, 011, 100, 101, 110.
From the table:

    (I1) f(a,b,0) = a        (I2) f(0,b,c) = c        (I3) f(a,0,1) = 1 = f(1,0,c)
    (I4) f(0,1,0) = 0        (I5) f(a,b,c) = f(c,b,a)

Cycles, G1, S (noise-selected cycles), k_v, k*: paper, Section `sec:setting`. Used from the paper: Lemma `lem:kzero`:
k_v = 0 iff v is contained in a state of a noise-selected cycle; k_v <= 1 if some flip of some state of a noise-selected
cycle contains v.

I(x) is the set of the cells i with x_(i-1) x_i x_(i+1) = 010 ("isolated ones"). A *checkerboard state* is a state with
x_i != x_(i+1) for all i (n even); F exchanges the two checkerboard states (010 -> 0, 101 -> 1); CB is their 2-cycle.

Let y be a state that is not a checkerboard, with I(y) not empty. A **chain** of y is a set
A = {j0, j0 + 2, ..., j0 + 2(m-1)} of isolated ones, m >= 1, with j0 - 2 and j0 + 2m not in I(y); j0 is its left end and
j1 = j0 + 2(m-1) its right end. I(y) is the disjoint union of its chains: starting from an isolated one and going down in
steps of 2 inside I(y) one must stop, because otherwise all cells j - 2s are isolated ones; for odd n these are all cells
(impossible, a one next to a one), for even n they are all cells of one parity and the others are then 0, a
checkerboard. The same holds upwards, and the m cells of a chain are distinct for the same reason. c(y) is the number of
chains. For a chain A put l(A) = 1 if y_(j0-3) = 0 and l(A) = 0 otherwise; r(A) = 1 if y_(j1+3) = 0 and 0 otherwise.

## 2. Lemmas

**Lemma C1 (isolated ones, one step). PROVED, n >= 3.** Let y be a state and x = F y.
(a) If j is in I(y), then x_j = 0 and x_(j-1) = x_(j+1) = 1.
(b) If i is in I(x), then y_(i-2) = y_i = y_(i+2) = 0, and i - 1 or i + 1 is in I(y).
(c) If j is in I(y): j + 1 is in I(x) iff y_(j+3) = 0, and j - 1 is in I(x) iff y_(j-3) = 0.

*Proof.* (a) x_(j-1) = f(y_(j-2), 0, 1) = 1 and x_(j+1) = f(1, 0, y_(j+2)) = 1 by (I3); x_j = f(0,1,0) = 0.
(b) x_(i-1) = 0 means that the code of y at i - 1 is 000, 010 or 111, so y_(i-2) = y_i; likewise x_(i+1) = 0 gives
y_i = y_(i+2). If y_i = 1, both codes are 111, so y_(i-1) = y_(i+1) = 1, the code of y at i is 111 and x_i = 0, a
contradiction. So y_(i-2) = y_i = y_(i+2) = 0. x_i = f(y_(i-1), 0, y_(i+1)) = 1 excludes y_(i-1) = y_(i+1) = 0; a one at
i - 1 has the neighbours y_(i-2) = y_i = 0 and is isolated, and the same for i + 1.
(c) By (a), x_(j+1) = 1 and x_j = 0. x_(j+2) = f(y_(j+1), y_(j+2), y_(j+3)) = f(0, y_(j+2), y_(j+3)) = y_(j+3) by (I2). The
other statement is the mirror image (I5, or (I1)). []

For a chain A of y let ch(A) be the set of the cells of I(F y) of the form j - 1 or j + 1 with j in A (the *children*).
By (c) the candidates are j0 - 1, j0 + 1, ..., j1 + 1; the m - 1 inner ones j + 1 (j and j + 2 in A) are children, because
y_(j+3) = 0 is a neighbour of the isolated one j + 2; j0 - 1 is a child iff l(A) = 1, and j1 + 1 iff r(A) = 1.
The m + 1 candidates are different cells: two of them coincide only if 2s = 0 (mod n) for some 1 <= s <= m. For odd n
this needs s >= n, but m <= (n - 1)/2, because the cell j0 + 2 (n - 1)/2 = j0 - 1 is a zero and so is not in A. For even n
it needs m >= n/2; then all cells of one parity are isolated ones and y is a checkerboard, which is excluded. So

    |ch(A)| = m - 1 + l(A) + r(A),   and ch(A) is a set of the form {i0, i0 + 2, ..., i0 + 2(m'-1)}.

Candidates of different chains are different cells: if j + 1 or j - 1 equals j' + 1 or j' - 1 with j, j' isolated
ones, then j' is j or j + 2 or j - 2, so j and j' lie in the same chain. If I(y) is empty put c(y) = 0.

**Lemma C2 (chains do not multiply). PROVED, n >= 3.** Let y and x = F y be states that are not checkerboards.
(a) I(x) is the disjoint union of the sets ch(A), A running through the chains of y.
(b) Every non-empty ch(A) is contained in one chain of x.
(c) c(x) <= c(y). If c(x) = c(y) >= 1, then every ch(A) is non-empty and is a chain of x, and A -> ch(A) is a bijection from
    the chains of y onto the chains of x.

*Proof.* If I(y) is empty, so is I(x) (Lemma C1(b)). Let I(y) be non-empty. (a) Lemma C1(b): every isolated one of x is
a child. (b) Its cells are isolated ones of x at mutual distance 2.
(c) By (a) and (b) the map "A -> the chain of x that contains ch(A)", defined on the chains with children, is onto the
chains of x. If c(x) = c(y), it is defined on all chains and is a bijection; then a chain of x contains ch(A) for exactly
one A and, by (a), nothing else. []

**Lemma C3 (a shrinking end stays shrinking). PROVED, n >= 3.** Let y and x = F y be not checkerboards, and let A be a
chain of y such that A+ := ch(A) is non-empty and is a chain of x. If l(A) = 0 then l(A+) = 0; if r(A) = 0 then
r(A+) = 0.

*Proof.* Let l(A) = 0, i.e. y_(j0-3) = 1. Then j0 - 1 is not a child, and the left end of A+ is j0 + 1 (it is a child: an
inner one if m >= 2; if m = 1 it is the only remaining candidate and ch(A) is not empty). l(A+) refers to the cell
(j0 + 1) - 3 = j0 - 2 of x: x_(j0-2) = f(y_(j0-3), y_(j0-2), y_(j0-1)) = f(1, y_(j0-2), 0) = 1 by (I1), because y_(j0-1) = 0
is a neighbour of the isolated one j0. So l(A+) = 0. The statement for r is the mirror image. []

**Lemma C4 (a flip that creates 010). PROVED, n >= 3.** Every state other than 1^n contains 010 or has a single flip
that contains 010.

*Proof.* A flip of 0 is e_j, which contains 010. Otherwise let a, ..., b be a run of ones of the state, of length
L <= n - 1, between zeros at a - 1 and b + 1. If L = 1 the state contains 010. If L >= 2, the flip of the cell a + 1
leaves 0 1 0 on the cells a - 1, a, a + 1. []
(The first version of this lemma and of its test P4 read "has a single flip that contains 010". The test failed for the
three states e_j at n = 3, which contain 010 themselves and whose flips do not. The statement was corrected to the one
above; the corrected test passes.)

## 3. Theorem C

**Theorem C. PROVED, n >= 3.** A periodic state of rule 122 that contains the code 010 is a checkerboard state.

*Proof.* Let x_0, ..., x_(T-1) be the states of a cycle (x_(t+1) = F x_t, t mod T), and suppose that I(x_s) is not empty
for some s. If some x_t is a checkerboard, all are (F exchanges the two checkerboards), and we are done. Suppose none is.

*Step 1: a constant number of chains.* By Lemma C1(b), I(x_(t+1)) non-empty implies I(x_t) non-empty; going backwards
around the cycle from s, every I(x_t) is non-empty, so c(x_t) >= 1. By Lemma C2(c), c(x_(t+1)) <= c(x_t) for all t mod T,
so c is constant on the cycle. Hence at every step every chain A of x_t has the successor A+ = ch(A), a chain of
x_(t+1), and A -> A+ is a bijection.

*Step 2: every chain has one growing and one shrinking end, for ever.* Fix a chain A_0 of x_0 and let A_(t+1) = (A_t)+.
The T-fold successor map is a permutation of the finitely many chains of x_0, so A_(pT) = A_0 for some p >= 1, and the
sequence (A_t) is periodic. By Lemma C3, l(A_t) and r(A_t) do not increase with t; being periodic, they are constant, say
l and r. |A_(t+1)| = |A_t| - 1 + l + r and |A_t| is periodic, so l + r = 1. By the reflection symmetry (I5), which maps
cycles to cycles and chains to chains and exchanges l and r, we may assume r = 1 and l = 0.

*Step 3: everything ahead of the chain is 0.* Let b_t be the right end of A_t. Since r = 1, the right end of A_(t+1) is
the child b_t + 1: b_(t+1) = b_t + 1. Claim P(s), for s >= 1: x_t(b_t + s) = 0 for every t.
P(1): b_t is an isolated one. P(3): r(A_t) = 1. P(2): if x_t(b_t + 2) = 1, then by P(1) and P(3) the cell b_t + 2 is an
isolated one, and b_t would not be the right end of a chain.
P(s-1) and P(s) imply P(s+1), for s >= 2: by P(s-1) at time t + 1, x_(t+1)(b_t + s) = x_(t+1)(b_(t+1) + s - 1) = 0. On the
other hand x_(t+1)(b_t + s) = f(x_t(b_t + s - 1), x_t(b_t + s), x_t(b_t + s + 1)) = f(0, 0, x_t(b_t + s + 1)) =
x_t(b_t + s + 1) by P(s-1), P(s) at time t and (I2). So x_t(b_t + s + 1) = 0.
All indices are taken mod n and every equation used is the definition of F at one cell, so the induction runs through
all s >= 1. P(n) says x_t(b_t) = 0; but b_t carries a one. Contradiction. []

## 4. Consequences for k_010 and k*

**Corollary C5. PROVED, given `lem:kzero` of the paper.**
(i) Let n >= 3 be odd. Then k_010 = 1, and therefore k* >= 1.
(ii) Let n >= 4 be even. Then k_010 = 0 if the checkerboard cycle CB is noise-selected and k_010 = 1 otherwise. In
particular k* = 0 implies that CB is noise-selected.

*Proof.* By Theorem C the only periodic states that contain 010 are the two states of CB, which exist for even n only. By
`lem:kzero`, k_010 = 0 iff a state of a selected cycle contains 010, i.e. iff n is even and CB is selected. In the other
case take any state x of a selected cycle; x is periodic, so x is not 1^n (F(1^n) = 0 = F(0)), and x does not contain
010; by Lemma C4 a flip of x contains 010, and `lem:kzero` gives k_010 <= 1. []

Combined with what is proved in `PROOF_154.md`, Section 7.1 (used as given, with Theorem A): for even n, if {0} is
selected then CB is selected (R5); for n = 2^k - 2 the pair { {0}, CB } is a closed class (R4).

## 4a. The single seed on odd rings

Let n >= 3 be odd, t0 = (n-1)/2, p = t0, and B_s(i) = binomial(s, i) mod 2 for 0 <= i <= s (B_s(i) = 0 otherwise), so
B_(s+1)(i) = B_s(i-1) + B_s(i) and B_s(0) = B_s(s) = 1. From the rule table, f(a,b,b) = a + b and f(b,b,c) = b + c (mod 2).

**Lemma S (the orbit of e_0). PROVED, odd n >= 3.**
(1) For 0 <= t <= t0, F^t(e_0) has ones exactly at the cells -t, -t+2, ..., t.
(2) For 0 <= s <= t0, the state Y_s := F^(t0+s)(e_0) is: the cells p - s + 2i and p - s + 2i + 1 carry B_s(i), for
    i = 0, ..., s ("blocks"; 2s + 2 cells for s < t0), and the remaining cells p - s - 1 - u, u = 0, ..., n - 2s - 3
    ("exterior") carry 1 iff u is odd. For s = t0 there is no exterior and the 2s + 2 = n + 1 block cells are the n cells
    of the ring, the cell p - s = p + s + 1 being the left cell of block 0 and the right cell of block s; both
    prescriptions give 1.

*Proof.* (1) is the argument of Lemma R1 of `PROOF_154.md`: let x have ones exactly at -t, -t+2, ..., t, with
t <= t0 - 1, so that these cells, the zeros between them and the cells -t-1, t+1 are 2t + 3 <= n different cells. A one
has two zero neighbours (010 -> 0); a zero between two ones gives 101 -> 1; the cell t + 1 has the code
(1, 0, x_(t+2)) and the cell -t-1 the code (x_(-t-2), 0, 1), both with image 1 by (I3); every other cell has no
neighbour among -t, ..., t and has the code 000.
(2), s = 0: by (1), Y_0 has ones at -t0, -t0 + 2, ..., t0, i.e. at the cells p, p - 2, p - 4, ..., p - 2 t0 = p + 1
(mod n). So the block cells p, p + 1 carry 1 = B_0(0), and the exterior cell p - 1 - u carries 1 iff u is odd
(u = 0, ..., n - 3). Note that the exterior, read from its other end (the cells p + s + 2 + u'), has the same
description, because its length n - 2s - 2 is odd.
Step s -> s + 1, for s <= t0 - 1. Left cell c = p - s + 2i of block i: its left neighbour is the right cell of block
i - 1, or for i = 0 the exterior cell u = 0, with value 0 = B_s(-1); its code is (B_s(i-1), B_s(i), B_s(i)), with image
B_s(i-1) + B_s(i) = B_(s+1)(i); and c = p - (s+1) + 2i + 1 is the right cell of block i at step s + 1. Right cell
c = p - s + 2i + 1 of block i: its code is (B_s(i), B_s(i), B_s(i+1)) (for i = s the right neighbour is the exterior
cell next to the blocks, with value 0 = B_s(s+1)), with image B_(s+1)(i+1); and c = p - (s+1) + 2(i+1) is the left cell
of block i + 1 at step s + 1. Exterior: if it has at least 3 cells, the cell u = 0 has the code (1, 0, 1) (its
neighbours are the exterior cell u = 1 and the left block cell, both 1), image 1 = B_(s+1)(0), and it is the left cell
of block 0 at step s + 1; the same at the other end, with image 1 = B_(s+1)(s+1); an exterior cell with both neighbours
in the exterior has the code 010 or 101 and changes its value, which is the prescription for step s + 1 (u is replaced
by u - 1). If the exterior is a single cell (s = t0 - 1), its neighbours are the two outer block cells, both 1; its
image is 1, which is the common value prescribed for s + 1 = t0. []

**Proposition S. PROVED, n = 2^k - 1, k >= 2.** F^(n-1)(e_j) = 1^n and F^n(e_j) = 0 for every cell j. Hence no edge of
G1 leaves {0}: {0} is a closed class of G1.

*Proof.* By rotation let j = 0. t0 = 2^(k-1) - 1, and B_(t0)(i) = 1 for all 0 <= i <= t0, because
(1 + z)^(2^m - 1) = (1 + z^(2^m))/(1 + z) = 1 + z + ... + z^(2^m - 1) over GF(2). By Lemma S(2), Y_(t0) = F^(2 t0)(e_0) =
F^(n-1)(e_0) = 1^n, and F(1^n) = 0. By Lemma `lem:edge` of the paper an edge {0} -> C needs a cell j such that the orbit
of e_j ends on C != {0}. []

Remarks. (i) For odd n that is not of the form 2^k - 1, Lemma S(2) shows F^(n-1)(e_0) != 1^n (row t0 of Pascal's
triangle mod 2 contains a zero unless t0 = 2^j - 1, by Lucas' theorem; this standard fact is used here only and is
tested in S3); whether the orbit reaches 0 later is not decided here. (ii) With Theorem A (as given):
at n = 2^k - 1 the set of noise-selected cycles is a union of closed classes, and {0} is a closed class; that it is the only
one holds trivially at n = 3 (there {0} is the only cycle: the non-zero states are e_j, F(e_j) and 1^3 = F^2(e_j), which
all end in 0 by Proposition S; Table 2 lists one periodic state), is computed at n = 7 and 15 (Table 3), and is open
beyond (verification report, point V6). (iii) k* >= 1 at these n does not need this: it is
Corollary C5(i).

**What remains open for class 122.**
* Even n: whether CB is selected. The computed pattern (selected at 4, 6, 8, 12, 14, 16, 20, 22, 24, 26; not at 10, 18)
  is not explained; nothing is added here to `PROOF_154.md`, Section 7.1. **OPEN.**
* Even n: when CB is selected, whether all the other codes are carried by selected cycles (true at 8, 12, 16, 20, 22;
  false at 6, 14, and at 4 by the table of `PROOF_154.md`). **COMPUTED ONLY**, even n = 6..22 (Table 3).
* Odd n: the exact value k* = 1 (that every code other than 010 has k_v <= 1). **COMPUTED ONLY**, odd n = 9..21
  (`mechanisms.csv`, Table 4). At n = 7 and 15 the closed class is {0} alone (Table 3), so there k_v >= 1 for all seven
  non-zero codes.
* Uniqueness of the closed class at any n. **COMPUTED ONLY**, n = 5..22 (Table 3; one closed class at every n).

## 5. Status of every claim, and the weakest step

| claim | status | depends on |
|---|---|---|
| Lemma C1 | PROVED (n >= 3) | rule table |
| Lemma C2 | PROVED (n >= 3) | Lemma C1 |
| Lemma C3 | PROVED (n >= 3) | Lemma C1 |
| Lemma C4 | PROVED (n >= 3), after one correction of the statement | - |
| Theorem C | PROVED (n >= 3) | Lemmas C1 to C3 |
| Corollary C5 | PROVED (odd n >= 3; even n >= 4) | Theorem C, Lemma C4, `lem:kzero` of the paper |
| Lemma S | PROVED (odd n >= 3) | rule table |
| Proposition S | PROVED (n = 2^k - 1, k >= 2) | Lemma S, `lem:edge` of the paper |
| seed does not return at odd n other than 2^k - 1 | OPEN | - |
| {0} the only closed class at n = 2^k - 1 | trivial at n = 3 ({0} is the only cycle); COMPUTED ONLY (n = 7, 15); OPEN beyond | - |
| k* = 1 at odd n | COMPUTED ONLY (odd n = 9..21) | `mechanisms.csv` |
| selection of CB at even n | COMPUTED ONLY (even n = 4..26, existing table); OPEN in general | - |

**The weakest step** is Step 1/Step 2 of the proof of Theorem C: the passage from "the number of chains is constant
around the cycle" to "every chain has exactly one successor chain, which consists of its children only" (Lemma C2(c)),
and then the use of Lemma C3 along that successor sequence. It is a counting argument on a structure (chains) that I
defined for this proof; the tests P2 and P3 check its two ingredients on all states for n <= 18, and P2b checks
Lemma C2(c) itself (chains computed from the definition; equal chain numbers imply that the chains of F y are exactly
the child sets) on all states for n <= 14. The successor sequence around a whole cycle is not tested separately (by
Theorem C there is no cycle on which it could be observed). Theorem C as a whole is tested by brute force for n = 3..24 (Table 2: the only
periodic states with 010 are the two checkerboards, at every even n; none at odd n). The reduction "we may assume
r = 1" uses the reflection symmetry of rule 122; for a rule without that symmetry the argument would need the mirror
lemmas written out. No reader other than the author has checked the proof (the state before the independent verification
of 8 December 2026, `VERIFICATION_open_94_122.md`; see the header); nothing is formalised.

For Lemma S the delicate point is the bookkeeping at the two ends of the exterior and its last cell; the explicit form
is tested at every step for all odd n = 3..601 and n = 1023, 2047, 4095, 8191 (`scripts/09_seed_122_odd.py`, Table 5).

Scripts: `scripts/06_check_122.py` (own code; the comparison TD uses the repository's `proofs_94_26/ring.py` and
`data/ring_size/mechanisms.csv`), output `out/06_check_122.json`, `out/06_check_122.log`; `scripts/09_seed_122_odd.py`, output
`out/09_seed_122_odd.json`, `.log`; tables by
`scripts/08_make_tables.py`.

## 6. Computations (verbatim copy of `out/tables_122.md`)

### Table 1. Exhaustive tests (`scripts/06_check_122.py` -> `out/06_check_122.json`)

| test | statement tested | range | cases | violations |
|---|---|---|---|---|
| P1a | Lemma C1(a): isolated one -> 1 0 1 one step later | n = 3..18, all states | 1114111 | 0 |
| P1b | Lemma C1(b): isolated one in F y has zeros at distance 0, 2 and an isolated parent at distance 1 in y | n = 3..18, all states | 835587 | 0 |
| P1c | Lemma C1(c): child j+1 (j-1) of an isolated one j is isolated iff y_(j+3) = 0 (y_(j-3) = 0) | n = 3..18, all states | 1114111 | 0 |
| P2 | Lemma C2: number of chains does not increase | n = 3..18, all states | 523890 | 0 |
| P2b | child sets and Lemma C2(c): child sets: sizes m - 1 + l + r, disjoint, union = I(F y); equal chain numbers => chains of F y = child sets | n = 3..14, all states with an isolated one | 26516 | 0 |
| P3 | Lemma C3: a shrinking end stays shrinking | n = 3..18, all states | 557026 | 0 |
| P4 | Lemma C4: every state except 1^n contains 010 or has a flip containing 010 | n = 3..18, all states | 524264 | 0 |
| TC | Theorem C: every periodic state with 010 is a checkerboard state | n = 3..24, all states | 24744 | 0 |
| TD | Corollary C5 against the repository: 010 on the closed class iff n even and the checkerboard is in it; mechanisms.csv: k_010 = 1 at odd n | n = 5..22 (ring.g1) and the rule-122 rows of mechanisms.csv (n = 8..22) | 33 | 0 |

### Table 2. Periodic states of rule 122 that contain 010 (TC), all 2^n states

| n | periodic states | periodic states with 010 | of these not a checkerboard |
|---|---|---|---|
| 3 | 1 | 0 | 0 |
| 4 | 7 | 2 | 0 |
| 5 | 11 | 0 | 0 |
| 6 | 9 | 2 | 0 |
| 7 | 1 | 0 | 0 |
| 8 | 31 | 2 | 0 |
| 9 | 73 | 0 | 0 |
| 10 | 83 | 2 | 0 |
| 11 | 89 | 0 | 0 |
| 12 | 193 | 2 | 0 |
| 13 | 287 | 0 | 0 |
| 14 | 199 | 2 | 0 |
| 15 | 101 | 0 | 0 |
| 16 | 559 | 2 | 0 |
| 17 | 1123 | 0 | 0 |
| 18 | 1233 | 2 | 0 |
| 19 | 1293 | 0 | 0 |
| 20 | 2987 | 2 | 0 |
| 21 | 5335 | 0 | 0 |
| 22 | 4315 | 2 | 0 |
| 23 | 2301 | 0 | 0 |
| 24 | 4513 | 2 | 0 |

### Table 3. Closed classes of G1 for rule 122 by the repository code `proofs_94_26/ring.py` (TD)

| n | cycles | closed classes | codes missing on the closed class | checkerboard cycle in the closed class | {0} in the closed class |
|---|---|---|---|---|---|
| 5 | 6 | 1 | [2] | - | yes |
| 6 | 5 | 1 | [1, 3, 4, 6, 7] | yes | yes |
| 7 | 1 | 1 | [1, 2, 3, 4, 5, 6, 7] | - | yes |
| 8 | 8 | 1 | [] | yes | yes |
| 9 | 19 | 1 | [2] | - | yes |
| 10 | 27 | 1 | [2] | no | no |
| 11 | 25 | 1 | [2] | - | no |
| 12 | 21 | 1 | [] | yes | yes |
| 13 | 29 | 1 | [2] | - | yes |
| 14 | 46 | 1 | [1, 3, 4, 6, 7] | yes | yes |
| 15 | 51 | 1 | [1, 2, 3, 4, 5, 6, 7] | - | yes |
| 16 | 80 | 1 | [] | yes | yes |
| 17 | 120 | 1 | [2] | - | yes |
| 18 | 167 | 1 | [2] | no | no |
| 19 | 229 | 1 | [2] | - | no |
| 20 | 289 | 1 | [] | yes | yes |
| 21 | 379 | 1 | [2] | - | yes |
| 22 | 466 | 1 | [] | yes | yes |

### Table 4. `data/ring_size/mechanisms.csv`, rule 122 (TD)

| n | k* | k_c for the codes 000..111 | k_010 |
|---|---|---|---|
| 8 | 0 | 0-0-0-0-0-0-0-0 | 0 |
| 9 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 10 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 11 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 12 | 0 | 0-0-0-0-0-0-0-0 | 0 |
| 13 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 14 | 1 | 0-1-0-1-1-0-1-1 | 0 |
| 15 | 1 | 0-1-1-1-1-1-1-1 | 1 |
| 16 | 0 | 0-0-0-0-0-0-0-0 | 0 |
| 17 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 18 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 19 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 20 | 0 | 0-0-0-0-0-0-0-0 | 0 |
| 21 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 22 | 0 | 0-0-0-0-0-0-0-0 | 0 |

### Table 5. The orbit of a single one on odd rings (`scripts/09_seed_122_odd.py` -> `out/09_seed_122_odd.json`)

Odd ring sizes tested: 304 (all odd n = 3..601 and 1023, 2047, 4095, 8191). Ring sizes where the explicit form of Lemma S fails at some step: S1 none, S2 none. Ring sizes with F^(n-1)(e_0) = 1^n: 3, 7, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095, 8191 (test S3, "exactly the n = 2^k - 1, and then F^n(e_0) = 0": violations none). All single flips of 0 followed to their cycle at n = 3, 7, 15: all end in 0: True.

## 7. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, together with `proofs_open_c/PROOF_122.md` and Section 7.1
of `verify_ring_size/part2_154/PROOF_154.md`, before it opened the reports of the two
verifications, and tested them with programs of its own: `SECOND_READING_122.md` in the repository root, with its programs and outputs in `second_reading_122/`.
In this document it found no wrong statement; in the count of the children of a chain one line was missing (O3). Its
findings on this document:

| finding | place | change |
|---|---|---|
| O2 (wording that claimed more than is proved) | Section 4a, remark (ii) | "a union of closed classes, one of which is {0}" could be read as: {0} is selected at every n = 2^k - 1. That is proved at n = 3, computed at n = 7 and 15 and open beyond, as the rest of the remark says. Now "a union of closed classes, and {0} is a closed class" |
| O3 (a missing line in a proof) | Section 2, the paragraph on children before Lemma C2 | the formula for the number of children, which Step 2 of the proof of Theorem C uses, needs that the m + 1 candidates of one chain are different cells; no reason was given. The reader's reason is added. The count is tested on all states for n = 3..14 in `second_reading_122/brute.py` |
| O5 (entries that were overtaken; a title) | header; Section 0, row "k* = 1 exactly at odd n" | the statuses for odd n, for the selection of CB and for the number of closed classes are those of 8 December 2026: they are unchanged, and a dated note in the header says what is proved or computed since. The title of the row could be read as "at odd n and only there" (k* = 1 also at n = 4, 6, 10, 14, 18, 30); it is now "k* = 1 at every odd n" |

O1, O4 and O6 of that report concern the two other documents: see the note at the head of Section 7.1 of `PROOF_154.md`
and Section 7 of `proofs_open_c/PROOF_122.md`.

The changes were made by Claude in the conversation that started the reading, not by the reading session. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root); what was changed after that was not read again.
