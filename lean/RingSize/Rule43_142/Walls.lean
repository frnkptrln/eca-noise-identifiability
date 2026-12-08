module

public import RingSize.Rule43_142.Bits
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142: walls, the wall map, conservation and flips

Proofs of `WallCount_even`, `Delta_cpl_flip`, `Isolated_interior_iff`, `G226_refl`, `Lemma_wall`, `Lemma_cons`
and `Lemma_flip` of `Statement.lean` (paper, paragraph "Walls" and Lemmas `43:lem:wall`, `43:lem:cons`,
`43:lem:flip`).

The number of ones of a word is written as a sum over the cells, `hammingNorm d = ∑ i, bv (d i)`; equations
between such numbers are proved cell by cell and summed, with a shift of the index of summation.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

/-! ### Sums over the ring -/

theorem sum_shift {M : Type} [AddCommMonoid M] (h : ZMod n → M) (c : ZMod n) :
    ∑ i, h (i + c) = ∑ i, h i :=
  Equiv.sum_comp (Equiv.addRight c) h

theorem sum_shift_sub {M : Type} [AddCommMonoid M] (h : ZMod n → M) (c : ZMod n) :
    ∑ i, h (i - c) = ∑ i, h i :=
  Equiv.sum_comp (Equiv.subRight c) h

theorem hammingNorm_eq_sum (d : State n) : hammingNorm d = ∑ i, bv (d i) := by
  unfold hammingNorm
  rw [Finset.card_filter]
  refine Finset.sum_congr rfl fun i _ => ?_
  rcases bit_cases (d i) with h | h <;> simp [h]

/-! ### Membership in `P` and `Q` -/

variable {n} in
theorem mem_P {d : State n} {i : ZMod n} : i ∈ P n d ↔ d i = 1 ∧ d (i + 1) = 1 := by
  simp [P]

variable {n} in
theorem mem_Q {d : State n} {i : ZMod n} : i ∈ Q n d ↔ d i = 0 ∧ d (i + 1) = 0 := by
  simp [Q]

theorem P_empty_iff (d : State n) : P n d = ∅ ↔ ∀ i, ¬ (d i = 1 ∧ d (i + 1) = 1) := by
  constructor
  · intro h i hi
    have hmem : i ∈ P n d := mem_P.mpr hi
    rw [h] at hmem
    simp at hmem
  · intro h
    ext i
    constructor
    · intro hi
      exact absurd (mem_P.mp hi) (h i)
    · intro hi
      simp at hi

theorem Q_empty_iff (d : State n) : Q n d = ∅ ↔ ∀ i, ¬ (d i = 0 ∧ d (i + 1) = 0) := by
  constructor
  · intro h i hi
    have hmem : i ∈ Q n d := mem_Q.mpr hi
    rw [h] at hmem
    simp at hmem
  · intro h
    ext i
    constructor
    · intro hi
      exact absurd (mem_Q.mp hi) (h i)
    · intro hi
      simp at hi

/-! ### The wall word -/

omit [NeZero n] in
theorem delta_cpl (x : State n) : delta n (cpl n x) = delta n x := by
  funext i
  show x i + 1 + (x (i + 1) + 1) = x i + x (i + 1)
  rw [add_add_add_comm, bit_one_add_one, add_zero]

omit [NeZero n] in
theorem delta_flip (x : State n) (j : ZMod n) :
    delta n (TheoremA.flip n x j) = delta n x + e n (j - 1) + e n j := by
  funext i
  have h : e n j (i + 1) = e n (j - 1) i := by
    unfold e
    simp only [eq_sub_iff_add_eq]
  show x i + e n j i + (x (i + 1) + e n j (i + 1)) = x i + x (i + 1) + e n (j - 1) i + e n j i
  rw [h]
  ring

theorem delta_cpl_flip : Delta_cpl_flip := fun n _ x => ⟨delta_cpl n x, delta_flip n x⟩

omit [NeZero n] in
theorem isolated_iff' (x : State n) (j : ZMod n) :
    IsIsolated n x j ↔ delta n x (j - 1) = 1 ∧ delta n x j = 1 := by
  show (x j ≠ x (j - 1) ∧ x j ≠ x (j + 1)) ↔ (x (j - 1) + x (j - 1 + 1) = 1 ∧ x j + x (j + 1) = 1)
  rw [sub_add_cancel, bit_add_eq_one_iff, bit_add_eq_one_iff]
  exact and_congr_left' ne_comm

omit [NeZero n] in
theorem interior_iff' (x : State n) (j : ZMod n) :
    IsInterior n x j ↔ delta n x (j - 1) = 0 ∧ delta n x j = 0 := by
  show (x j = x (j - 1) ∧ x j = x (j + 1)) ↔ (x (j - 1) + x (j - 1 + 1) = 0 ∧ x j + x (j + 1) = 0)
  rw [sub_add_cancel, bit_add_eq_zero_iff, bit_add_eq_zero_iff]
  exact and_congr_left' eq_comm

