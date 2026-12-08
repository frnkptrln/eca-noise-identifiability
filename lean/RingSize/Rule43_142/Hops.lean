module

public import RingSize.Rule43_142.Levels
public import RingSize.Rule43_142.Heal
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142: slides as hops of interior and of isolated cells

A slide of the paper (Lemma `43:lem:slides`) is a single flip that leads from a periodic state to a periodic
state with the same wall count. In a state without isolated cell, flipping the right neighbour `p + 1` of an
interior cell `p`, when `p + 1` is not interior, is a slide: the interior cell `p` disappears and the cell
`p + 2` becomes interior (`hop_lower`). In a state without interior cell the same holds with "isolated" in
place of "interior" (`hop_upper`). The paper speaks of the lengths of the runs instead: the flipped cell is
the last cell of a run of length at least 3, or the first cell of a run of length 2 after a run of length 1.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

omit [NeZero n] in
theorem flip_apply_ne (y : State n) {c k : ZMod n} (h : k ≠ c) : TheoremA.flip n y c k = y k := by
  show y k + e n c k = y k
  rw [e_apply_ne n h, add_zero]

omit [NeZero n] in
theorem flip_apply_self (y : State n) (c : ZMod n) : TheoremA.flip n y c c = y c + 1 := by
  show y c + e n c c = y c + 1
  rw [e_apply_self]

omit [NeZero n] in
/-- A flip of the cell `c` does not change whether a cell `i` outside `c - 1, c, c + 1` is interior or
isolated. -/
theorem flip_far (y : State n) (c i : ZMod n) (h1 : i - 1 ≠ c) (h2 : i ≠ c) (h3 : i + 1 ≠ c) :
    (IsInterior n (TheoremA.flip n y c) i ↔ IsInterior n y i) ∧
    (IsIsolated n (TheoremA.flip n y c) i ↔ IsIsolated n y i) := by
  unfold IsInterior IsIsolated
  rw [flip_apply_ne n y h1, flip_apply_ne n y h2, flip_apply_ne n y h3]
  exact ⟨Iff.rfl, Iff.rfl⟩

omit [NeZero n] in
theorem cell_two_ne_zero (hn : 3 ≤ n) : (2 : ZMod n) ≠ 0 := by
  intro h
  have h' : ((2 : ℕ) : ZMod n) = 0 := by exact_mod_cast h
  rw [ZMod.natCast_eq_zero_iff] at h'
  have := Nat.le_of_dvd (by norm_num) h'
  omega

