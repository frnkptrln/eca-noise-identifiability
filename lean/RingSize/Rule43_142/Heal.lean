module

public import RingSize.Rule43_142.StatementHeal
public import RingSize.Rule43_142.Crystal
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142 on rings with `4 ∣ n`: the healing time

Proof of `Proposition_heal` of `StatementHeal.lean` (paper, Proposition `43:prop:heal`).

As in the paper: the wall word `h` of `x + e_j` has `P(h)` and `Q(h)` of one element each, two cells apart;
under the wall map either the two meet at once (`heal_fast`), or they move apart by one cell per step and
meet after `n/2 - 2` steps on the other side of the ring (`heal_slow`). Both lemmas are written for a map `G`
and two families of sets `A`, `B`, and used with `(G_184, P, Q)` and `(G_226, Q, P)`.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

/-! ### One element of `A` and one of `B` under the wall map -/

omit [NeZero n] in
theorem heal_fast (G : State n → State n) (A B : State n → Finset (ZMod n))
    (h1 : ∀ d, (A (G d)).card + ((B d).filter fun i => i + 2 ∈ A d).card = (A d).card)
    (d : State n) (a b : ZMod n) (hA : A d = {a}) (hB : B d = {b}) (hab : b + 2 = a) :
    A (G d) = ∅ := by
  have hmem : b ∈ (B d).filter fun i => i + 2 ∈ A d := by
    rw [Finset.mem_filter, hA, hB, hab]
    exact ⟨Finset.mem_singleton_self _, Finset.mem_singleton_self _⟩
  have hpos : 0 < ((B d).filter fun i => i + 2 ∈ A d).card := Finset.card_pos.mpr ⟨b, hmem⟩
  have h := h1 d
  have hc : (A d).card = 1 := by rw [hA, Finset.card_singleton]
  rw [← Finset.card_eq_zero]
  omega

