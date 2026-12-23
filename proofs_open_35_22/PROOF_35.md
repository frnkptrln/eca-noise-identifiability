# Class 35: k* = 1 iff 3 | n, for every ring size n >= 3

Date: 2026-12-08. Branch `open-cases-a`. Nothing outside `proofs_open_35_22/` was changed.

Independent verification (2026-12-08): `VERIFICATION_open_35_22.md` in the repository root, with its own
code and outputs in `verify_open_35_22/`.

The statement was written down before the proof and before any lemma was checked by a script:
`CONJECTURE_35.md` (2026-12-08 13:35 CET). The theorem below is that conjecture; no part of it had to be
weakened. Two things were added while proving it: the hop lemma (Lemma 11), which the conjecture
needed for (C4) at n ≡ 1 (mod 3), and the case n = 3 of (C5).

Status words used here: **PROVED** (complete argument, every step justified below), **COMPUTED** (range
stated), **OPEN**.

---

## 0. Definitions used (pointers to `paper/ring_size_paper.tex`)

All of Section 2 of the paper (`sec:setting`) is used as it stands:

* ring `Z_n`, n >= 3, states `x in {0,1}^n`, `e_j`, flip `x + e_j`, rotation `(sigma x)_i = x_{i-1}`;
  rule number N: `f(a,b,c)` = bit of weight `2^(4a+2b+c)` of N; `(Fx)_i = f(x_{i-1}, x_i, x_{i+1})`;
* noise model `X_{t+1} = F(X_t) + Z_t`, resistance of a step `r(x,y) = H(Fx, y)`;
* cycle = orbit of a periodic state, m = number of cycles; `R(A -> B)`, `V(C,C') = R(C -> C')`;
  stochastic potential `gamma(C)` = least weight of a spanning in-tree rooted at C; `gamma_min`;
  `Sel` = set of noise-selected cycles (`gamma(C) = gamma_min`);
* a state *contains* the code `v = abc` if `(x_{i-1}, x_i, x_{i+1}) = v` for some cell i; `D_v`;
* `k_v = min_C [gamma(C) + R(C -> D_v)] - gamma_min`, `k* = max_v k_v` (`eq:kv`);
* one-flip graph G1 (nodes: cycles; edge `C -> C'` iff `V(C,C') = 1`), closed class (`sec:g1`).

Results of the paper that are used, and nothing else from it:

* **Lemma `lem:kzero`**: `k_v = 0` iff v is contained in a state of a selected cycle; `k_v <= 1` if
  some flip of some state of a selected cycle contains v.
* **Lemma `lem:edge`**: for cycles `C != C'`, `C -> C'` is an edge of G1 iff there are a state x of C
  and a cell j such that the orbit of `x + e_j` ends on C'. In particular, if x and `x + e_j` are both
  periodic and lie on different cycles, the two cycles are joined by edges of G1 in both directions.
* **Theorem A (`thm:A`)**: if G1 has a unique closed class K, then `Sel = K` and `gamma_min = m - 1`.

Rule 35 has the binary expansion 00100011, so `f(a,b,c) = 1` iff `abc in {000, 001, 101}`, that is

    f(a,b,c) = 1  iff  b = 0 and (a,c) != (1,0).                                   (0.1)

### Runs

Let x be a non-constant state. A *1-run* is a maximal cyclic interval of cells with value 1, a *0-run*
a maximal cyclic interval of cells with value 0. `kappa(x)` is the number of 1-runs (equal to the number
of 0-runs); `kappa = 0` for the two constant states. Number the 1-runs cyclically by `i in Z_kappa`;
1-run i occupies the cells `s_i, ..., s_i + p_i - 1`, the 0-run after it the cells
`s_i + p_i, ..., s_i + p_i + q_i - 1`, and `s_{i+1} = s_i + p_i + q_i (mod n)`. The *pair sequence* of x
is `((p_i, q_i))_{i in Z_kappa}`; `p_i, q_i >= 1` and `sum_i (p_i + q_i) = n`. `[P]` is 1 if P holds and
0 otherwise.

`c(x)` is the number of cells at which the code 101 is centred; `c(x) = #{i : q_i = 1}`.

Two sets of states:

* `S` = non-constant states that do not contain 101 = non-constant states with all `q_i >= 2`;
* `W` = states that contain neither 11 nor 000 = non-constant states with all `p_i = 1` and all
  `q_i in {1,2}` = cyclic words over the blocks `10` and `100`. (For n >= 3 the constant states contain
  000 or 11.)

`C_0 = {0^n, 1^n}`.

---

## 1. Theorem

**Theorem 35.** Let F be rule 35 on the ring of n >= 3 cells.

1. (*Conservation.*) `kappa(Fx) = kappa(x)` for every non-constant state x, and Fx is non-constant.
   `F(0^n) = 1^n`, `F(1^n) = 0^n`.
