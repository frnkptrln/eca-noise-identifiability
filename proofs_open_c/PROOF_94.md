# Rule 94: the number of rotations of C_Z, and the ring sizes n = 3 and n = 4

Date: 2026-12-15. Branch `open-cases-c`. Nothing outside `proofs_open_c/` was changed.

Starting point: `paper/ring_size_paper.tex`, Subsection `sec:open` [6.2], paragraph "Rule 94": "Not determined by a proof is
the number of rotations of C_Z. [...] The ring sizes n = 3 and n = 4 are not covered (Remark `94:rem:small` [3.44])."
Both gaps are closed here.

Status words: **PROVED** (complete argument below, every step justified), **COMPUTED** (range stated), **OPEN**.

Citations: results of the paper are named by their LaTeX labels, with the number in brackets that they carry in the paper update of the open pull request (branch `paper-open-cases-update`, commit a2a248e, `paper/ring_size_paper.pdf` built 14 December 2026 from its `ring_size_paper.tex`), e.g. Lemma `lem:edge` [2.3]. The labels of Subsection `sec:later` [6.3] (`22:prop:*`, `94:thm:zero`, `94:thm:emptyK`, `122:*`) exist only in that version, not yet on `main`.

Note of 23 December 2026, added by Claude: in version 3 of the paper the results of this file are Propositions `94:prop:three` [3.45] and `94:prop:four` [3.46], Corollary `94:cor:all` [3.47] and Theorem `94:thm:emptyK` [6.6](c), (d). The paragraph "Rule 94" of Subsection `sec:open` [6.2] that is quoted above and in Sections 0, 2 and 5 is no longer in the paper; Remark `94:rem:small` [3.44] now points to the two propositions, and the counts quoted at the end of Section 2 stand in Subsection `sec:later` [6.3], after Theorem `94:thm:emptyK`. The other numbers in brackets are the same in version 3.

## 0. Result in brief

| # | statement | status |
|---|---|---|
| Theorem R | Let n = 6k + 2 >= 8. If n is a power of two, C_Z = {0}. Otherwise sigma^(n/2) C_Z = C_Z, and the cycles sigma^i C_Z, i = 0, ..., n/2 - 1, are pairwise distinct: there are exactly **n/2** distinct rotations of C_Z. | **PROVED** for every such n (no result of the paper is used) |
| Corollary R | For n >= 8 with 3 not dividing n, the number of cycles with empty frozen set ({0} and the cycles of doubled words) that lie in the closed class K of Theorem `94:thm:main` [3.43](ii) is: n/2 if n = 2 (mod 6) and n is not a power of two (all of them cycles of doubled words); 1, namely {0}, if n = 2^m with m odd; 0 otherwise. | **PROVED**, given Theorem D of `proofs_open_94_122/PROOF_94_zero_8.md` (which rests on Theorem `94:thm:main` [3.43](ii) of the paper) |
| Proposition S3 | n = 3: the cycles are {000} and the three fixed points with two ones; G1 has the unique closed class {{000}}; Sel = {{000}}, gamma_min = 3; k_000 = 0 and k_v = 1 for the seven other codes; **k* = 1**. | **PROVED** (by hand; uses Lemmas `lem:kzero` [2.2], `lem:edge` [2.3] and Theorem `thm:A` [2.8] of the paper); recomputed from the definitions without Theorem A |
| Proposition S4 | n = 4: the cycles are {0000}, {0101}, {1010}; G1 has the unique closed class {{0101}, {1010}}; Sel = {{0101}, {1010}}, gamma_min = 2; k_010 = k_101 = 0 and k_v = 1 for the six other codes; **k* = 1**. | **PROVED** (same) ; recomputed from the definitions without Theorem A |
| Corollary S | Rule 94, every n >= 3: **k* = 1 if 3 \| n or n = 4, and k* = 0 otherwise.** | **PROVED** (Propositions S3, S4 and Theorem `94:thm:main` [3.43] of the paper) |

