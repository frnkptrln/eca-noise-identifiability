module

public import RingSize.Rule43_142.Walls
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142: Lemma `43:lem:pairs`

Proof of `Lemma_pairs` of `Statement.lean`. The four equivalences are checked on the sixteen values of
`d_{i-1}, d_i, d_{i+1}, d_{i+2}`. The equations between cardinalities are proved by splitting the set of cells
`i` with `i + 1 ∈ P(d)` according to whether `i - 1 ∈ Q(d)`; part (c) is proved by summing over the cells the
identity `[d_i = d_{i+1} = 1] + 1 = [d_i = d_{i+1} = 0] + d_i + d_{i+1}`, not by counting the blocks `10` and
`01` as the paper does.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

/-! ### Counting on the ring -/

theorem card_filter_shift (p : ZMod n → Prop) [DecidablePred p] (c : ZMod n) :
    (Finset.univ.filter fun i => p (i + c)).card = (Finset.univ.filter p).card := by
  rw [Finset.card_filter, Finset.card_filter]
  exact sum_shift n (fun i => if p i then 1 else 0) c

theorem card_filter_shift_sub (p : ZMod n → Prop) [DecidablePred p] (c : ZMod n) :
    (Finset.univ.filter fun i => p (i - c)).card = (Finset.univ.filter p).card := by
  rw [Finset.card_filter, Finset.card_filter]
  exact sum_shift_sub n (fun i => if p i then 1 else 0) c