2. (*Periodic states.*) The periodic states are exactly `0^n`, `1^n`, the states of S and the states
   of W. `F^2 = sigma` on S and `F = sigma^{-1}` on W. A periodic state contains the code 101 iff
   `3 kappa(x) > n`; on W, `c(x) = 3 kappa(x) - n` is the number of blocks `10`.
3. (*Selection.*) G1 has a unique closed class, namely
   `K = { cycles C : kappa(C) <= ceil(n/3) }`. Hence `Sel = K` and `gamma_min = m - 1`.
   The cycles that are not selected are exactly the cycles of words over `10` and `100` with at least
   `a0 + 3` blocks `10`, where `a0 = 3 ceil(n/3) - n in {0,1,2}`.
4. (*Indices.*)
   * If `3 | n` and `n >= 6`: `k_101 = 1` and `k_v = 0` for the seven other codes; `k* = 1`.
   * If `n = 3`: `k_v = 1` for `v in {011, 101, 110}` and `k_v = 0` otherwise; `k* = 1`.
   * If `3` does not divide n (so `n >= 4`): `k_v = 0` for all eight codes; `k* = 0`.

   So for every `n >= 3`: **`k* = 1` if `3 | n` and `k* = 0` otherwise.**

**Corollary 35 (the class).** The same values of `k*` hold for rules 49, 59 and 115 at every `n >= 3`;
for rules 59 and 115 the code with `k_v = 1` at `3 | n`, `n >= 6`, is 010.

Status: Theorem 35 and Corollary 35 are **PROVED** for all n >= 3 (Sections 2–4). In addition the lemmas
were checked exhaustively for n = 3..18, with three shorter ranges: the run map of Lemma 1 with
positions for n <= 14, the computation of Theorem 35.3–4 from the definitions (without Theorem A) for
n <= 13, and Corollary 35 from the definitions for n <= 11 (table in Section 5). Two parts of lemmas are
not evaluated on all states by these scripts: the equality clause of Lemma 4 and Lemma 6(d).

The mechanism in one paragraph: rule 35 conserves the number kappa of runs of ones. A cycle is fixed by
kappa up to a rearrangement that single flips can perform, and it contains 101 exactly when it is
"overfull", `3 kappa > n`. A flip changes kappa by at most one; kappa can be lowered from every cycle, and
raised only while `3 kappa < n`. So the noise climbs to `kappa = ceil(n/3)` and no further. At `3 | n` the
top level is the crystal `(100)^{n/3}`, which just fails to be overfull.

---

## 2. Lemmas on the dynamics

**Lemma 1 (run map).** Let x be non-constant with pair sequence `((p_i, q_i))`. Then Fx is non-constant
with `kappa(x)` runs. Its 1-runs are, for `i in Z_kappa`, the intervals that start at
`S_i = s_i + p_i + [q_i >= 2]` and have length `P_i = max(q_i - 1, 1)`; 1-run i of Fx ends at the cell
`s_{i+1} - 1`, the last cell of 0-run i of x; and the 0-run after it has length
`Q_i = p_{i+1} + [q_{i+1} >= 2]`. With this numbering of the runs of Fx:

    (P_i, Q_i) = ( max(q_i - 1, 1),  p_{i+1} + [q_{i+1} >= 2] ).                    (2.1)

Also `F(0^n) = 1^n` and `F(1^n) = 0^n`.

*Proof.* By (0.1), `(Fx)_c = 0` at every cell with `x_c = 1`. Let c be a cell of 0-run i.
If c is its first cell, then `x_{c-1} = 1`, and `x_{c+1} = 0` iff `q_i >= 2`; so `(Fx)_c = [q_i = 1]`.
If c is not its first cell (possible only if `q_i >= 2`), then `x_{c-1} = 0` and `(Fx)_c = 1`.
Hence the ones of Fx inside 0-run i are: the single cell `s_i + p_i` if `q_i = 1`; the `q_i - 1` cells
`s_i + p_i + 1, ..., s_i + p_i + q_i - 1` if `q_i >= 2`. In both cases this is an interval of length
`P_i` that starts at `S_i` and ends at `s_i + p_i + q_i - 1 = s_{i+1} - 1`. The cells between this
interval and the next one, which starts at `S_{i+1}`, are `s_{i+1}, ..., S_{i+1} - 1`; there are
`S_{i+1} - s_{i+1} = p_{i+1} + [q_{i+1} >= 2] >= 1` of them and all are 0. So the intervals are the
1-runs of Fx, there are kappa of them, and Fx is non-constant. (For `kappa = 1` the index `i + 1` is i;
the argument only uses that the cell after a 0-run is a 1 and the cell before it is a 1, which holds for
n >= 2.) The constant states: `f(0,0,0) = 1`, `f(1,1,1) = 0`. ∎

So `kappa` is constant along every orbit, and the orbit of a non-constant state never reaches `C_0`.
For a cycle C, `kappa(C)` is the common value on its states.

**Lemma 2 (S).** `F(S) ⊂ S` and `F^2 x = sigma x` for every `x in S`. Hence every state of S is
periodic.