What this changes in the paper's paragraph on rule 94: "Not determined by a proof is the number of rotations of
C_Z" becomes Theorem R (the computed values n/2 at n = 14, 20 and in Table 6 of `PROOF_94_zero_8.md` are instances);
"the ring sizes n = 3 and n = 4 are not covered" becomes Propositions S3 and S4. The values at n = 3 and n = 4 differ
in mechanism from Theorem `94:thm:main` [3.43]: at n = 3 the zero state, not the crystal, is selected (a single flip leaves the
crystal phases, as Remark `94:rem:small` [3.44] says), and at n = 4 the two checkerboards are.

## 1. Setting and what is used

Definitions of Section `sec:setting` [Section 2] of the paper: ring Z_n, cells = indices mod n, states x in {0,1}^n,
(Fx)_i = f(x_(i-1), x_i, x_(i+1)), sigma the rotation (sigma x)_i = x_(i-1), resistance, cycles, V, gamma, Sel,
k_v, k*, the one-flip graph G1 and its closed classes. Rule 94: f = 1 on 001, 010, 011, 100, 110 and f = 0 on
000, 101, 111. Words are written from the cell 0 on.

From `proofs_open_94_122/PROOF_94_zero_8.md` (verified in `VERIFICATION_open_94_122.md`): the doubled words and the
word Z, recalled now, and, for Corollary R only, its Theorem D. Lemma 5(a) of that file is re-derived below (Step 1),
so Theorem R does not depend on that file except for the definitions.

*Doubled words.* Let n be even and h = n/2. For v in {0,1}^h (indices mod h) and p in {0,1}, Delta_p(v) is the state
whose cells 2i + p and 2i + p + 1 both carry v_i. (tau v)_i = v_(i+1).

*The word Z.* For n = 6k + 2 (k >= 1): Z = 1^6 00 (111100)^(k-1) = Delta_0(v1) with v1 = 1110 (110)^(k-1), and C_Z is
the cycle on which the orbit of Z ends.

*Polynomials.* A = GF(2)[x]/(x^h - 1). A word v in {0,1}^h is identified with v(x) = sum_i v_i x^i in A. Then
tau v = x^(-1) v (because (tau v)(x) = sum_i v_(i+1) x^i). Put

    lambda = 1 + x^(-1) = x^(-1) (1 + x),       so that (1 + tau) v = lambda v.

Write h = 2^e q with q odd, and Phi(x) = 1 + x + ... + x^(q-1). Over GF(2), x^h - 1 = (x^q - 1)^(2^e) =
(x + 1)^(2^e) Phi(x)^(2^e), and gcd(x + 1, Phi) = 1 because Phi(1) = q = 1 in GF(2). By the Chinese remainder
theorem A = A_0 x A_1 with A_0 = GF(2)[x]/((x + 1)^(2^e)) and A_1 = GF(2)[x]/(Phi^(2^e)); pi_0, pi_1 are the
projections. "a = b (mod Phi^(2^e))" means pi_1(a) = pi_1(b).

## 2. Theorem R

**Theorem R. PROVED.** Let n = 6k + 2 >= 8. (a) If n is a power of two, C_Z = {0}. (b) Otherwise the set
Stab = {i in Z_n : sigma^i C_Z = C_Z} equals {0, n/2}; hence sigma^(n/2) C_Z = C_Z, the cycles sigma^i C_Z with
0 <= i < n/2 are pairwise distinct, and they are all the rotations of C_Z: n/2 cycles.

### Step 1: F on doubled words

