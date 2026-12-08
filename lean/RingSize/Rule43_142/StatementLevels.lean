module

public import RingSize.Rule43_142.StatementCrystal

/-!
# Rules 43 and 142 on rings with `4 ∤ n`, and the main theorem: statements

This file contains only definitions and statements. The proofs are in `RingSize/Rule43_142/Levels.lean`.
Source: `paper/ring_size_paper.tex`, subsection "Rules 43 and 142", paragraph "Rings with `4 ∤ n`":
the numbers `w_-`, `w_+`, Lemma `43:lem:levels` (the two levels), a part of Corollary `43:cor:ndiv`, and
Theorem `43:thm:main`.

Lemma `43:lem:slides`, Lemma `43:lem:Z`, Theorem `43:thm:levels` (`K` is a closed class of `G_1` and the only
one) and the full Corollary `43:cor:ndiv` are stated in `StatementSlides.lean`. The statements of this file,
and the Lean proof of `k* = 0` for `4 ∤ n` (`Corollary_ndiv_k`, `Theorem_main`), do not use them.
-/

@[expose] public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

/-- Paper, "Rings with `4 ∤ n`": `w_-`, "the largest even number below `n/2`". Written as `2 ⌊(n - 1)/4⌋`;
that this is the paper's number is the statement `W_levels`. -/
def wMinus (n : ℕ) : ℕ :=
  2 * ((n - 1) / 4)

/-- Paper, "Rings with `4 ∤ n`": `w_+`, "the smallest even number above `n/2`", for `4 ∤ n`. Written as
`2 ⌊(n - 1)/4⌋ + 2`; that this is the paper's number when `4 ∤ n` is the statement `W_levels`. -/
def wPlus (n : ℕ) : ℕ :=
  2 * ((n - 1) / 4) + 2

/-- Paper, "Rings with `4 ∤ n`": for `n ≥ 5`, `4 ∤ n`: `w_-` is the largest even number below `n/2`, `w_+` is
the smallest even number above `n/2`, and "`w_+ - w_- = 2` and `2 ≤ w_- < n/2 < w_+ ≤ n - 1`". ("Below `n/2`"
is written `2w < n`.) The paper's `η = n - 2 w_-` is not used here. -/
def W_levels : Prop :=
  ∀ n : ℕ, 5 ≤ n → ¬ 4 ∣ n →
    (Even (wMinus n) ∧ 2 * wMinus n < n ∧ ∀ w : ℕ, Even w → 2 * w < n → w ≤ wMinus n) ∧
    (Even (wPlus n) ∧ n < 2 * wPlus n ∧ ∀ w : ℕ, Even w → n < 2 * w → wPlus n ≤ w) ∧
    wPlus n = wMinus n + 2 ∧ 2 ≤ wMinus n ∧ wPlus n ≤ n - 1

/-- The set of the cycles of the rule `f` all of whose states have `w` walls. (By `Lemma_cons` all states of
a cycle have the same wall count.) Paper: the lower level is `level n f (wMinus n)`, the upper level is
`level n f (wPlus n)`. -/
def level (n : ℕ) [NeZero n] (f : LocalRule) (w : ℕ) : Set (Cyc (globalMap n f)) :=
  {C | ∀ x ∈ C.1, wallCount n x = w}

/-- Paper, "Rings with `4 ∤ n`": `K`, the union of the lower and the upper level. -/
def KLevels (n : ℕ) [NeZero n] (f : LocalRule) : Set (Cyc (globalMap n f)) :=
  level n f (wMinus n) ∪ level n f (wPlus n)

