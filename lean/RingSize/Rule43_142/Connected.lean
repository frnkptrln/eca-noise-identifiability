module

public import RingSize.Rule43_142.Packing
public import RingSize.Rule43_142.PerC
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142 on rings with `4 ∤ n`: the two levels are strongly connected

`levels_connected_for`: any two cycles of `K` are joined by a directed path of `G_1`. This is the content of
Lemma `43:lem:slides`, Lemma `43:lem:Z` and Steps 1 and 2 of the proof of Theorem `43:thm:levels` of the
paper, in the language of hops (`Hops.lean`, `Packing.lean`) instead of run lengths.

Two periodic states are called linked (`Lk`) if their cycles are joined by directed paths of `G_1` in both
directions. A slide links its two states (Lemma 2.3, last sentence).

* `lower_det`: a state without isolated cell is determined by its interior cells up to the complement.
* `lower_packed_cpl`, `lower_cpl` (the paper's Lemma `43:lem:Z`): a state of the lower level is linked to its
  complement. The block of interior cells is moved two cells forward by hops; the result is the complement of
  `σ² z`, and `σ² z` lies on the cycle of `z`.
* `lower_connected` (Step 1): any two states of the lower level are linked: both are packed, one packed state
  is rotated onto the interior cells of the other, and Lemma `43:lem:per`(c) with `lower_cpl` is used.
* `upper_to_lower` (replaces Step 2): a state of the upper level is packed; then all its isolated cells
  (at most three) are neighbours of one of them, and the flip of that cell is a state of the lower level.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

/-! ### Linked states -/

/-- The cycles of `y` and `y'` are joined by directed paths of `G_1` in both directions. -/
@[expose] def Lk (f : LocalRule) (y y' : State n) : Prop :=
  ∀ C C' : Cyc (globalMap n f), y ∈ C.1 → y' ∈ C'.1 →
    Reach (VE n f) C C' ∧ Reach (VE n f) C' C

variable {n} in
theorem Lk_refl (f : LocalRule) (y : State n) : Lk n f y y := by
  intro C C' hC hC'
  have h : C = C' := Cyc.eq_of_mem _ hC hC'
  rw [h]
  exact ⟨reach_refl _, reach_refl _⟩

variable {n} in
theorem Lk_symm {f : LocalRule} {y y' : State n} (h : Lk n f y y') : Lk n f y' y :=
  fun C C' hC hC' => (h C' C hC' hC).symm

variable {n} in
theorem Lk_trans {f : LocalRule} {a b c : State n} (h1 : Lk n f a b)
    (hb : b ∈ periodicPts (globalMap n f)) (h2 : Lk n f b c) : Lk n f a c := by
  intro C C'' hC hC''
  obtain ⟨r1, r2⟩ := h1 C (cycleOf _ b hb) hC (mem_cycleOf _ b hb)
  obtain ⟨r3, r4⟩ := h2 (cycleOf _ b hb) C'' (mem_cycleOf _ b hb) hC''
  exact ⟨reach_trans r1 r3, reach_trans r4 r2⟩

variable {n} in
theorem Lk_flip (f : LocalRule) (y : State n) (j : ZMod n) : Lk n f y (TheoremA.flip n y j) := by
  intro C C' hC hC'
  by_cases h : C = C'
  · rw [h]
    exact ⟨reach_refl _, reach_refl _⟩
  · obtain ⟨g1, g2⟩ := (lemma_2_3 n f C C' h).2.2 y hC j hC'
    exact ⟨Relation.ReflTransGen.single g1, Relation.ReflTransGen.single g2⟩

variable {n} in
/-- The complement on cycles. -/
theorem cpl_cycle {f : LocalRule} (hg : Good n f) :
    ∃ cc : Cyc (globalMap n f) → Cyc (globalMap n f),
      (∀ (C : Cyc (globalMap n f)) (y : State n), y ∈ C.1 → cpl n y ∈ (cc C).1) ∧
      (∀ C C' : Cyc (globalMap n f), Reach (VE n f) C C' → Reach (VE n f) (cc C) (cc C')) := by
  have hres : ∀ x y : State n,
      resistance n f (cplEquiv n x) (cplEquiv n y) = resistance n f x y := by
    intro x y
    show hammingDist (globalMap n f (cpl n x)) (cpl n y) = hammingDist (globalMap n f x) y
    rw [hg.cplF, hammingDist_cpl]
  obtain ⟨hcyc, -, hinv⟩ := lemma_2_4_general.{0} (State n) (globalMap n f) (resistance n f)
    (cplEquiv n) hg.cplF hres
  refine ⟨fun C => ⟨cplEquiv n '' C.1, hcyc C⟩, fun C y hy => ⟨y, hy, rfl⟩, ?_⟩
  intro C C' h
  unfold Reach at h
  induction h with
  | refl => exact reach_refl _
  | @tail b c _ hbc ih =>
    exact reach_tail ih
      (((hinv b c ⟨cplEquiv n '' b.1, hcyc b⟩ ⟨cplEquiv n '' c.1, hcyc c⟩ rfl rfl).2.2.2).mpr hbc)

variable {n} in
theorem Lk_cpl {f : LocalRule} (hg : Good n f) {y y' : State n} (h : Lk n f y y') :
    Lk n f (cpl n y) (cpl n y') := by
  obtain ⟨cc, hmem, hreach⟩ := cpl_cycle hg
  intro D D' hD hD'
  have h1 : y ∈ (cc D).1 := by
    have h' := hmem D _ hD
    rwa [cpl_cpl] at h'
  have h2 : y' ∈ (cc D').1 := by
    have h' := hmem D' _ hD'
    rwa [cpl_cpl] at h'
  obtain ⟨r1, r2⟩ := h (cc D) (cc D') h1 h2
  have e1 : cc (cc D) = D := Cyc.eq_of_mem _ (hmem _ _ h1) hD
  have e2 : cc (cc D') = D' := Cyc.eq_of_mem _ (hmem _ _ h2) hD'
  have r1' := hreach _ _ r1
  have r2' := hreach _ _ r2
  rw [e1, e2] at r1'
  rw [e2, e1] at r2'
  exact ⟨r1', r2'⟩

/-! ### A state without isolated cell is determined by its interior cells -/

theorem bit_det (v u u' : ZMod 2) (h1 : ¬ (v = 1 ∧ u = 1)) (h2 : ¬ (v = 1 ∧ u' = 1))
    (h3 : (v = 0 ∧ u = 0) ↔ (v = 0 ∧ u' = 0)) : u = u' := by
  revert h1 h2 h3
  bits3 v u u'

theorem bit_sum4 (a b a' b' : ZMod 2) (h : a + b = a' + b') : b' + b = a' + a := by
  revert h
  bits4 a b a' b'

theorem lower_det (y y' : State n) (hy : NoIsolated n y) (hy' : NoIsolated n y')
    (hI : ∀ i, IsInterior n y i ↔ IsInterior n y' i) (j : ZMod n) (hj : IsInterior n y j) :
    y' = y ∨ y' = cpl n y := by
  have hP := (P_empty_iff n _).mp ((noIsolated_iff n y).mp hy)
  have hP' := (P_empty_iff n _).mp ((noIsolated_iff n y').mp hy')
  have hQ : ∀ i, (delta n y i = 0 ∧ delta n y (i + 1) = 0) ↔
      (delta n y' i = 0 ∧ delta n y' (i + 1) = 0) := by
    intro i
    have h := hI (i + 1)
    rw [interior_iff', interior_iff', add_sub_cancel_right] at h
    exact h
  have hbase : delta n y j = delta n y' j := by
    rw [((interior_iff' n y j).mp hj).2, ((interior_iff' n y' j).mp ((hI j).mp hj)).2]
  have key : ∀ k : ℕ, delta n y (j + (k : ZMod n)) = delta n y' (j + (k : ZMod n)) := by
    intro k
    induction k with
    | zero => rw [Nat.cast_zero, add_zero]; exact hbase
    | succ k ih =>
      have e : j + ((k + 1 : ℕ) : ZMod n) = j + (k : ZMod n) + 1 := by
        push_cast
        ring
      rw [e]
      have h3 := hQ (j + (k : ZMod n))
      have h2 := hP' (j + (k : ZMod n))
      rw [← ih] at h3 h2
      exact bit_det _ _ _ (hP (j + (k : ZMod n))) h2 h3
  have hd : ∀ i, delta n y i = delta n y' i := by
    intro i
    have h := key (i - j).val
    have e : j + (((i - j).val : ℕ) : ZMod n) = i := by
      rw [ZMod.natCast_zmod_val]
      ring
    rwa [e] at h
  have hval : ∀ k : ℕ, y' (j + (k : ZMod n)) + y (j + (k : ZMod n)) = y' j + y j := by
    intro k
    induction k with
    | zero => rw [Nat.cast_zero, add_zero]
    | succ k ih =>
      have e : j + ((k + 1 : ℕ) : ZMod n) = j + (k : ZMod n) + 1 := by
        push_cast
        ring
      rw [e, ← ih]
      exact bit_sum4 _ _ _ _ (hd (j + (k : ZMod n)))
  have hall : ∀ i, y' i + y i = y' j + y j := by
    intro i
    have h := hval (i - j).val
    have e : j + (((i - j).val : ℕ) : ZMod n) = i := by
      rw [ZMod.natCast_zmod_val]
      ring
    rwa [e] at h
  rcases bit_cases (y' j + y j) with h0 | h1
  · left
    funext i
    have h := hall i
    rw [h0] at h
    exact (bit_add_eq_zero_iff _ _).mp h
  · right
    funext i
    have h := hall i
    rw [h1] at h
    exact bit_eq_add_one _ _ (Ne.symm ((bit_add_eq_one_iff _ _).mp h))

/-! ### The sets of interior and of isolated cells -/

/-- The set of the interior cells of `z`. -/
@[expose] def Iset (z : State n) : Finset (ZMod n) :=
  Finset.univ.filter fun i => i - 1 ∈ Q n (delta n z)

/-- The set of the isolated cells of `z`. -/
@[expose] def Jset (z : State n) : Finset (ZMod n) :=
  Finset.univ.filter fun i => i - 1 ∈ P n (delta n z)

theorem mem_Iset (z : State n) (i : ZMod n) : i ∈ Iset n z ↔ IsInterior n z i := by
  unfold Iset
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  exact ((isolated_interior_iff n z i).2).symm

theorem mem_Jset (z : State n) (i : ZMod n) : i ∈ Jset n z ↔ IsIsolated n z i := by
  unfold Jset
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  exact ((isolated_interior_iff n z i).1).symm

theorem card_Iset (z : State n) (hz : NoIsolated n z) : (Iset n z).card + 2 * wallCount n z = n := by
  have h1 : (Iset n z).card = (Q n (delta n z)).card := card_shift_sub_mem n _ 1
  have hc := card_P_add n (delta n z)
  rw [(noIsolated_iff n z).mp hz, Finset.card_empty] at hc
  have hw : hammingNorm (delta n z) = wallCount n z := rfl
  omega

theorem card_Jset (z : State n) (hz : NoInterior n z) : (Jset n z).card + n = 2 * wallCount n z := by
  have h1 : (Jset n z).card = (P n (delta n z)).card := card_shift_sub_mem n _ 1
  have hc := card_P_add n (delta n z)
  rw [(noInterior_iff n z).mp hz, Finset.card_empty] at hc
  have hw : hammingNorm (delta n z) = wallCount n z := rfl
  omega

/-! ### Rotations -/

omit [NeZero n] in
theorem interior_rotZ (s : ℤ) (y : State n) (i : ZMod n) :
    IsInterior n (rotZ n s y) i ↔ IsInterior n y (i - (s : ZMod n)) := by
  show (y (i - (s : ZMod n)) = y (i - 1 - (s : ZMod n)) ∧ y (i - (s : ZMod n)) = y (i + 1 - (s : ZMod n))) ↔
    (y (i - (s : ZMod n)) = y (i - (s : ZMod n) - 1) ∧ y (i - (s : ZMod n)) = y (i - (s : ZMod n) + 1))
  have e1 : i - 1 - (s : ZMod n) = i - (s : ZMod n) - 1 := by ring
  have e2 : i + 1 - (s : ZMod n) = i - (s : ZMod n) + 1 := by ring
  rw [e1, e2]

omit [NeZero n] in
theorem isolated_rotZ (s : ℤ) (y : State n) (i : ZMod n) :
    IsIsolated n (rotZ n s y) i ↔ IsIsolated n y (i - (s : ZMod n)) := by
  show (y (i - (s : ZMod n)) ≠ y (i - 1 - (s : ZMod n)) ∧ y (i - (s : ZMod n)) ≠ y (i + 1 - (s : ZMod n))) ↔
    (y (i - (s : ZMod n)) ≠ y (i - (s : ZMod n) - 1) ∧ y (i - (s : ZMod n)) ≠ y (i - (s : ZMod n) + 1))
  have e1 : i - 1 - (s : ZMod n) = i - (s : ZMod n) - 1 := by ring
  have e2 : i + 1 - (s : ZMod n) = i - (s : ZMod n) + 1 := by ring
  rw [e1, e2]

/-- The rotation `σ^s` of a packed state is packed, at the rotated cell. -/
theorem rotZ_packed (s : ℤ) (z : State n) (hz : NoIsolated n z) (q0 : ZMod n)
    (hq : IsInterior n z q0) (hpk : ∀ p, IsInterior n z p → p ≠ q0 → IsInterior n z (p + 1)) :
    NoIsolated n (rotZ n s z) ∧ IsInterior n (rotZ n s z) (q0 + (s : ZMod n)) ∧
    (∀ p, IsInterior n (rotZ n s z) p → p ≠ q0 + (s : ZMod n) → IsInterior n (rotZ n s z) (p + 1)) ∧
    (Iset n (rotZ n s z)).card = (Iset n z).card := by
  refine ⟨fun i hi => hz _ ((isolated_rotZ n s z i).mp hi), ?_, ?_, ?_⟩
  · rw [interior_rotZ, add_sub_cancel_right]
    exact hq
  · intro p hp hne
    rw [interior_rotZ] at hp ⊢
    have h := hpk _ hp (fun h => hne (by rw [← h]; ring))
    have e : p + 1 - (s : ZMod n) = p - (s : ZMod n) + 1 := by ring
    rw [e]
    exact h
  · have h : Iset n (rotZ n s z) = Finset.univ.filter fun i => i - (s : ZMod n) ∈ Iset n z := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, mem_Iset]
      exact interior_rotZ n s z i
    rw [h]
    exact card_shift_sub_mem n (Iset n z) (s : ZMod n)

omit [NeZero n] in
/-- Where `F` acts as "rotate, then complement", `σ² u` lies on the cycle of `u`. -/
theorem rot2_of_cpl_rot (F : State n → State n) (S : State n → Prop)
    (hF : ∀ x, S x → F x = cpl n (rot n x)) (hS : ∀ x, S x → S (cpl n (rot n x)))
    (u : State n) (hu : S u) (C : Cyc F) (huC : u ∈ C.1) : rot n (rot n u) ∈ C.1 := by
  have h1 : F u = cpl n (rot n u) := hF u hu
  have h2 : F (cpl n (rot n u)) = cpl n (rot n (cpl n (rot n u))) := hF _ (hS u hu)
  have e : cpl n (rot n (cpl n (rot n u))) = rot n (rot n u) := by
    funext i
    show u (i - 1 - 1) + 1 + 1 = u (i - 1 - 1)
    exact bit_add_one_add_one _
  have h3 := C.iterate_mem F huC 2
  have e2 : F^[2] u = rot n (rot n u) := by
    show F (F u) = rot n (rot n u)
    rw [h1, h2, e]
  rw [e2] at h3
  exact h3

omit [NeZero n] in
theorem rotZ_two (u : State n) : rotZ n 2 u = rot n (rot n u) := by
  funext i
  show u (i - ((2 : ℤ) : ZMod n)) = u (i - 1 - 1)
  have e : i - ((2 : ℤ) : ZMod n) = i - 1 - 1 := by
    push_cast
    ring
  rw [e]

/-- The two facts about rotations that the proof of connectedness uses, for one rule. -/
structure Rots (f : LocalRule) : Prop where
  rot2 : ∀ (C : Cyc (globalMap n f)) (u : State n), u ∈ C.1 → rot n (rot n u) ∈ C.1
  rotc : ∀ (u : State n) (s : ℤ) (C Cbar : Cyc (globalMap n f)), u ∈ C.1 → cpl n u ∈ Cbar.1 →
    rotZ n s u ∈ C.1 ∨ rotZ n s u ∈ Cbar.1

theorem rots43 : Rots n (ruleOfNumber 43) where
  rot2 := by
    intro C u hu
    rcases periodic_F43_imp n u (cyc_mem_periodic n _ C hu) with h | h
    · exact rot2_of_cpl_rot n (F43 n) (NoIsolated n) (F43_noIso n)
        (fun x hx => (noIsolated_cpl n _).mpr ((noIsolated_rot n x).mpr hx)) u h C hu
    · rw [← rotZ_two]
      exact rotZ_mem_of_rotInv n (F43 n) (NoInterior n) (F43_noInt n)
        (fun x hx => (noInterior_rotInv n x).mpr hx) u h C hu 2
  rotc := fun u s C Cbar hu hc =>
    ((lemma_per_c n u s).1 (cyc_mem_periodic n _ C hu)).2 C Cbar hu hc

theorem rots142 : Rots n (ruleOfNumber 142) where
  rot2 := by
    intro C u hu
    rcases periodic_F142_imp n u (cyc_mem_periodic n _ C hu) with h | h
    · rw [← rotZ_two]
      exact rotZ_mem_of_rotInv n (F142 n) (NoIsolated n) (F142_noIso n)
        (fun x hx => (noIsolated_rotInv n x).mpr hx) u h C hu 2
    · exact rot2_of_cpl_rot n (F142 n) (NoInterior n) (F142_noInt n)
        (fun x hx => (noInterior_cpl n _).mpr ((noInterior_rot n x).mpr hx)) u h C hu
  rotc := fun u s C Cbar hu hc =>
    ((lemma_per_c n u s).2 (cyc_mem_periodic n _ C hu)).2 C Cbar hu hc

/-! ### The lower level -/

section Lower

variable {n} {f : LocalRule} (hg : Good n f) (hr : Rots n f) (hn : 5 ≤ n) (h4 : ¬ 4 ∣ n)

/-- The relation used for packing: if `y` is periodic, so is `z`, and they are linked. -/
@[expose] def RelE (f : LocalRule) (y z : State n) : Prop :=
  y ∈ periodicPts (globalMap n f) → z ∈ periodicPts (globalMap n f) ∧ Lk n f y z

theorem relE_refl (y : State n) : RelE (n := n) f y y := fun hy => ⟨hy, Lk_refl f y⟩

theorem relE_trans (a b c : State n) (h1 : RelE (n := n) f a b) (h2 : RelE (n := n) f b c) :
    RelE (n := n) f a c := by
  intro ha
  obtain ⟨hb, l1⟩ := h1 ha
  obtain ⟨hc, l2⟩ := h2 hb
  exact ⟨hc, Lk_trans l1 hb l2⟩

include hg hn in
theorem relE_hop_lower (y : State n) (hy : NoIsolated n y) (p : ZMod n) (hp : IsInterior n y p)
    (hp1 : ¬ IsInterior n y (p + 1)) : RelE (n := n) f y (TheoremA.flip n y (p + 1)) := by
  intro _
  exact ⟨hg.per' _ (Or.inl (hop_lower n (by omega) y hy p hp hp1).1), Lk_flip f y (p + 1)⟩

include hg hn in
theorem relE_hop_upper (y : State n) (hy : NoInterior n y) (p : ZMod n) (hp : IsIsolated n y p)
    (hp1 : ¬ IsIsolated n y (p + 1)) : RelE (n := n) f y (TheoremA.flip n y (p + 1)) := by
  intro _
  exact ⟨hg.per' _ (Or.inr (hop_upper n (by omega) y hy p hp hp1).1), Lk_flip f y (p + 1)⟩

include hn h4 in
/-- A packed state of the lower level: the right neighbour of the last interior cell is not interior. -/
theorem packed_next (z : State n) (hzw : wallCount n z = wMinus n) (q0 : ZMod n)
    (hq : IsInterior n z q0) (hpk : ∀ p, IsInterior n z p → p ≠ q0 → IsInterior n z (p + 1)) :
    ¬ IsInterior n z (q0 + 1) := by
  obtain ⟨-, -, -, hge2, -⟩ := w_levels n hn h4
  intro hq1
  have hall : ∀ k : ℕ, IsInterior n z (q0 + (k : ZMod n)) := by
    intro k
    induction k with
    | zero => rw [Nat.cast_zero, add_zero]; exact hq
    | succ k ih =>
      have e : q0 + ((k + 1 : ℕ) : ZMod n) = q0 + (k : ZMod n) + 1 := by
        push_cast
        ring
      rw [e]
      by_cases hk : q0 + (k : ZMod n) = q0
      · rw [hk]
        exact hq1
      · exact hpk _ ih hk
  have hpos : 0 < hammingNorm (delta n z) := by
    have hw : hammingNorm (delta n z) = wallCount n z := rfl
    omega
  unfold hammingNorm at hpos
  obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
  have hi' : delta n z i ≠ 0 := (Finset.mem_filter.mp hi).2
  have h := hall (i - q0).val
  have e : q0 + (((i - q0).val : ℕ) : ZMod n) = i := by
    rw [ZMod.natCast_zmod_val]
    ring
  rw [e] at h
  exact hi' ((interior_iff' n z i).mp h).2

include hg hr hn h4 in
/-- A packed state of the lower level is linked to its complement (paper, Lemma `43:lem:Z`). -/
theorem lower_packed_cpl (z : State n) (hz : NoIsolated n z) (hzw : wallCount n z = wMinus n)
    (q0 : ZMod n) (hq : IsInterior n z q0)
    (hpk : ∀ p, IsInterior n z p → p ≠ q0 → IsInterior n z (p + 1)) : Lk n f z (cpl n z) := by
  have hzper := hg.per' z (Or.inl hz)
  have hq1 := packed_next hn h4 z hzw q0 hq hpk
  obtain ⟨hL1, hw1, -, hiff⟩ := hop_lower n (by omega) z hz q0 hq hq1
  have hpart : IsInterior n (TheoremA.flip n z (q0 + 1)) (q0 + 1 + 1) := (hiff _).mpr (Or.inr rfl)
  have hz1per := hg.per' _ (Or.inl hL1)
  obtain ⟨z2, hR, hL2, hw2, hval, hq2, hpk2⟩ :=
    packing n (by omega) (NoIsolated n) (IsInterior n) (hopSys_lower n (by omega)) (RelE (n := n) f)
      relE_refl relE_trans (relE_hop_lower hg hn) (q0 + 1 + 1) _ _ hL1 hpart le_rfl
  obtain ⟨hz2per, l12⟩ := hR hz1per
  have l02 : Lk n f z z2 := Lk_trans (Lk_flip f z (q0 + 1)) hz1per l12
  -- the rotation of `z` by two cells
  have c2 : q0 + ((2 : ℤ) : ZMod n) = q0 + 1 + 1 := by
    push_cast
    ring
  obtain ⟨hrL, hrq, hrpk, hrc⟩ := rotZ_packed n 2 z hz q0 hq hpk
  rw [c2] at hrq hrpk
  have hcard : (Iset n (rotZ n 2 z)).card = (Iset n z2).card := by
    have a1 := card_Iset n z hz
    have a2 := card_Iset n z2 hL2
    omega
  have hset : Iset n (rotZ n 2 z) = Iset n z2 :=
    packed_eq n _ _ (q0 + 1 + 1) ((mem_Iset n _ _).mpr hrq) ((mem_Iset n _ _).mpr hq2)
      (fun p hp hne => (mem_Iset n _ _).mpr (hrpk p ((mem_Iset n _ _).mp hp) hne))
      (fun p hp hne => (mem_Iset n _ _).mpr (hpk2 p ((mem_Iset n _ _).mp hp) hne)) hcard
  have hI : ∀ i, IsInterior n z2 i ↔ IsInterior n (rotZ n 2 z) i := by
    intro i
    rw [← mem_Iset, ← mem_Iset, hset]
  have hne : rotZ n 2 z ≠ z2 := by
    intro h
    have h' := congrFun h (q0 + 1 + 1)
    have one_ne := cell_one_ne_zero n (by omega)
    have c3 : q0 + 1 + 1 ≠ q0 + 1 := fun h => one_ne (by linear_combination h)
    rw [hval, flip_apply_ne n z c3] at h'
    have e : rotZ n 2 z (q0 + 1 + 1) = z q0 := by
      show z (q0 + 1 + 1 - ((2 : ℤ) : ZMod n)) = z q0
      have e' : q0 + 1 + 1 - ((2 : ℤ) : ZMod n) = q0 := by
        push_cast
        ring
      rw [e']
    rw [e] at h'
    apply hq1
    unfold IsInterior
    rw [add_sub_cancel_right]
    exact ⟨hq.2.symm, by rw [← h']; exact hq.2.symm⟩
  have hz2 : z2 = cpl n (rotZ n 2 z) := by
    rcases lower_det n z2 (rotZ n 2 z) hL2 hrL hI (q0 + 1 + 1) hq2 with h | h
    · exact absurd h hne
    · rw [h, cpl_cpl]
  -- conclusion
  obtain ⟨cc, hmem, -⟩ := cpl_cycle hg
  intro C Cbar hC hCbar
  have h1 : rotZ n 2 z ∈ C.1 := by
    rw [rotZ_two]
    exact hr.rot2 C z hC
  have h2 : z2 ∈ (cc C).1 := by
    rw [hz2]
    exact hmem C _ h1
  have h3 : Cbar = cc C := Cyc.eq_of_mem _ hCbar (hmem C z hC)
  rw [h3]
  exact l02 C (cc C) hC h2

include hg hn h4 in
/-- Packing in the lower level. -/
theorem lower_pack (y : State n) (hy : NoIsolated n y) (hyw : wallCount n y = wMinus n) :
    ∃ (z : State n) (q0 : ZMod n), z ∈ periodicPts (globalMap n f) ∧ Lk n f y z ∧ NoIsolated n z ∧
      wallCount n z = wMinus n ∧ IsInterior n z q0 ∧
      ∀ p, IsInterior n z p → p ≠ q0 → IsInterior n z (p + 1) := by
  obtain ⟨⟨-, hlt, -⟩, -, -, -, -⟩ := w_levels n hn h4
  have hyper := hg.per' y (Or.inl hy)
  obtain ⟨⟨q0, hq⟩, -⟩ := below_half hg y hyper (by omega)
  obtain ⟨z, hR, hL, hw, -, hzq, hpk⟩ :=
    packing n (by omega) (NoIsolated n) (IsInterior n) (hopSys_lower n (by omega)) (RelE (n := n) f)
      relE_refl relE_trans (relE_hop_lower hg hn) q0 _ y hy hq le_rfl
  obtain ⟨hzper, l⟩ := hR hyper
  exact ⟨z, q0, hzper, l, hL, by rw [hw, hyw], hzq, hpk⟩

include hg hr hn h4 in
/-- Every state of the lower level is linked to its complement. -/
theorem lower_cpl (y : State n) (hy : NoIsolated n y) (hyw : wallCount n y = wMinus n) :
    Lk n f y (cpl n y) := by
  obtain ⟨z, q0, hzper, l, hL, hw, hq, hpk⟩ := lower_pack hg hn h4 y hy hyw
  have l1 := lower_packed_cpl hg hr hn h4 z hL hw q0 hq hpk
  have hcz : cpl n z ∈ periodicPts (globalMap n f) := hg.per' _ (Or.inl ((noIsolated_cpl n z).mpr hL))
  exact Lk_trans l hzper (Lk_trans l1 hcz (Lk_symm (Lk_cpl hg l)))

include hg hr hn h4 in
/-- Any two states of the lower level are linked (paper, Step 1 of the proof of Theorem `43:thm:levels`). -/
theorem lower_connected (y y' : State n) (hy : NoIsolated n y) (hyw : wallCount n y = wMinus n)
    (hy' : NoIsolated n y') (hyw' : wallCount n y' = wMinus n) : Lk n f y y' := by
  obtain ⟨z, q0, hzper, l, hL, hw, hq, hpk⟩ := lower_pack hg hn h4 y hy hyw
  obtain ⟨z', q0', hzper', l', hL', hw', hq', hpk'⟩ := lower_pack hg hn h4 y' hy' hyw'
  have hs : ((((q0' - q0).val : ℕ) : ℤ) : ZMod n) = q0' - q0 := by
    rw [Int.cast_natCast, ZMod.natCast_zmod_val]
  obtain ⟨hrL, hrq, hrpk, hrc⟩ := rotZ_packed n (((q0' - q0).val : ℕ) : ℤ) z hL q0 hq hpk
  have c : q0 + ((((q0' - q0).val : ℕ) : ℤ) : ZMod n) = q0' := by
    rw [hs]
    ring
  rw [c] at hrq hrpk
  have hcard : (Iset n (rotZ n (((q0' - q0).val : ℕ) : ℤ) z)).card = (Iset n z').card := by
    have a1 := card_Iset n z hL
    have a2 := card_Iset n z' hL'
    omega
  have hset : Iset n (rotZ n (((q0' - q0).val : ℕ) : ℤ) z) = Iset n z' :=
    packed_eq n _ _ q0' ((mem_Iset n _ _).mpr hrq) ((mem_Iset n _ _).mpr hq')
      (fun p hp hne => (mem_Iset n _ _).mpr (hrpk p ((mem_Iset n _ _).mp hp) hne))
      (fun p hp hne => (mem_Iset n _ _).mpr (hpk' p ((mem_Iset n _ _).mp hp) hne)) hcard
  have hI : ∀ i, IsInterior n z' i ↔ IsInterior n (rotZ n (((q0' - q0).val : ℕ) : ℤ) z) i := by
    intro i
    rw [← mem_Iset, ← mem_Iset, hset]
  have hrper := hg.per' _ (Or.inl hrL)
  have hczper : cpl n z ∈ periodicPts (globalMap n f) :=
    hg.per' _ (Or.inl ((noIsolated_cpl n z).mpr hL))
  -- `z` is linked to its rotation
  have l1 : Lk n f z (rotZ n (((q0' - q0).val : ℕ) : ℤ) z) := by
    intro C Cr hC hCr
    rcases hr.rotc z _ C (cycleOf _ _ hczper) hC (mem_cycleOf _ _ hczper) with h | h
    · have e : Cr = C := Cyc.eq_of_mem _ hCr h
      rw [e]
      exact ⟨reach_refl _, reach_refl _⟩
    · have e : Cr = cycleOf _ _ hczper := Cyc.eq_of_mem _ hCr h
      rw [e]
      exact lower_cpl hg hr hn h4 z hL hw C _ hC (mem_cycleOf _ _ hczper)
  -- the rotation is `z'` or its complement
  have l2 : Lk n f (rotZ n (((q0' - q0).val : ℕ) : ℤ) z) z' := by
    rcases lower_det n z' _ hL' hrL hI q0' hq' with h | h
    · rw [h]
      exact Lk_refl f z'
    · rw [h]
      exact Lk_symm (lower_cpl hg hr hn h4 z' hL' hw')
  exact Lk_trans l hzper (Lk_trans l1 hrper (Lk_trans l2 hzper' (Lk_symm l')))

include hg hn h4 in
/-- Every state of the upper level is linked to a state of the lower level. -/
theorem upper_to_lower (y : State n) (hy : NoInterior n y) (hyw : wallCount n y = wPlus n) :
    ∃ z, NoIsolated n z ∧ wallCount n z = wMinus n ∧ z ∈ periodicPts (globalMap n f) ∧
      Lk n f y z := by
  obtain ⟨⟨-, hlt, -⟩, ⟨-, hgt, -⟩, hpm, -, -⟩ := w_levels n hn h4
  have one_ne := cell_one_ne_zero n (by omega)
  have two_ne := cell_two_ne_zero n (by omega)
  have hyper := hg.per' y (Or.inr hy)
  obtain ⟨⟨q0, hq⟩, -⟩ := above_half hg y hyper (by omega)
  obtain ⟨z, hR, hL, hw, -, hzq, hpk⟩ :=
    packing n (by omega) (NoInterior n) (IsIsolated n) (hopSys_upper n (by omega)) (RelE (n := n) f)
      relE_refl relE_trans (relE_hop_upper hg hn) q0 _ y hy hq le_rfl
  obtain ⟨hzper, l⟩ := hR hyper
  have hzw : wallCount n z = wPlus n := by rw [hw, hyw]
  have hcard : (Jset n z).card ≤ 3 := by
    have a := card_Jset n z hL
    omega
  -- the number of steps from an isolated cell forward to `q0` is at most 2
  have hk2 : ∀ i, IsIsolated n z i → (q0 - i).val ≤ 2 := by
    intro i hi
    by_contra hgt3
    have hk : 3 ≤ (q0 - i).val := by omega
    have hrep := cell_rep n q0 i
    have hi' : IsIsolated n z (q0 - (((q0 - i).val : ℕ) : ZMod n)) := by
      rw [← hrep]
      exact hi
    have down := packed_down n (IsIsolated n z) q0 hpk
    have ha : IsIsolated n z (q0 - 1 - 1) := by
      have h := down ((q0 - i).val - 2) (q0 - i).val (ZMod.val_lt _) hi' (by omega)
      have e : (q0 - i).val - ((q0 - i).val - 2) = 2 := by omega
      rw [e] at h
      have e' : q0 - ((2 : ℕ) : ZMod n) = q0 - 1 - 1 := by
        push_cast
        ring
      rwa [e'] at h
    have hb : IsIsolated n z (q0 - 1) := by
      have h := down ((q0 - i).val - 1) (q0 - i).val (ZMod.val_lt _) hi' (by omega)
      have e : (q0 - i).val - ((q0 - i).val - 1) = 1 := by omega
      rw [e, Nat.cast_one] at h
      exact h
    have v0 : i ≠ q0 := by
      intro h
      rw [h, sub_self, ZMod.val_zero] at hk
      omega
    have v1 : i ≠ q0 - 1 := by
      intro h
      rw [h, sub_sub_cancel, ZMod.val_one_eq_one_mod, Nat.mod_eq_of_lt (by omega)] at hk
      omega
    have v2 : i ≠ q0 - 1 - 1 := by
      intro h
      have e : q0 - (q0 - 1 - 1) = 2 := by ring
      rw [h, e, ZMod.val_two_eq_two_mod, Nat.mod_eq_of_lt (by omega)] at hk
      omega
    have n1 : q0 - 1 - 1 ≠ q0 - 1 := fun h => one_ne (by linear_combination (-1 : ZMod n) * h)
    have n2 : q0 - 1 - 1 ≠ q0 := fun h => two_ne (by linear_combination (-1 : ZMod n) * h)
    have n3 : q0 - 1 ≠ q0 := fun h => one_ne (by linear_combination (-1 : ZMod n) * h)
    have hmi : i ∈ Jset n z := (mem_Jset n z i).mpr hi
    have h3 : 2 < ((Jset n z).erase i).card :=
      Finset.two_lt_card.mpr ⟨q0 - 1 - 1, Finset.mem_erase.mpr ⟨Ne.symm v2, (mem_Jset n z _).mpr ha⟩,
        q0 - 1, Finset.mem_erase.mpr ⟨Ne.symm v1, (mem_Jset n z _).mpr hb⟩,
        q0, Finset.mem_erase.mpr ⟨Ne.symm v0, (mem_Jset n z _).mpr hzq⟩, n1, n2, n3⟩
    rw [Finset.card_erase_of_mem hmi] at h3
    omega
  -- an isolated cell `c` whose neighbours contain all other isolated cells
  obtain ⟨c, hc, hcall⟩ : ∃ c, IsIsolated n z c ∧
      ∀ i, IsIsolated n z i → i = c - 1 ∨ i = c ∨ i = c + 1 := by
    by_cases hb : IsIsolated n z (q0 - 1)
    · refine ⟨q0 - 1, hb, fun i hi => ?_⟩
      have hk := hk2 i hi
      have hrep := cell_rep n q0 i
      have hcases : (q0 - i).val = 0 ∨ (q0 - i).val = 1 ∨ (q0 - i).val = 2 := by omega
      rcases hcases with h | h | h
      · right
        right
        rw [h, Nat.cast_zero, sub_zero] at hrep
        rw [hrep, sub_add_cancel]
      · right
        left
        rw [h, Nat.cast_one] at hrep
        exact hrep
      · left
        rw [h] at hrep
        rw [hrep]
        push_cast
        ring
    · refine ⟨q0, hzq, fun i hi => ?_⟩
      right
      left
      by_contra hne
      have hrep := cell_rep n q0 i
      have hpos : 1 ≤ (q0 - i).val := by
        by_contra h0
        have h0' : (q0 - i).val = 0 := by omega
        rw [h0', Nat.cast_zero, sub_zero] at hrep
        exact hne hrep
      have hi' : IsIsolated n z (q0 - (((q0 - i).val : ℕ) : ZMod n)) := by
        rw [← hrep]
        exact hi
      have h := packed_down n (IsIsolated n z) q0 hpk ((q0 - i).val - 1) (q0 - i).val
        (ZMod.val_lt _) hi' (by omega)
      have e : (q0 - i).val - ((q0 - i).val - 1) = 1 := by omega
      rw [e, Nat.cast_one] at h
      exact hb h
  -- the flip of `c`
  have em : z (c - 1) = z c + 1 := bit_eq_add_one _ _ hc.1
  have e1 : z (c + 1) = z c + 1 := bit_eq_add_one _ _ hc.2
  have d1 : c - 1 ≠ c := fun h => one_ne (by linear_combination (-1 : ZMod n) * h)
  have d2 : c + 1 ≠ c := fun h => one_ne (by linear_combination h)
  have vm : TheoremA.flip n z c (c - 1) = z c + 1 := by rw [flip_apply_ne n z d1, em]
  have v0 : TheoremA.flip n z c c = z c + 1 := flip_apply_self n z c
  have v1 : TheoremA.flip n z c (c + 1) = z c + 1 := by rw [flip_apply_ne n z d2, e1]
  have hnoiso : NoIsolated n (TheoremA.flip n z c) := by
    intro i hi
    by_cases h1 : i = c - 1
    · rw [h1] at hi
      unfold IsIsolated at hi
      rw [sub_add_cancel, vm, v0] at hi
      exact hi.2 rfl
    by_cases h2 : i = c
    · rw [h2] at hi
      unfold IsIsolated at hi
      rw [v0, vm] at hi
      exact hi.1 rfl
    by_cases h3 : i = c + 1
    · rw [h3] at hi
      unfold IsIsolated at hi
      rw [add_sub_cancel_right, v1, v0] at hi
      exact hi.1 rfl
    · have hfar := (flip_far n z c i (fun h => h3 (sub_eq_iff_eq_add.mp h)) h2
        (fun h => h1 (eq_sub_of_add_eq h))).2.mp hi
      rcases hcall i hfar with h | h | h
      · exact h1 h
      · exact h2 h
      · exact h3 h
  have hflip := (lemma_flip n (by omega) z c).2.1 hc
  have hfper := hg.per' _ (Or.inl hnoiso)
  exact ⟨TheoremA.flip n z c, hnoiso, by omega, hfper, Lk_trans l hzper (Lk_flip f z c)⟩

include hg hr hn h4 in
/-- Any two cycles of `K` are joined by a directed path of `G_1`. -/
theorem levels_connected_for : ∀ C ∈ KLevels n f, ∀ C' ∈ KLevels n f, Reach (VE n f) C C' := by
  obtain ⟨⟨-, hlt, -⟩, ⟨-, hgt, -⟩, -, -, -⟩ := w_levels n hn h4
  have key : ∀ C ∈ KLevels n f, ∃ y ∈ C.1, ∃ z, NoIsolated n z ∧ wallCount n z = wMinus n ∧
      z ∈ periodicPts (globalMap n f) ∧ Lk n f y z := by
    intro C hC
    obtain ⟨y, hy⟩ := C.nonempty _
    have hyper := cyc_mem_periodic n _ C hy
    rcases hC with h | h
    · have hyw : wallCount n y = wMinus n := h y hy
      obtain ⟨-, hnoiso⟩ := below_half hg y hyper (by omega)
      exact ⟨y, hy, y, hnoiso, hyw, hyper, Lk_refl f y⟩
    · have hyw : wallCount n y = wPlus n := h y hy
      obtain ⟨-, hnoint⟩ := above_half hg y hyper (by omega)
      obtain ⟨z, hz, hzw, hzper, l⟩ := upper_to_lower hg hn h4 y hnoint hyw
      exact ⟨y, hy, z, hz, hzw, hzper, l⟩
  intro C hC C' hC'
  obtain ⟨y, hy, z, hz, hzw, hzper, l⟩ := key C hC
  obtain ⟨y', hy', z', hz', hzw', hzper', l'⟩ := key C' hC'
  have lz := lower_connected hg hr hn h4 z z' hz hzw hz' hzw'
  exact (Lk_trans l hzper (Lk_trans lz hzper' (Lk_symm l')) C C' hy hy').1

end Lower

end RingSize.Rule43_142

end
