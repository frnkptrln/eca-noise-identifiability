module

public import RingSize.TheoremA.Statement
public import RingSize.TheoremA.StatementRotation
public import Mathlib.Algebra.Group.Even
public import Mathlib.Algebra.Ring.Parity

/-!
# Rules 43 and 142: statements for Section 3.2 of the ring-size paper, up to Lemma "periodic states"

This file contains only definitions and statements (as `Prop`-valued definitions). The proofs are in
`RingSize/Rule43_142/Bits.lean`, `Walls.lean`, `Pairs.lean`, `Periodic.lean` and `PerC.lean`;
`AxiomCheckRule43_142.lean` checks for every statement of this file that the theorem of that name has this type.

Source: `paper/ring_size_paper.tex`, subsection "Rules 43 and 142" (label `sec:43`): the table of the two
rules, Lemma `43:lem:R` (common form), the paragraph "Walls" with equation `43:eq:flip`, Lemma `43:lem:wall`
(wall map), Lemma `43:lem:cons` (conservation), Lemma `43:lem:flip`, Lemma `43:lem:pairs`, Lemma `43:lem:pww`
(periodic wall words) and Lemma `43:lem:per` (periodic states; parts (a), (b) are `Lemma_per_ab`, part (c) is
`Lemma_per_c`).

The statements for the rest of the subsection are in `StatementCrystal.lean` (rings with `4 ∣ n`),
`StatementHeal.lean` (the healing time), `StatementLevels.lean` (rings with `4 ∤ n`, and Theorem
`43:thm:main`) and `StatementSlides.lean` (slides, Theorem `43:thm:levels`, Corollary `43:cor:ndiv`).

The paper fixes `n ≥ 3` in this subsection. All statements below are made for every ring size `n ≥ 1`, except
`Lemma_flip`, which needs `n ≥ 2`; each doc comment says so. Rule numbers, the global map, `x + e_j` (`flip`)
and cycles are those of `RingSize/TheoremA/Statement.lean`; the rotation `σ` is `rot` of
`RingSize/TheoremA/StatementRotation.lean`.
-/

@[expose] public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

/-! ## Definitions -/

/-- The global map of rule 43 on a ring of `n` cells. -/
abbrev F43 (n : ℕ) [NeZero n] : State n → State n :=
  globalMap n (ruleOfNumber 43)

/-- The global map of rule 142 on a ring of `n` cells. -/
abbrev F142 (n : ℕ) [NeZero n] : State n → State n :=
  globalMap n (ruleOfNumber 142)

/-- Paper, "Walls": `G_184`, the global map of rule 184 (acting on wall words). The paper defines its local
rule by "`g_184(a, b, c) = 1` iff `(b, c) = (1, 1)` or `(a, b) = (1, 0)`"; that this is rule number 184 is the
statement `Rule184_226_local`. -/
abbrev G184 (n : ℕ) [NeZero n] : State n → State n :=
  globalMap n (ruleOfNumber 184)

/-- Paper, "Walls": `G_226`, the global map of rule 226; see `G184` and `Rule184_226_local`. -/
abbrev G226 (n : ℕ) [NeZero n] : State n → State n :=
  globalMap n (ruleOfNumber 226)

/-- Paper, 2.1: the complement `x̄ = x + 𝟏`, cell by cell `x_i + 1`. -/
def cpl (n : ℕ) (x : State n) : State n :=
  fun i => x i + 1

/-- The power `σ^s` of the rotation for an integer `s`: `(σ^s x)_i = x_{i-s}`. That this is the `s`-th power
of `σ = rot n` is the statement `RotZ_spec`. -/
def rotZ (n : ℕ) (s : ℤ) (x : State n) : State n :=
  fun i => x (i - (s : ZMod n))

/-- The inverse `σ⁻¹` of the rotation `σ = rot n` of the paper (`(σ x)_i = x_{i-1}`): `(σ⁻¹ x)_i = x_{i+1}`. -/
def rotInv (n : ℕ) (x : State n) : State n :=
  fun i => x (i + 1)

