# Class 22: partial results (the case stays open)

Date: 2026-12-08. Branch `open-cases-a`. Second target, reached after `PROOF_35.md` was finished.

Independent verification (2026-12-08): `VERIFICATION_open_35_22.md` in the repository root, with its own
code and outputs in `verify_open_35_22/`.

Note of 23 December 2026, added by Claude: R(n) has since been computed for n = 3..30, see
`proofs_open_c/COMPUTED_22_37_45_73.md` of 15 December 2026 (`k* = 0` at n = 26..29; at n = 30 the zero state is
selected alone and `k* = 1`); for n >= 31 it is open. The entries "n = 3..25", "**OPEN** for n >= 26" and "rest on
this computation alone" below describe the state of 8 December 2026.

**Summary.** The paper reports as computed: `k* >= 1` at n = 8, 14, 15, 16 in the range 8..22, where the
zero state is selected alone; and the report proves, for `4 | n`, that no single flip leaves the zero
state iff n is a power of two (Proposition R22). This file does **not** turn the pattern into a theorem
for all n. It proves the part of the mechanism that concerns the single flip `e_0` on three infinite
families of n, reduces a part of the rest to one statement about the one-flip graph, `R(n)`, and computes
that statement for n = 3..25. `R(n)` for all n is **OPEN**, and so is the full set of n at which the
single flip dies.

Status words: **PROVED**, **PROVED FOR n IN …**, **COMPUTED** (range stated), **OPEN**.

---

## 0. Definitions used

Section 2 of `paper/ring_size_paper.tex` (`sec:setting`) as it stands; see `PROOF_35.md`, Section 0,
for the list. From the paper: Lemma `lem:kzero`, Lemma `lem:edge`, Lemma `lem:closure` (if C is selected
and `V(C,C') = 1` then C' is selected), Lemma `lem:sym` (rotation invariance), Theorem A (`thm:A`: Sel
is a union of closed classes of G1; if the closed class is unique it equals Sel and `gamma_min = m - 1`).

Rule 22 is "exactly one of the three cells is 1": `f(a,b,c) = 1` iff `a + b + c = 1` (sum in the
integers); over GF(2), `f = a + b + c + abc`. `F(0^n) = 0^n`, so `{0^n}` is a cycle; it is written `{0}`.
A cell *has window sum* `w` in a state x if `x_{i-1} + x_i + x_{i+1} = w`; `Fx = 0` iff no cell has
window sum 1.

*The seed.* The orbit of `e_0` is called the seed orbit, `C_seed` the cycle on which it ends; "the seed
returns" means that the seed orbit reaches `0^n` (`C_seed = {0}`). By rotation invariance this does not
depend on the cell.

*Rule 90.* `(F_90 x)_i = x_{i-1} + x_{i+1}` (mod 2). States are identified with elements of
`GF(2)[X]/(X^n - 1)` (on the line Z: of `GF(2)[X, X^{-1}]`), the state with ones at the cells of a set A
being `sum_{i in A} X^i`; then `F_90` is multiplication by `X + X^{-1}`, and `R_t = (X + X^{-1})^t` is the
rule-90 orbit of `e_0`. `R_t` is supported on the cells of the parity of t (on a ring: if n is even).

*The statement R(n).* "On the ring of n cells, every cycle of rule 22 has a directed path of G1 to {0}."

---

## 1. Statements and their status

