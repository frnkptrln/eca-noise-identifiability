import AnchoredCensus
import AnchoredInvariants

namespace ECA.Anchored

open ECA.Mirror (Rule Row evolve blackAbsorbing black_persists)
open Invariants (agree_1_51 agree_156_157 agree_178_179 agree_198_199)

def SameAllTime (r s : Rule) : Prop :=
  ∀ row : Row, row 0 = true → ∀ t : Nat, evolve r row t 0 = evolve s row t 0

/-- Each generator has the all-time behavior of its class representative at a black anchor. -/
theorem agrees_with_representative (r : Rule) (row : Row) (black : row 0 = true) (t : Nat) :
    evolve r row t 0 = evolve (classRepresentative r) row t 0 := by
  by_cases fixed : blackAbsorbing r = true
  · have persistent : blackAbsorbing 204 = true := by decide
    simp only [classRepresentative, fixed, ↓reduceIte]
    exact (black_persists r row 0 fixed black t).trans
      (black_persists 204 row 0 persistent black t).symm
  · simp only [classRepresentative, fixed, Bool.false_eq_true, ↓reduceIte]
    by_cases h : r = 51
    · subst r
      simpa using (agree_1_51 row 0 black t).symm
    · simp only [h, ↓reduceIte]
      by_cases h : r = 157
      · subst r
        simpa using (agree_156_157 row 0 black t).symm
      · simp only [h, ↓reduceIte]
        by_cases h : r = 179
        · subst r
          simpa using (agree_178_179 row 0 black t).symm
        · simp only [h, ↓reduceIte]
          by_cases h : r = 199
          · subst r
            simpa using (agree_198_199 row 0 black t).symm
          · simp only [h, ↓reduceIte]

/-- Equality under every black-anchored intervention, for unbounded time, is
    exactly equality in the 237-element finite classification. -/
theorem same_all_time_iff_representative (r s : Rule) :
    SameAllTime r s ↔ classRepresentative r = classRepresentative s := by
  constructor
  · intro equality
    exact (same_through_three_iff_representative r s).mp
      (fun row h t _ => equality row h t)
  · intro same row black t
    rw [agrees_with_representative r row black t, agrees_with_representative s row black t, same]

theorem same_all_time_iff_four_extra_fingerprint (r s : Rule) :
    SameAllTime r s ↔ fingerprint 3 4 r = fingerprint 3 4 s :=
  (same_all_time_iff_representative r s).trans (fingerprint4_iff_representative r s).symm

end ECA.Anchored