/-- Paper, 2.1: the reflection `ρ`, `(ρ x)_i = x_{-i}`. -/
def refl (n : ℕ) (x : State n) : State n :=
  fun i => x (-i)

/-- Paper, "Walls": the wall word `δ(x)`, `δ(x)_i = x_i + x_{i+1}`. -/
def delta (n : ℕ) (x : State n) : State n :=
  fun i => x i + x (i + 1)

/-- Paper, "Walls": the wall count `w(x) = |δ(x)|`. Here `|d|`, the number of ones of a word `d`, is Mathlib's
`hammingNorm d`, the number of cells `i` with `d i ≠ 0`. -/
def wallCount (n : ℕ) [NeZero n] (x : State n) : ℕ :=
  hammingNorm (delta n x)

/-- Paper, "Walls": cell `j` of `x` is isolated "if it differs from both neighbours". -/
def IsIsolated (n : ℕ) (x : State n) (j : ZMod n) : Prop :=
  x j ≠ x (j - 1) ∧ x j ≠ x (j + 1)

/-- Paper, "Walls": cell `j` of `x` is interior "if it equals both neighbours". -/
def IsInterior (n : ℕ) (x : State n) (j : ZMod n) : Prop :=
  x j = x (j - 1) ∧ x j = x (j + 1)

/-- `x` has no isolated cell. -/
def NoIsolated (n : ℕ) (x : State n) : Prop :=
  ∀ j : ZMod n, ¬ IsIsolated n x j

/-- `x` has no interior cell. -/
def NoInterior (n : ℕ) (x : State n) : Prop :=
  ∀ j : ZMod n, ¬ IsInterior n x j

/-- Paper, "Walls": `P(d) = {i : d_i = d_{i+1} = 1}`, as a finite set of cells. -/
def P (n : ℕ) [NeZero n] (d : State n) : Finset (ZMod n) :=
  Finset.univ.filter fun i => d i = 1 ∧ d (i + 1) = 1

/-- Paper, "Walls": `Q(d) = {i : d_i = d_{i+1} = 0}`, as a finite set of cells. -/
def Q (n : ℕ) [NeZero n] (d : State n) : Finset (ZMod n) :=
  Finset.univ.filter fun i => d i = 0 ∧ d (i + 1) = 0

/-- Paper, Lemma `43:lem:pairs`(a): `N(d) = {i ∈ Q(d) : i + 2 ∈ P(d)}`. -/
def N184 (n : ℕ) [NeZero n] (d : State n) : Finset (ZMod n) :=
  (Q n d).filter fun i => i + 2 ∈ P n d

/-- Paper, Lemma `43:lem:pairs`(b): `N'(d) = {i ∈ P(d) : i + 2 ∈ Q(d)}`. -/
def N226 (n : ℕ) [NeZero n] (d : State n) : Finset (ZMod n) :=
  (P n d).filter fun i => i + 2 ∈ Q n d

/-! ## The two rules -/

/-- Paper, the table at the head of the subsection: the values of rule 142 and of rule 43 on the eight codes
`abc = 000, 001, …, 111`. (A check that the rule numbers 142 and 43 of `ruleOfNumber` name the rules of the
paper.) -/
def Rule_table : Prop :=
  (ruleOfNumber 142 0 0 0 = 0 ∧ ruleOfNumber 142 0 0 1 = 1 ∧ ruleOfNumber 142 0 1 0 = 1 ∧
    ruleOfNumber 142 0 1 1 = 1 ∧ ruleOfNumber 142 1 0 0 = 0 ∧ ruleOfNumber 142 1 0 1 = 0 ∧
    ruleOfNumber 142 1 1 0 = 0 ∧ ruleOfNumber 142 1 1 1 = 1) ∧
  (ruleOfNumber 43 0 0 0 = 1 ∧ ruleOfNumber 43 0 0 1 = 1 ∧ ruleOfNumber 43 0 1 0 = 0 ∧
    ruleOfNumber 43 0 1 1 = 1 ∧ ruleOfNumber 43 1 0 0 = 0 ∧ ruleOfNumber 43 1 0 1 = 1 ∧
    ruleOfNumber 43 1 1 0 = 0 ∧ ruleOfNumber 43 1 1 1 = 0)