theorem card_filter_split (p q : ZMod n → Prop) [DecidablePred p] [DecidablePred q] :
    (Finset.univ.filter fun i => p i ∧ ¬ q i).card + (Finset.univ.filter fun i => p i ∧ q i).card =
      (Finset.univ.filter p).card := by
  rw [Finset.card_filter, Finset.card_filter, Finset.card_filter, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  by_cases hp : p i <;> by_cases hq : q i <;> simp [hp, hq]

theorem filter_mem_univ (s : Finset (ZMod n)) : (Finset.univ.filter fun i => i ∈ s) = s := by
  ext i
  simp

theorem card_shift_mem (s : Finset (ZMod n)) (c : ZMod n) :
    (Finset.univ.filter fun i => i + c ∈ s).card = s.card := by
  have h := card_filter_shift n (fun i => i ∈ s) c
  rw [filter_mem_univ] at h
  exact h

theorem card_shift_sub_mem (s : Finset (ZMod n)) (c : ZMod n) :
    (Finset.univ.filter fun i => i - c ∈ s).card = s.card := by
  have h := card_filter_shift_sub n (fun i => i ∈ s) c
  rw [filter_mem_univ] at h
  exact h

/-! ### Rule 184 -/

theorem mem_P_G184 (d : State n) (i : ZMod n) :
    i ∈ P n (G184 n d) ↔ i + 1 ∈ P n d ∧ i - 1 ∉ Q n d := by
  rw [mem_P, mem_P, mem_Q]
  show (ruleOfNumber 184 (d (i - 1)) (d i) (d (i + 1)) = 1 ∧
      ruleOfNumber 184 (d (i + 1 - 1)) (d (i + 1)) (d (i + 1 + 1)) = 1) ↔
    (d (i + 1) = 1 ∧ d (i + 1 + 1) = 1) ∧ ¬ (d (i - 1) = 0 ∧ d (i - 1 + 1) = 0)
  rw [add_sub_cancel_right, sub_add_cancel]
  generalize d (i - 1) = a
  generalize d i = b
  generalize d (i + 1 + 1) = c'
  generalize d (i + 1) = c
  bits4 a b c c'

theorem mem_Q_G184 (d : State n) (i : ZMod n) :
    i ∈ Q n (G184 n d) ↔ i - 1 ∈ Q n d ∧ i + 1 ∉ P n d := by
  rw [mem_Q, mem_Q, mem_P]
  show (ruleOfNumber 184 (d (i - 1)) (d i) (d (i + 1)) = 0 ∧
      ruleOfNumber 184 (d (i + 1 - 1)) (d (i + 1)) (d (i + 1 + 1)) = 0) ↔
    (d (i - 1) = 0 ∧ d (i - 1 + 1) = 0) ∧ ¬ (d (i + 1) = 1 ∧ d (i + 1 + 1) = 1)
  rw [add_sub_cancel_right, sub_add_cancel]
  generalize d (i - 1) = a
  generalize d i = b
  generalize d (i + 1 + 1) = c'
  generalize d (i + 1) = c
  bits4 a b c c'

theorem card_N184 (d : State n) :
    (N184 n d).card = (Finset.univ.filter fun i : ZMod n => i + 1 ∈ P n d ∧ i - 1 ∈ Q n d).card := by
  have h1 : N184 n d = Finset.univ.filter fun i : ZMod n => i + 2 ∈ P n d ∧ i ∈ Q n d := by
    ext i
    simp only [N184, Finset.mem_filter, Finset.mem_univ, true_and]
    exact and_comm
  have h2 : (Finset.univ.filter fun i : ZMod n => i - 1 + 2 ∈ P n d ∧ i - 1 ∈ Q n d).card =
      (Finset.univ.filter fun i : ZMod n => i + 2 ∈ P n d ∧ i ∈ Q n d).card :=
    card_filter_shift_sub n (fun i => i + 2 ∈ P n d ∧ i ∈ Q n d) 1
  have e1 : ∀ i : ZMod n, i - 1 + 2 = i + 1 := fun i => by ring
  rw [h1, ← h2]
  simp only [e1]

theorem card_P_G184 (d : State n) : (P n (G184 n d)).card + (N184 n d).card = (P n d).card := by
  have h1 : P n (G184 n d) = Finset.univ.filter fun i : ZMod n => i + 1 ∈ P n d ∧ ¬ i - 1 ∈ Q n d := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    exact mem_P_G184 n d i
  rw [h1, card_N184, ← card_shift_mem n (P n d) 1]
  exact card_filter_split n (fun i => i + 1 ∈ P n d) (fun i => i - 1 ∈ Q n d)

theorem card_Q_G184 (d : State n) : (Q n (G184 n d)).card + (N184 n d).card = (Q n d).card := by
  have h1 : Q n (G184 n d) = Finset.univ.filter fun i : ZMod n => i - 1 ∈ Q n d ∧ ¬ i + 1 ∈ P n d := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    exact mem_Q_G184 n d i
  have h2 : (N184 n d).card =
      (Finset.univ.filter fun i : ZMod n => i - 1 ∈ Q n d ∧ i + 1 ∈ P n d).card := by
    rw [card_N184]
    congr 1
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    exact and_comm
  rw [h1, h2, ← card_shift_sub_mem n (Q n d) 1]
  exact card_filter_split n (fun i => i - 1 ∈ Q n d) (fun i => i + 1 ∈ P n d)

theorem N184_empty (d : State n) (h : N184 n d = ∅) (i : ZMod n) (hP : i + 1 ∈ P n d) :
    i - 1 ∉ Q n d := by
  intro hQ
  have hmem : i - 1 ∈ N184 n d := by
    unfold N184
    rw [Finset.mem_filter]
    refine ⟨hQ, ?_⟩
    have e : i - 1 + 2 = i + 1 := by ring
    rw [e]
    exact hP
  rw [h] at hmem
  simp at hmem

/-! ### Rule 226 -/

theorem mem_P_G226 (d : State n) (i : ZMod n) :
    i ∈ P n (G226 n d) ↔ i - 1 ∈ P n d ∧ i + 1 ∉ Q n d := by
  rw [mem_P, mem_P, mem_Q]
  show (ruleOfNumber 226 (d (i - 1)) (d i) (d (i + 1)) = 1 ∧
      ruleOfNumber 226 (d (i + 1 - 1)) (d (i + 1)) (d (i + 1 + 1)) = 1) ↔
    (d (i - 1) = 1 ∧ d (i - 1 + 1) = 1) ∧ ¬ (d (i + 1) = 0 ∧ d (i + 1 + 1) = 0)
  rw [add_sub_cancel_right, sub_add_cancel]
  generalize d (i - 1) = a
  generalize d i = b
  generalize d (i + 1 + 1) = c'
  generalize d (i + 1) = c
  bits4 a b c c'

theorem mem_Q_G226 (d : State n) (i : ZMod n) :
    i ∈ Q n (G226 n d) ↔ i + 1 ∈ Q n d ∧ i - 1 ∉ P n d := by
  rw [mem_Q, mem_Q, mem_P]
  show (ruleOfNumber 226 (d (i - 1)) (d i) (d (i + 1)) = 0 ∧
      ruleOfNumber 226 (d (i + 1 - 1)) (d (i + 1)) (d (i + 1 + 1)) = 0) ↔
    (d (i + 1) = 0 ∧ d (i + 1 + 1) = 0) ∧ ¬ (d (i - 1) = 1 ∧ d (i - 1 + 1) = 1)
  rw [add_sub_cancel_right, sub_add_cancel]
  generalize d (i - 1) = a
  generalize d i = b
  generalize d (i + 1 + 1) = c'
  generalize d (i + 1) = c
  bits4 a b c c'

theorem card_N226 (d : State n) :
    (N226 n d).card = (Finset.univ.filter fun i : ZMod n => i + 1 ∈ Q n d ∧ i - 1 ∈ P n d).card := by
  have h1 : N226 n d = Finset.univ.filter fun i : ZMod n => i + 2 ∈ Q n d ∧ i ∈ P n d := by
    ext i
    simp only [N226, Finset.mem_filter, Finset.mem_univ, true_and]
    exact and_comm
  have h2 : (Finset.univ.filter fun i : ZMod n => i - 1 + 2 ∈ Q n d ∧ i - 1 ∈ P n d).card =
      (Finset.univ.filter fun i : ZMod n => i + 2 ∈ Q n d ∧ i ∈ P n d).card :=
    card_filter_shift_sub n (fun i => i + 2 ∈ Q n d ∧ i ∈ P n d) 1
  have e1 : ∀ i : ZMod n, i - 1 + 2 = i + 1 := fun i => by ring
  rw [h1, ← h2]
  simp only [e1]

theorem card_Q_G226 (d : State n) : (Q n (G226 n d)).card + (N226 n d).card = (Q n d).card := by
  have h1 : Q n (G226 n d) = Finset.univ.filter fun i : ZMod n => i + 1 ∈ Q n d ∧ ¬ i - 1 ∈ P n d := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    exact mem_Q_G226 n d i
  rw [h1, card_N226, ← card_shift_mem n (Q n d) 1]
  exact card_filter_split n (fun i => i + 1 ∈ Q n d) (fun i => i - 1 ∈ P n d)

theorem card_P_G226 (d : State n) : (P n (G226 n d)).card + (N226 n d).card = (P n d).card := by
  have h1 : P n (G226 n d) = Finset.univ.filter fun i : ZMod n => i - 1 ∈ P n d ∧ ¬ i + 1 ∈ Q n d := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    exact mem_P_G226 n d i
  have h2 : (N226 n d).card =
      (Finset.univ.filter fun i : ZMod n => i - 1 ∈ P n d ∧ i + 1 ∈ Q n d).card := by
    rw [card_N226]
    congr 1
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    exact and_comm
  rw [h1, h2, ← card_shift_sub_mem n (P n d) 1]
  exact card_filter_split n (fun i => i - 1 ∈ P n d) (fun i => i + 1 ∈ Q n d)

theorem N226_empty (d : State n) (h : N226 n d = ∅) (i : ZMod n) (hQ : i + 1 ∈ Q n d) :
    i - 1 ∉ P n d := by
  intro hP
  have hmem : i - 1 ∈ N226 n d := by
    unfold N226
    rw [Finset.mem_filter]
    refine ⟨hP, ?_⟩
    have e : i - 1 + 2 = i + 1 := by ring
    rw [e]
    exact hQ
  rw [h] at hmem
  simp at hmem

/-! ### Part (c) -/

theorem card_P_add (d : State n) :
    (P n d).card + n = (Q n d).card + hammingNorm d + hammingNorm d := by
  have key : ∀ i : ZMod n, (if d i = 1 ∧ d (i + 1) = 1 then 1 else 0) + 1 =
      (if d i = 0 ∧ d (i + 1) = 0 then 1 else 0) + bv (d i) + bv (d (i + 1)) := by
    intro i
    generalize d i = a
    generalize d (i + 1) = c
    rcases bit_cases a with rfl | rfl <;> rcases bit_cases c with rfl | rfl <;> simp
  have hs : ∑ i : ZMod n, ((if d i = 1 ∧ d (i + 1) = 1 then 1 else 0) + 1) =
      ∑ i : ZMod n, ((if d i = 0 ∧ d (i + 1) = 0 then 1 else 0) + bv (d i) + bv (d (i + 1))) :=
    Finset.sum_congr rfl fun i _ => key i
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_add_distrib] at hs
  have hP : (P n d).card = ∑ i : ZMod n, if d i = 1 ∧ d (i + 1) = 1 then 1 else 0 :=
    Finset.card_filter _ _
  have hQ : (Q n d).card = ∑ i : ZMod n, if d i = 0 ∧ d (i + 1) = 0 then 1 else 0 :=
    Finset.card_filter _ _
  have hn : ∑ _i : ZMod n, 1 = n := by
    rw [Finset.sum_const, Finset.card_univ, ZMod.card, smul_eq_mul, mul_one]
  have hsh : ∑ i, bv (d (i + 1)) = ∑ i, bv (d i) := sum_shift n (fun i => bv (d i)) 1
  rw [hammingNorm_eq_sum, hP, hQ]
  rw [hn, hsh] at hs
  exact hs

theorem lemma_pairs : Lemma_pairs := by
  intro n _ d
  refine ⟨⟨mem_P_G184 n d, mem_Q_G184 n d, card_P_G184 n d, card_Q_G184 n d, ?_⟩,
    ⟨mem_P_G226 n d, mem_Q_G226 n d, card_P_G226 n d, card_Q_G226 n d, ?_⟩, ?_⟩
  · intro h
    constructor
    · intro i
      rw [mem_P_G184]
      exact ⟨fun hi => hi.1, fun hi => ⟨hi, N184_empty n d h i hi⟩⟩
    · intro i
      rw [mem_Q_G184]
      refine ⟨fun hi => hi.1, fun hi => ⟨hi, fun hP => ?_⟩⟩
      exact N184_empty n d h i hP hi
  · intro h
    constructor
    · intro i
      rw [mem_P_G226]
      refine ⟨fun hi => hi.1, fun hi => ⟨hi, fun hQ => ?_⟩⟩
      exact N226_empty n d h i hQ hi
    · intro i
      rw [mem_Q_G226]
      exact ⟨fun hi => hi.1, fun hi => ⟨hi, N226_empty n d h i hi⟩⟩
  · have h := card_P_add n d
    omega

end RingSize.Rule43_142

end
