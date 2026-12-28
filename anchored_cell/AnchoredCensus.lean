import Mirror

namespace ECA.Anchored
open ECA.Mirror (Rule Row evolve step localOutput blackAbsorbing)

abbrev Probe := Nat × Nat

/-- Bit zero is the leftmost initial site of the finite cone. -/
def packedCone (rule : Rule) (pattern : Nat) : Nat → Nat → Bool
  | 0, index => pattern.testBit index
  | t + 1, index => localOutput rule
    (packedCone rule pattern t index)
    (packedCone rule pattern t (index + 1))
    (packedCone rule pattern t (index + 2))

def rowFromBits (left : Int) (pattern : Nat) : Row :=
  fun x => if left ≤ x then pattern.testBit (x - left).toNat else false

theorem packedCone_sound (rule : Rule) (pattern : Nat) (left : Int) (t index : Nat) :
    packedCone rule pattern t index =
      evolve rule (rowFromBits left pattern) t (left + (index : Int) + (t : Int)) := by
  induction t generalizing index with
  | zero =>
    have nonnegative : left ≤ left + (index : Int) := by omega
    have idx : (left + (index : Int) - left).toNat = index := by omega
    simp [packedCone, evolve, rowFromBits, nonnegative, idx]
  | succ t ih =>
    simp only [packedCone, evolve, step, ih]
    congr 2 <;> omega

def probeOutput (rule : Rule) (p : Probe) : Bool := packedCone rule p.2 p.1 0

def probeRow (p : Probe) : Row := rowFromBits (-(p.1 : Int)) p.2

theorem probeOutput_sound (rule : Rule) (p : Probe) :
    probeOutput rule p = evolve rule (probeRow p) p.1 0 := by
  unfold probeOutput probeRow
  rw [packedCone_sound rule p.2 (-(p.1 : Int)) p.1 0]
  congr 1
  omega

/-- Count the black cells off the center in the `2*t+1`-site cone. -/
def extraOnes (t pattern : Nat) : Nat :=
  (List.range (2 * t)).countP (fun i => pattern.testBit (if i < t then i else i + 1))

def allowed (maxExtra : Nat) (p : Probe) : Bool :=
  p.2.testBit p.1 && decide (extraOnes p.1 p.2 ≤ maxExtra)

def probes (maxTime maxExtra : Nat) : List Probe :=
  (List.range maxTime).flatMap fun n =>
    let t := n + 1
    ((List.range (2 ^ (2 * t + 1))).map (fun p => (t, p))).filter (allowed maxExtra)

def fingerprint (maxTime maxExtra : Nat) (rule : Rule) : List Bool :=
  (probes maxTime maxExtra).map (probeOutput rule)

def fingerprintCount (maxTime maxExtra : Nat) : Nat :=
  ((List.finRange 256).map (fingerprint maxTime maxExtra)).eraseDups.length

/-- Representatives of the finite partition at three ticks. -/
def classRepresentative (rule : Rule) : Rule :=
  if blackAbsorbing rule then 204
  else if rule = 51 then 1
  else if rule = 157 then 156
  else if rule = 179 then 178
  else if rule = 199 then 198
  else rule

def representativeRules : List Rule :=
  (List.finRange 256).filter fun r => decide (classRepresentative r = r)

private def changedRules : List Rule :=
  (List.finRange 256).filter fun r => decide (classRepresentative r ≠ r)

section FiniteCensus
set_option maxRecDepth 16384
set_option maxHeartbeats 30000000

theorem counts_by_time : fingerprintCount 1 6 = 16 ∧
    fingerprintCount 2 6 = 199 ∧ fingerprintCount 3 6 = 237 := by decide

theorem counts_by_budget : fingerprintCount 3 0 = 8 ∧ fingerprintCount 3 1 = 162 ∧
    fingerprintCount 3 2 = 234 ∧ fingerprintCount 3 3 = 236 ∧
    fingerprintCount 3 4 = 237 := by decide