/-- Paper, Lemma `43:lem:R` (common form): "For both rules `f(a, b, c) = c` if `a ≠ c`. If `a = c`, then
`f(a, b, c) = b` for rule 142 and `f(a, b, c) = 1 - b` for rule 43." -/
def Lemma_R : Prop :=
  ∀ a b c : ZMod 2,
    (a ≠ c → ruleOfNumber 142 a b c = c ∧ ruleOfNumber 43 a b c = c) ∧
    (a = c → ruleOfNumber 142 a b c = b ∧ ruleOfNumber 43 a b c = 1 - b)

/-! ## Walls -/

/-- Paper, "Walls": the wall count "is even, because mod 2 the sum of the `δ(x)_i` is twice the sum of the
`x_i`". For every `n ≥ 1`. -/
def WallCount_even : Prop :=
  ∀ (n : ℕ) [NeZero n] (x : State n), Even (wallCount n x)

/-- Paper, "Walls": "`δ(x̄) = δ(x)`", and equation `43:eq:flip`: "A flip toggles the two walls next to the
flipped cell: `δ(x + e_j) = δ(x) + e_{j-1} + e_j`". For every `n ≥ 1`. -/
def Delta_cpl_flip : Prop :=
  ∀ (n : ℕ) [NeZero n] (x : State n),
    delta n (cpl n x) = delta n x ∧
    ∀ j : ZMod n, delta n (TheoremA.flip n x j) = delta n x + e n (j - 1) + e n j

