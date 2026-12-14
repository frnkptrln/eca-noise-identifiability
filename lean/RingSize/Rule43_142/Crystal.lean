module

public import RingSize.Rule43_142.StatementCrystal
public import RingSize.Rule43_142.Periodic
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142 on rings with `4 ∣ n`: Lemma `43:lem:half` and Theorem `43:thm:crystal`

Proofs of `Lemma_half` and `Theorem_crystal` of `StatementCrystal.lean`.

A state `x` is called alternating (`Alt`) if `x_{i+2} = x_i + 1` for every cell `i`. This is the same as
"no isolated cell and no interior cell" (`alt_iff`), and for `4 ∣ n` the alternating states are the four
states of `X` (`mem_X_iff`): an alternating state is determined by its values at the cells 0 and 1
(`alt_ext`).

The facts about a rule that the proofs use are collected in `Good`; they hold for rule 43 and for rule 142
(`good43`, `good142`), and the theorem is proved once, for a rule with these properties.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

/-! ### Alternating states -/

/-- `x_{i+2} = x_i + 1` for every cell `i`. -/
@[expose] def Alt (x : State n) : Prop :=
  ∀ i : ZMod n, x (i + 1 + 1) = x i + 1

theorem bit_alt (a b c : ZMod 2) : (¬ (b ≠ a ∧ b ≠ c) ∧ ¬ (b = a ∧ b = c)) ↔ c = a + 1 := by
  bits3 a b c

omit [NeZero n] in
theorem alt_iff (x : State n) : NoIsolated n x ∧ NoInterior n x ↔ Alt n x := by
  constructor
  · rintro ⟨h1, h2⟩ i
    have a1 := h1 (i + 1)
    have a2 := h2 (i + 1)
    unfold IsIsolated at a1
    unfold IsInterior at a2
    rw [add_sub_cancel_right] at a1 a2
    exact (bit_alt (x i) (x (i + 1)) (x (i + 1 + 1))).mp ⟨a1, a2⟩
  · intro h
    have key : ∀ j, x (j + 1) = x (j - 1) + 1 := by
      intro j
      have h' := h (j - 1)
      rwa [sub_add_cancel] at h'
    constructor
    · intro j hj
      exact ((bit_alt (x (j - 1)) (x j) (x (j + 1))).mpr (key j)).1 hj
    · intro j hj
      exact ((bit_alt (x (j - 1)) (x j) (x (j + 1))).mpr (key j)).2 hj

theorem alt_iff_PQ (x : State n) : P n (delta n x) = ∅ ∧ Q n (delta n x) = ∅ ↔ Alt n x := by
  rw [← noIsolated_iff, ← noInterior_iff, alt_iff]

omit [NeZero n] in
theorem alt_rotInv {x : State n} (h : Alt n x) : Alt n (rotInv n x) :=
  fun i => h (i + 1)

omit [NeZero n] in
theorem alt_rot {x : State n} (h : Alt n x) : Alt n (rot n x) := by
  intro i
  show x (i + 1 + 1 - 1) = x (i - 1) + 1
  have h' := h (i - 1)
  have e : i + 1 + 1 - 1 = i - 1 + 1 + 1 := by ring
  rw [e]
  exact h'

omit [NeZero n] in
theorem rotInv_rot (x : State n) : rotInv n (rot n x) = x := by
  funext i
  show x (i + 1 - 1) = x i
  rw [add_sub_cancel_right]

/-- An alternating state is determined by its values at the cells 0 and 1. -/
theorem alt_ext {y z : State n} (hy : Alt n y) (hz : Alt n z) (h0 : y 0 = z 0) (h1 : y 1 = z 1) :
    y = z := by
  have key : ∀ k : ℕ, y (k : ZMod n) = z (k : ZMod n) ∧
      y ((k : ZMod n) + 1) = z ((k : ZMod n) + 1) := by
    intro k
    induction k with
    | zero =>
      simp only [Nat.cast_zero, zero_add]
      exact ⟨h0, h1⟩
    | succ k ih =>
      rw [Nat.cast_succ]
      refine ⟨ih.2, ?_⟩
      rw [hy, hz, ih.1]
  funext i
  have h := (key i.val).1
  rwa [ZMod.natCast_zmod_val] at h

theorem pair_cases (a b u v : ZMod 2) :
    (u = a ∧ v = b) ∨ (u = b ∧ v = a + 1) ∨ (u = a + 1 ∧ v = b + 1) ∨ (u = b + 1 ∧ v = a) := by
  bits4 a b u v

