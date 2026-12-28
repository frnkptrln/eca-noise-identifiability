import Std.Tactic

namespace ECA.Mirror

abbrev Rule := Fin 256
abbrev Row := Int → Bool

def localOutput (rule : Rule) (left center right : Bool) : Bool :=
  rule.val.testBit (4 * left.toNat + 2 * center.toNat + right.toNat)

/-- Reflection swaps neighborhood bits 1↔4 and 3↔6. -/
def mirror (rule : Rule) : Rule := Fin.ofNat 256
  ((rule.val &&& 165) ||| ((rule.val &&& 10) <<< 3) ||| ((rule.val &&& 80) >>> 3))

set_option maxRecDepth 8192 in
theorem mirror_local : ∀ (rule : Rule) (left center right : Bool),
    localOutput (mirror rule) left center right = localOutput rule right center left := by
  decide

set_option maxRecDepth 8192 in
theorem mirror_involutive : ∀ rule : Rule, mirror (mirror rule) = rule := by decide

def step (rule : Rule) (row : Row) : Row :=
  fun x => localOutput rule (row (x - 1)) (row x) (row (x + 1))

def evolve (rule : Rule) (row : Row) : Nat → Row
  | 0 => row
  | n + 1 => step rule (evolve rule row n)

def reflectRow (row : Row) : Row := fun x => row (-x)

theorem evolve_reflected (rule : Rule) (row : Row) (t : Nat) (x : Int) :
    evolve (mirror rule) (reflectRow row) t x = evolve rule row t (-x) := by
  induction t generalizing x with
  | zero => rfl
  | succ t ih =>
    simp only [evolve, step, ih, mirror_local]
    rw [show -(x + 1) = -x - 1 by omega, show -(x - 1) = -x + 1 by omega]

def twoSeeds (distance : Nat) : Row := fun x => decide (x = 0 ∨ x = (distance : Int))

def observe (rule : Rule) (t distance : Nat) : Bool :=
  evolve rule (twoSeeds distance) t 0

/-- The leftmost coordinate of a finite cone is shifted to a natural index. -/
def pointCone (rule : Rule) (distance offset : Nat) : Nat → Nat → Bool
  | 0, index => decide (index = offset ∨ index = offset + distance)
  | t + 1, index => localOutput rule
      (pointCone rule distance offset t index)
      (pointCone rule distance offset t (index + 1))
      (pointCone rule distance offset t (index + 2))

theorem pointCone_sound (rule : Rule) (distance offset t index : Nat) :
    pointCone rule distance offset t index =
      evolve rule (twoSeeds distance) t ((index : Int) + (t : Int) - (offset : Int)) := by
  induction t generalizing index with
  | zero =>
    by_cases atSeed : index = offset ∨ index = offset + distance
    · have atPosition : ((index : Int) - (offset : Int)) = 0 ∨
          (index : Int) - (offset : Int) = (distance : Int) := by omega
      simp [pointCone, evolve, twoSeeds, atSeed, atPosition]
    · have offSeed : ¬ (((index : Int) - (offset : Int)) = 0 ∨
          (index : Int) - (offset : Int) = (distance : Int)) := by omega
      simp [pointCone, evolve, twoSeeds, atSeed, offSeed]
  | succ t ih =>
    simp only [pointCone, evolve, step, ih]
    congr 2 <;> omega

def coneObserve (rule : Rule) (t distance : Nat) : Bool := pointCone rule distance t t 0

theorem coneObserve_sound (rule : Rule) (t distance : Nat) :
    coneObserve rule t distance = observe rule t distance := by
  unfold coneObserve observe
  rw [pointCone_sound]
  simp

def separates (rule : Rule) (t distance : Nat) : Bool :=
  decide (coneObserve rule t distance ≠ coneObserve (mirror rule) t distance)

theorem separates_sound {rule : Rule} {t distance : Nat} (h : separates rule t distance = true) :
    observe rule t distance ≠ observe (mirror rule) t distance := by
  simpa only [coneObserve_sound] using (of_decide_eq_true h :
    coneObserve rule t distance ≠ coneObserve (mirror rule) t distance)

inductive ProbeClass where
  | symmetric
  | time1_distance1
  | time2_distance1
  | time2_distance2
  | time3_distance3
  | exceptional
  deriving DecidableEq

def classify (rule : Rule) : ProbeClass :=
  if mirror rule = rule then .symmetric
  else if separates rule 1 1 then .time1_distance1
  else if separates rule 2 1 then .time2_distance1
  else if separates rule 2 2 then .time2_distance2
  else if separates rule 3 3 then .time3_distance3
  else .exceptional

