import StripCertificate

namespace Rule30.Doublet
open Rule30.Strip

/-- The state at time `t` consists of the six cells right of the observed column. -/
structure Run where
  center : Nat → Bool
  exterior : Nat → Bool
  state : Nat → State
  step (t : Nat) : state (t+1) = transition (center t) (exterior t) (state t)

def nextColumn (r : Run) (t : Nat) : Bool := readSite (r.state t) 1

def anchor (start q k : Nat) := start + k * (q+2)

theorem anchor_succ (start q k : Nat) : anchor start q (k+1) = anchor start q k + (q+2) := by
  simp [anchor, Nat.succ_mul, Nat.add_assoc]

/-- At each aligned block start the input is `q` zeroes followed by two ones. -/
def Doublets (center : Nat → Bool) (start q : Nat) : Prop := ∀ k : Nat,
  (∀ d : Nat, d < q → center (anchor start q k + d) = false) ∧
  center (anchor start q k + q) = true ∧ center (anchor start q k + q + 1) = true

def PairPeriodic (c right : Nat → Bool) : Prop := ∃ T P : Nat, 0 < P ∧ ∀ t : Nat, T ≤ t →
  c (t+P) = c t ∧ right (t+P) = right t

private theorem zeros (r : Run) (a n : Nat) {s : StateSet} (initial : r.state a ∈ s)
    (hz : ∀ i, i < n → r.center (a+i) = false) : r.state (a+n) ∈ zeroRun n s := by
  induction n with
  | zero => exact initial
  | succ n ih =>
    change r.state ((a+n)+1) ∈ image false (zeroRun n s)
    rw [r.step, hz n (by omega)]
    exact transition_mem_image (ih (fun i hi => hz i (by omega)))

private theorem one_block (r : Run) (start q k : Nat) (long : 9 ≤ q)
    (word : Doublets r.center start q) {s g t : StateSet} (cert : Certificate s g t)
    (initial : r.state (anchor start q k) ∈ s) : r.state (anchor start q (k+1)) ∈ t := by
  obtain ⟨hz, h1, h2⟩ := word k
  have z := zeros r _ q initial hz
  have first : r.state (anchor start q k + q + 1) ∈ image true (zeroRun q s) := by
    rw [r.step, h1]; exact transition_mem_image z
  have both : r.state (anchor start q k + q + 1 + 1) ∈ twoOnes (zeroRun q s) := by
    rw [r.step, h2]; exact transition_mem_image first
  rw [anchor_succ, show anchor start q k + (q+2) = anchor start q k + q + 1 + 1 by omega]
  exact zero_run_then_two_ones cert q long both

private theorem anchored (r : Run) (start q : Nat) (long : 9 ≤ q)
    (word : Doublets r.center start q) (k : Nat) : r.state (anchor start q (k+2)) ∈ B := by
  induction k with
  | zero =>
    have h := one_block r start q 0 long word certificate_U (all_mem_U _)
    exact one_block r start q 1 long word certificate_A h
  | succ k ih => exact one_block r start q (k+2) long word certificate_B ih

private theorem high_step : ∀ (s : State) (l b : Bool), readSite s 1 = true →
    readSite (transition l b s) 1 = !l := by decide

private theorem high_prefix (r : Run) (a q : Nat) (high : nextColumn r a = true)
    (hz : ∀ i : Nat, i < q → r.center (a+i) = false) (d : Nat) (hd : d ≤ q) :
    nextColumn r (a+d) = true := by
  induction d with
  | zero => exact high
  | succ d ih =>
    change readSite (r.state (a+(d+1))) 1 = true
    rw [Nat.add_succ, r.step, high_step _ _ _ (ih (by omega)), hz d (by omega)]; rfl

/-- At phase d of each block after synchronization, the right cell is zero
    exactly at the second one (phase `q+1`). -/
