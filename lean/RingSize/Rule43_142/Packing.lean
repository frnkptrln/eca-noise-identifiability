module

public import RingSize.Rule43_142.Hops
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142: packing by hops

`packing`: in a level with hops (`HopSys`), from a state `y` with a distinguished particle `q0` (an interior
cell in the lower level, an isolated cell in the upper level) a sequence of hops leads to a state in which
the particles are the consecutive cells `q0 - k, …, q0`: every particle other than `q0` has a particle as
right neighbour. The cell `q0` keeps its value. This is the normal form of Lemma `43:lem:slides` of the paper:
runs of lengths `(n - 2w + 2, 2, …, 2)` in the lower level, `(2, …, 2, 1, …, 1)` in the upper level.

The induction is on the sum over the particles `p` of the number of steps from `p` forward to `q0`; a hop
of a particle other than `q0` lowers it by 2.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

/-- A level (`Lvl`) with particles (`Part`) in which a particle `p` whose right neighbour is not a particle
can hop to `p + 2` by the flip of the cell `p + 1`. -/
@[expose] def HopSys (Lvl : State n → Prop) (Part : State n → ZMod n → Prop) : Prop :=
  ∀ y, Lvl y → ∀ p, Part y p → ¬ Part y (p + 1) →
    Lvl (TheoremA.flip n y (p + 1)) ∧ wallCount n (TheoremA.flip n y (p + 1)) = wallCount n y ∧
    ¬ Part y (p + 1 + 1) ∧
    ∀ i, Part (TheoremA.flip n y (p + 1)) i ↔ (Part y i ∧ i ≠ p) ∨ i = p + 1 + 1

theorem hopSys_lower (hn : 3 ≤ n) : HopSys n (NoIsolated n) (IsInterior n) :=
  fun y hy p hp hp1 => hop_lower n hn y hy p hp hp1

theorem hopSys_upper (hn : 3 ≤ n) : HopSys n (NoInterior n) (IsIsolated n) :=
  fun y hy p hp hp1 => hop_upper n hn y hy p hp hp1

open Classical in
/-- The sum over the particles `p` of `y` of the number of steps from `p` forward to `q0`. -/
noncomputable def mu (Part : State n → ZMod n → Prop) (q0 : ZMod n) (y : State n) : ℕ :=
  ∑ i : ZMod n, if Part y i then (q0 - i).val else 0