/-- Count each unordered reflection pair once, using its smaller rule number. -/
def representatives (probe : ProbeClass) : List Rule :=
  (List.finRange 256).filter fun r => decide (r.val < (mirror r).val ∧ classify r = probe)

def exception (rule : Rule) : Bool :=
  [206, 207, 238, 239].contains (min rule.val (mirror rule).val)

def blackAbsorbing (rule : Rule) : Bool := (rule.val &&& 204) == 204

section FiniteClassification
set_option maxHeartbeats 15000000
set_option maxRecDepth 8192

theorem symmetric_count :
    ((List.finRange 256).filter fun r => decide (mirror r = r)).length = 64 := by decide

theorem mirror_pair_counts : (representatives .time1_distance1).length = 64 ∧
    (representatives .time2_distance1).length = 16 ∧
    (representatives .time2_distance2).length = 8 ∧
    (representatives .time3_distance3).length = 4 := by
  decide

theorem final_probe_pairs_exact :
    (representatives .time3_distance3).map (fun r => (r.val, (mirror r).val)) =
      [(2, 16), (38, 52), (130, 144), (202, 216)] := by
  decide

theorem exceptional_pairs_exact :
    (representatives .exceptional).map (fun r => (r.val, (mirror r).val)) =
      [(206, 220), (207, 221), (238, 252), (239, 253)] := by
  decide

theorem exceptional_class_exact : ∀ rule : Rule,
    classify rule = .exceptional ↔ exception rule = true := by decide

theorem finite_upper_certificate : ∀ rule : Rule,
    rule = mirror rule ∨ exception rule = true ∨
      separates rule 1 1 = true ∨ separates rule 2 1 = true ∨
      separates rule 2 2 = true ∨ separates rule 3 3 = true := by decide

theorem exceptional_absorbing : ∀ rule : Rule, exception rule = true →
    blackAbsorbing rule = true ∧ blackAbsorbing (mirror rule) = true := by decide

theorem absorbing_local : ∀ (rule : Rule) (left right : Bool), blackAbsorbing rule = true →
    localOutput rule left true right = true := by decide

end FiniteClassification

/-- The center stays black even if the two incoming neighbor sequences are arbitrary. -/
theorem black_persists_with_arbitrary_neighbors (rule : Rule) (left center right : Nat → Bool)
    (absorbs : blackAbsorbing rule = true) (seed : center 0 = true)
    (updates : ∀ t, center (t + 1) = localOutput rule (left t) (center t) (right t))
    (t : Nat) : center t = true := by
  induction t with
  | zero => exact seed
  | succ t ih => rw [updates, ih, absorbing_local _ _ _ absorbs]

theorem black_persists (rule : Rule) (row : Row) (x : Int)
    (absorbs : blackAbsorbing rule = true) (seed : row x = true) (t : Nat) :
    evolve rule row t x = true :=
  black_persists_with_arbitrary_neighbors rule
    (fun s => evolve rule row s (x - 1)) (fun s => evolve rule row s x)
    (fun s => evolve rule row s (x + 1)) absorbs seed (fun _ => rfl) t

theorem exceptional_observations_always_one (rule : Rule) (h : exception rule = true)
    (t distance : Nat) : observe rule t distance = true ∧ observe (mirror rule) t distance = true := by
  obtain ⟨left, right⟩ := exceptional_absorbing rule h
  have seed : twoSeeds distance 0 = true := by simp [twoSeeds]
  exact ⟨black_persists rule _ _ left seed t, black_persists (mirror rule) _ _ right seed t⟩

theorem mirror_dichotomy (rule : Rule) : rule = mirror rule ∨ exception rule = true ∨
    ∃ t d : Nat, 1 ≤ t ∧ t ≤ 3 ∧ 1 ≤ d ∧ d ≤ 3 ∧
      observe rule t d ≠ observe (mirror rule) t d := by
  rcases finite_upper_certificate rule with same | sticky | h1 | h21 | h22 | h33
  · exact Or.inl same
  · exact Or.inr (Or.inl sticky)
  · exact Or.inr (Or.inr ⟨1, 1, by decide, by decide, by decide, by decide, separates_sound h1⟩)
  · exact Or.inr (Or.inr ⟨2, 1, by decide, by decide, by decide, by decide, separates_sound h21⟩)
  · exact Or.inr (Or.inr ⟨2, 2, by decide, by decide, by decide, by decide, separates_sound h22⟩)
  · exact Or.inr (Or.inr ⟨3, 3, by decide, by decide, by decide, by decide, separates_sound h33⟩)

end ECA.Mirror