*Proof.* Let all `q_i >= 2`. By (2.1), `P_i = q_i - 1`, `Q_i = p_{i+1} + 1 >= 2`, `S_i = s_i + p_i + 1`;
so `Fx in S`. Apply Lemma 1 to Fx, whose 0-runs all have length `>= 2`: 1-run i of `F^2 x` starts at
`S_i + P_i + 1 = s_i + p_i + q_i + 1 = s_{i+1} + 1` and has length `Q_i - 1 = p_{i+1}`. So the ones of
`F^2 x` are the ones of x moved by one cell: `(F^2 x)_c = x_{c-1} = (sigma x)_c`. Then `F^{2n} x = x`. ∎

**Lemma 3 (W).** `F x = sigma^{-1} x` for every `x in W`. Hence every state of W is periodic, and the
cycle of `x in W` is the set of all rotations of x. `S ∩ W` is the set of the three rotations of
`(100)^{n/3}` (the *crystal*) if `3 | n`, and empty otherwise.

*Proof.* Let all `p_i = 1`, `q_i in {1,2}`. By Lemma 1, `P_i = 1` and
`S_i = s_i + 1 + [q_i = 2] = s_i + q_i = s_{i+1} - 1`. So the ones of Fx are the ones of x moved back
by one cell, `(Fx)_c = x_{c+1}`. The cycle of x is `{sigma^{-t} x}`, all rotations. A state of `S ∩ W`
has all pairs equal to `(1,2)`. ∎

**Lemma 4 (c does not increase).** For non-constant x: `c(Fx) = #{i : (p_i, q_i) = (1,1)} <= c(x)`,
with equality iff `p_i = 1` for every i with `q_i = 1`.

*Proof.* By (2.1), `Q_i = 1` iff `p_{i+1} = 1` and `q_{i+1} = 1`. ∎

**Lemma 5 (periodic states).** A state is periodic iff it is `0^n`, `1^n`, in S or in W.

*Proof.* "If": Lemmas 1, 2, 3. "Only if": let x be periodic and non-constant. If `c(x) = 0` then
`x in S` by definition. Let `c(x) >= 1`; we show `x in W`.

`c` does not increase along the orbit (Lemma 4) and the orbit returns to x, so c is constant on the
cycle. By Lemma 4, every periodic non-constant state y satisfies

    (A)   q_i(y) = 1  implies  p_i(y) = 1.

Let `I(y) = {i : q_i(y) = 1}`. With the numbering of Lemma 1, `I(Fy) = {i : (p_{i+1}, q_{i+1})(y) = (1,1)}`,
which by (A) is `{i : i + 1 in I(y)}`:

    (B)   I(Fy) = I(y) - 1     for every periodic non-constant y.

*Claim(d)*, for `d >= 0`: for every periodic non-constant state y and every `j in I(y)`, the pairs
`j - d, ..., j` of y all lie in `{(1,1), (1,2)}`.

Claim(0) is (A). Suppose Claim(d), let y be periodic and non-constant, `j in I(y)`, and write
`(p, q)` for the pair `j - d - 1` of y. The states `y' = Fy` and `y'' = F^2 y` are periodic and
non-constant, and by (B) `j - 1 in I(y')` and `j - 2 in I(y'')`.
Claim(d) for `y'` at `j - 1`: the pair `j - 1 - d` of `y'` has first entry 1; by (2.1) this entry is
`max(q - 1, 1)`. So `q <= 2`.
Claim(d) for `y''` at `j - 2`: the pair `j - 2 - d` of `y''` has first entry 1; by (2.1) applied to `y'`
this entry is `max(Q' - 1, 1)`, where `Q'` is the second entry of the pair `j - 2 - d` of `y'`, and by
(2.1) applied to y, `Q' = p + [q >= 2]`. So `p + [q >= 2] <= 2`.
If `q = 2` this gives `p = 1`. If `q = 1` then `p = 1` by (A). So `(p,q) in {(1,1), (1,2)}`, which
together with Claim(d) for y is Claim(d+1).

Now take `j in I(x)` (non-empty because `c(x) >= 1`) and `d = kappa - 1`: all pairs of x lie in
`{(1,1), (1,2)}`, that is, `x in W`. ∎

**Lemma 6 (levels).** (a) For `x in S`: `3 kappa(x) <= n`, with equality iff x is a crystal state.
(b) For `x in W`: `c(x) = 3 kappa(x) - n` and `2 kappa(x) <= n <= 3 kappa(x)`.
(c) A periodic state x contains 101 iff `3 kappa(x) > n`.
(d) Let x be any state, `kappa = kappa(x)`. The orbit of x ends on `C_0` if `kappa = 0`; on a cycle of
S-states with kappa runs if `kappa >= 1` and `3 kappa <= n`; on a cycle of W-states with
`c = 3 kappa - n >= 1` if `3 kappa > n`.

