module

public import RingSize.Rule43_142.Periodic
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142: Lemma `43:lem:per`, part (c)

Proof of `RotZ_spec` and `Lemma_per_c` of `Statement.lean`.

Where `F` acts as `σ⁻¹`, `F^t u = σ^(-t) u`; where it acts as "rotate, then complement",
`F^t u` is `σ^t u` for even `t` and its complement for odd `t`. The paper takes `t = s` mod `2n` in the second
case, which also tells on which of the two cycles `σ^s u` lies; for the statement "on the cycle of `u` or of
its complement" any `t = s` mod `n` suffices, and that is what is used here.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

theorem rotZ_spec : RotZ_spec := by
  intro n x
  refine ⟨?_, fun s => ?_, ?_⟩
  · funext i
    show x (i - ((0 : ℤ) : ZMod n)) = x i
    rw [Int.cast_zero, sub_zero]
  · funext i
    show x (i - ((s + 1 : ℤ) : ZMod n)) = x (i - 1 - (s : ZMod n))
    have e : i - ((s + 1 : ℤ) : ZMod n) = i - 1 - (s : ZMod n) := by
      push_cast
      ring
    rw [e]
  · funext i
    show x (i - ((-1 : ℤ) : ZMod n)) = x (i + 1)
    have e : i - ((-1 : ℤ) : ZMod n) = i + 1 := by
      push_cast
      ring
    rw [e]