| # | statement | status |
|---|---|---|
| 22.1 | `{0}` is a closed class of G1 iff the seed returns | PROVED, all n >= 3 |
| 22.2 | on the line Z the seed orbit is `R_t` at even t and `R_t + R_{t-1}` at odd t | PROVED |
| 22.3 | on the ring the seed orbit equals the line orbit as long as `2t + 1 <= n` | PROVED, all n >= 3 |
| 22.4 | for `n = 2^k - 2` (k >= 3), `n = 2^k - 1` (k >= 2), `n = 2^k` (k >= 2) the seed returns, at time exactly `2^{k-1}` | PROVED (for `2^k` the return itself is Proposition R22 of the report, which states no return time; the time `2^{k-1}` is proved here for all three families, and the two other families are new here) |
| 22.5 | for `n ≡ 0 (mod 4)`: the seed returns iff n is a power of two | PROVED in the report (Proposition R22); proof restated |
| 22.6 | for `n ≡ 0 (mod 4)`, n not a power of two: `C_seed` contains all eight codes | PROVED |
| 22.7 | (a) zero selected alone implies the seed returns; (b) for `n ≡ 0 (mod 4)`, n not a power of two, the zero state is not selected alone; (c) for n in the families of 22.4, `{0}` is a closed class of G1 | PROVED |
| 22.8 | if the zero state is selected alone and n >= 7: `k_000 = 0`, `k_v = 1` for the other seven codes, `k* = 1` | PROVED (n = 4, 5, 6: the same values, COMPUTED; n = 3: `k* = 2`, COMPUTED) |
| 22.9 | if R(n) holds: G1 has a unique closed class K, `Sel = K`, `gamma_min = m - 1`, `{0}` is selected; zero is selected alone iff the seed returns; for `n ≡ 0 (mod 4)`, `n >= 8`: `k* = 1` if n is a power of two and `k* = 0` otherwise | PROVED conditional on R(n) |
| R(n) | every cycle reaches `{0}` in G1 | COMPUTED for n = 3..25 (always within two edges); **OPEN** for n >= 26 |
| 22.10 | for 3 <= n <= 25: zero is selected alone iff the seed returns iff n in {3, 4, 5, 6, 7, 8, 14, 15, 16}; `k* >= 1` exactly at these n | COMPUTED, exhaustive, n = 3..25 (the one-flip graph and the codes on K), combined with 22.1, 22.8, 22.9 and Theorem A; no argument beyond n = 25 |
| — | the set of all n at which the seed returns | **OPEN**. It contains the families of 22.4 and no multiple of 4 other than powers of two; computed members outside the families: 5, 61 (here, n <= 64), and 121, 125, 241, 253 (repository, `seed_orbits.csv` and the report) |
| — | `k*` for n >= 26 | **OPEN**. If R(n) is known, 22.9 gives it when the seed returns and when `n ≡ 0 (mod 4)`; for the other n one also needs the codes on the cycles of K |

What the paper's sentence on class 22 becomes: "`k* >= 1` where the zero state is selected alone" is
22.8 (proved, with the value `k* = 1`); "the zero state is selected alone at n = 8, 14, 15, 16 and at no
other n of 8..22" is recomputed here and extended to 3..25 (22.10); for all n it depends on R(n) and on the
set of n at which the seed returns.

---

## 2. Proofs

**Lemma 22.1.** `{0}` is a closed class of G1 iff the seed returns.

*Proof.* By `lem:edge`, `{0} -> C'` is an edge of G1 iff the orbit of some `0^n + e_j = e_j` ends on
`C' != {0}`. `e_j = sigma^j e_0` and `F sigma = sigma F`, `sigma 0^n = 0^n`; so this happens for some j
iff the seed orbit does not end on `{0}`. A node without out-edges is a strongly connected component by
itself and no edge leaves it; a closed class `{0}` has no out-edge. ∎

**Lemma 22.2 (line).** On Z, let `y_t` be the rule-22 orbit of `e_0`. Then `y_t = R_t` for even t and
`y_t = R_t + R_{t-1}` for odd t (the two supports are disjoint, having different parity).