*Proof.* (a) `n = sum (p_i + q_i) >= 3 kappa`, with equality iff all pairs are `(1,2)`.
(b) `n = sum (1 + q_i) = 2 kappa + #{i : q_i = 2} = 2 kappa + (kappa - c)`.
(c) By Lemma 5 a periodic state that contains 101 is in W with `c >= 1`, so `3 kappa > n` by (b).
Conversely a periodic state with `3 kappa > n` is non-constant and not in S by (a), so it is in W with
`c = 3 kappa - n >= 1`.
(d) By Lemma 1 the cycle on which the orbit ends has kappa runs, and is `C_0` iff x is constant. Apply
Lemma 5, (a) and (b) to its states; a W-state with `3 kappa <= n` has `c = 0` and is in S. ∎

**Lemma 7 (flips and kappa).** For every state x and cell j (n >= 3):
`kappa(x + e_j) - kappa(x)` is `0` if `x_{j-1} != x_{j+1}`; `+1` if `x_{j-1} = x_j = x_{j+1}`; `-1` if
`x_{j-1} = x_{j+1} != x_j`.

*Proof.* `2 kappa(x)` is the number of cells i with `x_{i-1} != x_i`. The flip of cell j toggles exactly
the two indicators `[x_{j-1} != x_j]` and `[x_j != x_{j+1}]` (two different indicators, as n >= 3). ∎

---

## 3. Lemmas on the one-flip graph

Throughout, "the orbit of `x + e_j` ends on a cycle with `kappa(x + e_j)` runs" is Lemma 6(d), and a
cycle with a different number of runs is a different cycle.

**Lemma 8 (down).** From every cycle C with `kappa(C) >= 1` there is a directed path of G1 to a cycle
with `kappa(C) - 1` runs. Hence from every cycle there is a directed path of G1 to `C_0`.

*Proof.* If a state x of C contains 010 or 101 centred at a cell j, then `x + e_j` has `kappa(C) - 1`
runs (Lemma 7), and `C -> C'` is an edge of G1 for the cycle C' on which its orbit ends (`lem:edge`).
A state of W has `p_i = 1` for all i, so it contains 010 (n >= 3). This settles the cycles of W-states.
By Lemma 5 the other cycles with `kappa >= 1` consist of S-states. Let `x in S` be a state of C; if some
`p_i = 1` we are done as before. Otherwise let `x^(t)`, `t = 0, ..., p_1 - 1`, be x with the last t cells
of 1-run 1 set to 0. Each `x^(t)` is non-constant, has `kappa(C)` runs and all its 0-runs have length
`>= 2`; so `x^(t) in S`, and it is periodic (Lemma 2). Consecutive states differ by one flip, so their
cycles are equal or joined by an edge of G1 (`lem:edge`, last sentence). The state `x^(p_1 - 1)` has an
isolated 1, and its cycle has an edge to a cycle with `kappa(C) - 1` runs. The second statement follows
by induction on kappa, since `C_0` is the only cycle with `kappa = 0`. ∎

**Lemma 9 (up).** From every cycle C with `3 kappa(C) < n` there is an edge of G1 to a cycle with
`kappa(C) + 1` runs.

*Proof.* `C = C_0`: the state `0^n + e_0` has one run. Otherwise C consists of S-states (Lemma 6(d)).
Let x be one of them. `sum (p_i + q_i) = n > 3 kappa`, so `p_i + q_i >= 4` for some i. If `q_i >= 3`,
let j be the second cell of 0-run i; `x_{j-1} = x_j = x_{j+1} = 0`, so `x + e_j` has `kappa + 1` runs
(Lemma 7). If `q_i = 2`, then `p_i >= 2`, and the state Fx of C has `Q_{i-1} = p_i + 1 >= 3` by (2.1);
argue with Fx. In both cases `lem:edge` gives the edge. ∎

**Lemma 10 (levels of S are connected).** Any two cycles of S-states with the same kappa are joined by
directed paths of G1 in both directions.

*Proof.* Two *moves* on a state `x in S`: (a) if `p_i >= 2`, flip the last cell of 1-run i; the pairs
change by `(p_i, q_i) -> (p_i - 1, q_i + 1)`. (b) If `q_i >= 3`, flip the last cell of 0-run i;
`q_i -> q_i - 1`, `p_{i+1} -> p_{i+1} + 1`. Both keep kappa and keep all 0-runs of length `>= 2`, so the
result is in S and periodic; by `lem:edge` its cycle is equal to that of x or joined to it by edges in
both directions. Let `e = n - 3 kappa`. Starting from x, for `i = 1, ..., kappa - 1` in turn apply (a)
to run i until `p_i = 1`, then (b) to run i until `q_i = 2`; finally apply (a) to run kappa until
`p_kappa = 1`. None of these moves changes the first cell `s_1` of 1-run 1. The result is the state
`N_{s_1}` with pair sequence `(1,2), ..., (1,2), (1, 2 + e)` and first run at `s_1`. The states `N_s`,
`s in Z_n`, are rotations of one another and lie on one cycle, because `sigma = F^2` on S (Lemma 2).
So every S-state with kappa runs lies on a cycle that is equal to, or joined in both directions with,
the cycle of `N_0`. ∎