/-- Where `F` acts as `σ⁻¹`: every `σ^s u` is on the cycle of `u`. -/
theorem rotZ_mem_of_rotInv (F : State n → State n) (S : State n → Prop)
    (hF : ∀ x, S x → F x = rotInv n x) (hS : ∀ x, S x → S (rotInv n x))
    (u : State n) (hu : S u) (C : Cyc F) (huC : u ∈ C.1) (s : ℤ) : rotZ n s u ∈ C.1 := by
  have key : ∀ t : ℕ, S (F^[t] u) ∧ F^[t] u = fun i => u (i + (t : ZMod n)) := by
    intro t
    induction t with
    | zero =>
      refine ⟨hu, ?_⟩
      funext i
      simp
    | succ t ih =>
      rw [Function.iterate_succ_apply', hF _ ih.1]
      refine ⟨hS _ ih.1, ?_⟩
      rw [ih.2]
      funext i
      show u (i + 1 + (t : ZMod n)) = u (i + ((t + 1 : ℕ) : ZMod n))
      have e : i + 1 + (t : ZMod n) = i + ((t + 1 : ℕ) : ZMod n) := by
        push_cast
        ring
      rw [e]
  obtain ⟨t, ht⟩ : ∃ t : ℕ, (t : ZMod n) = -(s : ZMod n) :=
    ⟨((-s : ℤ) : ZMod n).val, by rw [ZMod.natCast_zmod_val]; exact Int.cast_neg s⟩
  have h : rotZ n s u = F^[t] u := by
    rw [(key t).2]
    funext i
    show u (i - (s : ZMod n)) = u (i + (t : ZMod n))
    rw [ht, sub_eq_add_neg]
  rw [h]
  exact C.iterate_mem F huC t

/-- Where `F` acts as "rotate, then complement": every `σ^s u` is on the cycle of `u` or on the cycle of
the complement of `u`. -/
theorem rotZ_mem_of_cpl_rot (F : State n → State n) (S : State n → Prop)
    (hF : ∀ x, S x → F x = cpl n (rot n x)) (hS : ∀ x, S x → S (cpl n (rot n x)))
    (hcpl : ∀ x, F (cpl n x) = cpl n (F x))
    (u : State n) (hu : S u) (C Cbar : Cyc F) (huC : u ∈ C.1) (hcC : cpl n u ∈ Cbar.1) (s : ℤ) :
    rotZ n s u ∈ C.1 ∨ rotZ n s u ∈ Cbar.1 := by
  have key : ∀ t : ℕ, S (F^[t] u) ∧
      F^[t] u = fun i => u (i - (t : ZMod n)) + ((t : ℕ) : ZMod 2) := by
    intro t
    induction t with
    | zero =>
      refine ⟨hu, ?_⟩
      funext i
      simp
    | succ t ih =>
      rw [Function.iterate_succ_apply', hF _ ih.1]
      refine ⟨hS _ ih.1, ?_⟩
      rw [ih.2]
      funext i
      show u (i - 1 - (t : ZMod n)) + ((t : ℕ) : ZMod 2) + 1 =
        u (i - ((t + 1 : ℕ) : ZMod n)) + ((t + 1 : ℕ) : ZMod 2)
      have e : i - 1 - (t : ZMod n) = i - ((t + 1 : ℕ) : ZMod n) := by
        push_cast
        ring
      rw [e]
      push_cast
      ring
  have hiter : ∀ t : ℕ, F^[t] (cpl n u) = cpl n (F^[t] u) := by
    intro t
    induction t with
    | zero => rfl
    | succ t ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih, hcpl]
  obtain ⟨t, ht⟩ : ∃ t : ℕ, (t : ZMod n) = (s : ZMod n) :=
    ⟨((s : ℤ) : ZMod n).val, ZMod.natCast_zmod_val _⟩
  rcases bit_cases ((t : ℕ) : ZMod 2) with h0 | h1
  · left
    have h : rotZ n s u = F^[t] u := by
      rw [(key t).2]
      funext i
      show u (i - (s : ZMod n)) = u (i - (t : ZMod n)) + ((t : ℕ) : ZMod 2)
      rw [h0, add_zero, ht]
    rw [h]
    exact C.iterate_mem F huC t
  · right
    have h : rotZ n s u = F^[t] (cpl n u) := by
      rw [hiter, (key t).2]
      funext i
      show u (i - (s : ZMod n)) = u (i - (t : ZMod n)) + ((t : ℕ) : ZMod 2) + 1
      rw [h1, ht, bit_add_one_add_one]
    rw [h]
    exact Cbar.iterate_mem F hcC t

theorem lemma_per_c : Lemma_per_c := by
  intro n _ u s
  constructor
  · intro hper
    have hu := periodic_F43_imp n u hper
    refine ⟨?_, fun C Cbar huC hcC => ?_⟩
    · rcases hu with h | h
      · exact periodic_F43_of_noIso n _ ((noIsolated_cpl n u).mpr h)
      · exact periodic_F43_of_noInt n _ ((noInterior_cpl n u).mpr h)
    · rcases hu with h | h
      · exact rotZ_mem_of_cpl_rot n (F43 n) (NoIsolated n) (F43_noIso n)
          (fun x hx => (noIsolated_cpl n _).mpr ((noIsolated_rot n x).mpr hx)) (F43_cpl n)
          u h C Cbar huC hcC s
      · exact Or.inl (rotZ_mem_of_rotInv n (F43 n) (NoInterior n) (F43_noInt n)
          (fun x hx => (noInterior_rotInv n x).mpr hx) u h C huC s)
  · intro hper
    have hu := periodic_F142_imp n u hper
    refine ⟨?_, fun C Cbar huC hcC => ?_⟩
    · rcases hu with h | h
      · exact periodic_F142_of_noIso n _ ((noIsolated_cpl n u).mpr h)
      · exact periodic_F142_of_noInt n _ ((noInterior_cpl n u).mpr h)
    · rcases hu with h | h
      · exact Or.inl (rotZ_mem_of_rotInv n (F142 n) (NoIsolated n) (F142_noIso n)
          (fun x hx => (noIsolated_rotInv n x).mpr hx) u h C huC s)
      · exact rotZ_mem_of_cpl_rot n (F142 n) (NoInterior n) (F142_noInt n)
          (fun x hx => (noInterior_cpl n _).mpr ((noInterior_rot n x).mpr hx)) (F142_cpl n)
          u h C Cbar huC hcC s

end RingSize.Rule43_142

end