/-- The statement of Lemma `43:lem:levels` for one rule `f`; see `Lemma_levels`. The four parts are (a) to
(d) of the paper. In (b), "a single flip of a state of a cycle of `K` leads to a cycle of `K`" reads: if the
orbit of `x + e_j` ends on the cycle `C'`, then `C'` is in `K`. -/
def LevelsFor (n : ℕ) [NeZero n] (f : LocalRule) : Prop :=
  ((∀ x ∈ periodicPts (globalMap n f), wallCount n x = wMinus n →
      (∃ j, IsInterior n x j) ∧ NoIsolated n x) ∧
    (∀ x ∈ periodicPts (globalMap n f), wallCount n x = wPlus n →
      (∃ j, IsIsolated n x j) ∧ NoInterior n x)) ∧
  ((∀ C ∈ KLevels n f, ∀ x ∈ C.1, ∀ (j : ZMod n) (C' : Cyc (globalMap n f)),
      EndsOn (globalMap n f) (TheoremA.flip n x j) C' → C' ∈ KLevels n f) ∧
    (∀ C ∈ KLevels n f, ∀ C' : Cyc (globalMap n f), G1 (VE n f) C C' → C' ∈ KLevels n f)) ∧
  ((∀ C ∈ level n f (wMinus n), ∃ C' ∈ level n f (wPlus n), G1 (VE n f) C C') ∧
    (∀ C ∈ level n f (wPlus n), ∃ C' ∈ level n f (wMinus n), G1 (VE n f) C C')) ∧
  (∀ C : Cyc (globalMap n f), ∃ C' ∈ KLevels n f, Reach (VE n f) C C')

/-- Paper, Lemma `43:lem:levels` (the two levels), for `n ≥ 5`, `4 ∤ n` and both rules:
"(a) Every periodic state with `w_-` walls has an interior cell and no isolated cell; every periodic state with
`w_+` walls has an isolated cell and no interior cell.
(b) A single flip of a state of a cycle of `K` leads to a cycle of `K`. So no edge of `G_1` leaves `K`.
(c) Every cycle of the lower level has an edge of `G_1` to a cycle of the upper level, and conversely.
(d) Every cycle has a directed path in `G_1` into `K`." -/
def Lemma_levels : Prop :=
  ∀ (n : ℕ) [NeZero n], 5 ≤ n → ¬ 4 ∣ n →
    LevelsFor n (ruleOfNumber 43) ∧ LevelsFor n (ruleOfNumber 142)

/-- The statement of `Corollary_ndiv_k` for one rule `f`: every noise-selected cycle lies in `K`; each of the
two levels contains a noise-selected cycle; every code occurs in a state of a noise-selected cycle; `k_v = 0`
for all eight codes; `k* = 0`. -/
def NdivFor (n : ℕ) [NeZero n] (f : LocalRule) : Prop :=
  Sel (VE n f) ⊆ KLevels n f ∧
  ((∃ C ∈ Sel (VE n f), C ∈ level n f (wMinus n)) ∧ (∃ C ∈ Sel (VE n f), C ∈ level n f (wPlus n))) ∧
  (∀ v : Code, ∃ C ∈ Sel (VE n f), ∃ x ∈ C.1, Contains n x v) ∧
  (∀ v : Code, kIndex n f v = 0) ∧
  kStar n f = 0

/-- A part of Corollary `43:cor:ndiv` of the paper: "Let `n ≥ 5`, `4 ∤ n`. For both rules [`S = K` and
`γ_min = m - 1`;] every code occurs in a state of a cycle of `K`; `k_v = 0` for all `v`; and `k* = 0`."
Stated here: `S ⊆ K`, and each of the two levels contains a noise-selected cycle; every code occurs in a
state of a noise-selected cycle; `k_v = 0` for all eight codes; `k* = 0`.
The clauses "`S = K`" (only `S ⊆ K` is stated) and "`γ_min = m - 1`" are not stated here: they rest on
Theorem `43:thm:levels`. The corollary with these clauses is `Corollary_ndiv` in `StatementSlides.lean`. "A
state of a cycle of `K`" is replaced here by "a state of a noise-selected cycle"; since `S ⊆ K` this is the
stronger statement. -/
def Corollary_ndiv_k : Prop :=
  ∀ (n : ℕ) [NeZero n], 5 ≤ n → ¬ 4 ∣ n →
    NdivFor n (ruleOfNumber 43) ∧ NdivFor n (ruleOfNumber 142)

/-- Paper, Theorem `43:thm:main` (part (b) of the main theorem, Theorem 3.1): "For rules 43 and 142 and every
`n ≥ 4`: `k* = 1` if `4 ∣ n`, and `k* = 0` otherwise. In particular `k* = 1` iff `4 ∣ n`." -/
def Theorem_main : Prop :=
  ∀ (n : ℕ) [NeZero n], 4 ≤ n →
    ((4 ∣ n → kStar n (ruleOfNumber 43) = 1 ∧ kStar n (ruleOfNumber 142) = 1) ∧
      (¬ 4 ∣ n → kStar n (ruleOfNumber 43) = 0 ∧ kStar n (ruleOfNumber 142) = 0)) ∧
    ((kStar n (ruleOfNumber 43) = 1 ↔ 4 ∣ n) ∧ (kStar n (ruleOfNumber 142) = 1 ↔ 4 ∣ n))

end RingSize.Rule43_142

end