/-- Two alternating states differ by at most three steps of `σ⁻¹`. -/
theorem alt_cases (x y : State n) (hx : Alt n x) (hy : Alt n y) :
    y = x ∨ y = rotInv n x ∨ y = rotInv n (rotInv n x) ∨
      y = rotInv n (rotInv n (rotInv n x)) := by
  have e0 : x (1 + 1) = x 0 + 1 := by
    have h := hx 0
    rwa [zero_add] at h
  have e1 : x (1 + 1 + 1) = x 1 + 1 := hx 1
  have e2 : x (1 + 1 + 1 + 1) = x (1 + 1) + 1 := hx (1 + 1)
  have hx1 := alt_rotInv n hx
  have hx2 := alt_rotInv n hx1
  have hx3 := alt_rotInv n hx2
  rcases pair_cases (x 0) (x 1) (y 0) (y 1) with h | h | h | h
  · exact Or.inl (alt_ext n hy hx h.1 h.2)
  · refine Or.inr (Or.inl (alt_ext n hy hx1 ?_ ?_))
    · show y 0 = x (0 + 1)
      rw [zero_add]
      exact h.1
    · show y 1 = x (1 + 1)
      rw [e0]
      exact h.2
  · refine Or.inr (Or.inr (Or.inl (alt_ext n hy hx2 ?_ ?_)))
    · show y 0 = x (0 + 1 + 1)
      rw [zero_add, e0]
      exact h.1
    · show y 1 = x (1 + 1 + 1)
      rw [e1]
      exact h.2
  · refine Or.inr (Or.inr (Or.inr (alt_ext n hy hx3 ?_ ?_)))
    · show y 0 = x (0 + 1 + 1 + 1)
      rw [zero_add, e1]
      exact h.1
    · show y 1 = x (1 + 1 + 1 + 1)
      rw [e2, e0, bit_add_one_add_one]
      exact h.2

/-! ### The state `x̂` and the set `X` -/

theorem val_add_one_mod4 (h4 : 4 ∣ n) (i : ZMod n) : (i + 1).val % 4 = (i.val + 1) % 4 := by
  have hn : 4 ≤ n := Nat.le_of_dvd (NeZero.pos n) h4
  rw [ZMod.val_add, ZMod.val_one_eq_one_mod, Nat.mod_eq_of_lt (show 1 < n by omega),
    Nat.mod_mod_of_dvd _ h4]

