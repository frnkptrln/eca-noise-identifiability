module

public import RingSize.Rule43_142.Statement
public import RingSize.TheoremA.ECA
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Tauto

/-!
# Rules 43 and 142: bits and the local rules

Facts about elements of `ZMod 2` and the values of the local rules 43, 142, 184 and 226. Proofs of
`Rule_table`, `Lemma_R` and `Rule184_226_local` of `Statement.lean`.

A statement about all bits is proved by splitting each bit into the cases `0` and `1` (`bit_cases`) and
simplifying; no decision procedure is called.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

/-- Every element of `ZMod 2` is `0` or `1`. -/
theorem bit_cases (a : ZMod 2) : a = 0 ∨ a = 1 := by
  have h := ZMod.val_lt a
  have h2 : ((a.val : ℕ) : ZMod 2) = a := ZMod.natCast_zmod_val a
  have h3 : a.val = 0 ∨ a.val = 1 := by omega
  rcases h3 with h0 | h1
  · left
    rw [← h2, h0]
    exact Nat.cast_zero
  · right
    rw [← h2, h1]
    exact Nat.cast_one

theorem bit_one_add_one : (1 : ZMod 2) + 1 = 0 := CharTwo.add_self_eq_zero 1

theorem bit_two : (2 : ZMod 2) = 0 := by
  rw [← one_add_one_eq_two]
  exact bit_one_add_one

theorem bit_add_self (a : ZMod 2) : a + a = 0 := CharTwo.add_self_eq_zero a

/-- A bit as a natural number. -/
def bv (a : ZMod 2) : ℕ :=
  if a = 0 then 0 else 1

@[simp] theorem bv_zero : bv 0 = 0 := by simp [bv]

@[simp] theorem bv_one : bv 1 = 1 := by simp [bv]

theorem bit_eq_zero_iff (a : ZMod 2) : a = 0 ↔ ¬ a = 1 := by
  rcases bit_cases a with rfl | rfl <;> simp

theorem bit_ne_zero_iff (a : ZMod 2) : a ≠ 0 ↔ a = 1 := by
  rcases bit_cases a with rfl | rfl <;> simp

theorem bit_add_eq_zero_iff (a b : ZMod 2) : a + b = 0 ↔ a = b := by
  rcases bit_cases a with rfl | rfl <;> rcases bit_cases b with rfl | rfl <;>
    simp [bit_one_add_one]

theorem bit_add_eq_one_iff (a b : ZMod 2) : a + b = 1 ↔ a ≠ b := by
  rcases bit_cases a with rfl | rfl <;> rcases bit_cases b with rfl | rfl <;>
    simp [bit_one_add_one]

theorem bit_add_one_add_one (a : ZMod 2) : a + 1 + 1 = a := by
  rw [add_assoc, bit_one_add_one, add_zero]

theorem bit_eq_add_one (a b : ZMod 2) (h : a ≠ b) : b = a + 1 := by
  revert h
  rcases bit_cases a with rfl | rfl <;> rcases bit_cases b with rfl | rfl <;> simp [bit_one_add_one]

/-! ### The tables of the four rules -/

theorem table142 :
    ruleOfNumber 142 0 0 0 = 0 ∧ ruleOfNumber 142 0 0 1 = 1 ∧ ruleOfNumber 142 0 1 0 = 1 ∧
    ruleOfNumber 142 0 1 1 = 1 ∧ ruleOfNumber 142 1 0 0 = 0 ∧ ruleOfNumber 142 1 0 1 = 0 ∧
    ruleOfNumber 142 1 1 0 = 0 ∧ ruleOfNumber 142 1 1 1 = 1 :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

theorem table43 :
    ruleOfNumber 43 0 0 0 = 1 ∧ ruleOfNumber 43 0 0 1 = 1 ∧ ruleOfNumber 43 0 1 0 = 0 ∧
    ruleOfNumber 43 0 1 1 = 1 ∧ ruleOfNumber 43 1 0 0 = 0 ∧ ruleOfNumber 43 1 0 1 = 1 ∧
    ruleOfNumber 43 1 1 0 = 0 ∧ ruleOfNumber 43 1 1 1 = 0 :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

theorem table184 :
    ruleOfNumber 184 0 0 0 = 0 ∧ ruleOfNumber 184 0 0 1 = 0 ∧ ruleOfNumber 184 0 1 0 = 0 ∧
    ruleOfNumber 184 0 1 1 = 1 ∧ ruleOfNumber 184 1 0 0 = 1 ∧ ruleOfNumber 184 1 0 1 = 1 ∧
    ruleOfNumber 184 1 1 0 = 0 ∧ ruleOfNumber 184 1 1 1 = 1 :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

theorem table226 :
    ruleOfNumber 226 0 0 0 = 0 ∧ ruleOfNumber 226 0 0 1 = 1 ∧ ruleOfNumber 226 0 1 0 = 0 ∧
    ruleOfNumber 226 0 1 1 = 0 ∧ ruleOfNumber 226 1 0 0 = 0 ∧ ruleOfNumber 226 1 0 1 = 1 ∧
    ruleOfNumber 226 1 1 0 = 1 ∧ ruleOfNumber 226 1 1 1 = 1 :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

theorem rule_table : Rule_table := ⟨table142, table43⟩