omit [NeZero n] in
theorem heal_slow (G : State n → State n) (A B : State n → Finset (ZMod n))
    (h2 : ∀ d, ((B d).filter fun i => i + 2 ∈ A d) = ∅ →
      (∀ i, i ∈ A (G d) ↔ i + 1 ∈ A d) ∧ (∀ i, i ∈ B (G d) ↔ i - 1 ∈ B d))
    (d : State n) (a b : ZMod n) (hA : A d = {a}) (hB : B d = {b}) (hab : a + 2 = b) :
    ∀ t : ℕ, 2 * t + 4 ≤ n →
      A (G^[t] d) = {a - (t : ZMod n)} ∧ B (G^[t] d) = {b + (t : ZMod n)} := by
  intro t
  induction t with
  | zero =>
    intro _
    exact ⟨by rw [Nat.cast_zero, sub_zero]; exact hA, by rw [Nat.cast_zero, add_zero]; exact hB⟩
  | succ t ih =>
    intro ht
    obtain ⟨iA, iB⟩ := ih (by omega)
    have hN : ((B (G^[t] d)).filter fun i => i + 2 ∈ A (G^[t] d)) = ∅ := by
      rw [Finset.filter_eq_empty_iff]
      intro i hi hi2
      rw [iB, Finset.mem_singleton] at hi
      rw [iA, Finset.mem_singleton, hi] at hi2
      have hz : ((2 * t + 4 : ℕ) : ZMod n) = 0 := by
        push_cast
        linear_combination hi2 + hab
      rw [ZMod.natCast_eq_zero_iff] at hz
      have hle := Nat.le_of_dvd (by omega) hz
      omega
    obtain ⟨hA', hB'⟩ := h2 _ hN
    rw [Function.iterate_succ_apply']
    constructor
    · ext i
      rw [hA', iA, Finset.mem_singleton, Finset.mem_singleton]
      constructor
      · intro h
        push_cast
        linear_combination h
      · intro h
        push_cast at h
        linear_combination h
    · ext i
      rw [hB', iB, Finset.mem_singleton, Finset.mem_singleton]
      constructor
      · intro h
        push_cast
        linear_combination h
      · intro h
        push_cast at h
        linear_combination h

theorem heal_slow_end (G : State n → State n) (A B : State n → Finset (ZMod n))
    (h1 : ∀ d, (A (G d)).card + ((B d).filter fun i => i + 2 ∈ A d).card = (A d).card)
    (h2 : ∀ d, ((B d).filter fun i => i + 2 ∈ A d) = ∅ →
      (∀ i, i ∈ A (G d) ↔ i + 1 ∈ A d) ∧ (∀ i, i ∈ B (G d) ↔ i - 1 ∈ B d))
    (d : State n) (a b : ZMod n) (hA : A d = {a}) (hB : B d = {b}) (hab : a + 2 = b)
    (h4 : 4 ∣ n) : A (G^[n / 2 - 1] d) = ∅ := by
  have hpos := NeZero.pos n
  obtain ⟨t, ht⟩ : ∃ t : ℕ, 2 * t + 4 = n := by
    obtain ⟨c, hc⟩ := h4
    exact ⟨2 * c - 2, by omega⟩
  obtain ⟨iA, iB⟩ := heal_slow n G A B h2 d a b hA hB hab t (by omega)
  have e : n / 2 - 1 = t + 1 := by omega
  rw [e, Function.iterate_succ_apply']
  refine heal_fast n G A B h1 _ _ _ iA iB ?_
  have hz : ((2 * t + 4 : ℕ) : ZMod n) = 0 := by
    rw [ht]
    exact ZMod.natCast_self n
  push_cast at hz
  linear_combination hz - hab

/-! ### The wall word of `x + e_j` for `x ∈ X` -/

omit [NeZero n] in
theorem alt_delta (x : State n) (h : Alt n x) (i : ZMod n) :
    delta n x (i + 1) = delta n x i + 1 := by
  show x (i + 1) + x (i + 1 + 1) = x i + x (i + 1) + 1
  rw [h i]
  ring

theorem bit_shift (a b : ZMod 2) (h : a = b + 1) : b = a + 1 := by
  rw [h, bit_add_one_add_one]

theorem bit_ne_succ (a : ZMod 2) : a ≠ a + 1 := by
  rcases bit_cases a with rfl | rfl <;> simp [bit_one_add_one]

omit [NeZero n] in
/-- The wall word of `x + e_j` at the cells `j - 2, …, j + 1` and elsewhere, for an alternating `x`. -/
theorem heal_values (hn : 4 ≤ n) (x : State n) (halt : Alt n x) (j : ZMod n) :
    delta n (TheoremA.flip n x j) (j - 1 - 1) = delta n x (j - 1) + 1 ∧
    delta n (TheoremA.flip n x j) (j - 1) = delta n x (j - 1) + 1 ∧
    delta n (TheoremA.flip n x j) j = delta n x (j - 1) ∧
    delta n (TheoremA.flip n x j) (j + 1) = delta n x (j - 1) ∧
    ∀ i, i ≠ j - 1 → i ≠ j → delta n (TheoremA.flip n x j) i = delta n x i := by
  have one_ne : (1 : ZMod n) ≠ 0 := cell_one_ne_zero n (by omega)
  have two_ne : (2 : ZMod n) ≠ 0 := by
    intro h
    have h' : ((2 : ℕ) : ZMod n) = 0 := by exact_mod_cast h
    rw [ZMod.natCast_eq_zero_iff] at h'
    have := Nat.le_of_dvd (by norm_num) h'
    omega
  have hfl : ∀ i, delta n (TheoremA.flip n x j) i = delta n x i + e n (j - 1) i + e n j i := by
    intro i
    rw [delta_flip]
    rfl
  have n1 : j - 1 - 1 ≠ j - 1 := fun h => one_ne (by linear_combination (-1 : ZMod n) * h)
  have n2 : j - 1 - 1 ≠ j := fun h => two_ne (by linear_combination (-1 : ZMod n) * h)
  have n3 : j - 1 ≠ j := fun h => one_ne (by linear_combination (-1 : ZMod n) * h)
  have n4 : j + 1 ≠ j - 1 := fun h => two_ne (by linear_combination h)
  have n5 : j + 1 ≠ j := fun h => one_ne (by linear_combination h)
  have d0 : delta n x j = delta n x (j - 1) + 1 := by
    have h := alt_delta n x halt (j - 1)
    rwa [sub_add_cancel] at h
  have dm : delta n x (j - 1 - 1) = delta n x (j - 1) + 1 := by
    have h := alt_delta n x halt (j - 1 - 1)
    rw [sub_add_cancel] at h
    exact bit_shift _ _ h
  have dp : delta n x (j + 1) = delta n x (j - 1) := by
    rw [alt_delta n x halt j, d0, bit_add_one_add_one]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [hfl, e_apply_ne n n1, e_apply_ne n n2, add_zero, add_zero, dm]
  · rw [hfl, e_apply_self, e_apply_ne n n3, add_zero]
  · rw [hfl, e_apply_ne n (Ne.symm n3), e_apply_self, add_zero, d0, bit_add_one_add_one]
  · rw [hfl, e_apply_ne n n4, e_apply_ne n n5, add_zero, add_zero, dp]
  · intro i h1 h2
    rw [hfl, e_apply_ne n h1, e_apply_ne n h2, add_zero, add_zero]

/-- `P` and `Q` of the wall word of `x + e_j`: one element each. -/
theorem heal_PQ (hn : 4 ≤ n) (x : State n) (halt : Alt n x) (j : ZMod n) :
    (delta n x (j - 1) = 0 →
      P n (delta n (TheoremA.flip n x j)) = {j - 1 - 1} ∧ Q n (delta n (TheoremA.flip n x j)) = {j}) ∧
    (delta n x (j - 1) = 1 →
      P n (delta n (TheoremA.flip n x j)) = {j} ∧ Q n (delta n (TheoremA.flip n x j)) = {j - 1 - 1}) := by
  obtain ⟨v1, v2, v3, v4, velse⟩ := heal_values n hn x halt j
  -- equal neighbours in the wall word occur only at the cells `j - 2`, `j - 1`, `j`
  have key : ∀ i, delta n (TheoremA.flip n x j) i = delta n (TheoremA.flip n x j) (i + 1) →
      i = j - 1 - 1 ∨ i = j - 1 ∨ i = j := by
    intro i hi
    by_contra hne
    rw [not_or, not_or] at hne
    obtain ⟨e1, e2, e3⟩ := hne
    have a1 : i + 1 ≠ j - 1 := fun h => e1 (by rw [← h, add_sub_cancel_right])
    have a2 : i + 1 ≠ j := fun h => e2 (by rw [← h, add_sub_cancel_right])
    rw [velse i e2 e3, velse (i + 1) a1 a2, alt_delta n x halt i] at hi
    exact bit_ne_succ _ hi
  constructor
  · intro hc
    rw [hc, zero_add] at v1 v2
    rw [hc] at v3 v4
    constructor
    · ext i
      rw [mem_P, Finset.mem_singleton]
      constructor
      · rintro ⟨a1, a2⟩
        rcases key i (by rw [a1, a2]) with h | h | h
        · exact h
        · rw [h, sub_add_cancel, v3] at a2
          exact absurd a2 zero_ne_one
        · rw [h, v3] at a1
          exact absurd a1 zero_ne_one
      · rintro rfl
        exact ⟨v1, by rw [sub_add_cancel]; exact v2⟩
    · ext i
      rw [mem_Q, Finset.mem_singleton]
      constructor
      · rintro ⟨a1, a2⟩
        rcases key i (by rw [a1, a2]) with h | h | h
        · rw [h, v1] at a1
          exact absurd a1 one_ne_zero
        · rw [h, v2] at a1
          exact absurd a1 one_ne_zero
        · exact h
      · rintro rfl
        exact ⟨v3, v4⟩
  · intro hc
    rw [hc, bit_one_add_one] at v1 v2
    rw [hc] at v3 v4
    constructor
    · ext i
      rw [mem_P, Finset.mem_singleton]
      constructor
      · rintro ⟨a1, a2⟩
        rcases key i (by rw [a1, a2]) with h | h | h
        · rw [h, v1] at a1
          exact absurd a1 zero_ne_one
        · rw [h, v2] at a1
          exact absurd a1 zero_ne_one
        · exact h
      · rintro rfl
        exact ⟨v3, v4⟩
    · ext i
      rw [mem_Q, Finset.mem_singleton]
      constructor
      · rintro ⟨a1, a2⟩
        rcases key i (by rw [a1, a2]) with h | h | h
        · exact h
        · rw [h, sub_add_cancel, v3] at a2
          exact absurd a2 one_ne_zero
        · rw [h, v3] at a1
          exact absurd a1 one_ne_zero
      · rintro rfl
        exact ⟨v1, by rw [sub_add_cancel]; exact v2⟩

/-! ### The proposition -/

theorem proposition_heal : Proposition_heal := by
  intro n _ hn h4 x hx j
  have halt := (mem_X_iff n h4 x).mp hx
  have hw : 2 * wallCount n (TheoremA.flip n x j) = n := by
    rw [flip_alt_wallCount n (by omega) x halt j]
    exact alt_wallCount n x halt
  have d0 : delta n x j = delta n x (j - 1) + 1 := by
    have h := alt_delta n x halt (j - 1)
    rwa [sub_add_cancel] at h
  have dm : delta n x (j - 1) = x (j - 1) + x j := by
    show x (j - 1) + x (j - 1 + 1) = x (j - 1) + x j
    rw [sub_add_cancel]
  have dj : delta n x j = x j + x (j + 1) := rfl
  have hleft : (x (j - 1) ≠ x j ∧ x j = x (j + 1)) ↔ delta n x (j - 1) = 1 := by
    constructor
    · rintro ⟨h, -⟩
      rw [dm]
      exact (bit_add_eq_one_iff _ _).mpr h
    · intro h
      refine ⟨(bit_add_eq_one_iff _ _).mp (by rw [← dm]; exact h), ?_⟩
      rw [h, bit_one_add_one, dj] at d0
      exact (bit_add_eq_zero_iff _ _).mp d0
  have hright : (x (j - 1) = x j ∧ x j ≠ x (j + 1)) ↔ delta n x (j - 1) = 0 := by
    constructor
    · rintro ⟨h, -⟩
      rw [dm]
      exact (bit_add_eq_zero_iff _ _).mpr h
    · intro h
      refine ⟨(bit_add_eq_zero_iff _ _).mp (by rw [← dm]; exact h), ?_⟩
      rw [h, zero_add, dj] at d0
      exact (bit_add_eq_one_iff _ _).mp d0
  obtain ⟨hPQ0, hPQ1⟩ := heal_PQ n hn x halt j
  -- membership in `X` along the two orbits
  have in43P : ∀ t, P n ((G184 n)^[t] (delta n (TheoremA.flip n x j))) = ∅ →
      (F43 n)^[t] (TheoremA.flip n x j) ∈ X n := by
    intro t hP
    rw [mem_X_iff n h4]
    refine half_alt n _ (Or.inl ((noIsolated_iff n _).mpr ?_)) (by rw [wallCount_iterate_F43]; exact hw)
    rw [delta_iterate_F43]
    exact hP
  have in142Q : ∀ t, Q n ((G226 n)^[t] (delta n (TheoremA.flip n x j))) = ∅ →
      (F142 n)^[t] (TheoremA.flip n x j) ∈ X n := by
    intro t hQ
    rw [mem_X_iff n h4]
    refine half_alt n _ (Or.inr ((noInterior_iff n _).mpr ?_)) (by rw [wallCount_iterate_F142]; exact hw)
    rw [delta_iterate_F142]
    exact hQ
  have out43 : ∀ t, (F43 n)^[t] (TheoremA.flip n x j) ∈ X n →
      P n ((G184 n)^[t] (delta n (TheoremA.flip n x j))) = ∅ := by
    intro t ht
    rw [mem_X_iff n h4, ← alt_iff_PQ, delta_iterate_F43] at ht
    exact ht.1
  have out142 : ∀ t, (F142 n)^[t] (TheoremA.flip n x j) ∈ X n →
      Q n ((G226 n)^[t] (delta n (TheoremA.flip n x j))) = ∅ := by
    intro t ht
    rw [mem_X_iff n h4, ← alt_iff_PQ, delta_iterate_F142] at ht
    exact ht.2
  -- the properties of Lemma `43:lem:pairs` used by `heal_fast` and `heal_slow`
  have h184a : ∀ d : State n,
      (P n (G184 n d)).card + ((Q n d).filter fun i => i + 2 ∈ P n d).card = (P n d).card :=
    fun d => card_P_G184 n d
  have h184b : ∀ d : State n, ((Q n d).filter fun i => i + 2 ∈ P n d) = ∅ →
      (∀ i, i ∈ P n (G184 n d) ↔ i + 1 ∈ P n d) ∧ (∀ i, i ∈ Q n (G184 n d) ↔ i - 1 ∈ Q n d) :=
    fun d h => (lemma_pairs n d).1.2.2.2.2 h
  have h226a : ∀ d : State n,
      (Q n (G226 n d)).card + ((P n d).filter fun i => i + 2 ∈ Q n d).card = (Q n d).card :=
    fun d => card_Q_G226 n d
  have h226b : ∀ d : State n, ((P n d).filter fun i => i + 2 ∈ Q n d) = ∅ →
      (∀ i, i ∈ Q n (G226 n d) ↔ i + 1 ∈ Q n d) ∧ (∀ i, i ∈ P n (G226 n d) ↔ i - 1 ∈ P n d) :=
    fun d h => ((lemma_pairs n d).2.1.2.2.2.2 h).symm
  have e2 : j - 1 - 1 + 2 = j := by ring
  have hhalf : 1 ≤ n / 2 - 1 := by omega
  refine ⟨?_, fun hl => ?_, fun hr => ?_⟩
  · rcases bit_cases (delta n x (j - 1)) with h | h
    · exact Or.inr (hright.mpr h)
    · exact Or.inl (hleft.mpr h)
  · obtain ⟨hP, hQ⟩ := hPQ1 (hleft.mp hl)
    constructor
    · -- rule 43, left cell: one step
      have hfast := heal_fast n (G184 n) (P n) (Q n) h184a _ j (j - 1 - 1) hP hQ e2
      exact ⟨⟨le_refl 1, in43P 1 hfast⟩, fun t ht => ht.1⟩
    · -- rule 142, left cell: `n/2 - 1` steps
      have hend := heal_slow_end n (G226 n) (Q n) (P n) h226a h226b _ (j - 1 - 1) j hQ hP e2 h4
      refine ⟨⟨hhalf, in142Q _ hend⟩, ?_⟩
      rintro t ⟨-, htX⟩
      by_contra hlt
      have hslow := heal_slow n (G226 n) (Q n) (P n) h226b _ (j - 1 - 1) j hQ hP e2 t (by omega)
      have hempty := out142 t htX
      rw [hslow.1] at hempty
      exact Finset.singleton_ne_empty _ hempty
  · obtain ⟨hP, hQ⟩ := hPQ0 (hright.mp hr)
    constructor
    · -- rule 43, right cell: `n/2 - 1` steps
      have hend := heal_slow_end n (G184 n) (P n) (Q n) h184a h184b _ (j - 1 - 1) j hP hQ e2 h4
      refine ⟨⟨hhalf, in43P _ hend⟩, ?_⟩
      rintro t ⟨-, htX⟩
      by_contra hlt
      have hslow := heal_slow n (G184 n) (P n) (Q n) h184b _ (j - 1 - 1) j hP hQ e2 t (by omega)
      have hempty := out43 t htX
      rw [hslow.1] at hempty
      exact Finset.singleton_ne_empty _ hempty
    · -- rule 142, right cell: one step
      have hfast := heal_fast n (G226 n) (Q n) (P n) h226a _ j (j - 1 - 1) hQ hP e2
      exact ⟨⟨le_refl 1, in142Q 1 hfast⟩, fun t ht => ht.1⟩

end RingSize.Rule43_142

end