theorem alt_xhat (h4 : 4 ∣ n) : Alt n (xhat n) := by
  intro i
  unfold xhat
  have h1 := val_add_one_mod4 n h4 i
  have h2 := val_add_one_mod4 n h4 (i + 1)
  by_cases hc : i.val % 4 < 2
  · have hc' : ¬ ((i + 1 + 1).val % 4 < 2) := by omega
    simp only [hc, hc', ↓reduceIte, zero_add]
  · have hc' : (i + 1 + 1).val % 4 < 2 := by omega
    simp only [hc, hc', ↓reduceIte, bit_one_add_one]

theorem mem_X_iff (h4 : 4 ∣ n) (x : State n) : x ∈ X n ↔ Alt n x := by
  have hx := alt_xhat n h4
  constructor
  · intro h
    simp only [X, Set.mem_insert_iff, Set.mem_singleton_iff] at h
    rcases h with rfl | rfl | rfl | rfl
    · exact hx
    · exact alt_rot n hx
    · exact alt_rot n (alt_rot n hx)
    · exact alt_rot n (alt_rot n (alt_rot n hx))
  · intro h
    have h3 := alt_rot n (alt_rot n (alt_rot n hx))
    have hc := alt_cases n _ x h3 h
    simp only [rotInv_rot] at hc
    simp only [X, Set.mem_insert_iff, Set.mem_singleton_iff]
    rcases hc with h | h | h | h
    · exact Or.inr (Or.inr (Or.inr h))
    · exact Or.inr (Or.inr (Or.inl h))
    · exact Or.inr (Or.inl h)
    · exact Or.inl h

omit [NeZero n] in
theorem xhat_zero : xhat n 0 = 0 := by
  simp [xhat]

theorem xhat_one (h4 : 4 ∣ n) : xhat n 1 = 0 := by
  have hn : 4 ≤ n := Nat.le_of_dvd (NeZero.pos n) h4
  have h1 : (1 : ZMod n).val = 1 := by
    rw [ZMod.val_one_eq_one_mod, Nat.mod_eq_of_lt (show 1 < n by omega)]
  simp [xhat, h1]

/-- The values of the four rotations of `x̂` at the cells 0 and 1. -/
theorem rot_values (h4 : 4 ∣ n) :
    (rot n (xhat n) 0 = 1 ∧ rot n (xhat n) 1 = 0) ∧
    (rot n (rot n (xhat n)) 0 = 1 ∧ rot n (rot n (xhat n)) 1 = 1) ∧
    (rot n (rot n (rot n (xhat n))) 0 = 0 ∧ rot n (rot n (rot n (xhat n))) 1 = 1) := by
  have hx := alt_xhat n h4
  have h0 := xhat_zero n
  have h1 := xhat_one n h4
  -- `x̂` at the cells `-1`, `-2`, `-3`
  have a1 : xhat n (0 - 1) = 1 := by
    have h := hx (0 - 1)
    have e : (0 : ZMod n) - 1 + 1 + 1 = 1 := by ring
    rw [e, h1] at h
    have h' : xhat n (0 - 1) = xhat n (0 - 1) + 1 + 1 := (bit_add_one_add_one _).symm
    rw [← h, zero_add] at h'
    exact h'
  have a2 : xhat n (0 - 1 - 1) = 1 := by
    have h := hx (0 - 1 - 1)
    have e : (0 : ZMod n) - 1 - 1 + 1 + 1 = 0 := by ring
    rw [e, h0] at h
    have h' : xhat n (0 - 1 - 1) = xhat n (0 - 1 - 1) + 1 + 1 := (bit_add_one_add_one _).symm
    rw [← h, zero_add] at h'
    exact h'
  have a3 : xhat n (0 - 1 - 1 - 1) = 0 := by
    have h := hx (0 - 1 - 1 - 1)
    have e : (0 : ZMod n) - 1 - 1 - 1 + 1 + 1 = 0 - 1 := by ring
    rw [e, a1] at h
    have h' : xhat n (0 - 1 - 1 - 1) = xhat n (0 - 1 - 1 - 1) + 1 + 1 := (bit_add_one_add_one _).symm
    rw [← h, bit_one_add_one] at h'
    exact h'
  have b1 : xhat n (1 - 1) = 0 := by rw [sub_self]; exact h0
  have b2 : xhat n (1 - 1 - 1) = 1 := by rw [sub_self]; exact a1
  have b3 : xhat n (1 - 1 - 1 - 1) = 1 := by rw [sub_self]; exact a2
  exact ⟨⟨a1, b1⟩, ⟨a2, b2⟩, ⟨a3, b3⟩⟩

theorem X_ncard (h4 : 4 ∣ n) : (X n).ncard = 4 := by
  obtain ⟨⟨p1, q1⟩, ⟨p2, q2⟩, ⟨p3, q3⟩⟩ := rot_values n h4
  have h0 := xhat_zero n
  have h1 := xhat_one n h4
  have n01 : xhat n ≠ rot n (xhat n) := by
    intro h
    have h' := congrFun h 0
    rw [h0, p1] at h'
    exact zero_ne_one h'
  have n02 : xhat n ≠ rot n (rot n (xhat n)) := by
    intro h
    have h' := congrFun h 0
    rw [h0, p2] at h'
    exact zero_ne_one h'
  have n03 : xhat n ≠ rot n (rot n (rot n (xhat n))) := by
    intro h
    have h' := congrFun h 1
    rw [h1, q3] at h'
    exact zero_ne_one h'
  have n12 : rot n (xhat n) ≠ rot n (rot n (xhat n)) := by
    intro h
    have h' := congrFun h 1
    rw [q1, q2] at h'
    exact zero_ne_one h'
  have n13 : rot n (xhat n) ≠ rot n (rot n (rot n (xhat n))) := by
    intro h
    have h' := congrFun h 0
    rw [p1, p3] at h'
    exact one_ne_zero h'
  have n23 : rot n (rot n (xhat n)) ≠ rot n (rot n (rot n (xhat n))) := by
    intro h
    have h' := congrFun h 0
    rw [p2, p3] at h'
    exact one_ne_zero h'
  unfold X
  rw [Set.ncard_insert_of_notMem, Set.ncard_insert_of_notMem, Set.ncard_insert_of_notMem,
    Set.ncard_singleton]
  · simpa using n23
  · simp only [Set.mem_insert_iff, Set.mem_singleton_iff, not_or]
    exact ⟨n12, n13⟩
  · simp only [Set.mem_insert_iff, Set.mem_singleton_iff, not_or]
    exact ⟨n01, n02, n03⟩

/-! ### The facts about a rule -/

/-- The properties of rule 43 and of rule 142 that the proofs below use. -/
structure Good (f : LocalRule) : Prop where
  wall : ∀ (x : State n) (t : ℕ), wallCount n ((globalMap n f)^[t] x) = wallCount n x
  per : ∀ x : State n, x ∈ periodicPts (globalMap n f) → NoIsolated n x ∨ NoInterior n x
  per' : ∀ x : State n, NoIsolated n x ∨ NoInterior n x → x ∈ periodicPts (globalMap n f)
  act : ∀ x : State n, Alt n x → globalMap n f x = rotInv n x
  cplF : ∀ x : State n, globalMap n f (cpl n x) = cpl n (globalMap n f x)

theorem good43 : Good n (ruleOfNumber 43) where
  wall := wallCount_iterate_F43 n
  per := periodic_F43_imp n
  per' := fun x h => h.elim (periodic_F43_of_noIso n x) (periodic_F43_of_noInt n x)
  act := fun x h => F43_noInt n x ((alt_iff n x).mpr h).2
  cplF := F43_cpl n

theorem good142 : Good n (ruleOfNumber 142) where
  wall := wallCount_iterate_F142 n
  per := periodic_F142_imp n
  per' := fun x h => h.elim (periodic_F142_of_noIso n x) (periodic_F142_of_noInt n x)
  act := fun x h => F142_noIso n x ((alt_iff n x).mpr h).1
  cplF := F142_cpl n

/-! ### Wall counts -/

theorem alt_wallCount (x : State n) (h : Alt n x) : 2 * wallCount n x = n := by
  have hc := card_P_add n (delta n x)
  obtain ⟨hP, hQ⟩ := (alt_iff_PQ n x).mpr h
  rw [hP, hQ, Finset.card_empty] at hc
  unfold wallCount
  omega

theorem half_alt (x : State n) (h : NoIsolated n x ∨ NoInterior n x) (hw : 2 * wallCount n x = n) :
    Alt n x := by
  have hc := card_P_add n (delta n x)
  have hw' : 2 * hammingNorm (delta n x) = n := hw
  rw [← alt_iff_PQ]
  rcases h with h | h
  · rw [noIsolated_iff] at h
    refine ⟨h, ?_⟩
    rw [h, Finset.card_empty] at hc
    rw [← Finset.card_eq_zero]
    omega
  · rw [noInterior_iff] at h
    refine ⟨?_, h⟩
    rw [h, Finset.card_empty] at hc
    rw [← Finset.card_eq_zero]
    omega

theorem flip_alt_wallCount (hn : 2 ≤ n) (x : State n) (h : Alt n x) (j : ZMod n) :
    wallCount n (TheoremA.flip n x j) = wallCount n x := by
  obtain ⟨h1, h2⟩ := (alt_iff n x).mpr h
  exact (lemma_flip n hn x j).2.2 (h2 j) (h1 j)

/-! ### Cycles -/

omit [NeZero n] in
theorem cyc_mem_periodic (F : State n → State n) (C : Cyc F) {z : State n} (hz : z ∈ C.1) :
    z ∈ periodicPts F := by
  obtain ⟨x, hx, hC⟩ := C.2
  rw [hC] at hz
  obtain ⟨s, rfl⟩ := hz
  obtain ⟨t0, ht0, hper⟩ := mem_periodicPts.mp hx
  exact mem_periodicPts.mpr ⟨t0, ht0, hper.apply_iterate s⟩

variable {n} in
theorem cyc_wall {f : LocalRule} (hg : Good n f) (C : Cyc (globalMap n f)) {x y : State n}
    (hx : x ∈ C.1) (hy : y ∈ C.1) : wallCount n y = wallCount n x := by
  rw [C.eq_orbit _ hx] at hy
  obtain ⟨t, rfl⟩ := hy
  exact hg.wall x t

variable {n} in
/-- For `4 ∣ n`, `X` is a cycle of a good rule. -/
theorem X_cycle {f : LocalRule} (hg : Good n f) (h4 : 4 ∣ n) : IsCycle (globalMap n f) (X n) := by
  have hx := alt_xhat n h4
  have hper : xhat n ∈ periodicPts (globalMap n f) := hg.per' _ (Or.inl ((alt_iff n _).mpr hx).1)
  refine ⟨xhat n, hper, ?_⟩
  have halt : ∀ t, Alt n ((globalMap n f)^[t] (xhat n)) := by
    intro t
    induction t with
    | zero => exact hx
    | succ t ih =>
      rw [Function.iterate_succ_apply', hg.act _ ih]
      exact alt_rotInv n ih
  ext y
  rw [mem_X_iff n h4]
  constructor
  · intro hy
    rcases alt_cases n (xhat n) y hx hy with h | h | h | h
    · exact ⟨0, h.symm⟩
    · refine ⟨1, ?_⟩
      rw [h]
      exact hg.act _ hx
    · refine ⟨2, ?_⟩
      rw [h]
      show globalMap n f (globalMap n f (xhat n)) = _
      rw [hg.act _ hx, hg.act _ (alt_rotInv n hx)]
    · refine ⟨3, ?_⟩
      rw [h]
      show globalMap n f (globalMap n f (globalMap n f (xhat n))) = _
      rw [hg.act _ hx, hg.act _ (alt_rotInv n hx), hg.act _ (alt_rotInv n (alt_rotInv n hx))]
  · rintro ⟨t, rfl⟩
    exact halt t

variable {n} in
/-- A cycle with a state of wall count `n/2` is `X`. -/
theorem cyc_eq_X {f : LocalRule} (hg : Good n f) (h4 : 4 ∣ n) (CX C : Cyc (globalMap n f))
    (hCX : CX.1 = X n) {z : State n} (hz : z ∈ C.1) (hw : 2 * wallCount n z = n) : C = CX := by
  have hper := cyc_mem_periodic n _ C hz
  have halt := half_alt n z (hg.per z hper) hw
  have hzX : z ∈ CX.1 := by
    rw [hCX, mem_X_iff n h4]
    exact halt
  exact Cyc.eq_of_mem _ hz hzX

/-! ### Part (1) -/

variable {n} in
theorem crystal_endsOn {f : LocalRule} (hg : Good n f) (h4 : 4 ∣ n) (CX : Cyc (globalMap n f))
    (hCX : CX.1 = X n) (x : State n) (hx : x ∈ X n) (j : ZMod n) :
    EndsOn (globalMap n f) (TheoremA.flip n x j) CX := by
  have hn : 4 ≤ n := Nat.le_of_dvd (NeZero.pos n) h4
  have halt := (mem_X_iff n h4 x).mp hx
  obtain ⟨C, ⟨t, ht⟩, -⟩ := endsOn_existsUnique (globalMap n f) (TheoremA.flip n x j)
  have hw : 2 * wallCount n ((globalMap n f)^[t] (TheoremA.flip n x j)) = n := by
    rw [hg.wall, flip_alt_wallCount n (by omega) x halt j]
    exact alt_wallCount n x halt
  have hC := cyc_eq_X hg h4 CX C hCX ht hw
  rw [hC] at ht
  exact ⟨t, ht⟩

variable {n} in
theorem crystal_no_edge {f : LocalRule} (hg : Good n f) (h4 : 4 ∣ n) (CX : Cyc (globalMap n f))
    (hCX : CX.1 = X n) (C' : Cyc (globalMap n f)) : ¬ G1 (VE n f) CX C' := by
  intro hG
  have hr := resistanceECA n f
  by_cases hne : CX = C'
  · subst hne
    obtain ⟨x, hx⟩ := CX.nonempty _
    have h0 : VE n f CX CX = 0 := (R_cycle_eq_zero_iff hr CX (CX.nonempty _)).mpr ⟨x, hx, hx⟩
    have h1 : VE n f CX CX = 1 := hG
    omega
  · obtain ⟨x, hx, j, hend⟩ := (VE_eq_one_iff hne).mp hG
    rw [hCX] at hx
    have hend' := crystal_endsOn hg h4 CX hCX x hx j
    exact hne ((endsOn_existsUnique (globalMap n f) (TheoremA.flip n x j)).unique hend' hend)

/-! ### Part (2) -/

variable {n} in
/-- Below `n/2` walls: an edge of `G_1` to a cycle with two more walls. -/
theorem step_up {f : LocalRule} (hg : Good n f) (hn : 2 ≤ n) (C : Cyc (globalMap n f)) (x : State n)
    (hx : x ∈ C.1) (hlt : 2 * wallCount n x < n) :
    ∃ C' : Cyc (globalMap n f), G1 (VE n f) C C' ∧ ∀ y ∈ C'.1, wallCount n y = wallCount n x + 2 := by
  have hc := card_P_add n (delta n x)
  have hw : hammingNorm (delta n x) = wallCount n x := rfl
  have hpos : 0 < (Q n (delta n x)).card := by omega
  obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
  have hint : IsInterior n x (i + 1) := by
    rw [(isolated_interior_iff n x (i + 1)).2, add_sub_cancel_right]
    exact hi
  have hflip := (lemma_flip n hn x (i + 1)).1 hint
  obtain ⟨C', ⟨t, ht⟩, -⟩ := endsOn_existsUnique (globalMap n f) (TheoremA.flip n x (i + 1))
  have hC' : ∀ y ∈ C'.1, wallCount n y = wallCount n x + 2 := by
    intro y hy
    rw [cyc_wall hg C' ht hy, hg.wall, hflip]
  have hne : C ≠ C' := by
    intro h
    rw [h] at hx
    have := hC' x hx
    omega
  exact ⟨C', (VE_eq_one_iff hne).mpr ⟨x, hx, i + 1, t, ht⟩, hC'⟩

variable {n} in
/-- Above `n/2` walls: an edge of `G_1` to a cycle with two walls less. -/
theorem step_down {f : LocalRule} (hg : Good n f) (hn : 2 ≤ n) (C : Cyc (globalMap n f)) (x : State n)
    (hx : x ∈ C.1) (hgt : n < 2 * wallCount n x) :
    ∃ C' : Cyc (globalMap n f), G1 (VE n f) C C' ∧ ∀ y ∈ C'.1, wallCount n y + 2 = wallCount n x := by
  have hc := card_P_add n (delta n x)
  have hw : hammingNorm (delta n x) = wallCount n x := rfl
  have hpos : 0 < (P n (delta n x)).card := by omega
  obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
  have hiso : IsIsolated n x (i + 1) := by
    rw [(isolated_interior_iff n x (i + 1)).1, add_sub_cancel_right]
    exact hi
  have hflip := (lemma_flip n hn x (i + 1)).2.1 hiso
  obtain ⟨C', ⟨t, ht⟩, -⟩ := endsOn_existsUnique (globalMap n f) (TheoremA.flip n x (i + 1))
  have hC' : ∀ y ∈ C'.1, wallCount n y + 2 = wallCount n x := by
    intro y hy
    rw [cyc_wall hg C' ht hy, hg.wall, hflip]
  have hne : C ≠ C' := by
    intro h
    rw [h] at hx
    have := hC' x hx
    omega
  exact ⟨C', (VE_eq_one_iff hne).mpr ⟨x, hx, i + 1, t, ht⟩, hC'⟩

/-- The sequence `a, s 0, s 1, …`. -/
@[expose] def consSeq {α : Type} (a : α) (s : ℕ → α) : ℕ → α
  | 0 => a
  | i + 1 => s i

variable {n} in
theorem path_up {f : LocalRule} (hg : Good n f) (hn : 2 ≤ n) (h4 : 4 ∣ n) (CX : Cyc (globalMap n f))
    (hCX : CX.1 = X n) :
    ∀ (k : ℕ) (C : Cyc (globalMap n f)) (w : ℕ), (∀ x ∈ C.1, wallCount n x = w) → 2 * w + 4 * k = n →
      ∃ (c : ℕ → Cyc (globalMap n f)) (u : ℕ → ℕ), c 0 = C ∧ c k = CX ∧ u 0 = w ∧
        (∀ i ≤ k, ∀ x ∈ (c i).1, wallCount n x = u i) ∧
        (∀ i < k, G1 (VE n f) (c i) (c (i + 1)) ∧ u (i + 1) = u i + 2) := by
  intro k
  induction k with
  | zero =>
    intro C w hCw hk
    obtain ⟨x, hx⟩ := C.nonempty _
    have hC : C = CX := cyc_eq_X hg h4 CX C hCX hx (by rw [hCw x hx]; omega)
    refine ⟨fun _ => C, fun _ => w, rfl, hC, rfl, fun i _ x hx => hCw x hx, fun i hi => ?_⟩
    omega
  | succ k ih =>
    intro C w hCw hk
    obtain ⟨x, hx⟩ := C.nonempty _
    have hxw := hCw x hx
    obtain ⟨C', hG, hC'⟩ := step_up hg hn C x hx (by omega)
    obtain ⟨c, u, hc0, hck, hu0, hcu, hstep⟩ :=
      ih C' (w + 2) (fun y hy => by rw [hC' y hy, hxw]) (by omega)
    refine ⟨consSeq C c, consSeq w u, rfl, hck, rfl, ?_, ?_⟩
    · intro i hi y hy
      cases i with
      | zero => exact hCw y hy
      | succ i => exact hcu i (by omega) y hy
    · intro i hi
      cases i with
      | zero =>
        refine ⟨?_, ?_⟩
        · show G1 (VE n f) C (c 0)
          rw [hc0]
          exact hG
        · show u 0 = w + 2
          exact hu0
      | succ i => exact hstep i (by omega)

variable {n} in
theorem path_down {f : LocalRule} (hg : Good n f) (hn : 2 ≤ n) (h4 : 4 ∣ n)
    (CX : Cyc (globalMap n f)) (hCX : CX.1 = X n) :
    ∀ (k : ℕ) (C : Cyc (globalMap n f)) (w : ℕ), (∀ x ∈ C.1, wallCount n x = w) → 2 * w = n + 4 * k →
      ∃ (c : ℕ → Cyc (globalMap n f)) (u : ℕ → ℕ), c 0 = C ∧ c k = CX ∧ u 0 = w ∧
        (∀ i ≤ k, ∀ x ∈ (c i).1, wallCount n x = u i) ∧
        (∀ i < k, G1 (VE n f) (c i) (c (i + 1)) ∧ u (i + 1) + 2 = u i) := by
  intro k
  induction k with
  | zero =>
    intro C w hCw hk
    obtain ⟨x, hx⟩ := C.nonempty _
    have hC : C = CX := cyc_eq_X hg h4 CX C hCX hx (by rw [hCw x hx]; omega)
    refine ⟨fun _ => C, fun _ => w, rfl, hC, rfl, fun i _ x hx => hCw x hx, fun i hi => ?_⟩
    omega
  | succ k ih =>
    intro C w hCw hk
    obtain ⟨x, hx⟩ := C.nonempty _
    have hxw := hCw x hx
    obtain ⟨C', hG, hC'⟩ := step_down hg hn C x hx (by omega)
    obtain ⟨c, u, hc0, hck, hu0, hcu, hstep⟩ :=
      ih C' (w - 2) (fun y hy => by have := hC' y hy; omega) (by omega)
    refine ⟨consSeq C c, consSeq w u, rfl, hck, rfl, ?_, ?_⟩
    · intro i hi y hy
      cases i with
      | zero => exact hCw y hy
      | succ i => exact hcu i (by omega) y hy
    · intro i hi
      cases i with
      | zero =>
        refine ⟨?_, ?_⟩
        · show G1 (VE n f) C (c 0)
          rw [hc0]
          exact hG
        · show u 0 + 2 = w
          omega
      | succ i => exact hstep i (by omega)

variable {n} in
/-- A sequence of edges of `G_1` is a directed path. -/
theorem reach_of_seq {f : LocalRule} (c : ℕ → Cyc (globalMap n f)) (k : ℕ)
    (h : ∀ i < k, G1 (VE n f) (c i) (c (i + 1))) : Reach (VE n f) (c 0) (c k) := by
  induction k with
  | zero => exact reach_refl _
  | succ k ih => exact reach_tail (ih fun i hi => h i (by omega)) (h k (by omega))

/-! ### The theorem -/

variable {n} in
theorem crystalFor {f : LocalRule} (hg : Good n f) (h4 : 4 ∣ n) : CrystalFor n f := by
  have hn : 4 ≤ n := Nat.le_of_dvd (NeZero.pos n) h4
  have hr := resistanceECA n f
  refine ⟨⟨X_cycle hg h4, X_ncard n h4⟩, fun CX hCX => ?_⟩
  have hnoedge := crystal_no_edge hg h4 CX hCX
  have hpath : ∀ (C : Cyc (globalMap n f)) (w : ℕ), (∀ x ∈ C.1, wallCount n x = w) →
      ∃ (k : ℕ) (c : ℕ → Cyc (globalMap n f)) (u : ℕ → ℕ),
        c 0 = C ∧ c k = CX ∧ u 0 = w ∧
        (∀ i ≤ k, ∀ x ∈ (c i).1, wallCount n x = u i) ∧
        ((2 * w + 4 * k = n ∧ ∀ i < k, G1 (VE n f) (c i) (c (i + 1)) ∧ u (i + 1) = u i + 2) ∨
          (2 * w = n + 4 * k ∧ ∀ i < k, G1 (VE n f) (c i) (c (i + 1)) ∧ u (i + 1) + 2 = u i)) := by
    intro C w hCw
    obtain ⟨x, hx⟩ := C.nonempty _
    obtain ⟨a, ha⟩ := wallCount_even n x
    obtain ⟨b, hb⟩ := h4
    rw [hCw x hx] at ha
    rcases le_total a b with hab | hab
    · obtain ⟨c, u, h1, h2, h3, h4', h5⟩ :=
        path_up hg (by omega) ⟨b, hb⟩ CX hCX (b - a) C w hCw (by omega)
      exact ⟨b - a, c, u, h1, h2, h3, h4', Or.inl ⟨by omega, h5⟩⟩
    · obtain ⟨c, u, h1, h2, h3, h4', h5⟩ :=
        path_down hg (by omega) ⟨b, hb⟩ CX hCX (a - b) C w hCw (by omega)
      exact ⟨a - b, c, u, h1, h2, h3, h4', Or.inr ⟨by omega, h5⟩⟩
  have hreach : ∀ C : Cyc (globalMap n f), Reach (VE n f) C CX := by
    intro C
    obtain ⟨x, hx⟩ := C.nonempty _
    obtain ⟨k, c, u, h1, h2, -, -, h5⟩ :=
      hpath C (wallCount n x) (fun y hy => cyc_wall hg C hx hy)
    have hedges : ∀ i < k, G1 (VE n f) (c i) (c (i + 1)) := by
      rcases h5 with h5 | h5
      · exact fun i hi => (h5.2 i hi).1
      · exact fun i hi => (h5.2 i hi).1
    have := reach_of_seq c k hedges
    rwa [h1, h2] at this
  refine ⟨⟨crystal_endsOn hg h4 CX hCX, hnoedge, ?_⟩, hpath, ?_, ?_⟩
  · intro C' hne
    have h1 := one_le_Vc hr (Ne.symm hne)
    have h2 : VE n f CX C' ≠ 1 := hnoedge C'
    have h1' : 1 ≤ VE n f CX C' := h1
    omega
  · refine ⟨⟨CX, rfl⟩, ?_, ?_⟩
    · intro a ha b hb
      rw [Set.mem_singleton_iff] at ha hb
      rw [ha, hb]
      exact reach_refl _
    · intro a ha b hab
      rw [Set.mem_singleton_iff] at ha
      rw [ha] at hab
      exact absurd hab (hnoedge b)
  · intro K hK
    obtain ⟨⟨C, hC⟩, hsc, hcl⟩ := hK
    have hCXK : CX ∈ K := reach_mem_of_closed (VE n f) hcl hC (hreach C)
    ext a
    rw [Set.mem_singleton_iff]
    constructor
    · intro ha
      have hreach' : Reach (VE n f) CX a := hsc CX hCXK a ha
      rcases Relation.ReflTransGen.cases_head hreach' with h | ⟨c, hc, -⟩
      · exact h.symm
      · exact absurd hc (hnoedge c)
    · intro ha
      rw [ha]
      exact hCXK

theorem theorem_crystal : Theorem_crystal :=
  fun n _ _ h4 => ⟨crystalFor (good43 n) h4, crystalFor (good142 n) h4⟩

/-! ### Lemma `43:lem:half` -/

omit [NeZero n] in
theorem alt_two_mul (x : State n) (h : Alt n x) (k : ℕ) :
    x ((2 * k : ℕ) : ZMod n) = x 0 + (k : ZMod 2) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have e : ((2 * (k + 1) : ℕ) : ZMod n) = ((2 * k : ℕ) : ZMod n) + 1 + 1 := by
      push_cast
      ring
    rw [e, h, ih]
    push_cast
    ring

omit [NeZero n] in
theorem alt_four_dvd (hn : Even n) (x : State n) (h : Alt n x) : 4 ∣ n := by
  obtain ⟨m, hm⟩ := hn
  have h1 := alt_two_mul n x h m
  have e : ((2 * m : ℕ) : ZMod n) = 0 := by
    have : 2 * m = n := by omega
    rw [this]
    exact ZMod.natCast_self n
  rw [e] at h1
  have h2 : (m : ZMod 2) = 0 := by
    have h3 : x 0 + 0 = x 0 + (m : ZMod 2) := by rw [add_zero]; exact h1
    exact (add_left_cancel h3).symm
  have h3 : 2 ∣ m := (ZMod.natCast_eq_zero_iff m 2).mp h2
  obtain ⟨c, hc⟩ := h3
  exact ⟨c, by omega⟩

theorem bit_codes (a b : ZMod 2) :
    ((a, b, a + 1) : Code) = (0, 0, 1) ∨ ((a, b, a + 1) : Code) = (0, 1, 1) ∨
      ((a, b, a + 1) : Code) = (1, 1, 0) ∨ ((a, b, a + 1) : Code) = (1, 0, 0) := by
  rcases bit_cases a with rfl | rfl <;> rcases bit_cases b with rfl | rfl <;>
    simp [bit_one_add_one]

theorem lemma_half : Lemma_half := by
  intro n _ hn
  refine ⟨?_, fun h4 => ?_⟩
  · rintro ⟨x, hx⟩
    exact alt_four_dvd n hn x ((alt_iff_PQ n x).mp hx)
  have h4' := h4
  obtain ⟨b, hb⟩ := h4'
  have per_iff : ∀ {f : LocalRule}, Good n f → ∀ x : State n,
      (x ∈ periodicPts (globalMap n f) ∧ wallCount n x = n / 2) ↔ x ∈ X n := by
    intro f hg x
    rw [mem_X_iff n h4]
    constructor
    · rintro ⟨hper, hw⟩
      exact half_alt n x (hg.per x hper) (by omega)
    · intro h
      have hw := alt_wallCount n x h
      exact ⟨hg.per' x (Or.inl ((alt_iff n x).mpr h).1), by omega⟩
  refine ⟨X_ncard n h4, fun x => ?_, per_iff (good43 n), per_iff (good142 n),
    ⟨X_cycle (good43 n) h4, X_cycle (good142 n) h4⟩, fun x hx => ?_, fun x hx v hv => ?_⟩
  · rw [mem_X_iff n h4]
    exact alt_iff_PQ n x
  · have h := (mem_X_iff n h4 x).mp hx
    exact ⟨(good43 n).act x h, (good142 n).act x h⟩
  · have h := (mem_X_iff n h4 x).mp hx
    obtain ⟨i, rfl⟩ := hv
    have e := h (i - 1)
    rw [sub_add_cancel] at e
    rw [e]
    exact bit_codes _ _

end RingSize.Rule43_142

end