/-- Paper, "Walls": "cell `j` of `x` is isolated iff `j - 1 ∈ P(δ(x))` and interior iff `j - 1 ∈ Q(δ(x))`."
For every `n ≥ 1`. (The paper's remarks on runs, "in a non-constant state the isolated cells are the runs of
length 1, and there is an interior cell iff there is a run of length at least 3", are not stated.) -/
def Isolated_interior_iff : Prop :=
  ∀ (n : ℕ) [NeZero n] (x : State n) (j : ZMod n),
    (IsIsolated n x j ↔ j - 1 ∈ P n (delta n x)) ∧ (IsInterior n x j ↔ j - 1 ∈ Q n (delta n x))

/-- Paper, "Walls": the local rules "`g_184(a, b, c) = 1` iff `(b, c) = (1, 1)` or `(a, b) = (1, 0)`,
`g_226(a, b, c) = 1` iff `(a, b) = (1, 1)` or `(b, c) = (0, 1)`", for the rule numbers 184 and 226 of
`ruleOfNumber`, and "`g_226(a, b, c) = g_184(c, b, a)`". -/
def Rule184_226_local : Prop :=
  ∀ a b c : ZMod 2,
    (ruleOfNumber 184 a b c = 1 ↔ (b = 1 ∧ c = 1) ∨ (a = 1 ∧ b = 0)) ∧
    (ruleOfNumber 226 a b c = 1 ↔ (a = 1 ∧ b = 1) ∨ (b = 0 ∧ c = 1)) ∧
    ruleOfNumber 226 a b c = ruleOfNumber 184 c b a

/-- Paper, "Walls": "`G_226 = ρ G_184 ρ`". For every `n ≥ 1`. -/
def G226_refl : Prop :=
  ∀ (n : ℕ) [NeZero n] (d : State n), G226 n d = refl n (G184 n (refl n d))

/-- Paper, Lemma `43:lem:wall` (wall map): "Let `d = δ(x)`. For rule 142, `(F x)_i = x_i + d_i (1 + d_{i-1})`
and `δ(F x) = G_226(δ(x))`. For rule 43, `(F x)_i = x_i + 1 + d_{i-1} (1 + d_i)` and `δ(F x) = G_184(δ(x))`."
For every `n ≥ 1`. -/
def Lemma_wall : Prop :=
  ∀ (n : ℕ) [NeZero n] (x : State n),
    ((∀ i : ZMod n, F142 n x i = x i + delta n x i * (1 + delta n x (i - 1))) ∧
      delta n (F142 n x) = G226 n (delta n x)) ∧
    ((∀ i : ZMod n, F43 n x i = x i + 1 + delta n x (i - 1) * (1 + delta n x i)) ∧
      delta n (F43 n x) = G184 n (delta n x))

/-- Paper, Lemma `43:lem:cons` (conservation): "(a) `|G_184(d)| = |d|` and `|G_226(d)| = |d|` for every word
`d`. (b) For both rules `F(x̄)` is the complement of `F(x)`, and `w(F x) = w(x)`. Hence the wall count is
constant along every orbit; it is an even number `w(C)` attached to each cycle `C`."
The five parts are, in this order: (a); the complement; `w(F x) = w(x)`; the wall count along an orbit; any two
states of a cycle have the same wall count. That this number is even is `WallCount_even`. For every `n ≥ 1`. -/
def Lemma_cons : Prop :=
  ∀ (n : ℕ) [NeZero n],
    (∀ d : State n, hammingNorm (G184 n d) = hammingNorm d ∧ hammingNorm (G226 n d) = hammingNorm d) ∧
    (∀ x : State n, F43 n (cpl n x) = cpl n (F43 n x) ∧ F142 n (cpl n x) = cpl n (F142 n x)) ∧
    (∀ x : State n, wallCount n (F43 n x) = wallCount n x ∧ wallCount n (F142 n x) = wallCount n x) ∧
    (∀ (x : State n) (t : ℕ),
      wallCount n ((F43 n)^[t] x) = wallCount n x ∧ wallCount n ((F142 n)^[t] x) = wallCount n x) ∧
    ((∀ C : Cyc (F43 n), ∀ x ∈ C.1, ∀ y ∈ C.1, wallCount n x = wallCount n y) ∧
      (∀ C : Cyc (F142 n), ∀ x ∈ C.1, ∀ y ∈ C.1, wallCount n x = wallCount n y))

/-- Paper, Lemma `43:lem:flip`: "`w(x + e_j) - w(x)` is `+2` if cell `j` of `x` is interior, `-2` if it is
isolated, and `0` otherwise."
Stated with natural numbers, so "`-2`" reads `w(x + e_j) + 2 = w(x)`. For every `n ≥ 2` (the paper's proof
uses `n ≥ 2`; for `n = 1` the statement is false: the only cell is interior and both wall counts are 0). -/
def Lemma_flip : Prop :=
  ∀ (n : ℕ) [NeZero n], 2 ≤ n → ∀ (x : State n) (j : ZMod n),
    (IsInterior n x j → wallCount n (TheoremA.flip n x j) = wallCount n x + 2) ∧
    (IsIsolated n x j → wallCount n (TheoremA.flip n x j) + 2 = wallCount n x) ∧
    (¬ IsInterior n x j → ¬ IsIsolated n x j → wallCount n (TheoremA.flip n x j) = wallCount n x)

/-- Paper, Lemma `43:lem:pairs`: "Let `d` be a word.
(a) Let `d' = G_184(d)` and `N(d) = {i ∈ Q(d) : i + 2 ∈ P(d)}`. Then `i ∈ P(d')` iff `i + 1 ∈ P(d)` and
`i - 1 ∉ Q(d)`; and `i ∈ Q(d')` iff `i - 1 ∈ Q(d)` and `i + 1 ∉ P(d)`. Hence `|P(d')| = |P(d)| - |N(d)|` and
`|Q(d')| = |Q(d)| - |N(d)|`, and if `N(d) = ∅` then `P(d') = P(d) - 1` and `Q(d') = Q(d) + 1`.
(b) Let `d' = G_226(d)` and `N'(d) = {i ∈ P(d) : i + 2 ∈ Q(d)}`. Then `i ∈ P(d')` iff `i - 1 ∈ P(d)` and
`i + 1 ∉ Q(d)`; and `i ∈ Q(d')` iff `i + 1 ∈ Q(d)` and `i - 1 ∉ P(d)`. Hence `|P(d')| = |P(d)| - |N'(d)|` and
`|Q(d')| = |Q(d)| - |N'(d)|`, and if `N'(d) = ∅` then `P(d') = P(d) + 1`, `Q(d') = Q(d) - 1`.
(c) `|P(d)| - |Q(d)| = 2|d| - n`."
The equations between cardinalities in (a) and (b) are written without subtraction, as
`|P(d')| + |N(d)| = |P(d)|`. "`P(d') = P(d) - 1`" is written as: `i ∈ P(d')` iff `i + 1 ∈ P(d)`, for every
cell `i`; likewise for the other three translates. (c) is an equation between integers. For every `n ≥ 1`. -/
def Lemma_pairs : Prop :=
  ∀ (n : ℕ) [NeZero n] (d : State n),
    ((∀ i : ZMod n, i ∈ P n (G184 n d) ↔ i + 1 ∈ P n d ∧ i - 1 ∉ Q n d) ∧
      (∀ i : ZMod n, i ∈ Q n (G184 n d) ↔ i - 1 ∈ Q n d ∧ i + 1 ∉ P n d) ∧
      (P n (G184 n d)).card + (N184 n d).card = (P n d).card ∧
      (Q n (G184 n d)).card + (N184 n d).card = (Q n d).card ∧
      (N184 n d = ∅ →
        (∀ i : ZMod n, i ∈ P n (G184 n d) ↔ i + 1 ∈ P n d) ∧
        (∀ i : ZMod n, i ∈ Q n (G184 n d) ↔ i - 1 ∈ Q n d))) ∧
    ((∀ i : ZMod n, i ∈ P n (G226 n d) ↔ i - 1 ∈ P n d ∧ i + 1 ∉ Q n d) ∧
      (∀ i : ZMod n, i ∈ Q n (G226 n d) ↔ i + 1 ∈ Q n d ∧ i - 1 ∉ P n d) ∧
      (P n (G226 n d)).card + (N226 n d).card = (P n d).card ∧
      (Q n (G226 n d)).card + (N226 n d).card = (Q n d).card ∧
      (N226 n d = ∅ →
        (∀ i : ZMod n, i ∈ P n (G226 n d) ↔ i - 1 ∈ P n d) ∧
        (∀ i : ZMod n, i ∈ Q n (G226 n d) ↔ i + 1 ∈ Q n d))) ∧
    (((P n d).card : ℤ) - ((Q n d).card : ℤ) = 2 * (hammingNorm d : ℤ) - (n : ℤ))

/-- Paper, Lemma `43:lem:pww` (periodic wall words): "For `G = G_184` and for `G = G_226`, a word `d` is
periodic under `G` iff `P(d) = ∅` or `Q(d) = ∅`. Moreover, `G_184 d = σ d` and `G_226 d = σ⁻¹ d` if
`P(d) = ∅`, and `G_184 d = σ⁻¹ d` and `G_226 d = σ d` if `Q(d) = ∅`."
"Periodic under `G`" is membership in Mathlib's `Function.periodicPts G` (`G^t d = d` for some `t ≥ 1`), as in
`IsCycle`. For every `n ≥ 1`. -/
def Lemma_pww : Prop :=
  ∀ (n : ℕ) [NeZero n] (d : State n),
    (d ∈ periodicPts (G184 n) ↔ P n d = ∅ ∨ Q n d = ∅) ∧
    (d ∈ periodicPts (G226 n) ↔ P n d = ∅ ∨ Q n d = ∅) ∧
    (P n d = ∅ → G184 n d = rot n d ∧ G226 n d = rotInv n d) ∧
    (Q n d = ∅ → G184 n d = rotInv n d ∧ G226 n d = rot n d)

/-- Paper, Lemma `43:lem:per` (periodic states), parts (a) and (b): "For both rules:
(a) a state is periodic iff it has no isolated cell or no interior cell;
(b) for rule 43, `F x` is the complement of `σ x` if `x` has no isolated cell and `F x = σ⁻¹ x` if `x` has no
interior cell; for rule 142, `F x = σ⁻¹ x` if `x` has no isolated cell and `F x` is the complement of `σ x` if
`x` has no interior cell; each of the two properties is preserved by `F`, by `σ` and by the complement."
The parts are, in this order: (a) for rule 43 and for rule 142; the four formulas of (b); preservation by `F`
(both rules); by `σ`; by the complement. Preservation by `σ` and by the complement is stated as an equivalence,
which is the paper's statement for `σ`, `σ⁻¹` and the complement together. Part (c) of the lemma is
`Lemma_per_c`. For every `n ≥ 1`. -/
def Lemma_per_ab : Prop :=
  ∀ (n : ℕ) [NeZero n] (x : State n),
    ((x ∈ periodicPts (F43 n) ↔ NoIsolated n x ∨ NoInterior n x) ∧
      (x ∈ periodicPts (F142 n) ↔ NoIsolated n x ∨ NoInterior n x)) ∧
    ((NoIsolated n x → F43 n x = cpl n (rot n x)) ∧
      (NoInterior n x → F43 n x = rotInv n x) ∧
      (NoIsolated n x → F142 n x = rotInv n x) ∧
      (NoInterior n x → F142 n x = cpl n (rot n x))) ∧
    ((NoIsolated n x → NoIsolated n (F43 n x) ∧ NoIsolated n (F142 n x)) ∧
      (NoInterior n x → NoInterior n (F43 n x) ∧ NoInterior n (F142 n x))) ∧
    ((NoIsolated n (rot n x) ↔ NoIsolated n x) ∧ (NoInterior n (rot n x) ↔ NoInterior n x)) ∧
    ((NoIsolated n (cpl n x) ↔ NoIsolated n x) ∧ (NoInterior n (cpl n x) ↔ NoInterior n x))

/-- A check of the definition of `rotZ`: `σ^0 = id`, `σ^(s+1) = σ σ^s` for every integer `s`, and `σ^(-1)`
is `rotInv`. -/
def RotZ_spec : Prop :=
  ∀ (n : ℕ) (x : State n),
    rotZ n 0 x = x ∧ (∀ s : ℤ, rotZ n (s + 1) x = rot n (rotZ n s x)) ∧ rotZ n (-1) x = rotInv n x

/-- Paper, Lemma `43:lem:per` (periodic states), part (c): "For both rules: if `u` is periodic and `s` is an
integer, then `σ^s u` lies on the cycle of `u` or on the cycle of the complement of `u`."
Stated for rule 43 and for rule 142 as: if `u` is periodic, then its complement is periodic (so that it has a
cycle), and if `C` is a cycle that contains `u` and `Cbar` a cycle that contains the complement of `u`, then
`σ^s u` lies in `C` or in `Cbar`. For every `n ≥ 1`. -/
def Lemma_per_c : Prop :=
  ∀ (n : ℕ) [NeZero n] (u : State n) (s : ℤ),
    (u ∈ periodicPts (F43 n) →
      cpl n u ∈ periodicPts (F43 n) ∧
      ∀ C Cbar : Cyc (F43 n), u ∈ C.1 → cpl n u ∈ Cbar.1 →
        rotZ n s u ∈ C.1 ∨ rotZ n s u ∈ Cbar.1) ∧
    (u ∈ periodicPts (F142 n) →
      cpl n u ∈ periodicPts (F142 n) ∧
      ∀ C Cbar : Cyc (F142 n), u ∈ C.1 → cpl n u ∈ Cbar.1 →
        rotZ n s u ∈ C.1 ∨ rotZ n s u ∈ Cbar.1)

end RingSize.Rule43_142

end
