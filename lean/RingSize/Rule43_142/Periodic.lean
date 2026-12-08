module

public import RingSize.Rule43_142.Pairs
public import RingSize.Rule154.Periodic
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142: periodic wall words and periodic states

Proofs of `Lemma_pww` and `Lemma_per_ab` of `Statement.lean` (paper, Lemma `43:lem:pww` and parts (a), (b) of
Lemma `43:lem:per`).

"Periodic if `P = ∅` or `Q = ∅`": on such words (states) the map is an injective map of the set into itself
(a rotation, or a rotation followed by the complement), so every point of the set is periodic
(`RingSize.Rule154.periodic_of_injOn`). The paper computes `G^n d = d` and `F^{2n} x = x` instead.

"Only if": `periodic_imp_empty` is the paper's argument, written once for a map `G` and two families of sets
`A`, `B`, and applied with `(G, A, B) = (G_184, P, Q)` and `(G_226, Q, P)`; the paper obtains rule 226 from
rule 184 by the reflection.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

/-! ### Rotations and the complement -/

omit [NeZero n] in
theorem rot_injective : Function.Injective (rot n) := by
  intro x y h
  funext i
  have h1 := congrFun h (i + 1)
  simpa [rot] using h1

omit [NeZero n] in
theorem rotInv_injective : Function.Injective (rotInv n) := by
  intro x y h
  funext i
  have h1 := congrFun h (i - 1)
  simpa [rotInv] using h1

omit [NeZero n] in
theorem cpl_injective : Function.Injective (cpl n) := by
  intro x y h
  funext i
  have h1 : x i + 1 = y i + 1 := congrFun h i
  exact add_right_cancel h1

omit [NeZero n] in
theorem rot_rotInv (x : State n) : rot n (rotInv n x) = x := by
  funext i
  show x (i - 1 + 1) = x i
  rw [sub_add_cancel]

omit [NeZero n] in
theorem delta_rot (x : State n) : delta n (rot n x) = rot n (delta n x) := by
  funext i
  show x (i - 1) + x (i + 1 - 1) = x (i - 1) + x (i - 1 + 1)
  have e : i + 1 - 1 = i - 1 + 1 := by ring
  rw [e]

theorem P_rot_empty_iff (d : State n) : P n (rot n d) = ∅ ↔ P n d = ∅ := by
  rw [P_empty_iff, P_empty_iff]
  constructor
  · intro h i
    simpa [rot] using h (i + 1)
  · intro h i
    simpa [rot] using h (i - 1)

theorem Q_rot_empty_iff (d : State n) : Q n (rot n d) = ∅ ↔ Q n d = ∅ := by
  rw [Q_empty_iff, Q_empty_iff]
  constructor
  · intro h i
    simpa [rot] using h (i + 1)
  · intro h i
    simpa [rot] using h (i - 1)

theorem P_rotInv_empty_iff (d : State n) : P n (rotInv n d) = ∅ ↔ P n d = ∅ := by
  rw [← P_rot_empty_iff n (rotInv n d), rot_rotInv]

theorem Q_rotInv_empty_iff (d : State n) : Q n (rotInv n d) = ∅ ↔ Q n d = ∅ := by
  rw [← Q_rot_empty_iff n (rotInv n d), rot_rotInv]

theorem noIsolated_rot (x : State n) : NoIsolated n (rot n x) ↔ NoIsolated n x := by
  rw [noIsolated_iff, noIsolated_iff, delta_rot, P_rot_empty_iff]

theorem noInterior_rot (x : State n) : NoInterior n (rot n x) ↔ NoInterior n x := by
  rw [noInterior_iff, noInterior_iff, delta_rot, Q_rot_empty_iff]

theorem noIsolated_rotInv (x : State n) : NoIsolated n (rotInv n x) ↔ NoIsolated n x := by
  rw [← noIsolated_rot n (rotInv n x), rot_rotInv]

theorem noInterior_rotInv (x : State n) : NoInterior n (rotInv n x) ↔ NoInterior n x := by
  rw [← noInterior_rot n (rotInv n x), rot_rotInv]

theorem noIsolated_cpl (x : State n) : NoIsolated n (cpl n x) ↔ NoIsolated n x := by
  rw [noIsolated_iff, noIsolated_iff, delta_cpl]

theorem noInterior_cpl (x : State n) : NoInterior n (cpl n x) ↔ NoInterior n x := by
  rw [noInterior_iff, noInterior_iff, delta_cpl]