(1a) *Representation.* A doubled word y that is not constant has exactly one representation y = Delta_p(v). If
Delta_0(v) = Delta_1(v') = y, then for every i the cells 2i + 1 and 2i + 2 give v_i = y_(2i+1) = v'_i and
v'_i = y_(2i+2) = v_(i+1); so v is constant and y is constant. The constant states are 0 = Delta_p(0) and
1 = Delta_p(J), J = 1^h, for both p.

(1b) *An action of A.* For a doubled word y = Delta_p(v) and a in A put y * a = Delta_p(a v). This is well defined:
for non-constant y by (1a); for y = 0 it gives 0; for y = 1 it gives Delta_p(a J) = Delta_p(a(1) J), independent of p
(x J = J, so a J = a(1) J with a(1) in GF(2) the sum of the coefficients of a). Clearly (y * a) * b = y * (ab).

(1c) *Rotation.* sigma Delta_0(v) = Delta_1(v) and sigma Delta_1(v) = Delta_0(x v). The first is immediate. For the
second, (sigma Delta_1(v))_(2i+2) = Delta_1(v)_(2i+1) = v_i and (sigma Delta_1(v))_(2i+3) = Delta_1(v)_(2i+2) = v_i,
so the cells 2(i+1), 2(i+1)+1 carry v_i: this is Delta_0(w) with w_(i+1) = v_i, that is w = x v. Consequences:
sigma (y * a) = (sigma y) * a (check both phases: sigma Delta_0(a v) = Delta_1(a v) = Delta_1(v) * a and
sigma Delta_1(a v) = Delta_0(x a v) = Delta_0(x v) * a), and sigma^2 y = y * x (sigma^2 Delta_0(v) = Delta_0(x v),
sigma^2 Delta_1(v) = sigma Delta_0(x v) = Delta_1(x v)).

(1d) *F.* For rule 94, f(a, b, b) = a + b and f(a, a, b) = a + b (mod 2): f(000) = 0, f(100) = 1, f(011) = 1,
f(111) = 0, f(001) = 1, f(110) = 1. In Delta_0(v) the cell 2i has the code (v_(i-1), v_i, v_i) and the cell 2i + 1 the
code (v_i, v_i, v_(i+1)); both images are sums of two consecutive letters, and the cells 2i + 1, 2i + 2 of the image
both carry v_i + v_(i+1). So F Delta_0(v) = Delta_1((1 + tau) v) = Delta_1(lambda v). In Delta_1(v) the cells 2i + 1
and 2i + 2 have the codes (v_(i-1), v_i, v_i) and (v_i, v_i, v_(i+1)), so the cells 2i + 2, 2i + 3 of the image carry
v_i + v_(i+1): F Delta_1(v) = Delta_0(x lambda v). (This is Lemma 5(a) of `PROOF_94_zero_8.md`.) With (1c):

    F y = sigma (y * lambda)   for every doubled word y,   hence   F^t y = sigma^t (y * lambda^t)  (t >= 0),

the second by induction: F^(t+1) y = sigma((sigma^t (y * lambda^t)) * lambda) = sigma^(t+1)(y * lambda^(t+1)).

### Step 2: the cycle C_Z

*Case q = 1 (n a power of two).* Then (1 + x)^(2^e) = 1 + x^h = 0 in A, so lambda^(2^e) = 0 and
F^t Z = sigma^t Delta_0(lambda^t v1) = 0 for t >= 2^e. So C_Z = {0}: this is (a).

*Case q >= 3.* (i) pi_0(lambda) = x^(-1)(1 + x) is nilpotent in A_0; pi_1(lambda) is a unit of A_1 (x is a unit, and
1 + x is a unit because gcd(1 + x, Phi^(2^e)) = 1).

(ii) pi_1(v1) is a unit of A_1. The zeros of v1 = 1110 (110)^(k-1) are exactly the places 3, 6, ..., 3k, so
v1 = J + w with w = x^3 + x^6 + ... + x^(3k). First, pi_1(J) = 0: (x + 1) J = x^h - 1 = 0 in A and pi_1(x + 1) is a
unit. Second, telescoping, (x^3 + 1) w = x^(3k+3) + x^3 = x^(h+2) + x^3 = x^2 + x^3 in A (h = 3k + 1). With
x^3 + 1 = (x + 1)(x^2 + x + 1) and pi_1(x + 1) a unit: pi_1((x^2 + x + 1) w) = pi_1(x^2), a unit; a factor of a unit
of a commutative ring is a unit, so pi_1(w) = pi_1(v1) is a unit.

(iii) By (1d), F^t Z = sigma^t Delta_0(lambda^t v1). By (i) and (ii), pi_1(lambda^t v1) is a unit, in particular
lambda^t v1 != 0, so no state of the orbit of Z is 0 and C_Z != {0}. The only constant periodic state is 0
(F 1 = 0 because f(111) = 0), so every state of C_Z is a non-constant doubled word. Fix an even t1 >= 2^e such that
F^(t1) Z lies on C_Z (any even t1 beyond the transient). Then

    y0 := F^(t1) Z = sigma^(t1) (Z * lambda^(t1)) = Z * (x^(t1/2) lambda^(t1)) = Delta_0(u),
    u = x^(t1/2) lambda^(t1) v1,   pi_0(u) = 0  (t1 >= 2^e, (i)),   pi_1(u) a unit of A_1  ((i), (ii)).

### Step 3: the stabiliser as a congruence

Let i in Z_n. sigma^i C_Z is the cycle through sigma^i y0 (F commutes with sigma), so i is in Stab iff
sigma^i y0 is in C_Z = {F^s y0 : s >= 0}, i.e. iff sigma^i y0 = sigma^s (y0 * lambda^s) for some s >= 0, i.e. iff

    sigma^(i - s) y0 = y0 * lambda^s = Delta_0(lambda^s u)     for some s >= 0.                     (3.1)

The right side is a non-constant doubled word of phase 0 (it is sigma^(-s) F^s y0, a rotation of a state of C_Z).
If i - s is odd (n is even, so the parity of i - s is defined), the left side is
sigma (y0 * x^((i-s-1)/2)) = Delta_1(x^((i-s-1)/2) u), non-constant of phase 1, and (3.1) fails by (1a). If
i - s = 2a (mod n), the left side is y0 * x^a = Delta_0(x^a u), and (3.1) says x^a u = lambda^s u in A. As pi_0(u) = 0
and pi_1(u) is a unit, this holds iff x^a = lambda^s (mod Phi^(2^e)). With lambda = x^(-1)(1 + x) and b = a + s, this
is (1 + x)^s = x^b (mod Phi^(2^e)), and i = s + 2a = 2b - s. Conversely, if s >= 0 and b satisfy the congruence, then
i := 2b - s satisfies (3.1) with a = b - s. Hence

    Stab = { 2b - s mod n  :  s >= 0, b in Z, (1 + x)^s = x^b (mod Phi^(2^e)) }.                    (3.2)

(2b mod n, where n = 2h, depends only on b mod h.) (corrected after verification, VERIFICATION_open_c.md, finding V2)

### Step 4: Stab is contained in {0, h}

(4a) *x has order exactly h modulo Phi^(2^e).* x^h = 1 in A. Let j >= 1 with Phi^(2^e) | x^j - 1, j = 2^(e') q' with
q' odd. Let zeta be a primitive q-th root of unity in an algebraic closure of GF(2) (q is odd); zeta != 1 and
zeta^q = 1, so Phi(zeta) = 0 and zeta is a root of Phi^(2^e) of multiplicity at least 2^e. Since
x^j - 1 = (x^(q') - 1)^(2^(e')) and x^(q') - 1 has simple roots (q' odd), the multiplicity of zeta in x^j - 1 is
2^(e') if zeta^(q') = 1 and 0 otherwise. So q | q' and e' >= e, that is h | j.

(4b) *Reflection.* The map theta(a(x)) = a(x^(-1)) is a ring automorphism of A (x^(-1) = x^(h-1) and (x^(-1))^h = 1).
theta(Phi) = x^(-(q-1)) Phi, so theta maps the ideal Phi^(2^e) A onto itself and induces an automorphism of A_1. If
(1 + x)^s = x^b (mod Phi^(2^e)), applying theta gives (1 + x^(-1))^s = x^(-b), i.e. x^(-s)(1 + x)^s = x^(-b), so
x^(b-s) = x^(-b) and x^(2b - s) = 1 (mod Phi^(2^e)). By (4a), h | 2b - s. By (3.2), Stab is contained in {0, h}.

### Step 5: h lies in Stab

*Case e = 0 (h odd).* A_1 = GF(2)[x]/(Phi), and Phi is squarefree (it divides x^q - 1, which has simple roots), so
A_1 is a finite product of finite fields of characteristic 2 and its unit group has odd order (each factor
GF(2^d)^* has order 2^d - 1). Let T be the order of pi_1(1 + x); T is odd. (s, b) = (T, 0) satisfies the congruence,
so -T mod n lies in Stab, and h | T by Step 4. T and h are odd, so T/h is odd and -T = h(-T/h) = h (mod 2h).

*Case e >= 1 (h even).* Let S = GF(2)[z]/(Phi(z)), a finite product of fields of characteristic 2 (as above), with
unit group of odd order; z is a unit of S with z^q = 1. Put w = z^((q+1)/2) in S, so w^2 = z and w^q = 1. Let
R = S[eps]/(eps^2) and kappa: GF(2)[y] -> R the ring homomorphism with kappa(y) = w + eps. In characteristic 2,
kappa(y)^2 = w^2 + eps^2 = z, so kappa(Phi(y)^2) = kappa(Phi(y^2)) = Phi(z) = 0 (Phi(y)^2 = Phi(y^2) over GF(2)).
*kappa has kernel exactly (Phi(y)^2):* write p(y) = p0(y^2) + y p1(y^2); then
kappa(p) = (p0(z) + w p1(z)) + eps p1(z), which is 0 iff Phi(z) divides p0(z) and p1(z) in GF(2)[z], and then
Phi(y^2) = Phi(y)^2 divides p0(y^2) and p1(y^2), hence p. So kappa induces an injective ring homomorphism from
B = GF(2)[y]/(Phi(y)^2) into R. In B, y is a unit (y^(2q) - 1 = (y + 1)^2 Phi(y)^2).

Compute in R, with Y = w + eps: Y^q = w^q + q w^(q-1) eps = 1 + w^(-1) eps (q odd, eps^2 = 0, w^q = 1);
Y^(-1) = w^(-1) + w^(-2) eps (check: (w + eps)(w^(-1) + w^(-2) eps) = 1 + 2 w^(-1) eps = 1). So

    G := Y + Y^(-1) = g + (1 + w^(-2)) eps = g (1 + w^(-1) eps),   g = w + w^(-1) = w^(-1)(1 + z),

and g is a unit of S (1 + z is a unit since gcd(1 + z, Phi(z)) = 1). Let T0 be the order of g in S^*; T0 is odd. Then
G^(T0) = g^(T0) (1 + T0 w^(-1) eps) = 1 + w^(-1) eps = Y^q. By injectivity, in B:

    (y + y^(-1))^(T0) = y^q.                                                                         (5.1)

Let psi: B -> A_1 be the ring homomorphism with psi(y) = x^(2^(e-1)); it is well defined because
psi(Phi(y)^2) = Phi(x^(2^(e-1)))^2 = (Phi(x)^(2^(e-1)))^2 = Phi(x)^(2^e) = 0 in A_1. It maps y^(-1) to x^(-2^(e-1)).
Apply psi to (5.1) and use x^(2^(e-1)) + x^(-2^(e-1)) = (x + x^(-1))^(2^(e-1)):

    (x + x^(-1))^(s') = x^(2^(e-1) q) = x^(h/2)   in A_1,      s' = 2^(e-1) T0.

Then (1 + x)^(2s') = (1 + x^2)^(s') = (x (x + x^(-1)))^(s') = x^(s' + h/2) in A_1. So (s, b) = (2s', s' + h/2)
satisfies the congruence of (3.2), and 2b - s = h lies in Stab.

### Step 6: conclusion

By Steps 4 and 5, Stab = {0, h} for q >= 3. Stab is the stabiliser of C_Z in the rotation group Z_n, so the rotations
of C_Z form one orbit of n/|Stab| = n/2 cycles, and sigma^i C_Z = sigma^(i') C_Z iff i - i' is in {0, h}: the cycles
sigma^i C_Z, 0 <= i < h, are pairwise distinct. This is (b). []

**Corollary R. PROVED, given Theorem D of `PROOF_94_zero_8.md`.** Let n >= 8, 3 not dividing n, and K the closed
class of Theorem `94:thm:main` [3.43](ii). The cycles with empty frozen set that lie in K are: the n/2 cycles sigma^i C_Z
(0 <= i < n/2), all of them cycles of doubled words, if n = 2 (mod 6) and n is not a power of two; the single cycle
{0} if n = 2^m with m odd; none otherwise.

*Proof.* Theorem D(a): none if n = 4 (mod 6) or n is odd. Theorem D(b): for n = 2 (mod 6) they are the cycles
sigma^i C_Z, and C_Z = {0} iff n is a power of two; a power of two is 2 (mod 6) iff its exponent is odd. Count by
Theorem R. For n not a power of two the states of C_Z are non-constant doubled words (Step 2 (iii)). []

In the paper's numbers (`sec:open` [6.2]): "7 of 9 at n = 14, 10 of 45 at n = 20" are 14/2 and 20/2; "0 of 5 at n = 10 and
0 of 33 at n = 22" are Theorem D(a).

## 3. The ring sizes n = 3 and n = 4

Notation: x = x_0 x_1 ... x_(n-1); the code of the cell i is (x_(i-1), x_i, x_(i+1)). F commutes with sigma, so the
image of a rotation of x is the same rotation of F x.

**Proposition S3. PROVED.** Rule 94, n = 3. The cycles are {000} and the fixed points 110, 011, 101 (m = 4). G1 has
the edges 110 -> {000}, 011 -> {000}, 101 -> {000} and no others; {{000}} is its unique closed class. Hence
Sel = {{000}} and gamma_min = m - 1 = 3. k_000 = 0 and k_v = 1 for the seven other codes; k* = 1.

*Proof.* Images. 000 -> 000 (code 000). 111 -> 000 (code 111). 100: the cells 0, 1, 2 have the codes 010, 100, 001,
all mapped to 1, so 100 -> 111 -> 000; by rotation every state with one 1 goes to 111 and then to 000. 110: the cells
0, 1, 2 have the codes 011, 110, 101, mapped to 1, 1, 0; so 110 -> 110, and by rotation the three states with two ones
are fixed. So the cycles are the four listed, and the orbit of every state with one or three ones ends on {000}.
Edges (Lemma `lem:edge` [2.3]): every flip of 000 has one 1, so no edge leaves {000}. Every flip of 110 has one or three
ones (010, 100, 111), so its orbit ends on {000}; by rotation the same for 011 and 101. Thus {{000}} is the only
strongly connected component without leaving edge, i.e. the unique closed class, and Theorem `thm:A` [2.8] gives
Sel = {{000}}, gamma_min = m - 1 = 3.
Indices. By Lemma `lem:kzero` [2.2], k_000 = 0 and k_v >= 1 for v != 000 (000 contains only the code 000). The flip
100 of the selected state 000 contains 010, 100, 001 (cells 0, 1, 2): k_v <= 1 for these (Lemma `lem:kzero` [2.2]). The path
000, 100, 111 has resistance 1 (one flip, then a step of F), so R({000} -> D_111) <= 1 and, by `eq:kv` [(1)] with
C = {000}, k_111 <= gamma({000}) + 1 - gamma_min = 1. The state 110 contains 011, 110, 101 (cells 0, 1, 2). An in-tree
rooted at {110} is {000} -> {110}, {011} -> {000}, {101} -> {000}; its weight is at most 2 + 1 + 1 = 4, because the step
from 000 to 110 has resistance H(F 000, 110) = 2, and 011 + e_1 = 001, 101 + e_0 = 001 end on {000}. So
gamma({110}) <= 4 and, by `eq:kv` [(1)] with C = {110}, k_v <= 4 + 0 - 3 = 1 for v in {011, 110, 101}. []

**Proposition S4. PROVED.** Rule 94, n = 4. The cycles are {0000}, {0101}, {1010} (m = 3). G1 has the edges
{0000} -> {0101}, {0000} -> {1010}, {0101} -> {1010}, {1010} -> {0101} and no others; its unique closed class is
K = {{0101}, {1010}}. Hence Sel = K and gamma_min = m - 1 = 2. k_010 = k_101 = 0 and k_v = 1 for the six other
codes; k* = 1.

*Proof.* Images, by the codes of the cells 0, 1, 2, 3. 0000 -> 0000. 1111 -> 0000 (code 111). 1000: codes 010, 100,
000, 001, so 1000 -> 1101. 1101: codes 111, 110, 101, 011, so 1101 -> 0101. 1100: codes 011, 110, 100, 001, so
1100 -> 1111 -> 0000. 1010: codes 010, 101, 010, 101, so 1010 -> 1010, and by rotation 0101 -> 0101. By rotation: the
four states with one 1 go to a state with three ones and then to a checkerboard (e_j -> sigma^j 1101 -> sigma^j 0101:
to 0101 for even j and to 1010 for odd j, since sigma(0101) = 1010); the four states with three ones are the
sigma^j 1101 and go to a checkerboard; the four states with two adjacent ones go to 1111 and then to 0000. So the cycles
are the three listed.
Edges (Lemma `lem:edge` [2.3]): the flips of 0000 are the e_j, which end on 0101 (j = 0, 2) and on 1010 (j = 1, 3). The flips
of 1010 are 0010 = e_2 and 1000 = e_0, which end on 0101, and 1110 = sigma(1101) and 1011 = sigma^3(1101), which end on
sigma(0101) = 1010, i.e. on 1010 itself. By rotation the flips of 0101 end on 1010 or on 0101. So the edges are the
four listed. {0000} has leaving edges; {{0101}, {1010}} is strongly connected and has none; it is the unique closed
class, and Theorem `thm:A` [2.8] gives Sel = K, gamma_min = m - 1 = 2.
Indices. The states of K contain exactly the codes 010 and 101 (computed above for 1010; 0101 is a rotation), so
k_010 = k_101 = 0 and k_v >= 1 otherwise (Lemma `lem:kzero` [2.2]). The flips of the selected state 1010 contain: 1110 the
codes 011, 111, 110 (cells 0, 1, 2); 0010 the codes 000, 001, 100 (cells 0, 1, 3). So k_v <= 1 for these six codes
(Lemma `lem:kzero` [2.2]). []

**Corollary S. PROVED.** For rule 94 and every n >= 3: k* = 1 if 3 | n or n = 4, and k* = 0 otherwise.

*Proof.* n = 3, 4: Propositions S3, S4. n >= 5: Theorem `94:thm:main` [3.43](i) for 3 | n (n >= 6) and (ii) for 3 not
dividing n. []

## 4. Checks

Scripts in `scripts/`, outputs in `out/r94/`. All checks passed; no statement had to be changed after a check.

| statement | check | range | output |
|---|---|---|---|
| Theorem R, by the dynamics alone | Z iterated under rule 94 until a state repeats; C_Z = the states from the first repeated one on; for every i in Z_n the test sigma^i y0 in C_Z gives Stab; C_Z has no 101 | every n = 6k + 2 <= 200 whose cycle has at most 3 * 10^6 states: 27 ring sizes (n = 98, 122, 134, 158, 188, 194 not followed); Stab = {0, n/2} at each non-power of two, Stab = Z_n and C_Z = {0} at n = 8, 32, 128 | `out/r94/check94_rotations.txt` (D) |
| Theorem R, the algebra of Steps 2, 4, 5 | A1: gcd(v1, Phi^(2^e)) = 1; A2: the order of x mod Phi^(2^e) is h; A3: e = 0: (1+x)^N = 1 mod Phi, e >= 1: (y + y^-1)^N = y^q mod Phi(y)^2 and (x + x^-1)^(2^(e-1) N) = x^(h/2) mod Phi(x)^(2^e), with N the (odd) exponent lcm(2^(ord_d 2) - 1 : d \| q, d > 1) of S^* | all 162 n = 6k + 2 <= 1000 that are not powers of two | `out/r94/check94_rotations.txt` (A) |
| Corollary R against the whole one-flip graph | `scripts/g1ring` (own C code, all 2^n states, G1 by Lemma `lem:edge` [2.3]): cycles without 101 in the closed class | n = 8, 10, 11, 13, 14, 16, 17, 19, 20, 22, 23, 25, 26, 28, 29: in K 1, 0, 0, 0, 7, 0, 0, 0, 10, 0, 0, 0, 13, 0, 0 (n = 8: the cycle {0}); all as predicted | `out/r94/g1_count_doubled_in_K.txt` |
| Propositions S3, S4 without Theorem A | `scripts/direct.py`: V by a 0-1 search over all paths, gamma by Edmonds' algorithm on every root, k_v by `eq:kv` [(1)] | n = 3, 4 (and, as a test of the script, n = 5..8 of rule 94 and n = 6, 7 of rule 35: k* = 0, 1, 0, 0 and 1, 0, the known values; the outputs of these test runs had not been stored, and the runs were repeated on 23 December 2026) | `out/r94/direct94_n3_4.txt`; test runs: `out/r94/direct94_n5_8.txt`, `out/r94/direct35_n6_7.txt` |

The direct computation at n = 3 gives V({000}, A) = 2 and V(A, {000}) = 1 for the three fixed points A,
gamma = 3, 4, 4, 4, and k_v = 0, 1, 1, 1, 1, 1, 1, 1 (codes 000 to 111); at n = 4 it gives gamma = 3, 2, 2 for
{0000}, {0101}, {1010} and k_v = 1, 1, 0, 1, 1, 0, 1, 1. These are the values of Propositions S3 and S4.

## 5. Status table

| claim | status | depends on |
|---|---|---|
| Theorem R(a) (C_Z = {0} for n a power of two) | PROVED | Step 1 (rule table) |
| Theorem R(b) (exactly n/2 rotations; sigma^(n/2) C_Z = C_Z) | PROVED | Steps 1 to 6; nothing from the paper |
| Corollary R (cycles with empty frozen set in K: n/2, 1 or 0) | PROVED | Theorem R; Theorem D of `PROOF_94_zero_8.md`, which rests on Theorem `94:thm:main` [3.43](ii) |
| Propositions S3, S4 (n = 3, 4) | PROVED | rule table; Lemmas `lem:kzero` [2.2], `lem:edge` [2.3], Theorem `thm:A` [2.8] |
| Corollary S (k* for every n >= 3) | PROVED | S3, S4, Theorem `94:thm:main` [3.43] |

Nothing about the questions named in the paper's paragraph on rule 94 is left OPEN by this file. Not addressed: the
period and the transient of C_Z (computed values in `out/r94/check94_rotations.txt`), and V(C, C') > 1.

## 6. Weakest steps (named by the author)

1. **Step 5, case e >= 1.** It passes through the ring of dual numbers S[eps] and two homomorphisms (kappa, psi); an
   error in the injectivity of kappa or in the well-definedness of psi would break it. Both are checked by the identity
   A3, computed directly in GF(2)[y]/(Phi(y)^2) and in A_1 for every e >= 1 case among the 162 ring sizes, and by the
   dynamics at the 13 followed ring sizes with h even (n = 20, 44, 56, 68, 80, 92, 104, 116, 140, 152, 164, 176, 200).
2. **Step 3, the phase argument.** It needs that the states of C_Z are not constant, which uses q >= 3 (Step 2 (iii)).
   For n a power of two the statement is (a), proved separately.
3. **Corollary R** inherits everything Theorem D needs, in particular Theorem `94:thm:main` [3.43](ii) and the classification
   of live windows in the paper (`94:lem:live` [3.35]); see Section 6 of `PROOF_94_zero_8.md`. Theorem R itself does not.
4. Propositions S3 and S4 are finite case checks by hand; they were recomputed from the definitions (without Theorem A
   and without G1) by `scripts/direct.py`.

## 7. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, with the steps of Theorem R re-derived by hand and with
programs of its own: `SECOND_READING_open_c_94.md` in the repository root, with its programs and outputs in
`second_reading_open_c_94/`. It read the lines of `VERIFICATION_open_c.md` on this document after that work. It found no
wrong statement and no gap. Its three findings concern the record of a check and sentences that the later state of the
repository has overtaken:

| finding | place | change |
|---|---|---|
| O1 (a test without stored output) | Section 4, last row of the table; `scripts/run_all.sh` | the row names test runs of `scripts/direct.py` (rule 94 at n = 5..8, rule 35 at n = 6, 7) whose output was not stored and which `run_all.sh` did not make. The runs were repeated on 23 December 2026 with the same result (k* = 0, 1, 0, 0 and 1, 0); the outputs are stored, the two calls are in `run_all.sh`, and the row names the files |
| O2 (references to a paragraph that the paper no longer has) | header | the paragraph "Rule 94" of Subsection `sec:open` that this file quotes is not in version 3 of the paper, where the results of this file have numbers of their own. The quoted sentences are unchanged; a dated note in the header gives the present places |
| O3 (the companion document) | `proofs_open_94_122/PROOF_94_zero_8.md` | that file lists as COMPUTED ONLY and OPEN what Theorem R and Propositions S3, S4 prove; a dated note in its header and in the `README.md` of its folder now points here |

The changes were made by Claude in the conversation that started the reading, not by the reading session. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root); what was changed after that was not read again.

Claude