theorem representative_count : representativeRules.length = 237 := by decide

theorem initially_black_absorbing_rules :
    (((List.finRange 256).filter blackAbsorbing).map Fin.val) =
      [204, 205, 206, 207, 220, 221, 222, 223, 236, 237, 238, 239, 252, 253, 254, 255] := by
  decide

theorem representative_idempotent : ∀ r : Rule,
    classRepresentative (classRepresentative r) = classRepresentative r := by decide

private theorem changed_keys_checked :
    changedRules.all (fun r => decide (fingerprint 3 6 r = fingerprint 3 6 (classRepresentative r))) = true := by
  decide

private theorem representative_probes_nodup :
    (representativeRules.map (fingerprint 3 4)).Nodup := by decide

end FiniteCensus

private theorem representative_mem (r : Rule) : classRepresentative r ∈ representativeRules := by
  apply List.mem_filter.mpr
  exact ⟨List.mem_finRange _, decide_eq_true (representative_idempotent r)⟩

theorem fingerprint6_of_representative (r : Rule) :
    fingerprint 3 6 r = fingerprint 3 6 (classRepresentative r) := by
  by_cases same : classRepresentative r = r
  · rw [same]
  · have changed : r ∈ changedRules := List.mem_filter.mpr ⟨List.mem_finRange _, decide_eq_true same⟩
    exact of_decide_eq_true (List.all_eq_true.mp changed_keys_checked r changed)

theorem fingerprint_eq_iff (depth budget : Nat) (r s : Rule) :
    fingerprint depth budget r = fingerprint depth budget s ↔
      ∀ p ∈ probes depth budget, probeOutput r p = probeOutput s p :=
  List.map_inj_left

theorem probes_budget_mono {depth smaller larger : Nat} (order : smaller ≤ larger) {p : Probe}
    (inside : p ∈ probes depth smaller) : p ∈ probes depth larger := by
  obtain ⟨n, hn, atTime⟩ := List.mem_flatMap.mp inside
  obtain ⟨atWidth, okay⟩ := List.mem_filter.mp atTime
  apply List.mem_flatMap.mpr
  refine ⟨n, hn, List.mem_filter.mpr ⟨atWidth, ?_⟩⟩
  simp only [allowed, Bool.and_eq_true, decide_eq_true_eq] at okay ⊢
  exact ⟨okay.1, Nat.le_trans okay.2 order⟩

theorem fingerprint4_of_representative (r : Rule) :
    fingerprint 3 4 r = fingerprint 3 4 (classRepresentative r) := by
  apply (fingerprint_eq_iff 3 4 r (classRepresentative r)).mpr
  intro p hp
  exact (fingerprint_eq_iff 3 6 r (classRepresentative r)).mp (fingerprint6_of_representative r)
    p (probes_budget_mono (by decide) hp)

theorem fingerprint4_iff_representative (r s : Rule) :
    fingerprint 3 4 r = fingerprint 3 4 s ↔ classRepresentative r = classRepresentative s := by
  rw [fingerprint4_of_representative r, fingerprint4_of_representative s]
  constructor
  · intro equality
    obtain ⟨i, hi, hri⟩ := List.getElem_of_mem (representative_mem r)
    obtain ⟨j, hj, hsj⟩ := List.getElem_of_mem (representative_mem s)
    have indices : i = j := representative_probes_nodup.eq_of_getElem_eq
      (by simpa using hi) (by simpa using hj) (by simpa only [List.getElem_map, hri, hsj] using equality)
    subst j
    exact hri.symm.trans hsj
  · intro equality
    rw [equality]

theorem fingerprint6_iff_representative (r s : Rule) :
    fingerprint 3 6 r = fingerprint 3 6 s ↔ classRepresentative r = classRepresentative s := by
  constructor
  · intro same
    apply (fingerprint4_iff_representative r s).mp
    apply (fingerprint_eq_iff 3 4 r s).mpr
    intro p hp
    exact (fingerprint_eq_iff 3 6 r s).mp same p (probes_budget_mono (by decide) hp)
  · intro same
    rw [fingerprint6_of_representative r, fingerprint6_of_representative s, same]