/-! ### The maps on words with `P = ∅` or `Q = ∅` -/

theorem G184_noP (d : State n) (h : P n d = ∅) : G184 n d = rot n d := by
  rw [P_empty_iff] at h
  funext i
  have h1 := h (i - 1)
  rw [sub_add_cancel] at h1
  exact r184_noP _ _ _ h1 (h i)

theorem G226_noP (d : State n) (h : P n d = ∅) : G226 n d = rotInv n d := by
  rw [P_empty_iff] at h
  funext i
  have h1 := h (i - 1)
  rw [sub_add_cancel] at h1
  exact r226_noP _ _ _ h1 (h i)

theorem G184_noQ (d : State n) (h : Q n d = ∅) : G184 n d = rotInv n d := by
  rw [Q_empty_iff] at h
  funext i
  have h1 := h (i - 1)
  rw [sub_add_cancel] at h1
  exact r184_noQ _ _ _ h1 (h i)

theorem G226_noQ (d : State n) (h : Q n d = ∅) : G226 n d = rot n d := by
  rw [Q_empty_iff] at h
  funext i
  have h1 := h (i - 1)
  rw [sub_add_cancel] at h1
  exact r226_noQ _ _ _ h1 (h i)

/-! ### The maps on states without isolated cell or without interior cell -/

theorem F43_noIso (x : State n) (h : NoIsolated n x) : F43 n x = cpl n (rot n x) := by
  funext i
  exact r43_noIso _ _ _ (h i)

theorem F43_noInt (x : State n) (h : NoInterior n x) : F43 n x = rotInv n x := by
  funext i
  exact r43_noInt _ _ _ (h i)

theorem F142_noIso (x : State n) (h : NoIsolated n x) : F142 n x = rotInv n x := by
  funext i
  exact r142_noIso _ _ _ (h i)

theorem F142_noInt (x : State n) (h : NoInterior n x) : F142 n x = cpl n (rot n x) := by
  funext i
  exact r142_noInt _ _ _ (h i)

/-! ### Periodicity from an injective action -/

/-- If `F` agrees on the set `S` with an injective map `s` that maps `S` into itself, every point of `S` is
periodic under `F`. -/
theorem periodic_of_acts (F : State n → State n) (S : State n → Prop) (s : State n → State n)
    (hs : Function.Injective s) (hF : ∀ x, S x → F x = s x) (hS : ∀ x, S x → S (s x)) :
    ∀ x, S x → x ∈ periodicPts F := by
  intro x hx
  refine Rule154.periodic_of_injOn F {x | S x} ?_ ?_ x hx
  · intro y hy
    show S (F y)
    rw [hF y hy]
    exact hS y hy
  · intro y hy z hz hyz
    rw [hF y hy, hF z hz] at hyz
    exact hs hyz

/-! ### Periodic words have `P = ∅` or `Q = ∅` -/