*Proof.* Induction on t; `y_0 = R_0`.
*Even t to t + 1.* `y_t = R_t` lies on the cells of the parity of t, so no two of its ones are adjacent.
At a cell i of the other parity, `x_i = 0` and "exactly one" of `(a, 0, c)` is `a + c` mod 2, which is
`R_{t+1}(i)`. At a cell i of the parity of t both neighbours are 0 and the cell keeps its value
`R_t(i)`. So `y_{t+1} = R_{t+1} + R_t`.
*Odd t to t + 1.* `y_t = R_t + R_{t-1}`. At a cell i of the parity of t: the neighbours are
`a = R_{t-1}(i-1)`, `c = R_{t-1}(i+1)` and the cell is `R_t(i) = a + c`; the triple `(a, a+c, c)` is one of
000, 110, 011, 101, with window sum 0 or 2; the new value is 0. At a cell i of the parity of `t + 1`:
`b = R_{t-1}(i)`, `a = R_t(i-1)`, `c = R_t(i+1)`, and `f = a + b + c + abc` equals `a + c = R_{t+1}(i)` iff
`b(1 + ac) = 0`, that is, iff `b = 1` implies `a = c = 1`. If `b = R_{t-1}(i) = 1`, then
`a = R_{t-1}(i-2) + R_{t-1}(i)` and `c = R_{t-1}(i) + R_{t-1}(i+2)`, so the condition is

    (*)   R_{t-1} has no two ones at distance 2.

`t - 1 = 2s` is even and `R_{2s} = ((X + X^{-1})^s)^2 = R_s(X^2)` (squaring is additive over GF(2)): the
ones of `R_{2s}` are the cells 2p with `R_s(p) = 1`. Two of them at distance 2 would be two adjacent ones
of `R_s`, which lies on one parity class. So (*) holds and `y_{t+1} = R_{t+1}`. ∎

*Explicit forms.* Let `T = 2^j`.
(a) `R_T = X^T + X^{-T}` (repeated squaring).
(b) `R_{T-1} = sum_{i=0}^{T-1} X^{-(T-1)+2i}`: all cells of `[-(T-1), T-1]` of the parity of `T - 1`.
Indeed `(X + X^{-1})` times this sum telescopes to `X^T + X^{-T} = (X + X^{-1}) R_{T-1}`, and
`GF(2)[X, X^{-1}]` has no zero divisors.
(c) If `j >= 2`: `R_{T-2} = R_{T/2 - 1}(X^2)`, and `T/2 - 1` is odd, so by (b) `R_{T-2}` is the set of
cells `≡ 2 (mod 4)` in `[-(T-2), T-2]`.
Hence for `j >= 2`: `y_{T-2}` = the cells `≡ 2 (mod 4)` of `[-(T-2), T-2]`, and

    y_{T-1} = { i in [-(T-1), T-1] : i odd or i ≡ 2 (mod 4) };                      (2.1)

inside `[-(T-1), T-1]` the zeros of `y_{T-1}` are exactly the cells `≡ 0 (mod 4)`. Also `y_1` = cells
-1, 0, 1 and `y_3` = cells -3, ..., 3 without 0.

**Lemma 22.3 (ring = line before the wrap).** On the ring `Z_n`, for every t with `2t + 1 <= n`, the
state `F^t e_0` is `y_t` read on the cells `-t, ..., t` (which are different cells of the ring), and 0
elsewhere.

*Proof.* Induction on t. Let the claim hold for t and let `2(t+1) + 1 <= n`, so the cells
`-(t+1), ..., t+1` are different. A cell i of this window has the ring neighbours `i - 1`, `i + 1`
taken in the window or, for `i = ±(t+1)`, one neighbour outside it or equal to the other end `∓(t+1)`
(if `n = 2t + 3`); in each case that neighbour carries 0 at time t on the ring, as on the line, because
the support at time t is inside `[-t, t]`. So the new value at i is that of the line. A cell outside the
window has all three cells of its neighbourhood outside `[-t, t]`, value 0. ∎

**Proposition 22.4.** For `n = 2^k - 2` with `k >= 3`, `n = 2^k - 1` with `k >= 2`, and `n = 2^k` with
`k >= 2`, the seed orbit on `Z_n` reaches `0^n` at time exactly `T = 2^{k-1}`.