/-- Lower level: the interior cell `p` hops to `p + 2`. -/
theorem hop_lower (hn : 3 ≤ n) (y : State n) (hy : NoIsolated n y) (p : ZMod n)
    (hp : IsInterior n y p) (hp1 : ¬ IsInterior n y (p + 1)) :
    NoIsolated n (TheoremA.flip n y (p + 1)) ∧
    wallCount n (TheoremA.flip n y (p + 1)) = wallCount n y ∧
    ¬ IsInterior n y (p + 1 + 1) ∧
    ∀ i, IsInterior n (TheoremA.flip n y (p + 1)) i ↔ (IsInterior n y i ∧ i ≠ p) ∨ i = p + 1 + 1 := by
  have one_ne := cell_one_ne_zero n (by omega)
  have two_ne := cell_two_ne_zero n hn
  have c1 : p - 1 ≠ p + 1 := fun h => two_ne (by linear_combination (-1 : ZMod n) * h)
  have c2 : p ≠ p + 1 := fun h => one_ne (by linear_combination (-1 : ZMod n) * h)
  have c3 : p + 1 + 1 ≠ p + 1 := fun h => one_ne (by linear_combination h)
  have c4 : p + 1 + 1 + 1 ≠ p + 1 := fun h => two_ne (by linear_combination h)
  have em : y (p - 1) = y p := hp.1.symm
  have e0 : y (p + 1) = y p := hp.2.symm
  have e2 : y (p + 1 + 1) = y p + 1 := by
    apply bit_eq_add_one
    intro h
    apply hp1
    unfold IsInterior
    rw [add_sub_cancel_right]
    exact ⟨e0, by rw [e0]; exact h⟩
  have e3 : y (p + 1 + 1 + 1) = y p + 1 := by
    have h := hy (p + 1 + 1)
    unfold IsIsolated at h
    rw [add_sub_cancel_right, e2, e0] at h
    by_contra hne
    exact h ⟨fun h' => bit_ne_succ _ h'.symm, fun h' => hne h'.symm⟩
  have vm : TheoremA.flip n y (p + 1) (p - 1) = y p := by rw [flip_apply_ne n y c1, em]
  have v0 : TheoremA.flip n y (p + 1) p = y p := flip_apply_ne n y c2
  have v1 : TheoremA.flip n y (p + 1) (p + 1) = y p + 1 := by rw [flip_apply_self, e0]
  have v2 : TheoremA.flip n y (p + 1) (p + 1 + 1) = y p + 1 := by rw [flip_apply_ne n y c3, e2]
  have v3 : TheoremA.flip n y (p + 1) (p + 1 + 1 + 1) = y p + 1 := by
    rw [flip_apply_ne n y c4, e3]
  have far : ∀ i, i ≠ p → i ≠ p + 1 → i ≠ p + 1 + 1 →
      (IsInterior n (TheoremA.flip n y (p + 1)) i ↔ IsInterior n y i) ∧
      (IsIsolated n (TheoremA.flip n y (p + 1)) i ↔ IsIsolated n y i) :=
    fun i h1 h2 h3 => flip_far n y (p + 1) i (fun h => h3 (sub_eq_iff_eq_add.mp h)) h2
      (fun h => h1 (add_right_cancel h))
  refine ⟨?_, (lemma_flip n (by omega) y (p + 1)).2.2 hp1 (hy (p + 1)), ?_, ?_⟩
  · intro i hi
    by_cases h1 : i = p
    · rw [h1] at hi
      unfold IsIsolated at hi
      rw [v0, vm] at hi
      exact hi.1 rfl
    by_cases h2 : i = p + 1
    · rw [h2] at hi
      unfold IsIsolated at hi
      rw [v1, v2] at hi
      exact hi.2 rfl
    by_cases h3 : i = p + 1 + 1
    · rw [h3] at hi
      unfold IsIsolated at hi
      rw [v2, v3] at hi
      exact hi.2 rfl
    · exact hy i ((far i h1 h2 h3).2.mp hi)
  · intro h
    have h' := h.1
    rw [add_sub_cancel_right, e2, e0] at h'
    exact bit_ne_succ _ h'.symm
  · intro i
    by_cases h1 : i = p
    · rw [h1]
      constructor
      · intro h
        have h' := h.2
        rw [v0, v1] at h'
        exact absurd h' (bit_ne_succ _)
      · rintro (⟨-, h⟩ | h)
        · exact absurd rfl h
        · exact absurd h (fun h => two_ne (by linear_combination (-1 : ZMod n) * h))
    by_cases h2 : i = p + 1
    · rw [h2]
      constructor
      · intro h
        have h' := h.1
        rw [add_sub_cancel_right, v1, v0] at h'
        exact absurd h'.symm (bit_ne_succ _)
      · rintro (⟨h, -⟩ | h)
        · exact absurd h hp1
        · exact absurd h (fun h => one_ne (by linear_combination (-1 : ZMod n) * h))
    by_cases h3 : i = p + 1 + 1
    · rw [h3]
      constructor
      · intro _
        exact Or.inr rfl
      · intro _
        unfold IsInterior
        rw [add_sub_cancel_right, v2, v1, v3]
        exact ⟨rfl, rfl⟩
    · rw [(far i h1 h2 h3).1]
      constructor
      · intro h
        exact Or.inl ⟨h, h1⟩
      · rintro (⟨h, -⟩ | h)
        · exact h
        · exact absurd h h3