**Lemma 11 (hop).** Let `x in W` with `c(x) >= 1`, with pair sequence `((1, u_m))_{m in Z_kappa}`,
`u_m in {1,2}`. Let `u_i = 2`, and let j be the first index after i (in cyclic order) with `u_j = 1`.
Let `x'` be x with the last cell of 0-run i flipped (the cell `s_{i+1} - 1`). Then the orbit of `x'`
ends on the cycle of the W-states whose cyclic pair sequence is `((1, u'_m))` with `u'_i = 1`,
`u'_j = 2` and `u'_m = u_m` otherwise.

In words: flipping the last 0 of a block `100` turns it into a block `10`, and the next block `10`
after it becomes a block `100`. The next `10` hops back.

*Proof.* A W-state is determined up to rotation by its cyclic pair sequence, and by Lemma 3 its cycle
is the set of its rotations. So it is enough to follow pair sequences under the map (2.1), up to a
cyclic shift of the index. Write `tau` for the shift, `(tau v)_m = v_{m+1}`, and for a sequence
`v in {1,2}^{Z_kappa}` and an index r write `v^(r)` for v with entry r replaced by 2.
Two kinds of pair sequences:

* `A(r; v)`: `p_r = 2`, `p_m = 1` for `m != r`, and `q_m = v_m in {1,2}` for all m;
* `B(r; v)`, defined when `v_r = 2`: all `p_m = 1`, `q_r = 3`, and `q_m = v_m` for `m != r`.

Apply (2.1).

(i) To `A(r; v)`: all `q_m <= 2`, so all `P_m = 1`; `Q_m = p_{m+1} + [v_{m+1} = 2] = v_{m+1} + [m + 1 = r]`.
If `v_r = 1`, the image has all `P_m = 1` and `Q_m = (tau v^(r))_m`: it is the pair sequence of a
W-state with second entries `tau v^(r)`. If `v_r = 2`, the image is `B(r - 1; tau v)`.

(ii) To `B(r; v)`: `P_m = 1` for `m != r` and `P_r = 2`; `Q_m = 1 + [q_{m+1} >= 2] = v_{m+1}` for all m
(for `m + 1 = r` because `q_r = 3` and `v_r = 2`). The image is `A(r; tau v)`.

By (i) and (ii), if `v_r = 2` then two steps take `A(r; v)` to `A(r - 1; tau^2 v)`, and
`(tau^2 v)_{r-1} = v_{r+1}`. By induction on t: if `v_r = v_{r+1} = ... = v_{r+t-1} = 2`, then 2t steps
take `A(r; v)` to `A(r - t; tau^{2t} v)`, and `(tau^{2t} v)_{r-t} = v_{r+t}`. If moreover `v_{r+t} = 1`,
one more step gives, by (i), the W-sequence `tau (tau^{2t} v)^(r-t) = tau^{2t+1} v^(r+t)`.

The state `x'` has `kappa(x)` runs and the pair sequence `A(i + 1; v)` with `v_i = 1` and `v_m = u_m`
for `m != i`: the flip shortens 0-run i from 2 to 1 and lengthens 1-run `i + 1` from 1 to 2, and
`i + 1 != i` because `u_i = 2` and `c(x) >= 1` give `kappa >= 2`. The first index `r' = i + 1 + t`,
`t >= 0`, with `v_{r'} = 1` is j: the entries of v with value 1 are i and the indices where u is 1, and
j comes before i in the cyclic order starting at `i + 1`. So after `2t + 1` steps the orbit of `x'` is
at a W-state with second entries `tau^{2t+1} v^(j)`, a cyclic shift of `v^(j) = u'`. ∎

**Lemma 12 (levels of W are connected).** Any two cycles of W-states with the same kappa, where
`3 kappa > n`, are joined by directed paths of G1 in both directions.

*Proof.* Let `a = 3 kappa - n >= 1` be the number of blocks `10` and `b = n - 2 kappa` the number of
blocks `100` (Lemma 6(b)). If `a = 1` or `b = 0` there is one cyclic pair sequence up to shift, hence
one cycle. Let `a >= 2`, `b >= 1`. Let the blocks `10` be at the indices `j_1 < ... < j_a` (cyclically),
and let `g_t` be the number of blocks `100` between `j_t` and `j_{t+1}`; `sum g_t = b`. The cycle of a
W-state is determined by the cyclic sequence `(g_1, ..., g_a)` up to cyclic shift. By Lemma 11 and
`lem:edge`, for every t and every `h` with `1 <= h <= g_{t-1}` there is an edge of G1 (or equality of
cycles) from the cycle with gaps g to the cycle in which the block `10` at `j_t` has moved back by h
blocks, that is, with `g_{t-1}` replaced by `g_{t-1} - h` and `g_t` by `g_t + h` (indices of gaps mod
a). So units can be passed from any gap to the next one in cyclic order. Passing all units forward to
gap a turns any g into `(0, ..., 0, b)`; from there, pass all b units to gap 1, then `b - g'_1` of them
to gap 2, then `b - g'_1 - g'_2` to gap 3, and so on, to obtain any prescribed `g'`. ∎