*Proof.* "Exactly": at every time `t < T` the state is non-zero, because it is given by Lemma 22.3 or
is displayed below. `n = 3`: `100 -> 111 -> 000`. `n = 4`: `e_0 ->` cells 3, 0, 1 `-> 0` (cell 2 has
window sum 2, the others 2, 3, 2). Now let `k >= 3`, so `T >= 4` and `T - 1 ≡ 3 (mod 4)`.

*`n = 2^k - 1 = 2(T-1) + 1`.* By Lemma 22.3 the ring state at time `T - 1` is (2.1), and the window
`[-(T-1), T-1]` is the whole ring. A zero is a cell `i ≡ 0 (mod 4)`, `|i| <= T - 4`; its neighbours are
odd cells of the window, both 1: window sum 2. A one at an odd cell i has the even neighbours `i - 1`,
`i + 1`, one of which is `≡ 2 (mod 4)`; that one lies in the window (for `i = T - 1` it is `T - 2`, for
`i = -(T-1)` it is `-(T-2)`) and carries 1: window sum >= 2. A one at a cell `≡ 2 (mod 4)` has two odd
neighbours in the window: window sum 3. No cell has window sum 1, so the state at time T is `0^n`.

*`n = 2^k = 2(T-1) + 2`.* By Lemma 22.3 the ring state at time `T - 1` is (2.1) on the window and 0 at
the one cell outside it, the cell `T ≡ -T`. The cells of the window have the window sums just computed
(the ends `±(T-1)` have a one at `±(T-2)`). The cell T has the neighbours `T - 1` and `-(T-1)`, both 1:
window sum 2. So the state at time T is `0^n`.

*`n = 2^k - 2 = 2(T-2) + 2`.* By Lemma 22.3 the ring state at time `T - 2` is `y_{T-2}`: ones at
`c_r = -(T-2) + 4r`, `r = 0, ..., L`, `L = (T-2)/2 >= 1`, with `c_L = T - 2`. On the ring,
`c_0 = c_L + 2` (as `n = 2T - 2`), so the cell `T - 1` lies between the ones `c_L` and `c_0`; all other
gaps between cyclically consecutive ones have three zeros. Apply F: a one is isolated and stays; the
cell `T - 1` has window sum 2 and stays 0; every other neighbour of a one has window sum 1 and becomes
1; the cells `c_r + 2`, `r < L`, have window sum 0. So at time `T - 1` the ones are `c_r - 1, c_r, c_r + 1`
for all r, except the cell `T - 1 = c_L + 1 = c_0 - 1`. In this state every one has a neighbouring
one (the blocks are `{c_0, c_0 + 1}`, `{c_L - 1, c_L}` and `{c_r - 1, c_r, c_r + 1}` for `0 < r < L`),
and every zero (the cells `c_r + 2` for `r < L`, and `T - 1`) has two ones as neighbours. No cell has
window sum 1; the state at time T is `0^n`. ∎

**Proposition 22.5 (report, Proposition R22).** Let `4 | n`. On `Z_n` the seed orbit is `R_t` at even t and
`R_t + R_{t-1}` at odd t, with `R_t = (X + X^{-1})^t` in `GF(2)[X]/(X^n - 1)`. The seed returns iff n is
a power of two.