/-- Upper level: the isolated cell `p` hops to `p + 2`. -/
theorem hop_upper (hn : 3 ≤ n) (y : State n) (hy : NoInterior n y) (p : ZMod n)
    (hp : IsIsolated n y p) (hp1 : ¬ IsIsolated n y (p + 1)) :
    NoInterior n (TheoremA.flip n y (p + 1)) ∧
    wallCount n (TheoremA.flip n y (p + 1)) = wallCount n y ∧
    ¬ IsIsolated n y (p + 1 + 1) ∧
    ∀ i, IsIsolated n (TheoremA.flip n y (p + 1)) i ↔ (IsIsolated n y i ∧ i ≠ p) ∨ i = p + 1 + 1 := by
  have one_ne := cell_one_ne_zero n (by omega)
  have two_ne := cell_two_ne_zero n hn
  have c1 : p - 1 ≠ p + 1 := fun h => two_ne (by linear_combination (-1 : ZMod n) * h)
  have c2 : p ≠ p + 1 := fun h => one_ne (by linear_combination (-1 : ZMod n) * h)
  have c3 : p + 1 + 1 ≠ p + 1 := fun h => one_ne (by linear_combination h)
  have c4 : p + 1 + 1 + 1 ≠ p + 1 := fun h => two_ne (by linear_combination h)
  have em : y (p - 1) = y p + 1 := bit_eq_add_one _ _ hp.1
  have e1 : y (p + 1) = y p + 1 := bit_eq_add_one _ _ hp.2
  have e2 : y (p + 1 + 1) = y p + 1 := by
    by_contra hne
    apply hp1
    unfold IsIsolated
    rw [add_sub_cancel_right]
    refine ⟨?_, fun h => hne (by rw [← h]; exact e1)⟩
    rw [e1]
    exact (bit_ne_succ _).symm
  have e3 : y (p + 1 + 1 + 1) = y p := by
    have h := hy (p + 1 + 1)
    unfold IsInterior at h
    rw [add_sub_cancel_right, e2, e1] at h
    have hne : y p + 1 ≠ y (p + 1 + 1 + 1) := fun h' => h ⟨rfl, h'⟩
    rw [bit_eq_add_one _ _ hne, bit_add_one_add_one]
  have vm : TheoremA.flip n y (p + 1) (p - 1) = y p + 1 := by rw [flip_apply_ne n y c1, em]
  have v0 : TheoremA.flip n y (p + 1) p = y p := flip_apply_ne n y c2
  have v1 : TheoremA.flip n y (p + 1) (p + 1) = y p := by
    rw [flip_apply_self, e1, bit_add_one_add_one]
  have v2 : TheoremA.flip n y (p + 1) (p + 1 + 1) = y p + 1 := by rw [flip_apply_ne n y c3, e2]
  have v3 : TheoremA.flip n y (p + 1) (p + 1 + 1 + 1) = y p := by
    rw [flip_apply_ne n y c4, e3]
  have far : ∀ i, i ≠ p → i ≠ p + 1 → i ≠ p + 1 + 1 →
      (IsInterior n (TheoremA.flip n y (p + 1)) i ↔ IsInterior n y i) ∧
      (IsIsolated n (TheoremA.flip n y (p + 1)) i ↔ IsIsolated n y i) :=
    fun i h1 h2 h3 => flip_far n y (p + 1) i (fun h => h3 (sub_eq_iff_eq_add.mp h)) h2
      (fun h => h1 (add_right_cancel h))
  refine ⟨?_, (lemma_flip n (by omega) y (p + 1)).2.2 (hy (p + 1)) hp1, ?_, ?_⟩
  · intro i hi
    by_cases h1 : i = p
    · rw [h1] at hi
      unfold IsInterior at hi
      rw [v0, vm] at hi
      exact bit_ne_succ _ hi.1
    by_cases h2 : i = p + 1
    · rw [h2] at hi
      unfold IsInterior at hi
      rw [v1, v2] at hi
      exact bit_ne_succ _ hi.2
    by_cases h3 : i = p + 1 + 1
    · rw [h3] at hi
      unfold IsInterior at hi
      rw [v2, v3] at hi
      exact bit_ne_succ _ hi.2.symm
    · exact hy i ((far i h1 h2 h3).1.mp hi)
  · intro h
    have h' := h.1
    rw [add_sub_cancel_right, e2, e1] at h'
    exact h' rfl
  · intro i
    by_cases h1 : i = p
    · rw [h1]
      constructor
      · intro h
        have h' := h.2
        rw [v0, v1] at h'
        exact absurd rfl h'
      · rintro (⟨-, h⟩ | h)
        · exact absurd rfl h
        · exact absurd h (fun h => two_ne (by linear_combination (-1 : ZMod n) * h))
    by_cases h2 : i = p + 1
    · rw [h2]
      constructor
      · intro h
        have h' := h.1
        rw [add_sub_cancel_right, v1, v0] at h'
        exact absurd rfl h'
      · rintro (⟨h, -⟩ | h)
        · exact absurd h hp1
        · exact absurd h (fun h => one_ne (by linear_combination (-1 : ZMod n) * h))
    by_cases h3 : i = p + 1 + 1
    · rw [h3]
      constructor
      · intro _
        exact Or.inr rfl
      · intro _
        unfold IsIsolated
        rw [add_sub_cancel_right, v2, v1, v3]
        exact ⟨(bit_ne_succ _).symm, (bit_ne_succ _).symm⟩
    · rw [(far i h1 h2 h3).2]
      constructor
      · intro h
        exact Or.inl ⟨h, h1⟩
      · rintro (⟨h, -⟩ | h)
        · exact h
        · exact absurd h h3

end RingSize.Rule43_142

end