theorem isolated_interior_iff : Isolated_interior_iff := by
  intro n _ x j
  constructor
  · rw [isolated_iff', mem_P, sub_add_cancel]
  · rw [interior_iff', mem_Q, sub_add_cancel]

theorem noIsolated_iff (x : State n) : NoIsolated n x ↔ P n (delta n x) = ∅ := by
  rw [P_empty_iff]
  constructor
  · intro h i hi
    apply h (i + 1)
    rw [isolated_iff', add_sub_cancel_right]
    exact hi
  · intro h j hj
    rw [isolated_iff'] at hj
    apply h (j - 1)
    rw [sub_add_cancel]
    exact hj

theorem noInterior_iff (x : State n) : NoInterior n x ↔ Q n (delta n x) = ∅ := by
  rw [Q_empty_iff]
  constructor
  · intro h i hi
    apply h (i + 1)
    rw [interior_iff', add_sub_cancel_right]
    exact hi
  · intro h j hj
    rw [interior_iff'] at hj
    apply h (j - 1)
    rw [sub_add_cancel]
    exact hj

/-! ### The wall count is even -/

theorem bv_cast (a : ZMod 2) : ((bv a : ℕ) : ZMod 2) = a := by
  rcases bit_cases a with rfl | rfl <;> simp

theorem wallCount_even : WallCount_even := by
  intro n _ x
  have h1 : ((wallCount n x : ℕ) : ZMod 2) = ∑ i, delta n x i := by
    unfold wallCount
    rw [hammingNorm_eq_sum, Nat.cast_sum]
    exact Finset.sum_congr rfl fun i _ => bv_cast _
  have h2 : ∑ i, delta n x i = ∑ i, x i + ∑ i, x i := by
    have h3 : ∑ i, delta n x i = ∑ i, x i + ∑ i, x (i + 1) := Finset.sum_add_distrib
    rw [h3, sum_shift n x 1]
  rw [h2, bit_add_self] at h1
  exact even_iff_two_dvd.mpr ((ZMod.natCast_eq_zero_iff _ 2).mp h1)

/-! ### The reflection -/

theorem g226_refl : G226_refl := by
  intro n _ d
  funext i
  show ruleOfNumber 226 (d (i - 1)) (d i) (d (i + 1)) =
    ruleOfNumber 184 (d (-(-i - 1))) (d (-(-i))) (d (-(-i + 1)))
  have e1 : -(-i - 1) = i + 1 := by ring
  have e2 : -(-i + 1) = i - 1 := by ring
  rw [e1, e2, neg_neg]
  exact r226_eq_r184 _ _ _

/-! ### Lemma `43:lem:wall` -/

theorem F142_apply (x : State n) (i : ZMod n) :
    F142 n x i = x i + delta n x i * (1 + delta n x (i - 1)) := by
  show ruleOfNumber 142 (x (i - 1)) (x i) (x (i + 1)) =
    x i + (x i + x (i + 1)) * (1 + (x (i - 1) + x (i - 1 + 1)))
  rw [sub_add_cancel]
  generalize x (i - 1) = a
  generalize x i = b
  generalize x (i + 1) = c
  bits3 a b c

theorem F43_apply (x : State n) (i : ZMod n) :
    F43 n x i = x i + 1 + delta n x (i - 1) * (1 + delta n x i) := by
  show ruleOfNumber 43 (x (i - 1)) (x i) (x (i + 1)) =
    x i + 1 + (x (i - 1) + x (i - 1 + 1)) * (1 + (x i + x (i + 1)))
  rw [sub_add_cancel]
  generalize x (i - 1) = a
  generalize x i = b
  generalize x (i + 1) = c
  bits3 a b c

theorem delta_F142 (x : State n) : delta n (F142 n x) = G226 n (delta n x) := by
  funext i
  show ruleOfNumber 142 (x (i - 1)) (x i) (x (i + 1)) +
      ruleOfNumber 142 (x (i + 1 - 1)) (x (i + 1)) (x (i + 1 + 1)) =
    ruleOfNumber 226 (x (i - 1) + x (i - 1 + 1)) (x i + x (i + 1)) (x (i + 1) + x (i + 1 + 1))
  rw [sub_add_cancel, add_sub_cancel_right]
  generalize x (i - 1) = a
  generalize x i = b
  generalize x (i + 1 + 1) = c'
  generalize x (i + 1) = c
  bits4 a b c c'

theorem delta_F43 (x : State n) : delta n (F43 n x) = G184 n (delta n x) := by
  funext i
  show ruleOfNumber 43 (x (i - 1)) (x i) (x (i + 1)) +
      ruleOfNumber 43 (x (i + 1 - 1)) (x (i + 1)) (x (i + 1 + 1)) =
    ruleOfNumber 184 (x (i - 1) + x (i - 1 + 1)) (x i + x (i + 1)) (x (i + 1) + x (i + 1 + 1))
  rw [sub_add_cancel, add_sub_cancel_right]
  generalize x (i - 1) = a
  generalize x i = b
  generalize x (i + 1 + 1) = c'
  generalize x (i + 1) = c
  bits4 a b c c'

theorem lemma_wall : Lemma_wall :=
  fun n _ x => ⟨⟨F142_apply n x, delta_F142 n x⟩, ⟨F43_apply n x, delta_F43 n x⟩⟩

/-! ### Lemma `43:lem:cons` -/

theorem hammingNorm_G184 (d : State n) : hammingNorm (G184 n d) = hammingNorm d := by
  rw [hammingNorm_eq_sum, hammingNorm_eq_sum]
  have key : ∀ i, bv (G184 n d i) + bv (d (i - 1)) * bv (d i) =
      bv (d i) * bv (d (i + 1)) + bv (d (i - 1)) := by
    intro i
    show bv (ruleOfNumber 184 (d (i - 1)) (d i) (d (i + 1))) + bv (d (i - 1)) * bv (d i) =
      bv (d i) * bv (d (i + 1)) + bv (d (i - 1))
    generalize d (i - 1) = a
    generalize d i = b
    generalize d (i + 1) = c
    bits3 a b c
  have h1 : ∑ i, bv (d i) * bv (d (i + 1)) = ∑ i, bv (d (i - 1)) * bv (d i) := by
    have h := sum_shift n (fun i => bv (d (i - 1)) * bv (d i)) 1
    simp only [add_sub_cancel_right] at h
    exact h
  have h2 : ∑ i, bv (d (i - 1)) = ∑ i, bv (d i) := sum_shift_sub n (fun i => bv (d i)) 1
  have hs : ∑ i, (bv (G184 n d i) + bv (d (i - 1)) * bv (d i)) =
      ∑ i, (bv (d i) * bv (d (i + 1)) + bv (d (i - 1))) :=
    Finset.sum_congr rfl fun i _ => key i
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, h1, h2] at hs
  omega

theorem hammingNorm_G226 (d : State n) : hammingNorm (G226 n d) = hammingNorm d := by
  rw [hammingNorm_eq_sum, hammingNorm_eq_sum]
  have key : ∀ i, bv (G226 n d i) + bv (d i) * bv (d (i + 1)) =
      bv (d (i - 1)) * bv (d i) + bv (d (i + 1)) := by
    intro i
    show bv (ruleOfNumber 226 (d (i - 1)) (d i) (d (i + 1))) + bv (d i) * bv (d (i + 1)) =
      bv (d (i - 1)) * bv (d i) + bv (d (i + 1))
    generalize d (i - 1) = a
    generalize d i = b
    generalize d (i + 1) = c
    bits3 a b c
  have h1 : ∑ i, bv (d i) * bv (d (i + 1)) = ∑ i, bv (d (i - 1)) * bv (d i) := by
    have h := sum_shift n (fun i => bv (d (i - 1)) * bv (d i)) 1
    simp only [add_sub_cancel_right] at h
    exact h
  have h2 : ∑ i, bv (d (i + 1)) = ∑ i, bv (d i) := sum_shift n (fun i => bv (d i)) 1
  have hs : ∑ i, (bv (G226 n d i) + bv (d i) * bv (d (i + 1))) =
      ∑ i, (bv (d (i - 1)) * bv (d i) + bv (d (i + 1))) :=
    Finset.sum_congr rfl fun i _ => key i
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, h1, h2] at hs
  omega

theorem F43_cpl (x : State n) : F43 n (cpl n x) = cpl n (F43 n x) := by
  funext i
  exact r43_cpl _ _ _

theorem F142_cpl (x : State n) : F142 n (cpl n x) = cpl n (F142 n x) := by
  funext i
  exact r142_cpl _ _ _

theorem wallCount_F43 (x : State n) : wallCount n (F43 n x) = wallCount n x := by
  unfold wallCount
  rw [delta_F43, hammingNorm_G184]

theorem wallCount_F142 (x : State n) : wallCount n (F142 n x) = wallCount n x := by
  unfold wallCount
  rw [delta_F142, hammingNorm_G226]

theorem wallCount_iterate_F43 (x : State n) (t : ℕ) : wallCount n ((F43 n)^[t] x) = wallCount n x := by
  induction t with
  | zero => rfl
  | succ t ih => rw [Function.iterate_succ_apply', wallCount_F43, ih]

theorem wallCount_iterate_F142 (x : State n) (t : ℕ) :
    wallCount n ((F142 n)^[t] x) = wallCount n x := by
  induction t with
  | zero => rfl
  | succ t ih => rw [Function.iterate_succ_apply', wallCount_F142, ih]

theorem lemma_cons : Lemma_cons := by
  intro n _
  refine ⟨fun d => ⟨hammingNorm_G184 n d, hammingNorm_G226 n d⟩,
    fun x => ⟨F43_cpl n x, F142_cpl n x⟩,
    fun x => ⟨wallCount_F43 n x, wallCount_F142 n x⟩,
    fun x t => ⟨wallCount_iterate_F43 n x t, wallCount_iterate_F142 n x t⟩, ?_, ?_⟩
  · intro C x hx y hy
    have hC := C.eq_orbit _ hx
    rw [hC] at hy
    obtain ⟨t, rfl⟩ := hy
    exact (wallCount_iterate_F43 n x t).symm
  · intro C x hx y hy
    have hC := C.eq_orbit _ hx
    rw [hC] at hy
    obtain ⟨t, rfl⟩ := hy
    exact (wallCount_iterate_F142 n x t).symm

/-! ### Lemma `43:lem:flip` -/

/-- The wall counts of `x` and of `x + e_j` differ only through the two walls next to cell `j`. -/
theorem wallCount_flip_aux (hn : 2 ≤ n) (x : State n) (j : ZMod n) :
    wallCount n (TheoremA.flip n x j) + bv (delta n x (j - 1)) + bv (delta n x j) =
      wallCount n x + bv (delta n x (j - 1) + 1) + bv (delta n x j + 1) := by
  have hne : j - 1 ≠ j := by
    intro h
    apply cell_one_ne_zero n hn
    linear_combination (-1 : ZMod n) * h
  have hd' : ∀ i, delta n (TheoremA.flip n x j) i = delta n x i + e n (j - 1) i + e n j i := by
    intro i
    rw [delta_flip]
    rfl
  have hj1 : delta n (TheoremA.flip n x j) (j - 1) = delta n x (j - 1) + 1 := by
    rw [hd', e_apply_self, e_apply_ne n hne, add_zero]
  have hj : delta n (TheoremA.flip n x j) j = delta n x j + 1 := by
    rw [hd', e_apply_ne n (Ne.symm hne), add_zero, e_apply_self]
  have hrest : ∀ i ∈ (Finset.univ.erase (j - 1)).erase j,
      bv (delta n (TheoremA.flip n x j) i) = bv (delta n x i) := by
    intro i hi
    rw [Finset.mem_erase, Finset.mem_erase] at hi
    rw [hd', e_apply_ne n hi.2.1, e_apply_ne n hi.1, add_zero, add_zero]
  have hmem : j ∈ Finset.univ.erase (j - 1) :=
    Finset.mem_erase.mpr ⟨Ne.symm hne, Finset.mem_univ _⟩
  have split : ∀ h : ZMod n → ℕ,
      ∑ i, h i = h (j - 1) + (h j + ∑ i ∈ (Finset.univ.erase (j - 1)).erase j, h i) := by
    intro h
    rw [Finset.add_sum_erase _ h hmem, Finset.add_sum_erase _ h (Finset.mem_univ _)]
  have s1 : ∑ i, bv (delta n (TheoremA.flip n x j) i) =
      bv (delta n x (j - 1) + 1) + (bv (delta n x j + 1) +
        ∑ i ∈ (Finset.univ.erase (j - 1)).erase j, bv (delta n x i)) := by
    rw [split (fun i => bv (delta n (TheoremA.flip n x j) i)), Finset.sum_congr rfl hrest]
    simp only [hj1, hj]
  have s2 : ∑ i, bv (delta n x i) =
      bv (delta n x (j - 1)) + (bv (delta n x j) +
        ∑ i ∈ (Finset.univ.erase (j - 1)).erase j, bv (delta n x i)) :=
    split (fun i => bv (delta n x i))
  unfold wallCount
  rw [hammingNorm_eq_sum, hammingNorm_eq_sum, s1, s2]
  omega

theorem lemma_flip : Lemma_flip := by
  intro n _ hn x j
  have A := wallCount_flip_aux n hn x j
  rw [interior_iff', isolated_iff']
  generalize delta n x (j - 1) = p at A ⊢
  generalize delta n x j = q at A ⊢
  rcases bit_cases p with rfl | rfl <;> rcases bit_cases q with rfl | rfl <;>
    simp [bit_one_add_one] at A ⊢ <;> omega

end RingSize.Rule43_142

end