---

## 4. Proof of Theorem 35 and of Corollary 35

Parts 1 and 2 are Lemmas 1, 2, 3, 5 and 6.

**Part 3.** *Unique closed class.* Every finite directed graph has a closed class; let K be one. From a
cycle of K there is a directed path of G1 to `C_0` (Lemma 8); it cannot leave K; so `C_0 in K`.
Strongly connected components are disjoint, so K is the only closed class, and K is the set of cycles
that can be reached from `C_0` by directed paths of G1 (reachable cycles are in K because no edge
leaves K; cycles of K are reachable because K is strongly connected).

Let `top = ceil(n/3)` and `L = {C : kappa(C) <= top}`.

*`K ⊂ L`.* `C_0 in L`. Let `C -> C'` be an edge of G1 with `C in L`; by `lem:edge` there are a state x
of C and a cell j such that the orbit of `x + e_j` ends on C', and then
`kappa(C') = kappa(x + e_j) <= kappa(C) + 1` (Lemmas 6(d), 7). If `3 kappa(C) < n` then
`kappa(C) <= top - 1` and `C' in L`. If `3 kappa(C) >= n` then x is a W-state (Lemma 6(a),(d)); it
contains neither 000 nor 111, so by Lemma 7 no flip increases kappa, and `kappa(C') <= kappa(C) <= top`.
So no edge of G1 leaves L, and `K ⊂ L`.

*`L ⊂ K`.* By induction on `k = 0, ..., top`: every cycle with k runs lies in K, and there is at least
one. `k = 0`: `C_0`. Let `1 <= k <= top` and let D be a cycle with `k - 1` runs, `D in K`. Since
`k - 1 < top` we have `3(k - 1) < n`, and Lemma 9 gives an edge from D to a cycle D' with k runs;
`D' in K`. If `3k <= n`, all cycles with k runs consist of S-states (Lemma 6(d)) and can be reached
from D' (Lemma 10). If `3k > n`, all cycles with k runs consist of W-states and can be reached from D'
(Lemma 12). So all of them are in K.

Hence `K = L`. By Theorem A, `Sel = K` and `gamma_min = m - 1`. A cycle is outside L iff
`kappa > top`, that is `3 kappa - n > a0`; such a cycle consists of W-states with
`c = 3 kappa - n` blocks `10`, and `c ≡ -n ≡ a0 (mod 3)`, so `c >= a0 + 3`. Conversely a cycle of
W-states with `c >= a0 + 3` has `3 kappa - n > a0`.

**Part 4.** *The codes other than 101, n >= 4.* The state `e_0 = 1 0^{n-1}` is in S and has one run,
so its cycle is selected (the flip `0^n + e_0` gives an edge of G1 from `C_0` to it, by `lem:edge`; `C_0` is in
K, no edge leaves K, and `Sel = K`). It contains 010 (cell 0), 100 (cell 1), 001 (cell n - 1) and, as `n >= 4`,
000 (cell 2). By Lemma 1, `F e_0` has its ones at the cells `2, ..., n - 1`; it contains 011 (cell 2)
and 110 (cell n - 1), as `n >= 4`. The state `1^n` of the selected cycle `C_0` contains 111. By
`lem:kzero`, `k_v = 0` for the seven codes `v != 101`.

*The code 101, 3 does not divide n.* Starting from `C_0` and applying Lemma 9 at the levels
`k = 0, ..., top - 1` (each has `3k < n`) gives a directed path of G1 from `C_0` to a cycle D with
`top` runs. K is the set of cycles reachable from `C_0` (Part 3, first paragraph, which uses only
Lemma 8), so `D in K = Sel` (Theorem A). `3 top > n`, so the states of D contain 101 (Lemma 6(c)).
`k_101 = 0`, and `k* = 0`. This step uses neither `L ⊂ K` nor Lemmas 10, 11, 12.

*The code 101, 3 | n.* Every selected cycle has `3 kappa <= 3 top = n`; by Lemma 6(c) none of its
states contains 101; so `k_101 >= 1` (`lem:kzero`). The state `e_0` lies on a selected cycle and
`e_0 + e_2` contains 101 (cell 1; the cells 0, 1, 2 are different as n >= 3); so `k_101 <= 1`
(`lem:kzero`). Hence `k_101 = 1`, and `k* = 1` for `n >= 6`.

*n = 3.* `Sel = {C_0, {100, 010, 001}}`. These five states contain exactly the codes 000, 111, 010,
100, 001. So `k_v >= 1` for `v in {011, 101, 110}`; the flip `100 + e_1 = 110` of a state of a selected
cycle contains all three (centred at the cells 0, 2, 1 in the order 011, 101, 110), so `k_v = 1`. ∎

