import Mirror

namespace ECA.AnchoredBudget
open ECA.Mirror (Rule Row evolve step localOutput)

private theorem mixed_pair_local (rule : Rule) (allowed : rule = 76 ∨ rule = 77) :
    ∀ outsideLeft a b outsideRight : Bool, a ≠ b →
      localOutput rule outsideLeft a b = a ∧ localOutput rule a b outsideRight = b := by
  rcases allowed with rfl | rfl <;> decide

/-- Unlike adjacent cells are fixed under either rule, whatever their exterior. -/
theorem mixed_pair_persists (rule : Rule) (allowed : rule = 76 ∨ rule = 77)
    (row : Row) (x : Int) (different : row x ≠ row (x + 1)) (t : Nat) :
    evolve rule row t x = row x ∧ evolve rule row t (x + 1) = row (x + 1) := by
  induction t with
  | zero => exact ⟨rfl, rfl⟩
  | succ t ih =>
    simp only [evolve, step]
    rw [show x + 1 - 1 = x by omega, ih.1, ih.2]
    exact mixed_pair_local rule allowed _ _ _ _ different

private theorem evolve_after_step (rule : Rule) (row : Row) (t : Nat) :
    evolve rule row (t + 1) = evolve rule (step rule row) t := by
  induction t with
  | zero => rfl
  | succ t ih =>
    change step rule (evolve rule row (t + 1)) = step rule (evolve rule (step rule row) t)
    rw [ih]

private theorem triple_black_dies (rule : Rule) (allowed : rule = 76 ∨ rule = 77) :
    localOutput rule true true true = false := by
  rcases allowed with rfl | rfl <;> decide

private theorem neighbor_white_survives (rule : Rule) (allowed : rule = 76 ∨ rule = 77) :
    localOutput rule false true true = true ∧ localOutput rule true true false = true := by
  rcases allowed with rfl | rfl <;> decide

def aNearbyWhite (row : Row) : Prop :=
  row (-2) = false ∨ row (-1) = false ∨ row 1 = false ∨ row 2 = false

private def responseWithWhite (row : Row) : Nat → Bool
  | 0 => true
  | _ + 1 => !(row (-1) && row 1)

private theorem response_of_nearby_white (rule : Rule) (allowed : rule = 76 ∨ rule = 77)
    (row : Row) (anchored : row 0 = true) (white : aNearbyWhite row) (t : Nat) :
    evolve rule row t 0 = responseWithWhite row t := by
  cases t with
  | zero => exact anchored
  | succ t =>
    change evolve rule row (t + 1) 0 = !(row (-1) && row 1)
    by_cases leftWhite : row (-1) = false
    · have mixed : row (-1) ≠ row ((-1 : Int) + 1) := by simp [leftWhite, anchored]
      have fixed := (mixed_pair_persists rule allowed row (-1) mixed (t + 1)).2
      simpa [leftWhite, anchored] using fixed
    · have leftBlack : row (-1) = true := by simpa using leftWhite
      by_cases rightWhite : row 1 = false
      · have mixed : row 0 ≠ row ((0 : Int) + 1) := by simp [rightWhite, anchored]
        have fixed := (mixed_pair_persists rule allowed row 0 mixed (t + 1)).1
        simpa [rightWhite, anchored] using fixed
      · have rightBlack : row 1 = true := by simpa using rightWhite
        have center : step rule row 0 = false := by
          change localOutput rule (row (-1)) (row 0) (row 1) = false
          rw [leftBlack, anchored, rightBlack]
          exact triple_black_dies rule allowed
        rw [evolve_after_step, leftBlack, rightBlack]
        rcases white with farLeft | nearLeft | nearRight | farRight
        · have leftSurvives : step rule row (-1) = true := by
            change localOutput rule (row (-2)) (row (-1)) (row 0) = true
            rw [farLeft, leftBlack, anchored]
            exact (neighbor_white_survives rule allowed).1
          have mixed : step rule row (-1) ≠ step rule row ((-1 : Int) + 1) := by
            simp [leftSurvives, center]
          have fixed := (mixed_pair_persists rule allowed (step rule row) (-1) mixed t).2
          simpa using fixed.trans center
        · contradiction
        · contradiction
        · have rightSurvives : step rule row 1 = true := by
            change localOutput rule (row 0) (row 1) (row 2) = true
            rw [anchored, rightBlack, farRight]
            exact (neighbor_white_survives rule allowed).2
          have mixed : step rule row 0 ≠ step rule row ((0 : Int) + 1) := by
            simp [rightSurvives, center]
          exact (mixed_pair_persists rule allowed (step rule row) 0 mixed t).1.trans center

theorem agreement_with_nearby_white (row : Row) (anchored : row 0 = true)
    (white : aNearbyWhite row) (t : Nat) : evolve 76 row t 0 = evolve 77 row t 0 :=
  (response_of_nearby_white 76 (Or.inl rfl) row anchored white t).trans
    (response_of_nearby_white 77 (Or.inr rfl) row anchored white t).symm

def nearbyBlackCount (row : Row) : Nat :=
  [row (-2), row (-1), row 1, row 2].countP id

private theorem count_gives_white : ∀ a b c d : Bool, [a, b, c, d].countP id ≤ 3 →
    a = false ∨ b = false ∨ c = false ∨ d = false := by decide

theorem agreement_at_most_three_nearby (row : Row) (anchored : row 0 = true)
    (budget : nearbyBlackCount row ≤ 3) (t : Nat) : evolve 76 row t 0 = evolve 77 row t 0 :=
  agreement_with_nearby_white row anchored (count_gives_white _ _ _ _ budget) t

/-- If the initial radius-two cone is all black, both rules erase the central
    triple. At the second tick only rule 77 gives birth at its middle. -/
theorem separation_on_five_black (row : Row) (farLeft : row (-2) = true)
    (left : row (-1) = true) (center : row 0 = true) (right : row 1 = true)
    (farRight : row 2 = true) : evolve 76 row 2 0 = false ∧ evolve 77 row 2 0 = true := by
  have zeroTriple (rule : Rule) (allowed : rule = 76 ∨ rule = 77) :
      step rule row (-1) = false ∧ step rule row 0 = false ∧ step rule row 1 = false := by
    change localOutput rule (row (-2)) (row (-1)) (row 0) = false ∧
      localOutput rule (row (-1)) (row 0) (row 1) = false ∧
      localOutput rule (row 0) (row 1) (row 2) = false
    rw [farLeft, left, center, right, farRight]
    exact ⟨triple_black_dies rule allowed, triple_black_dies rule allowed, triple_black_dies rule allowed⟩
  have here76 := zeroTriple 76 (Or.inl rfl)
  have here77 := zeroTriple 77 (Or.inr rfl)
  change localOutput 76 (step 76 row (-1)) (step 76 row 0) (step 76 row 1) = false ∧
    localOutput 77 (step 77 row (-1)) (step 77 row 0) (step 77 row 1) = true
  rw [here76.1, here76.2.1, here76.2.2, here77.1, here77.2.1, here77.2.2]
  decide

def fiveBlackSeed : Row := fun x => decide (-2 ≤ x ∧ x ≤ 2)

theorem five_black_seed_sharp :
    evolve 76 fiveBlackSeed 2 0 = false ∧ evolve 77 fiveBlackSeed 2 0 = true :=
  separation_on_five_black fiveBlackSeed (by decide) (by decide) (by decide) (by decide) (by decide)

end ECA.AnchoredBudget
