module

public import RingSize.Rule43_142.Crystal
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142 on rings with `4 ∣ n`: Corollary `43:cor:div`

Proof of `Corollary_div` of `StatementCrystal.lean`: `S = {X}`, `γ_min = m - 1`, the eight `k_v` and `k* = 1`.

The codes are read off explicit states at the cells 0, 1, 2, 3 (which are distinct, as `n ≥ 4`):
`x̂ = 0011…` contains 001 and 011; `σ⁻² x̂ = 1100…` contains 110 and 100; the flips of `x̂` at the cells
2, 3, 0, 1 are `0001…`, `0010…`, `1011…`, `0111…` and contain 000, 010, 101, 111. (The paper reads 110 and
100 off `x̂` at the cells 3 and 4, and uses the flips `x̂ + e_2` and `x̂ + e_1` only.)
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

/-! ### Explicit cells -/

omit [NeZero n] in
theorem cell_ne (a b : ℕ) (ha : a < n) (hb : b < n) (hab : a ≠ b) : (a : ZMod n) ≠ (b : ZMod n) := by
  intro h
  rw [ZMod.natCast_eq_natCast_iff'] at h
  rw [Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] at h
  exact hab h

omit [NeZero n] in
theorem xhat_natCast (h4 : 4 ∣ n) (k : ℕ) :
    xhat n (k : ZMod n) = if k % 4 < 2 then 0 else 1 := by
  unfold xhat
  rw [ZMod.val_natCast, Nat.mod_mod_of_dvd _ h4]

omit [NeZero n] in
/-- A state with the values `a`, `b`, `c` at three consecutive cells contains the code `abc`. -/
theorem contains_cast (y : State n) (k0 k1 k2 : ℕ) (h1 : k1 = k0 + 1) (h2 : k2 = k0 + 2)
    (a b c : ZMod 2) (ha : y (k0 : ZMod n) = a) (hb : y (k1 : ZMod n) = b)
    (hc : y (k2 : ZMod n) = c) : Contains n y (a, b, c) := by
  subst h1 h2
  refine ⟨((k0 + 1 : ℕ) : ZMod n), ?_⟩
  have e1 : ((k0 + 1 : ℕ) : ZMod n) - 1 = (k0 : ZMod n) := by
    push_cast
    ring
  have e2 : ((k0 + 1 : ℕ) : ZMod n) + 1 = ((k0 + 2 : ℕ) : ZMod n) := by
    push_cast
    ring
  rw [e1, e2, ha, hb, hc]

omit [NeZero n] in
theorem flip_val_self (j : ℕ) :
    TheoremA.flip n (xhat n) (j : ZMod n) (j : ZMod n) = xhat n (j : ZMod n) + 1 := by
  show xhat n (j : ZMod n) + e n (j : ZMod n) (j : ZMod n) = xhat n (j : ZMod n) + 1
  rw [e_apply_self]

omit [NeZero n] in
theorem flip_val_ne (hn : 4 ≤ n) (j i : ℕ) (hj : j < 4) (hi : i < 4) (hij : i ≠ j) :
    TheoremA.flip n (xhat n) (j : ZMod n) (i : ZMod n) = xhat n (i : ZMod n) := by
  show xhat n (i : ZMod n) + e n (j : ZMod n) (i : ZMod n) = xhat n (i : ZMod n)
  rw [e_apply_ne n (cell_ne n i j (by omega) (by omega) hij), add_zero]

omit [NeZero n] in
theorem rotInv2_natCast (x : State n) (k k' : ℕ) (h : k' = k + 2) :
    rotInv n (rotInv n x) (k : ZMod n) = x (k' : ZMod n) := by
  subst h
  show x ((k : ZMod n) + 1 + 1) = x ((k + 2 : ℕ) : ZMod n)
  have e : (k : ZMod n) + 1 + 1 = ((k + 2 : ℕ) : ZMod n) := by
    push_cast
    ring
  rw [e]

/-- The codes of the states of `X` and of their flips. -/
theorem codes_X (h4 : 4 ∣ n) :
    ((∃ x ∈ X n, Contains n x (0, 0, 1)) ∧ (∃ x ∈ X n, Contains n x (0, 1, 1)) ∧
      (∃ x ∈ X n, Contains n x (1, 0, 0)) ∧ (∃ x ∈ X n, Contains n x (1, 1, 0))) ∧
    ((∃ x ∈ X n, ∃ j, Contains n (TheoremA.flip n x j) (0, 0, 0)) ∧
      (∃ x ∈ X n, ∃ j, Contains n (TheoremA.flip n x j) (0, 1, 0)) ∧
      (∃ x ∈ X n, ∃ j, Contains n (TheoremA.flip n x j) (1, 0, 1)) ∧
      (∃ x ∈ X n, ∃ j, Contains n (TheoremA.flip n x j) (1, 1, 1))) := by
  have hn : 4 ≤ n := Nat.le_of_dvd (NeZero.pos n) h4
  have hx := alt_xhat n h4
  have hX : xhat n ∈ X n := (mem_X_iff n h4 _).mpr hx
  have hZ : rotInv n (rotInv n (xhat n)) ∈ X n :=
    (mem_X_iff n h4 _).mpr (alt_rotInv n (alt_rotInv n hx))
  have x0 : xhat n ((0 : ℕ) : ZMod n) = 0 := by rw [xhat_natCast n h4]; rfl
  have x1 : xhat n ((1 : ℕ) : ZMod n) = 0 := by rw [xhat_natCast n h4]; rfl
  have x2 : xhat n ((2 : ℕ) : ZMod n) = 1 := by rw [xhat_natCast n h4]; rfl
  have x3 : xhat n ((3 : ℕ) : ZMod n) = 1 := by rw [xhat_natCast n h4]; rfl
  have x4 : xhat n ((4 : ℕ) : ZMod n) = 0 := by rw [xhat_natCast n h4]; rfl
  have x5 : xhat n ((5 : ℕ) : ZMod n) = 0 := by rw [xhat_natCast n h4]; rfl
  refine ⟨⟨⟨_, hX, ?_⟩, ⟨_, hX, ?_⟩, ⟨_, hZ, ?_⟩, ⟨_, hZ, ?_⟩⟩,
    ⟨⟨_, hX, ((2 : ℕ) : ZMod n), ?_⟩, ⟨_, hX, ((3 : ℕ) : ZMod n), ?_⟩,
      ⟨_, hX, ((0 : ℕ) : ZMod n), ?_⟩, ⟨_, hX, ((1 : ℕ) : ZMod n), ?_⟩⟩⟩
  · exact contains_cast n _ 0 1 2 rfl rfl 0 0 1 x0 x1 x2
  · exact contains_cast n _ 1 2 3 rfl rfl 0 1 1 x1 x2 x3
  · refine contains_cast n _ 1 2 3 rfl rfl 1 0 0 ?_ ?_ ?_
    · rw [rotInv2_natCast n _ 1 3 rfl]; exact x3
    · rw [rotInv2_natCast n _ 2 4 rfl]; exact x4
    · rw [rotInv2_natCast n _ 3 5 rfl]; exact x5
  · refine contains_cast n _ 0 1 2 rfl rfl 1 1 0 ?_ ?_ ?_
    · rw [rotInv2_natCast n _ 0 2 rfl]; exact x2
    · rw [rotInv2_natCast n _ 1 3 rfl]; exact x3
    · rw [rotInv2_natCast n _ 2 4 rfl]; exact x4
  · refine contains_cast n _ 0 1 2 rfl rfl 0 0 0 ?_ ?_ ?_
    · rw [flip_val_ne n hn 2 0 (by omega) (by omega) (by omega)]; exact x0
    · rw [flip_val_ne n hn 2 1 (by omega) (by omega) (by omega)]; exact x1
    · rw [flip_val_self, x2]; exact bit_one_add_one
  · refine contains_cast n _ 1 2 3 rfl rfl 0 1 0 ?_ ?_ ?_
    · rw [flip_val_ne n hn 3 1 (by omega) (by omega) (by omega)]; exact x1
    · rw [flip_val_ne n hn 3 2 (by omega) (by omega) (by omega)]; exact x2
    · rw [flip_val_self, x3]; exact bit_one_add_one
  · refine contains_cast n _ 0 1 2 rfl rfl 1 0 1 ?_ ?_ ?_
    · rw [flip_val_self, x0, zero_add]
    · rw [flip_val_ne n hn 0 1 (by omega) (by omega) (by omega)]; exact x1
    · rw [flip_val_ne n hn 0 2 (by omega) (by omega) (by omega)]; exact x2
  · refine contains_cast n _ 1 2 3 rfl rfl 1 1 1 ?_ ?_ ?_
    · rw [flip_val_self, x1, zero_add]
    · rw [flip_val_ne n hn 1 2 (by omega) (by omega) (by omega)]; exact x2
    · rw [flip_val_ne n hn 1 3 (by omega) (by omega) (by omega)]; exact x3

/-- A state of `X` contains none of the codes 000, 010, 101, 111. -/
theorem not_codes_X (h4 : 4 ∣ n) (x : State n) (hx : x ∈ X n) :
    ¬ Contains n x (0, 0, 0) ∧ ¬ Contains n x (0, 1, 0) ∧ ¬ Contains n x (1, 0, 1) ∧
      ¬ Contains n x (1, 1, 1) := by
  have h := (mem_X_iff n h4 x).mp hx
  have key : ∀ v : Code, Contains n x v →
      v = (0, 0, 1) ∨ v = (0, 1, 1) ∨ v = (1, 1, 0) ∨ v = (1, 0, 0) := by
    rintro v ⟨i, rfl⟩
    have e := h (i - 1)
    rw [sub_add_cancel] at e
    rw [e]
    exact bit_codes _ _
  refine ⟨fun hc => ?_, fun hc => ?_, fun hc => ?_, fun hc => ?_⟩ <;>
    · have hk := key _ hc
      simp at hk

/-! ### The corollary -/

variable {n} in
theorem corDivFor {f : LocalRule} (hg : Good n f) (h4 : 4 ∣ n) : CorDivFor n f := by
  intro CX hCX
  have hn : 4 ≤ n := Nat.le_of_dvd (NeZero.pos n) h4
  have hr := resistanceECA n f
  obtain ⟨-, hcr⟩ := crystalFor hg h4
  obtain ⟨-, -, hclosed, huniq⟩ := hcr CX hCX
  have hA := (theorem_2_8 (State n) (globalMap n f) (resistance n f) hr).2 {CX} hclosed huniq
  have hSel : Sel (VE n f) = {CX} := hA.1
  have hCXsel : CX ∈ Sel (VE n f) := by
    rw [hSel]
    exact Set.mem_singleton CX
  have h22 := lemma_2_2 n (by omega) f
  have hzero : ∀ v : Code, (∃ x ∈ X n, Contains n x v) → kIndex n f v = 0 := by
    rintro v ⟨x, hx, hv⟩
    exact (h22.1 v).mpr ⟨CX, hCXsel, x, by rw [hCX]; exact hx, hv⟩
  have hone : ∀ v : Code, (∀ x ∈ X n, ¬ Contains n x v) →
      (∃ x ∈ X n, ∃ j, Contains n (TheoremA.flip n x j) v) → kIndex n f v = 1 := by
    rintro v hv ⟨x, hx, j, hc⟩
    have hle : kIndex n f v ≤ 1 := h22.2.2 v ⟨CX, hCXsel, x, by rw [hCX]; exact hx, j, hc⟩
    have hne : kIndex n f v ≠ 0 := by
      intro h0
      obtain ⟨C, hC, y, hy, hcont⟩ := (h22.1 v).mp h0
      rw [hSel, Set.mem_singleton_iff] at hC
      rw [hC, hCX] at hy
      exact hv y hy hcont
    omega
  obtain ⟨⟨c1, c2, c3, c4⟩, ⟨d1, d2, d3, d4⟩⟩ := codes_X n h4
  have k001 := hzero _ c1
  have k011 := hzero _ c2
  have k100 := hzero _ c3
  have k110 := hzero _ c4
  have k000 := hone _ (fun x hx => (not_codes_X n h4 x hx).1) d1
  have k010 := hone _ (fun x hx => (not_codes_X n h4 x hx).2.1) d2
  have k101 := hone _ (fun x hx => (not_codes_X n h4 x hx).2.2.1) d3
  have k111 := hone _ (fun x hx => (not_codes_X n h4 x hx).2.2.2) d4
  refine ⟨hSel, hA.2, ⟨k001, k011, k100, k110⟩, ⟨k000, k010, k101, k111⟩, ?_⟩
  apply le_antisymm
  · refine Finset.sup_le fun v _ => ?_
    obtain ⟨a, b, c⟩ := v
    rcases bit_cases a with rfl | rfl <;> rcases bit_cases b with rfl | rfl <;>
      rcases bit_cases c with rfl | rfl <;> omega
  · have h := Finset.le_sup (f := kIndex n f) (Finset.mem_univ ((0, 0, 0) : Code))
    rw [k000] at h
    exact h

theorem corollary_div : Corollary_div :=
  fun n _ _ h4 => ⟨corDivFor (good43 n) h4, corDivFor (good142 n) h4⟩

end RingSize.Rule43_142

end