**Proof of Corollary 35.** Let `phi` be the reflection `(rho x)_i = x_{-i}`, the complementation
`x -> x + 1^n`, or their composition, and `G = phi F phi^{-1}`. G is the global map of the rule
`g(a,b,c) = f(c,b,a)`, `1 - f(1-a,1-b,1-c)`, `1 - f(1-c,1-b,1-a)` respectively; for `f` = rule 35 these
are the rules 49, 59, 115 (`f = 1` on {000, 001, 101}; reflected: on {000, 100, 101}, number
1 + 16 + 32 = 49; complemented: `g = 0` on {111, 110, 010}, number 255 - 128 - 64 - 4 = 59; both:
`g = 0` on {111, 011, 010}, number 255 - 128 - 8 - 4 = 115). `phi` is a bijection of the state space
with `H(phi x, phi y) = H(x, y)`, so `H(G phi x, phi y) = H(phi F x, phi y) = H(Fx, y)`: `phi` maps
paths to paths of the same resistance, cycles of F to cycles of G, in-trees to in-trees of the same
weight, and `D_v` to `D_{phi(v)}`, where `phi(v)` is the reflected and/or complemented code. Hence
`k^G_{phi(v)} = k^F_v` for all v and `k*` is the same. `phi(101)` is 101 for the reflection and 010 for
the two maps that complement. ∎

---

## 5. Checks

Scripts in `scripts/`, outputs in `out/`. All checks passed; no statement had to be changed after a
check.

| lemma / statement | check | range | output |
|---|---|---|---|
| (0.1), Lemmas 1 (number of runs), 2, 3, 4 (without the equality clause), 5, 6(a) to (c), 7 | all `2^n` states | n = 3..18 | `out/check35_lemmas.txt` |
| Lemma 1, full run map (2.1) with positions | all non-constant states | n = 3..14 | `out/check35_lemmas.txt` |
| Lemmas 8, 9, 10, 12 | whole one-flip graph, recomputed from `lem:edge` | n = 3..18 | `out/check35_graph.txt` |
| Lemma 11 (hop) | every W-state with c >= 1, every block `100` | n = 3..18 | `out/check35_graph.txt` |
| Theorem 35.3: one closed class, `K = L`, complement of K, its size by the necklace formula, codes on K | whole one-flip graph | n = 3..18 | `out/check35_graph.txt` |
| Theorem 35.3–4 without Theorem A: `gamma`, `Sel`, all `k_v` from the definitions (Bellman–Ford on the full state graph, Edmonds per root) | direct | n = 3..13 | `out/check35_direct.txt` |
| Corollary 35: `k_v`, `k*` of rules 49, 59, 115 from the definitions | direct | n = 3..11 | `out/check35_direct.txt` |
| agreement with `data/ring_size/mechanisms.csv` (cycles, n_selected, selected_cover, kstar, gamma_min) | recomputed | n = 8..18 | `out/check35_graph.txt` |
| same file, n = 19..22: number of unselected cycles = necklace count of Theorem 35.3; kstar; cover | formula against the CSV only, nothing enumerated here | n = 19..22 | `out/check35_graph.txt` |
| `data/ring_size/rule35_blocks.csv`, one row per cycle: pattern periodic and of the type of Lemma 5; `selected` = [kappa <= ceil(n/3)]; `has_code5` = [3 kappa > n]; `a` = 3 kappa - n; codes | every row (9 to 5407 rows per n), the `selected` flag being the repository solver's | n = 8..22 | `out/check35_blocks_csv.txt` |
| the repository's own verifier (`code/ring_size/verify_mech.py`, `independent`) against `scripts/direct.py` | rules 35 and 22 | n = 4..9 | `out/crosscheck_repo.txt` |
| Lemmas 1 (number of runs), 4 (only that c does not increase), 6(d), 11 beyond the exhaustive range | 300 random states and up to 300 random hops per n (sampled, evidence only) | n = 19, 20, 21, 24, 25, 27, 30, 33, 40, 64, 99, 128 | `out/check35_random.txt` |

A stored test that such checks can fail is in the independent verification: `verify_open_35_22/mutation_test.py`
with output `verify_open_35_22/out_mutation_test.txt` substitutes the rules 43, 49, 34, 33 for rule 35 in
the verifier's own structural checker at n = 8, and every substitution is detected. No stored mutation
test exists for the scripts of this directory.

The number of unselected cycles in Theorem 35.3 is
`sum over a = a0+3, a0+6, ... <= n/2 of N(a, (n - 2a)/3)`, with
`N(a,b) = (1/(a+b)) sum_{d | gcd(a,b)} phi(d) binom((a+b)/d, a/d)` the number of necklaces with a beads
`10` and b beads `100`. This is a consequence of Lemma 3 (cycle of a W-state = its rotations) and is
used only as a check.

---

## 6. Status table

