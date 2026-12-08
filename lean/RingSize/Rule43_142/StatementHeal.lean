module

public import RingSize.Rule43_142.StatementCrystal
public import Mathlib.Order.Bounds.Defs

/-!
# Rules 43 and 142 on rings with `4 ∣ n`: the healing time, statement

This file contains only the statement of Proposition `43:prop:heal` of `paper/ring_size_paper.tex`. The proof
is in `RingSize/Rule43_142/Heal.lean`.
-/

@[expose] public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

/-- Paper, Proposition `43:prop:heal` (healing time): "Let `n ≥ 4`, `4 ∣ n`, `x ∈ X`. Call cell `j` a left
cell if `x_{j-1} ≠ x_j = x_{j+1}` and a right cell if `x_{j-1} = x_j ≠ x_{j+1}`; every cell is one or the other.
Let `τ` be the least `t ≥ 1` with `F^t(x + e_j) ∈ X`. For rule 43, `τ = 1` for a left cell and `τ = n/2 - 1`
for a right cell. For rule 142, `τ = n/2 - 1` for a left cell and `τ = 1` for a right cell."
"`τ` is the least `t ≥ 1` with `F^t(x + e_j) ∈ X`" is written with Mathlib's `IsLeast`: `τ` belongs to the set
of these `t` and is at most every element of it. `n / 2` is the division of natural numbers, exact as `4 ∣ n`. -/
def Proposition_heal : Prop :=
  ∀ (n : ℕ) [NeZero n], 4 ≤ n → 4 ∣ n → ∀ x ∈ X n, ∀ j : ZMod n,
    ((x (j - 1) ≠ x j ∧ x j = x (j + 1)) ∨ (x (j - 1) = x j ∧ x j ≠ x (j + 1))) ∧
    ((x (j - 1) ≠ x j ∧ x j = x (j + 1)) →
      IsLeast {t : ℕ | 1 ≤ t ∧ (F43 n)^[t] (TheoremA.flip n x j) ∈ X n} 1 ∧
      IsLeast {t : ℕ | 1 ≤ t ∧ (F142 n)^[t] (TheoremA.flip n x j) ∈ X n} (n / 2 - 1)) ∧
    ((x (j - 1) = x j ∧ x j ≠ x (j + 1)) →
      IsLeast {t : ℕ | 1 ≤ t ∧ (F43 n)^[t] (TheoremA.flip n x j) ∈ X n} (n / 2 - 1) ∧
      IsLeast {t : ℕ | 1 ≤ t ∧ (F142 n)^[t] (TheoremA.flip n x j) ∈ X n} 1)

end RingSize.Rule43_142

end