*Proof* (the report's argument, restated). The induction of Lemma 22.2 works on the ring: the parity
classes exist because n is even, and (*) holds because `R_{2s} = R'_s(X^2)`, where `R'_s` is the rule-90
orbit on the ring `Z_{n/2}` (the map `Y -> X^2` from `GF(2)[Y]/(Y^{n/2} - 1)` to `GF(2)[X]/(X^n - 1)` is
well defined, additive, multiplicative, and sends the cell p to the cell 2p, injectively), and `R'_s`
lies on one parity class of `Z_{n/2}` because `n/2` is even. So the seed returns iff `R_t = 0` for some
t, iff `X^n - 1` divides `(1 + X)^{2t}` for some t. Write `n = 2^a m` with m odd;
`X^n - 1 = (X^m - 1)^{2^a}`. If `m = 1`, `(1 + X)^n = X^n + 1`. If `m > 1`,
`X^m - 1 = (X - 1)(1 + X + ... + X^{m-1})`, and the second factor has degree >= 1 and the value `m ≡ 1`
at `X = 1`, so it has an irreducible factor other than `1 + X`. ∎

**Lemma 22.6.** Let `4 | n`, n not a power of two, `n = 2^a m` with m odd, `m >= 3`, `a >= 2`,
`D = 2^a`. Then `C_seed` contains a state `e_p + e_{p+D}`, and the states of `C_seed` jointly contain all
eight codes.

*Proof.* For `t = 2^j`, Proposition 22.5 gives the seed state `R_t = X^t + X^{-t}`: ones at the cells u
and `-u`, `u = 2^j mod n`, at distance `2u = 2^{j+1} mod n`. Choose j so large that the seed orbit has
entered `C_seed` by time `2^j`, and such that `2^{j+1-a} ≡ 1 (mod m)` (possible: 2 is a unit mod m);
then `2^{j+1} ≡ 2^a (mod n)`. With `p = -u` the state is `z = e_p + e_{p+D}`, and `D >= 4`,
`n - D = 2^a (m - 1) >= 8`. It contains 010 (cell p), 100 (cell p + 1), 001 (cell p - 1) and 000
(cell p + 2). By Proposition 22.5 the next states are `z_1 = (X + X^{-1}) z + z` and
`z_3 = (X + X^{-1})^3 z + (X + X^{-1})^2 z`.
`z_1` has ones at `p - 1, p, p + 1` and `p + D - 1, p + D, p + D + 1` (six different cells): it contains
111 (cell p), 110 (cell p + 1), 011 (cell p - 1; the cell p - 2 is 0 because `n - D >= 8`).
If `a = 2` (`D = 4`): the cell p + 2 of `z_1` is 0 between the ones p + 1 and p + 3: code 101.
If `a >= 3` (`D >= 8`): `(X + X^{-1})^2 z` has ones at `p ± 2`, `p + D ± 2`, and `(X + X^{-1})^3 z` at
`p ± 1, p ± 3, p + D ± 1, p + D ± 3`; since `D >= 8` and `n - D >= 8` these twelve cells are different
and none of them is p. So `z_3` has a zero at p between ones at p - 1 and p + 1: code 101. ∎

**Corollary 22.7.** (a) If the zero state is selected alone, the seed returns. (b) For `4 | n`, n not a
power of two, the zero state is not selected alone. (c) For n in the families of Proposition 22.4,
`{0}` is a closed class of G1.

*Proof.* (a) Sel is a union of closed classes (Theorem A); if `Sel = {{0}}` then `{0}` is a closed
class; Lemma 22.1. (b) (a) and Proposition 22.5. (c) Lemma 22.1 and Proposition 22.4. ∎

**Proposition 22.8.** If `Sel = {{0}}` and `n >= 7`, then `k_000 = 0`, `k_v = 1` for every other code,
and `k* = 1`.

*Proof.* `0^n` contains only the code 000, so `k_000 = 0` and `k_v >= 1` otherwise (`lem:kzero`). By
`eq:kv` with `C = {0}` and `gamma({0}) = gamma_min`: `k_v <= R({0} -> D_v)`. The path
`0^n, e_0, F e_0, F^2 e_0, F^3 e_0` has resistance 1. `e_0` contains 010, 100, 001. By Lemma 22.3
(`n >= 7`), `F e_0` is the block of ones at the cells -1, 0, 1 and contains 111, 011, 110, and
`F^3 e_0` is `y_3`, ones at ±1, ±2, ±3 and a zero at 0: code 101. ∎

**Theorem 22.9 (conditional).** Suppose R(n) holds. Then:
(i) G1 has a unique closed class K, K is the set of cycles that can be reached from `{0}` in G1,
`Sel = K`, `gamma_min = m - 1`, and `{0}` is selected.
(ii) The zero state is selected alone iff the seed returns. In that case `k* = 1` if `n >= 7`.
(iii) If `4 | n` and `n >= 8`: `k* = 1` if n is a power of two, and `k* = 0` otherwise.
(iv) If n is in one of the families of Proposition 22.4 and `n >= 7`: `Sel = {{0}}` and `k* = 1`.

*Proof.* (i) As in `PROOF_35.md`, Part 3: every closed class contains `{0}`, so it is unique and equal
to the set reachable from `{0}`; Theorem A. (ii) `K = {{0}}` iff `{0}` has no out-edge, Lemma 22.1;
Proposition 22.8. (iii) Powers of two: Proposition 22.5, (ii). Otherwise `{0} -> C_seed` is an edge of
G1 (`lem:edge`; the seed does not return), so `C_seed in K = Sel`, and `C_seed` contains all eight codes
(Lemma 22.6); `lem:kzero`. (iv) Proposition 22.4 and (ii). ∎

Without R(n), (iii) still gives: for `4 | n`, n not a power of two, *if the zero state is selected at
all*, then `k* = 0` (`lem:closure` puts `C_seed` in Sel).

**Computation of R(n) and Corollary 22.10.** `scripts/check22_graph.py` recomputes all cycles and G1
for n = 3..25 from `lem:edge`. In this range R(n) holds, the longest shortest path to `{0}` has 2 edges,
the closed class is `{{0}}` exactly at n = 3, 4, 5, 6, 7, 8, 14, 15, 16, and at every other n the cycles
of K jointly contain all eight codes. With Theorem A and 22.8 this is Corollary 22.10; `k* = 1` at
n = 7, 8, 14, 15, 16 by 22.8, and at n = 4, 5, 6 (and `k* = 2` at n = 3) by the direct computation
`out/check22_direct.txt`.

**The other rule of the class.** Rule 22 is its own mirror image; its complement is rule 151. By the
conjugation argument in the proof of Corollary 35 (`PROOF_35.md`), every statement above holds for
rule 151 with `0^n` replaced by `1^n` and every code by its complement. Not checked by a script.

---

## 3. Checks

| statement | check | range | output |
|---|---|---|---|
| 22.2 | simulation on a ring too large to wrap | t <= 1024 | `out/check22_seed.txt` (a) |
| 22.3 | ring against line | n = 3..200, all t with 2t + 1 <= n | (b) |
| 22.4 | simulation: the seed dies at time exactly `2^{k-1}` | k <= 13, i.e. n <= 8192, all three families | (c) |
| 22.4, 22.5 against the repository | `data/ring_size/seed_orbits.csv`, n = 4..256 | 19 family members; no multiple of 4 other than a power of two (n = 188, 196, 212, 220, 236, 244 are undetermined in that file) | (g) |
| 22.5 | seed orbit = `R_t` / `R_t + R_{t-1}` for t <= 4n; cycle of the seed found (Brent) and without 0 | n ≡ 0 (mod 4), n <= 160 (no n left undecided) | (d) |
| 22.6 | `C_seed` enumerated: all eight codes, contains `e_p + e_{p+D}` | n ≡ 0 (mod 4), n not a power of two, n <= 160 | (e) |
| return set | simulation | n = 3..64: returns at 3, 4, 5, 6, 7, 8, 14, 15, 16, 30, 31, 32, 61, 62, 63, 64 | (f) |
| 22.1, 22.9(i),(ii), R(n), 22.10 | all cycles and G1 from `lem:edge` | n = 3..25 | `out/check22_graph.txt` |
| agreement with `mechanisms.csv` (cycles, n_selected, cover, `k* >= 1`, gamma_min) | | n = 8..22 | `out/check22_graph.txt` |
| 22.1, 22.7(a), 22.8 (the `k_v` are asserted for n >= 8; for n = 7 the same values are printed, not asserted), 22.9 (`gamma_min = m - 1`, (ii), (iii); Sel is not compared with the closed class), 22.10 (asserted: zero is selected alone iff the seed returns; `k* >= 1` there; `k* = 0` at n = 12. The list of the n, and `k* = 0` at n = 9, 10, 11, are printed, not asserted), all from the definitions (no Theorem A): `gamma`, Sel, `k_v`, radius of 0 | direct | n = 3..12 | `out/check22_direct.txt` |

n = 23, 24, 25 are beyond the range of the repository's `mechanisms.csv` (8..22); there the values
(`k* = 0`, closed class of 49, 155, 107 cycles out of 95, 163, 132) rest on this computation alone.

---

## 4. Weakest steps, and what is open

1. **R(n) is not proved for any n >= 26.** Everything that says "selected" for large n is conditional
   on it. The computation shows only that for n <= 25 every cycle is at most two one-flip steps from
   `{0}`; the flips that lead to `0^n` were listed for n = 9, 12, 16 in an exploration that was not stored; they show no common
   pattern, and the periodic states of rule 22 are not described. A proof would need either that
   description or a quantity that one-flip steps can always lower.
2. **The seed return set is not determined.** Proposition 22.4 covers `2^k - 2, 2^k - 1, 2^k`;
   Proposition 22.5 excludes the other multiples of 4. The returns at n = 5, 61, 121, 125, 241, 253 are
   not explained, and nothing is proved for the other n with `4` not dividing n (the repository lists
   n = 242, 243 as undecided even numerically).
3. Within the proved part, the step most exposed to an index slip is **Proposition 22.4 for
   `n = 2^k - 2`** (the seam between `c_L` and `c_0`); it was checked by simulation for k <= 13.
   Lemma 22.6 for `a >= 3` (twelve different cells) is of the same kind; checked for n <= 160.
4. Proposition 22.5 is the report's Proposition R22; its proof was re-read and restated here, not
   only cited.
5. The transfer to rule 151 is by the general conjugation argument only.

## 5. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, in full, before it opened
`VERIFICATION_open_35_22.md`, and tested it with programs of its own: `SECOND_READING_22.md` in the repository root, with its programs and outputs in
`second_reading_22/`. It found no wrong statement among those tagged PROVED and no gap in a proof. Its five findings
concern wording, a range that a later document has overtaken, and the table of checks:

| finding | place | change |
|---|---|---|
| O1 (wording that claimed more than is proved) | Summary; Section 1, last row of the table and the paragraph after it; `README.md` of this folder | "reduces everything else to ... R(n)": given R(n), Theorem 22.9 determines `k*` only when the seed returns or 4 divides n; the set of n at which the seed returns is a second open question. Now "a part of the rest"; the row and the paragraph name what else is needed |
| O2 (ambiguous wording) | Section 1, row 22.9; Theorem 22.9(iii) | "If 4 divides n: `k* = 1` if n is a power of two (n >= 8), and `k* = 0` otherwise" could be read to include n = 4, where `k* = 1` (computed). Now "If 4 divides n and n >= 8: ..."; the same change in Proposition `22:prop:cond`(iii) of the paper |
| O3 (a range that was overtaken) | header of this file and of `README.md` | R(n) is given here as computed for n = 3..25 and OPEN for n >= 26; `proofs_open_c/COMPUTED_22_37_45_73.md` has n = 3..30. The entries are unchanged; a dated note is added |
| O4 (range of a check) | Section 3, row "22.4, 22.5 against the repository" | six multiples of 4 are undetermined in `seed_orbits.csv`; the row now names them |
| O5 (the description of a check) | Section 3, last row | the row named more than `scripts/check22_direct.py` asserts; it now says what is asserted. The script and its output are unchanged |

The report also has a supplement of its reader to O1 (if R(n) holds and n >= 7, then `k* <= 1`; a computation of the
seed for n = 3..300). No other session has read it, and it is not taken over here.

The changes were made by Claude in the conversation that started the reading, not by the reading session. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root); what was changed after that was not read again.

Claude