| claim | status |
|---|---|
| Theorem 35.1 (kappa is conserved) | PROVED, all n >= 3 (Lemma 1); checked exhaustively n <= 18 |
| Theorem 35.2 (periodic states = constants, S, W; F^2 = sigma on S; F = sigma^{-1} on W; 101 iff 3 kappa > n) | PROVED, all n >= 3 (Lemmas 2–6); checked exhaustively n <= 18 |
| Theorem 35.3 (unique closed class `K = {kappa <= ceil(n/3)}`, `Sel = K`, `gamma_min = m - 1`, unselected cycles) | PROVED, all n >= 3 (Lemmas 7–12 and Theorem A of the paper); checked n <= 18 on G1, n <= 13 from the definitions |
| Theorem 35.4 (`k_v` for all codes; `k* = 1` iff `n ≡ 0 (mod 3)`) | PROVED, all n >= 3; checked from the definitions n <= 13 |
| Corollary 35 (rules 49, 59, 115) | PROVED, all n >= 3; checked from the definitions n <= 11 |
| the paper's computed statement on class 35 (`sec:open`: `k* >= 1` at n = 9, 12, 15, 18, 21 in 8..22, selected cycles without 101) | follows from Theorem 35; recomputed here for n <= 18; n = 19..22 taken from the CSV and consistent with the theorem |
| the report's block law (Section 5.2: family members with `a = a0` selected, `a0 + 3, a0 + 6, ...` not, everything else selected) | is Theorem 35.3 |

Nothing about class 35 is left OPEN by this write-up as far as `k*`, `k_v`, `Sel` and `gamma_min` are
concerned. Not addressed: the constants `a_v` of `nu_v(eps) ~ a_v eps^{k_v}` and the values `V(C,C')`
larger than 1.

---

## 7. Weakest steps (named by the author of this proof)

1. **Lemma 11 (hop), the index bookkeeping.** The proof follows two kinds of pair sequences under the
   map (2.1) while the index shifts by one per step; an off-by-one there would be invisible in the
   prose. It matters only for Theorem 35.3 at `n ≡ 1 (mod 3)`, `n >= 10`, where the top level has several
   cycles (two blocks `10`), i.e. for the statement that *all* of them are selected. Parts 1, 2 and 4 of the
   theorem (in particular `k*`) do not use Lemmas 11 and 12: of the inclusion `L ⊂ K`, Part 4 needs only
   that the cycle of `e_0` and one cycle of the top level are selected; `lem:edge` and Lemma 9 give both.
   Check: exhaustive for n <= 18 (every W-state, every block), sampled up to n = 128.
2. **Lemma 5, the induction Claim(d).** It applies the induction hypothesis to `Fy` and `F^2 y` at the
   shifted indices `j - 1` and `j - 2`, and relies on the numbering of the runs of Fy fixed in Lemma 1.
   Everything in Theorem 35 depends on this lemma. Check: the set of periodic states was compared with
   `{0,1} ∪ S ∪ W` for all states, n <= 18.
3. **Dependence on Theorem A of the paper** (`thm:A`), which is used as stated and not re-proved here.
   The direct computation for n <= 13 does not use it.
4. The exhaustive checks stop at n = 18 (direct computation at n = 13). For larger n the theorem rests
   on the written argument alone, apart from the sampled check and the agreement, cycle by cycle, with
   the repository's tables at n = 19..22 (`rule35_blocks.csv`, `mechanisms.csv`).

## 8. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, statement by statement and with programs of its own
(two of the three written before it opened `VERIFICATION_open_35_22.md` and the scripts of this folder):
`SECOND_READING_35.md` in the repository root, with its programs and outputs in `second_reading_35/`. It found no wrong
statement and no gap in a proof. Its three findings concern remarks about the proof and the description of the checks:

| finding | place | change |
|---|---|---|
| O1 (a remark that did not agree with the proof) | Section 4, Part 4, first paragraph; Section 7, item 1 | Part 4 uses that the cycle of `e_0` is selected. As written this came from `K = L`, whose proof uses Lemma 12, although Section 7 says that Part 4 does not use Lemmas 11 and 12. Part 4 now gives the direct reason (an edge of G1 from `C_0`), and Section 7 names both facts that Part 4 takes from the inclusion `L ⊂ K` |
| O2 (a remark that was false at two ring sizes) | Section 7, item 1 | "the top level has several cycles" at `n ≡ 1 (mod 3)` holds only for `n >= 10`; at n = 4 and n = 7 it has one cycle. "`n >= 10`" added |
| O3 (the description of the checks) | Section 1, paragraph "Status"; Section 5, first and last row of the table | the table named more than the scripts evaluate: `check35_lemmas.py` does not evaluate the equality clause of Lemma 4 and Lemma 6(d), and `check35_random.py` tests of Lemma 1 only that kappa is conserved and of Lemma 4 only that c does not increase. The two rows and the paragraph now say so; the scripts are unchanged. The restriction for Lemma 4 in the last row is not in the report; it is from the text of the script. The reading session evaluated these two parts on all states for n = 3..14 (`second_reading_35/lem.cpp`), without a failure |

The changes were made by Claude in the conversation that started the reading, not by the reading session. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root); what was changed after that was not read again.

Claude