open Classical in
theorem mu_hop (hn : 3 ≤ n) (Part : State n → ZMod n → Prop) (q0 : ZMod n) (y y' : State n)
    (p : ZMod n) (hp : Part y p) (hp2 : ¬ Part y (p + 1 + 1))
    (hiff : ∀ i, Part y' i ↔ (Part y i ∧ i ≠ p) ∨ i = p + 1 + 1)
    (h0 : p ≠ q0) (h1 : p + 1 ≠ q0) : mu n Part q0 y' + 2 = mu n Part q0 y := by
  have two_ne := cell_two_ne_zero n hn
  have hne : p ≠ p + 1 + 1 := fun h => two_ne (by linear_combination (-1 : ZMod n) * h)
  have hmem : p + 1 + 1 ∈ Finset.univ.erase p :=
    Finset.mem_erase.mpr ⟨Ne.symm hne, Finset.mem_univ _⟩
  have split : ∀ h : ZMod n → ℕ,
      ∑ i, h i = h p + (h (p + 1 + 1) + ∑ i ∈ (Finset.univ.erase p).erase (p + 1 + 1), h i) := by
    intro h
    rw [Finset.add_sum_erase _ h hmem, Finset.add_sum_erase _ h (Finset.mem_univ _)]
  have hy'p : ¬ Part y' p := by
    rw [hiff]
    rintro (⟨-, h⟩ | h)
    · exact h rfl
    · exact hne h
  have hy'p2 : Part y' (p + 1 + 1) := (hiff _).mpr (Or.inr rfl)
  have hrest : ∀ i ∈ (Finset.univ.erase p).erase (p + 1 + 1),
      (if Part y' i then (q0 - i).val else 0) = (if Part y i then (q0 - i).val else 0) := by
    intro i hi
    rw [Finset.mem_erase, Finset.mem_erase] at hi
    have hi' : Part y' i ↔ Part y i := by
      rw [hiff]
      constructor
      · rintro (⟨h, -⟩ | h)
        · exact h
        · exact absurd h hi.1
      · intro h
        exact Or.inl ⟨h, hi.2.1⟩
    simp only [hi']
  have hval2 : (2 : ZMod n).val = 2 := by
    rw [ZMod.val_two_eq_two_mod, Nat.mod_eq_of_lt (by omega)]
  have ha0 : (q0 - p).val ≠ 0 := by
    intro h
    have h' := (ZMod.val_eq_zero _).mp h
    exact h0 (sub_eq_zero.mp h').symm
  have ha1 : (q0 - p).val ≠ 1 := by
    intro h
    apply h1
    have h' : (((q0 - p).val : ℕ) : ZMod n) = q0 - p := ZMod.natCast_zmod_val _
    rw [h, Nat.cast_one] at h'
    linear_combination h'
  have hk : (q0 - (p + 1 + 1)).val + 2 = (q0 - p).val := by
    have e : q0 - (p + 1 + 1) = q0 - p - 2 := by ring
    rw [e, ZMod.val_sub (by rw [hval2]; omega), hval2]
    omega
  have s1 := split (fun i => if Part y' i then (q0 - i).val else 0)
  have s2 := split (fun i => if Part y i then (q0 - i).val else 0)
  rw [Finset.sum_congr rfl hrest] at s1
  simp only [hy'p, hy'p2, ↓reduceIte] at s1
  simp only [hp, hp2, ↓reduceIte] at s2
  unfold mu
  omega

open Classical in
/-- Packing: hops lead to a state whose particles are consecutive cells ending at `q0`. -/
theorem packing (hn : 3 ≤ n) (Lvl : State n → Prop) (Part : State n → ZMod n → Prop)
    (hs : HopSys n Lvl Part)
    (Rel : State n → State n → Prop) (hrefl : ∀ y, Rel y y)
    (htrans : ∀ a b c, Rel a b → Rel b c → Rel a c)
    (hhop : ∀ y, Lvl y → ∀ p, Part y p → ¬ Part y (p + 1) → Rel y (TheoremA.flip n y (p + 1)))
    (q0 : ZMod n) :
    ∀ (m : ℕ) (y : State n), Lvl y → Part y q0 → mu n Part q0 y ≤ m →
      ∃ z, Rel y z ∧ Lvl z ∧ wallCount n z = wallCount n y ∧ z q0 = y q0 ∧ Part z q0 ∧
        ∀ p, Part z p → p ≠ q0 → Part z (p + 1) := by
  intro m
  induction m with
  | zero =>
    intro y hy hq hm
    by_cases hall : ∀ p, Part y p → p ≠ q0 → Part y (p + 1)
    · exact ⟨y, hrefl y, hy, rfl, rfl, hq, hall⟩
    · exfalso
      push Not at hall
      obtain ⟨p, hp, hp0, hp1⟩ := hall
      obtain ⟨-, -, hp2, hiff⟩ := hs y hy p hp hp1
      have hne1 : p + 1 ≠ q0 := fun h => hp1 (by rw [h]; exact hq)
      have hmu := mu_hop n hn Part q0 y _ p hp hp2 hiff hp0 hne1
      omega
  | succ m ih =>
    intro y hy hq hm
    by_cases hall : ∀ p, Part y p → p ≠ q0 → Part y (p + 1)
    · exact ⟨y, hrefl y, hy, rfl, rfl, hq, hall⟩
    · push Not at hall
      obtain ⟨p, hp, hp0, hp1⟩ := hall
      obtain ⟨hL, hw, hp2, hiff⟩ := hs y hy p hp hp1
      have hne1 : p + 1 ≠ q0 := fun h => hp1 (by rw [h]; exact hq)
      have hmu := mu_hop n hn Part q0 y _ p hp hp2 hiff hp0 hne1
      have hq' : Part (TheoremA.flip n y (p + 1)) q0 := (hiff q0).mpr (Or.inl ⟨hq, Ne.symm hp0⟩)
      obtain ⟨z, hR, hLz, hwz, hz0, hzq, hzp⟩ := ih _ hL hq' (by omega)
      refine ⟨z, htrans _ _ _ (hhop y hy p hp hp1) hR, hLz, by rw [hwz, hw], ?_, hzq, hzp⟩
      rw [hz0, flip_apply_ne n y (Ne.symm hne1)]

/-! ### Sets of consecutive cells -/

omit [NeZero n] in
/-- If every element other than `q0` has its right neighbour in the set, then with `q0 - k` the set contains
`q0 - j` for all `j ≤ k`. -/
theorem packed_down (Pt : ZMod n → Prop) (q0 : ZMod n) (hp : ∀ p, Pt p → p ≠ q0 → Pt (p + 1)) :
    ∀ (m k : ℕ), k < n → Pt (q0 - (k : ZMod n)) → m ≤ k → Pt (q0 - ((k - m : ℕ) : ZMod n)) := by
  intro m
  induction m with
  | zero =>
    intro k _ h _
    simpa using h
  | succ m ih =>
    intro k hk h hm
    have h1 := ih k hk h (by omega)
    have hne : q0 - ((k - m : ℕ) : ZMod n) ≠ q0 := by
      intro he
      have hz : ((k - m : ℕ) : ZMod n) = 0 := by linear_combination (-1 : ZMod n) * he
      rw [ZMod.natCast_eq_zero_iff] at hz
      have := Nat.le_of_dvd (by omega) hz
      omega
    have h2 := hp _ h1 hne
    have e : q0 - ((k - m : ℕ) : ZMod n) + 1 = q0 - ((k - (m + 1) : ℕ) : ZMod n) := by
      have hkm : k - m = (k - (m + 1)) + 1 := by omega
      rw [hkm]
      push_cast
      ring
    rw [e] at h2
    exact h2

theorem cell_rep (q0 p : ZMod n) : p = q0 - (((q0 - p).val : ℕ) : ZMod n) := by
  rw [ZMod.natCast_zmod_val]
  ring

/-- Two sets of consecutive cells ending at `q0` with the same number of elements are equal. -/
theorem packed_eq (I I' : Finset (ZMod n)) (q0 : ZMod n) (h0 : q0 ∈ I) (h0' : q0 ∈ I')
    (hp : ∀ p ∈ I, p ≠ q0 → p + 1 ∈ I) (hp' : ∀ p ∈ I', p ≠ q0 → p + 1 ∈ I')
    (hc : I.card = I'.card) : I = I' := by
  have sub : ∀ (J J' : Finset (ZMod n)), (∀ p ∈ J', p ≠ q0 → p + 1 ∈ J') →
      ∀ pm ∈ J', (∀ p ∈ J, (q0 - p).val ≤ (q0 - pm).val) → J ⊆ J' := by
    intro J J' hpJ' pm hpm hle p hpJ
    have h1 : q0 - (((q0 - pm).val : ℕ) : ZMod n) ∈ J' := by
      rw [← cell_rep n q0 pm]
      exact hpm
    have h2 : q0 - ((((q0 - pm).val - ((q0 - pm).val - (q0 - p).val) : ℕ)) : ZMod n) ∈ J' :=
      packed_down n (fun i => i ∈ J') q0 hpJ' ((q0 - pm).val - (q0 - p).val) (q0 - pm).val
        (ZMod.val_lt _) h1 (by omega)
    have e : (q0 - pm).val - ((q0 - pm).val - (q0 - p).val) = (q0 - p).val := by
      have := hle p hpJ
      omega
    rw [e, ← cell_rep n q0 p] at h2
    exact h2
  obtain ⟨pm, hpm, hmax⟩ := Finset.exists_max_image I (fun p => (q0 - p).val) ⟨q0, h0⟩
  obtain ⟨pm', hpm', hmax'⟩ := Finset.exists_max_image I' (fun p => (q0 - p).val) ⟨q0, h0'⟩
  rcases le_total (q0 - pm).val (q0 - pm').val with h | h
  · exact Finset.eq_of_subset_of_card_le
      (sub I I' hp' pm' hpm' (fun p hp => (hmax p hp).trans h)) (by omega)
  · exact (Finset.eq_of_subset_of_card_le
      (sub I' I hp pm hpm (fun p hp => (hmax' p hp).trans h)) (by omega)).symm

end RingSize.Rule43_142

end