private theorem agrees_in_cone (rule : Rule) (a b : Row) (t : Nat) (x : Int)
    (same : ∀ j : Int, x - (t : Int) ≤ j → j ≤ x + (t : Int) → a j = b j) :
    evolve rule a t x = evolve rule b t x := by
  induction t generalizing x with
  | zero => exact same x (by omega) (by omega)
  | succ t ih =>
    have left := ih (x - 1) (fun j lo hi => same j (by omega) (by omega))
    have center := ih x (fun j lo hi => same j (by omega) (by omega))
    have right := ih (x + 1) (fun j lo hi => same j (by omega) (by omega))
    simp only [evolve, step, left, center, right]

private def boolWindow (t : Nat) (row : Row) : List Bool :=
  (List.range (2 * t + 1)).map fun i : Nat => row ((i : Int) - (t : Int))

def encodeRow (t : Nat) (row : Row) : Nat := (BitVec.ofBoolListLE (boolWindow t row)).toNat

private theorem encodeRow_bound (t : Nat) (row : Row) : encodeRow t row < 2 ^ (2 * t + 1) := by
  simpa [encodeRow, boolWindow] using (BitVec.ofBoolListLE (boolWindow t row)).isLt

private theorem encodeRow_bit (t : Nat) (row : Row) (i : Nat) (inside : i < 2 * t + 1) :
    (encodeRow t row).testBit i = row ((i : Int) - (t : Int)) := by
  have index : i < (boolWindow t row).length := by simpa [boolWindow] using inside
  unfold encodeRow
  rw [BitVec.testBit_toNat, BitVec.getLsbD_ofBoolListLE, List.getD_eq_getElem?_getD,
    List.getElem?_eq_getElem index]
  simp [boolWindow]

/-- Every actual cone is represented by its encoded finite pattern. -/
theorem probeOutput_of_row (rule : Rule) (t : Nat) (row : Row) :
    probeOutput rule (t, encodeRow t row) = evolve rule row t 0 := by
  rw [probeOutput_sound]
  apply agrees_in_cone
  intro j lo hi
  have left : -(t : Int) ≤ j := by omega
  have index : (j - -(t : Int)).toNat < 2 * t + 1 := by omega
  change (if -(t : Int) ≤ j then (encodeRow t row).testBit (j - -(t : Int)).toNat else false) = row j
  rw [ite_eq_left left, encodeRow_bit t row _ index]
  congr 1
  omega

private theorem valid_probe_row (maxTime maxExtra : Nat) (p : Probe) (inside : p ∈ probes maxTime maxExtra) :
    p.1 ≤ maxTime ∧ probeRow p 0 = true := by
  obtain ⟨n, hn, phase⟩ := List.mem_flatMap.mp inside
  obtain ⟨inRange, accepted⟩ := List.mem_filter.mp phase
  obtain ⟨pattern, _, rfl⟩ := List.mem_map.mp inRange
  have upper := List.mem_range.mp hn
  have anchored := (Bool.and_eq_true _ _).mp accepted |>.1
  refine ⟨by omega, ?_⟩
  change (if -((n + 1 : Nat) : Int) ≤ 0 then
    pattern.testBit (0 - -((n + 1 : Nat) : Int)).toNat else false) = true
  rw [ite_eq_left (by omega)]
  simpa using anchored