/-- Splits the bits `a`, `b`, `c` into their values and simplifies with the tables of the four rules. -/
macro "bits3 " a:ident b:ident c:ident : tactic =>
  `(tactic|
    (rcases bit_cases $a with h | h <;> subst h <;> rcases bit_cases $b with h | h <;> subst h <;>
      rcases bit_cases $c with h | h <;> subst h <;>
      simp [table142, table43, table184, table226, bit_one_add_one, bit_two]))

/-- The same for four bits. -/
macro "bits4 " a:ident b:ident c:ident d:ident : tactic =>
  `(tactic|
    (rcases bit_cases $a with h | h <;> subst h <;> rcases bit_cases $b with h | h <;> subst h <;>
      rcases bit_cases $c with h | h <;> subst h <;> rcases bit_cases $d with h | h <;> subst h <;>
      simp [table142, table43, table184, table226, bit_one_add_one, bit_two]))

/-! ### Closed forms -/

theorem r142_form (a b c : ZMod 2) : ruleOfNumber 142 a b c = (a + c) * c + (1 + a + c) * b := by
  bits3 a b c

theorem r43_form (a b c : ZMod 2) : ruleOfNumber 43 a b c = (a + c) * c + (1 + a + c) * (1 + b) := by
  bits3 a b c

theorem r184_form (a b c : ZMod 2) : ruleOfNumber 184 a b c = b * c + a * (1 + b) := by
  bits3 a b c

theorem r226_form (a b c : ZMod 2) : ruleOfNumber 226 a b c = a * b + (1 + b) * c := by
  bits3 a b c

theorem lemma_R : Lemma_R := by
  intro a b c
  bits3 a b c

theorem r184_eq_one_iff (a b c : ZMod 2) :
    ruleOfNumber 184 a b c = 1 ↔ (b = 1 ∧ c = 1) ∨ (a = 1 ∧ b = 0) := by
  bits3 a b c

theorem r226_eq_one_iff (a b c : ZMod 2) :
    ruleOfNumber 226 a b c = 1 ↔ (a = 1 ∧ b = 1) ∨ (b = 0 ∧ c = 1) := by
  bits3 a b c

theorem r226_eq_r184 (a b c : ZMod 2) : ruleOfNumber 226 a b c = ruleOfNumber 184 c b a := by
  bits3 a b c

theorem rule184_226_local : Rule184_226_local :=
  fun a b c => ⟨r184_eq_one_iff a b c, r226_eq_one_iff a b c, r226_eq_r184 a b c⟩

/-- Complementing the three arguments complements the value, for rules 43 and 142. -/
theorem r43_cpl (a b c : ZMod 2) : ruleOfNumber 43 (a + 1) (b + 1) (c + 1) = ruleOfNumber 43 a b c + 1 := by
  bits3 a b c

theorem r142_cpl (a b c : ZMod 2) :
    ruleOfNumber 142 (a + 1) (b + 1) (c + 1) = ruleOfNumber 142 a b c + 1 := by
  bits3 a b c

/-- Rule 184 on a word without two adjacent ones copies the left neighbour; rule 226 copies the right one. -/
theorem r184_noP (a b c : ZMod 2) (h1 : ¬ (a = 1 ∧ b = 1)) (h2 : ¬ (b = 1 ∧ c = 1)) :
    ruleOfNumber 184 a b c = a := by
  revert h1 h2
  bits3 a b c

theorem r226_noP (a b c : ZMod 2) (h1 : ¬ (a = 1 ∧ b = 1)) (h2 : ¬ (b = 1 ∧ c = 1)) :
    ruleOfNumber 226 a b c = c := by
  revert h1 h2
  bits3 a b c

/-- Rule 184 on a word without two adjacent zeros copies the right neighbour; rule 226 copies the left one. -/
theorem r184_noQ (a b c : ZMod 2) (h1 : ¬ (a = 0 ∧ b = 0)) (h2 : ¬ (b = 0 ∧ c = 0)) :
    ruleOfNumber 184 a b c = c := by
  revert h1 h2
  bits3 a b c

theorem r226_noQ (a b c : ZMod 2) (h1 : ¬ (a = 0 ∧ b = 0)) (h2 : ¬ (b = 0 ∧ c = 0)) :
    ruleOfNumber 226 a b c = a := by
  revert h1 h2
  bits3 a b c

/-- Rules 43 and 142 at a cell that is not isolated, and at a cell that is not interior. -/
theorem r43_noIso (a b c : ZMod 2) (h : ¬ (b ≠ a ∧ b ≠ c)) : ruleOfNumber 43 a b c = a + 1 := by
  revert h
  bits3 a b c

theorem r43_noInt (a b c : ZMod 2) (h : ¬ (b = a ∧ b = c)) : ruleOfNumber 43 a b c = c := by
  revert h
  bits3 a b c

theorem r142_noIso (a b c : ZMod 2) (h : ¬ (b ≠ a ∧ b ≠ c)) : ruleOfNumber 142 a b c = c := by
  revert h
  bits3 a b c

theorem r142_noInt (a b c : ZMod 2) (h : ¬ (b = a ∧ b = c)) : ruleOfNumber 142 a b c = a + 1 := by
  revert h
  bits3 a b c

/-! ### Cells -/

/-- On a ring of at least two cells, `1 ≠ 0`. -/
theorem cell_one_ne_zero (n : ℕ) (hn : 2 ≤ n) : (1 : ZMod n) ≠ 0 := by
  intro h
  have h' : ((1 : ℕ) : ZMod n) = 0 := by exact_mod_cast h
  rw [ZMod.natCast_eq_zero_iff] at h'
  have := Nat.le_of_dvd (by norm_num) h'
  omega

end RingSize.Rule43_142

end