/-- The paper's argument for "periodic under `G_184` implies `P = ∅` or `Q = ∅`", for a map `G` and two
families of sets `A`, `B` with the properties of Lemma `43:lem:pairs` that the argument uses. -/
theorem periodic_imp_empty (G : State n → State n) (A B : State n → Finset (ZMod n))
    (h1 : ∀ d, (A (G d)).card + ((B d).filter fun i => i + 2 ∈ A d).card = (A d).card)
    (h2 : ∀ d, ((B d).filter fun i => i + 2 ∈ A d) = ∅ →
      (∀ i, i + 1 ∈ A d → i ∈ A (G d)) ∧ (∀ i, i - 1 ∈ B d → i ∈ B (G d)))
    (h3 : ∀ d a, a ∈ A d → a ∉ B d)
    (h4 : ∀ d a, a + 1 ∈ A d → a ∉ B d)
    (d : State n) (hd : d ∈ periodicPts G) : A d = ∅ ∨ B d = ∅ := by
  have anti : ∀ (t : ℕ) (d : State n), (A (G^[t] d)).card ≤ (A d).card := by
    intro t
    induction t with
    | zero => intro d; exact le_rfl
    | succ t ih =>
      intro d
      rw [Function.iterate_succ_apply]
      have h := h1 d
      exact (ih (G d)).trans (by omega)
  have hN : ∀ d, d ∈ periodicPts G → ((B d).filter fun i => i + 2 ∈ A d) = ∅ := by
    intro d hd
    obtain ⟨t0, ht0, hper⟩ := mem_periodicPts.mp hd
    obtain ⟨s, rfl⟩ : ∃ s, t0 = s + 1 := ⟨t0 - 1, by omega⟩
    have e1 : G^[s] (G d) = d := by
      rw [← Function.iterate_succ_apply]
      exact hper
    have e2 := anti s (G d)
    rw [e1] at e2
    have e3 := h1 d
    rw [← Finset.card_eq_zero]
    omega
  have hiter : ∀ (t : ℕ) (d : State n), d ∈ periodicPts G → G^[t] d ∈ periodicPts G := by
    intro t d hd
    obtain ⟨t0, ht0, hper⟩ := mem_periodicPts.mp hd
    have hper' : G^[t0] d = d := hper
    refine mem_periodicPts.mpr ⟨t0, ht0, ?_⟩
    show G^[t0] (G^[t] d) = G^[t] d
    rw [← Function.iterate_add_apply, add_comm, Function.iterate_add_apply, hper']
  have step : ∀ (t : ℕ) (d : State n), d ∈ periodicPts G →
      (∀ a, a ∈ A d → a - (t : ZMod n) ∈ A (G^[t] d)) ∧
      (∀ b, b ∈ B d → b + (t : ZMod n) ∈ B (G^[t] d)) := by
    intro t
    induction t with
    | zero =>
      intro d _
      exact ⟨fun a ha => by simpa using ha, fun b hb => by simpa using hb⟩
    | succ t ih =>
      intro d hd
      have hG : G d ∈ periodicPts G := hiter 1 d hd
      obtain ⟨hA, hB⟩ := h2 d (hN d hd)
      obtain ⟨ihA, ihB⟩ := ih (G d) hG
      refine ⟨fun a ha => ?_, fun b hb => ?_⟩
      · have h := ihA (a - 1) (hA (a - 1) (by rw [sub_add_cancel]; exact ha))
        rw [Function.iterate_succ_apply]
        have e : a - ((t + 1 : ℕ) : ZMod n) = a - 1 - (t : ZMod n) := by
          push_cast
          ring
        rw [e]
        exact h
      · have h := ihB (b + 1) (hB (b + 1) (by rw [add_sub_cancel_right]; exact hb))
        rw [Function.iterate_succ_apply]
        have e : b + ((t + 1 : ℕ) : ZMod n) = b + 1 + (t : ZMod n) := by
          push_cast
          ring
        rw [e]
        exact h
  rcases (A d).eq_empty_or_nonempty with hA | ⟨a, ha⟩
  · exact Or.inl hA
  rcases (B d).eq_empty_or_nonempty with hB | ⟨b, hb⟩
  · exact Or.inr hB
  exfalso
  have hk : (((a - b).val : ℕ) : ZMod n) = a - b := ZMod.natCast_zmod_val _
  rcases Nat.eq_zero_or_pos (a - b).val with h0 | hpos
  · rw [h0, Nat.cast_zero] at hk
    have hab : a = b := sub_eq_zero.mp hk.symm
    rw [hab] at ha
    exact h3 d b ha hb
  · obtain ⟨t, r, hkr, hr⟩ : ∃ t r : ℕ, (a - b).val = 2 * t + r ∧ (r = 1 ∨ r = 2) :=
      ⟨((a - b).val - 1) / 2, (a - b).val - 2 * (((a - b).val - 1) / 2), by omega, by omega⟩
    rw [hkr] at hk
    obtain ⟨hA, hB⟩ := step t d hd
    have ha' := hA a ha
    have hb' := hB b hb
    rcases hr with rfl | rfl
    · push_cast at hk
      have e : a - (t : ZMod n) = b + (t : ZMod n) + 1 := by
        linear_combination (-1 : ZMod n) * hk
      rw [e] at ha'
      exact h4 _ _ ha' hb'
    · push_cast at hk
      have e : a - (t : ZMod n) = b + (t : ZMod n) + 2 := by
        linear_combination (-1 : ZMod n) * hk
      rw [e] at ha'
      have hmem : b + (t : ZMod n) ∈ (B (G^[t] d)).filter fun i => i + 2 ∈ A (G^[t] d) :=
        Finset.mem_filter.mpr ⟨hb', ha'⟩
      rw [hN _ (hiter t d hd)] at hmem
      simp at hmem

theorem periodic_G184_imp (d : State n) (hd : d ∈ periodicPts (G184 n)) : P n d = ∅ ∨ Q n d = ∅ := by
  refine periodic_imp_empty n (G184 n) (P n) (Q n) (fun d => card_P_G184 n d) ?_ ?_ ?_ d hd
  · intro d h
    have h' : N184 n d = ∅ := h
    refine ⟨fun i hi => (mem_P_G184 n d i).mpr ⟨hi, N184_empty n d h' i hi⟩,
      fun i hi => (mem_Q_G184 n d i).mpr ⟨hi, fun hP => N184_empty n d h' i hP hi⟩⟩
  · intro d a ha hb
    have h1 := (mem_P.mp ha).1
    have h2 := (mem_Q.mp hb).1
    rw [h1] at h2
    exact one_ne_zero h2
  · intro d a ha hb
    have h1 := (mem_P.mp ha).1
    have h2 := (mem_Q.mp hb).2
    rw [h1] at h2
    exact one_ne_zero h2

theorem periodic_G226_imp (d : State n) (hd : d ∈ periodicPts (G226 n)) : P n d = ∅ ∨ Q n d = ∅ := by
  refine (periodic_imp_empty n (G226 n) (Q n) (P n) (fun d => card_Q_G226 n d) ?_ ?_ ?_ d hd).symm
  · intro d h
    have h' : N226 n d = ∅ := h
    refine ⟨fun i hi => (mem_Q_G226 n d i).mpr ⟨hi, N226_empty n d h' i hi⟩,
      fun i hi => (mem_P_G226 n d i).mpr ⟨hi, fun hQ => N226_empty n d h' i hQ hi⟩⟩
  · intro d a ha hb
    have h1 := (mem_Q.mp ha).1
    have h2 := (mem_P.mp hb).1
    rw [h1] at h2
    exact zero_ne_one h2
  · intro d a ha hb
    have h1 := (mem_Q.mp ha).1
    have h2 := (mem_P.mp hb).2
    rw [h1] at h2
    exact zero_ne_one h2

/-! ### Lemma `43:lem:pww` -/

theorem lemma_pww : Lemma_pww := by
  intro n _ d
  refine ⟨⟨periodic_G184_imp n d, ?_⟩, ⟨periodic_G226_imp n d, ?_⟩,
    fun h => ⟨G184_noP n d h, G226_noP n d h⟩, fun h => ⟨G184_noQ n d h, G226_noQ n d h⟩⟩
  · rintro (h | h)
    · exact periodic_of_acts n (G184 n) (fun d => P n d = ∅) (rot n) (rot_injective n)
        (fun d hd => G184_noP n d hd) (fun d hd => (P_rot_empty_iff n d).mpr hd) d h
    · exact periodic_of_acts n (G184 n) (fun d => Q n d = ∅) (rotInv n) (rotInv_injective n)
        (fun d hd => G184_noQ n d hd) (fun d hd => (Q_rotInv_empty_iff n d).mpr hd) d h
  · rintro (h | h)
    · exact periodic_of_acts n (G226 n) (fun d => P n d = ∅) (rotInv n) (rotInv_injective n)
        (fun d hd => G226_noP n d hd) (fun d hd => (P_rotInv_empty_iff n d).mpr hd) d h
    · exact periodic_of_acts n (G226 n) (fun d => Q n d = ∅) (rot n) (rot_injective n)
        (fun d hd => G226_noQ n d hd) (fun d hd => (Q_rot_empty_iff n d).mpr hd) d h

/-! ### Lemma `43:lem:per`, parts (a) and (b) -/

theorem delta_iterate_F43 (t : ℕ) (x : State n) :
    delta n ((F43 n)^[t] x) = (G184 n)^[t] (delta n x) := by
  induction t generalizing x with
  | zero => rfl
  | succ t ih => rw [Function.iterate_succ_apply, Function.iterate_succ_apply, ih, delta_F43]

theorem delta_iterate_F142 (t : ℕ) (x : State n) :
    delta n ((F142 n)^[t] x) = (G226 n)^[t] (delta n x) := by
  induction t generalizing x with
  | zero => rfl
  | succ t ih => rw [Function.iterate_succ_apply, Function.iterate_succ_apply, ih, delta_F142]

theorem periodic_F43_imp (x : State n) (h : x ∈ periodicPts (F43 n)) :
    NoIsolated n x ∨ NoInterior n x := by
  obtain ⟨t, ht, hper⟩ := mem_periodicPts.mp h
  have hper' : (F43 n)^[t] x = x := hper
  have hd : delta n x ∈ periodicPts (G184 n) := by
    refine mem_periodicPts.mpr ⟨t, ht, ?_⟩
    show (G184 n)^[t] (delta n x) = delta n x
    rw [← delta_iterate_F43, hper']
  rw [noIsolated_iff, noInterior_iff]
  exact periodic_G184_imp n _ hd

theorem periodic_F142_imp (x : State n) (h : x ∈ periodicPts (F142 n)) :
    NoIsolated n x ∨ NoInterior n x := by
  obtain ⟨t, ht, hper⟩ := mem_periodicPts.mp h
  have hper' : (F142 n)^[t] x = x := hper
  have hd : delta n x ∈ periodicPts (G226 n) := by
    refine mem_periodicPts.mpr ⟨t, ht, ?_⟩
    show (G226 n)^[t] (delta n x) = delta n x
    rw [← delta_iterate_F142, hper']
  rw [noIsolated_iff, noInterior_iff]
  exact periodic_G226_imp n _ hd

omit [NeZero n] in
theorem cpl_rot_injective : Function.Injective fun x : State n => cpl n (rot n x) :=
  fun _ _ h => rot_injective n (cpl_injective n h)

theorem periodic_F43_of_noIso (x : State n) (h : NoIsolated n x) : x ∈ periodicPts (F43 n) :=
  periodic_of_acts n (F43 n) (NoIsolated n) (fun x => cpl n (rot n x)) (cpl_rot_injective n)
    (fun y hy => F43_noIso n y hy)
    (fun y hy => (noIsolated_cpl n _).mpr ((noIsolated_rot n y).mpr hy)) x h

theorem periodic_F43_of_noInt (x : State n) (h : NoInterior n x) : x ∈ periodicPts (F43 n) :=
  periodic_of_acts n (F43 n) (NoInterior n) (rotInv n) (rotInv_injective n)
    (fun y hy => F43_noInt n y hy) (fun y hy => (noInterior_rotInv n y).mpr hy) x h

theorem periodic_F142_of_noIso (x : State n) (h : NoIsolated n x) : x ∈ periodicPts (F142 n) :=
  periodic_of_acts n (F142 n) (NoIsolated n) (rotInv n) (rotInv_injective n)
    (fun y hy => F142_noIso n y hy) (fun y hy => (noIsolated_rotInv n y).mpr hy) x h

theorem periodic_F142_of_noInt (x : State n) (h : NoInterior n x) : x ∈ periodicPts (F142 n) :=
  periodic_of_acts n (F142 n) (NoInterior n) (fun x => cpl n (rot n x)) (cpl_rot_injective n)
    (fun y hy => F142_noInt n y hy)
    (fun y hy => (noInterior_cpl n _).mpr ((noInterior_rot n y).mpr hy)) x h

theorem lemma_per_ab : Lemma_per_ab := by
  intro n _ x
  refine ⟨⟨⟨periodic_F43_imp n x, ?_⟩, ⟨periodic_F142_imp n x, ?_⟩⟩,
    ⟨F43_noIso n x, F43_noInt n x, F142_noIso n x, F142_noInt n x⟩,
    ⟨fun h => ⟨?_, ?_⟩, fun h => ⟨?_, ?_⟩⟩,
    ⟨noIsolated_rot n x, noInterior_rot n x⟩, ⟨noIsolated_cpl n x, noInterior_cpl n x⟩⟩
  · rintro (h | h)
    · exact periodic_F43_of_noIso n x h
    · exact periodic_F43_of_noInt n x h
  · rintro (h | h)
    · exact periodic_F142_of_noIso n x h
    · exact periodic_F142_of_noInt n x h
  · rw [F43_noIso n x h]
    exact (noIsolated_cpl n _).mpr ((noIsolated_rot n x).mpr h)
  · rw [F142_noIso n x h]
    exact (noIsolated_rotInv n x).mpr h
  · rw [F43_noInt n x h]
    exact (noInterior_rotInv n x).mpr h
  · rw [F142_noInt n x h]
    exact (noInterior_cpl n _).mpr ((noInterior_rot n x).mpr h)

end RingSize.Rule43_142

end