theorem phase_profile (r : Run) (start q : Nat) (long : 9 ≤ q) (word : Doublets r.center start q)
    (k d : Nat) (hd : d < q+2) :
    r.center (anchor start q (k+2) + d) = decide (q ≤ d) ∧
    nextColumn r (anchor start q (k+2) + d) = decide (d ≠ q+1) := by
  obtain ⟨hz, h1, h2⟩ := word (k+2)
  have high := B_forces_site_one _ (anchored r start q long word k)
  constructor
  · by_cases h : d < q
    · simp [hz d h, Nat.not_le.mpr h]
    · have h' : q ≤ d := by omega
      simp only [h', decide_true]
      rcases (show d = q ∨ d = q+1 by omega) with h | h
      · simpa only [h] using h1
      · simpa only [h, Nat.add_assoc] using h2
  · by_cases h : d ≤ q
    · have h' : d ≠ q+1 := by omega
      rw [show decide (d ≠ q+1) = true from decide_eq_true h']
      exact high_prefix r _ q high hz d h
    · have h' : d = q+1 := by omega
      subst d
      simp only [ne_eq, not_true_eq_false, decide_false]
      change readSite (r.state (anchor start q (k+2) + (q+1))) 1 = false
      rw [Nat.add_succ, r.step, high_step _ _ _ (high_prefix r _ q high hz q (by omega)), h1]; rfl

/-- Covers every phase of every sufficiently late time, with the same period `q+2`. -/
theorem pair_periodic (r : Run) (start q : Nat) (long : 9 ≤ q) (word : Doublets r.center start q) :
    PairPeriodic r.center (nextColumn r) := by
  refine ⟨anchor start q 2, q+2, by omega, ?_⟩
  intro t ht
  let n := t - anchor start q 2
  let k := n / (q+2)
  let d := n % (q+2)
  have hd : d < q+2 := Nat.mod_lt _ (by omega)
  have dec : k*(q+2) + d = n := by
    simpa [k, d, Nat.mul_comm] using Nat.div_add_mod n (q+2)
  have eq1 : t = anchor start q (k+2) + d := by
    calc
      t = anchor start q 2 + (k*(q+2)+d) := by rw [dec]; exact (Nat.add_sub_of_le ht).symm
      _ = _ := by simp only [anchor, Nat.add_mul]; omega
  have eq2 : t + (q+2) = anchor start q ((k+1)+2) + d := by
    change t + (q+2) = anchor start q ((k+2)+1) + d
    rw [anchor_succ, eq1]; omega
  rw [eq2, eq1]
  obtain ⟨c1, r1⟩ := phase_profile r start q long word k d hd
  obtain ⟨c2, r2⟩ := phase_profile r start q long word (k+1) d hd
  exact ⟨c2.trans c1.symm, r2.trans r1.symm⟩

/-- Ordinary binary notation, with the cell at spatial offset 1 first. -/
def pack (a b c d e f : Bool) : State := Fin.ofNat 64
    (32*a.toNat + 16*b.toNat + 8*c.toNat + 4*d.toNat + 2*e.toNat + f.toNat)

private theorem pack_first : ∀ a b c d e f : Bool, readSite (pack a b c d e f) 1 = a := by decide

def rule (a b c : Bool) := Bool.xor a (b || c)

set_option maxHeartbeats 1000000 in
private theorem pack_step : ∀ l a b c d e f r : Bool,
    pack (rule l a b) (rule a b c) (rule b c d) (rule c d e) (rule d e f) (rule e f r) =
    transition l r (pack a b c d e f) := by decide

/-- The Rule 30 local recurrence on integer space, with the left index as argument. -/
def Evolves (field : Nat → Int → Bool) : Prop := ∀ (t : Nat) (i : Int),
    field (t+1) (i+1) = rule (field t i) (field t (i+1)) (field t (i+2))

/-- For any space-time solution and any chosen base column, restrict to its right strip. -/
def restrictOrbit (field : Nat → Int → Bool) (x : Int) (evolves : Evolves field) : Run where
  center t := field t x
  exterior t := field t (x+7)
  state t := pack (field t (x+1)) (field t (x+2)) (field t (x+3))
    (field t (x+4)) (field t (x+5)) (field t (x+6))
  step t := by
    have h (i : Int) : field (t+1) (x+(i+1)) =
        rule (field t (x+i)) (field t (x+(i+1))) (field t (x+(i+2))) := by
      simpa only [Int.add_assoc] using evolves t (x+i)
    have h0 := h 0; have h1 := h 1; have h2 := h 2
    have h3 := h 3; have h4 := h 4; have h5 := h 5
    simp only [Int.reduceAdd, Int.add_zero] at h0 h1 h2 h3 h4 h5
    rw [h0, h1, h2, h3, h4, h5]
    exact pack_step _ _ _ _ _ _ _ _

/-- An orbit containing the word from phase zero onward has two jointly
    periodic columns regardless of initial data on the rest of the line. -/
theorem orbit_pair_periodic {field : Nat → Int → Bool} (evolves : Evolves field)
    (x : Int) {start q : Nat} (long : 9 ≤ q) (word : Doublets (fun t => field t x) start q) :
    PairPeriodic (fun t => field t x) (fun t => field t (x+1)) := by
  have h := pair_periodic (restrictOrbit field x evolves) start q long word
  have hright : nextColumn (restrictOrbit field x evolves) = fun t => field t (x+1) := by
    funext t; exact pack_first _ _ _ _ _ _
  rw [hright] at h
  exact h

/-- Conditional only on the indicated no-joint-periodicity fact (Jen, for
    the one-seed Rule 30 orbit). No assumption is made on exterior bits. -/
theorem exclude_periodic_doublets {field : Nat → Int → Bool} (evolves : Evolves field)
    (x : Int) (jen : ¬PairPeriodic (fun t => field t x) (fun t => field t (x+1)))
    {start q : Nat} (long : 9 ≤ q) : ¬Doublets (fun t => field t x) start q :=
  fun word => jen (orbit_pair_periodic evolves x long word)

/-- The actual two-sided Rule 30 orbit from one black cell. -/
def cell : Nat → Int → Bool
  | 0, p => decide (p = 0)
  | t+1, p => rule (cell t (p-1)) (cell t p) (cell t (p+1))

theorem cell_evolves : Evolves cell := by
  intro t i
  change rule (cell t ((i+1)-1)) (cell t (i+1)) (cell t ((i+1)+1)) = _
  rw [show (i+1)-1=i by omega, show (i+1)+1=i+2 by omega]

private theorem left_of_front (t : Nat) : ∀ p : Int, p < -(t:Int) → cell t p = false := by
  induction t with
  | zero => intro p hp; simp [cell, show p ≠ 0 by omega]
  | succ t ih =>
    intro p hp
    change rule (cell t (p-1)) (cell t p) (cell t (p+1)) = false
    rw [ih _ (by omega), ih _ (by omega), ih _ (by omega)]; rfl

private theorem on_front (t : Nat) : cell t (-(t:Int)) = true := by
  induction t with
  | zero => rfl
  | succ t ih =>
    change rule (cell t (-(↑(t+1):Int)-1)) (cell t (-(↑(t+1):Int))) (cell t (-(↑(t+1):Int)+1)) = true
    rw [left_of_front t _ (by omega), left_of_front t _ (by omega),
      show -(↑(t+1):Int)+1 = -(t:Int) by omega, ih]; rfl

private theorem inverse_bit : ∀ a b c : Bool, a = Bool.xor (rule a b c) (b || c) := by decide

private theorem recover_left (t : Nat) (p : Int) : cell t (p-1) =
    Bool.xor (cell (t+1) p) (cell t p || cell t (p+1)) := inverse_bit _ _ _

/-- The adjacent-column aperiodicity argument of Jen, specialized to this seed:
    left recovery propagates the same transient and period back to the advancing front. -/
theorem seed_not_jointly_periodic : ¬PairPeriodic (fun t => cell t 0) (fun t => cell t 1) := by
  rintro ⟨T, P, pos, h⟩
  let good (p : Int) := ∀ t : Nat, T ≤ t → cell (t+P) p = cell t p
  have back (p : Int) (hp : good p) (hn : good (p+1)) : good (p-1) := by
    intro t ht
    rw [recover_left (t+P) p, recover_left t p, hp t ht, hn t ht,
      show t+P+1=(t+1)+P by omega, hp (t+1) (by omega)]
  have pairs : ∀ k : Nat, good (-(k:Int)) ∧ good (-(k:Int)+1) := by
    intro k
    induction k with
    | zero => exact ⟨fun t ht => (h t ht).1, fun t ht => (h t ht).2⟩
    | succ k ih =>
      rw [show -(↑(k+1):Int)= -(k:Int)-1 by omega, show -(k:Int)-1+1= -(k:Int) by omega]
      exact ⟨back _ ih.1 ih.2, ih.1⟩
  have eq := (pairs (T+P)).1 T (by omega)
  rw [on_front, left_of_front T _ (by omega)] at eq
  contradiction

/-- With single-seed initial data, the center of Rule 30 has no eventual tail
    consisting of repetitions of `q` zeroes followed by two ones for any `q ≥ 9`. -/
theorem seed_center_excludes_doublets (start q : Nat) (long : 9 ≤ q) :
    ¬Doublets (fun t => cell t 0) start q :=
  exclude_periodic_doublets cell_evolves 0 seed_not_jointly_periodic long

end Rule30.Doublet