private theorem encoded_probe_present (maxTime t : Nat) (row : Row) (anchored : row 0 = true)
    (nonzero : 1 ≤ t) (within : t ≤ maxTime) (depth : maxTime ≤ 3) :
    (t, encodeRow t row) ∈ probes maxTime 6 := by
  apply List.mem_flatMap.mpr
  refine ⟨t - 1, List.mem_range.mpr (by omega), ?_⟩
  rw [show t - 1 + 1 = t by omega]
  apply List.mem_filter.mpr
  refine ⟨List.mem_map.mpr ⟨encodeRow t row, List.mem_range.mpr (encodeRow_bound t row), rfl⟩, ?_⟩
  have center : (encodeRow t row).testBit t = true := by
    simpa using (encodeRow_bit t row t (by omega)).trans (by simpa using anchored)
  have extras : extraOnes t (encodeRow t row) ≤ 6 := by
    have count := List.countP_le_length (l := List.range (2 * t))
      (p := fun i => (encodeRow t row).testBit (if i < t then i else i + 1))
    simp only [List.length_range] at count
    unfold extraOnes
    omega
  simp [allowed, center, extras]

def SameThrough (maxTime : Nat) (r s : Rule) : Prop :=
  ∀ row : Row, row 0 = true → ∀ t : Nat, t ≤ maxTime → evolve r row t 0 = evolve s row t 0

/-- Six extras cover all patterns for horizons at most three. -/
theorem unrestricted_fingerprint_exact (maxTime : Nat) (depth : maxTime ≤ 3) (r s : Rule) :
    fingerprint maxTime 6 r = fingerprint maxTime 6 s ↔ SameThrough maxTime r s := by
  rw [fingerprint_eq_iff]
  constructor
  · intro equality row anchored t within
    by_cases timeZero : t = 0
    · subst t
      rfl
    · have h := equality (t, encodeRow t row)
        (encoded_probe_present maxTime t row anchored (by omega) within depth)
      simpa only [probeOutput_of_row] using h
  · intro equality p inside
    obtain ⟨bound, anchored⟩ := valid_probe_row maxTime 6 p inside
    simpa only [probeOutput_sound] using equality (probeRow p) anchored p.1 bound

theorem same_through_three_iff_representative (r s : Rule) :
    SameThrough 3 r s ↔ classRepresentative r = classRepresentative s :=
  (unrestricted_fingerprint_exact 3 (by decide) r s).symm.trans (fingerprint6_iff_representative r s)

theorem four_extra_separating_probe (r s : Rule) (different : classRepresentative r ≠ classRepresentative s) :
    ∃ p ∈ probes 3 4, probeRow p 0 = true ∧
      evolve r (probeRow p) p.1 0 ≠ evolve s (probeRow p) p.1 0 := by
  classical
  by_cases found : ∃ p ∈ probes 3 4, probeOutput r p ≠ probeOutput s p
  · obtain ⟨p, present, separate⟩ := found
    refine ⟨p, present, (valid_probe_row 3 4 p present).2, ?_⟩
    simpa only [probeOutput_sound] using separate
  · exfalso
    apply different
    apply (fingerprint4_iff_representative r s).mp
    apply (fingerprint_eq_iff 3 4 r s).mpr
    intro p hp
    by_cases same : probeOutput r p = probeOutput s p
    · exact same
    · exact False.elim (found ⟨p, hp, same⟩)

theorem two_ticks_do_not_separate_0_2 : SameThrough 2 0 2 :=
  (unrestricted_fingerprint_exact 2 (by decide) 0 2).mp (by decide)

/-- Pattern `0001001` at sites -3 through 3. -/
theorem three_ticks_separate_0_2 :
    evolve 0 (probeRow (3, 72)) 3 0 = false ∧ evolve 2 (probeRow (3, 72)) 3 0 = true := by
  have observed : probeOutput 0 (3, 72) = false ∧ probeOutput 2 (3, 72) = true := by decide
  simpa only [probeOutput_sound] using observed

/-- Pattern `11111` at sites -2 through 2 uses four extra black cells. -/
theorem four_extras_separate_76_77 :
    evolve 76 (probeRow (2, 31)) 2 0 = false ∧ evolve 77 (probeRow (2, 31)) 2 0 = true := by
  have observed : probeOutput 76 (2, 31) = false ∧ probeOutput 77 (2, 31) = true := by decide
  simpa only [probeOutput_sound] using observed

end ECA.Anchored
