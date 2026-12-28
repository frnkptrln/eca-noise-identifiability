import Std.Tactic

namespace Rule30.Strip

abbrev State := Fin 64
abbrev StateSet := List State

/-- Sites 1 through 6 are stored from most to least significant bit. -/
def readSite (state : State) (site : Nat) : Bool :=
  state.val.testBit (6 - site)

def bitWithBoundary (left right : Bool) (state : State) (site : Nat) : Bool :=
  if site = 0 then left else if site = 7 then right else readSite state site

/-- A synchronous Rule 30 tick with independent input bits at sites 0 and 7. -/
def transition (left right : Bool) (state : State) : State :=
  let l := (left.toNat <<< 5) ||| (state.val >>> 1)
  let r := ((state.val <<< 1) ||| right.toNat) &&& 63
  Fin.ofNat 64 (l ^^^ (state.val ||| r))

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem transition_is_local : ∀ (left right : Bool) (state : State) (j : Fin 6),
    readSite (transition left right state) (j.val + 1) =
      Bool.xor (bitWithBoundary left right state j.val)
        (bitWithBoundary left right state (j.val + 1) ||
          bitWithBoundary left right state (j.val + 2)) := by
  decide

def successors (left : Bool) (state : State) : StateSet :=
  [transition left false state, transition left true state]

def image (left : Bool) (source : StateSet) : StateSet :=
  (source.flatMap (successors left)).eraseDups

theorem mem_image {left : Bool} {source : StateSet} {y : State} :
    y ∈ image left source ↔ ∃ x ∈ source, ∃ right : Bool, transition left right x = y := by
  simp only [image, List.mem_eraseDups, List.mem_flatMap, successors,
    List.mem_cons, List.not_mem_nil, or_false]
  constructor
  · rintro ⟨x, hx, h | h⟩
    · exact ⟨x, hx, false, h.symm⟩
    · exact ⟨x, hx, true, h.symm⟩
  · rintro ⟨x, hx, right, h⟩
    cases right
    · exact ⟨x, hx, Or.inl h.symm⟩
    · exact ⟨x, hx, Or.inr h.symm⟩

theorem transition_mem_image {left right : Bool} {source : StateSet} {x : State}
    (hx : x ∈ source) : transition left right x ∈ image left source :=
  mem_image.mpr ⟨x, hx, right, rfl⟩

theorem image_mono (left : Bool) {source target : StateSet} (h : source ⊆ target) :
    image left source ⊆ image left target := by
  intro y hy
  obtain ⟨x, hx, right, step_eq⟩ := mem_image.mp hy
  exact mem_image.mpr ⟨x, h hx, right, step_eq⟩

def zeroRun : Nat → StateSet → StateSet
  | 0, source => source
  | n + 1, source => image false (zeroRun n source)

def twoOnes (source : StateSet) : StateSet := image true (image true source)

theorem zeroRun_add (m n : Nat) (source : StateSet) :
    zeroRun (m + n) source = zeroRun n (zeroRun m source) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Nat.add_succ]
    change image false (zeroRun (m + n) source) = image false (zeroRun n (zeroRun m source))
    rw [ih]

theorem zeroRun_stays {source guard : StateSet} (base : source ⊆ guard)
    (closed : image false guard ⊆ guard) (n : Nat) : zeroRun n source ⊆ guard := by
  induction n with
  | zero => exact base
  | succ n ih => exact (image_mono false ih).trans closed

def fromMask (mask : Nat) : StateSet :=
  (List.finRange 64).filter (fun state => mask.testBit state.val)

def U : StateSet := fromMask 0xffffffffffffffff
def A : StateSet := fromMask 0xbf00c00bfb5b0e8c
def B : StateSet := fromMask 0xbf00000000000000

def D0 : StateSet := fromMask 0xe08fff130e00304b
def D1 : StateSet := fromMask 0x000bff0000000000
def D2 : StateSet := fromMask 0x0000ff0000000000

theorem all_mem_U : ∀ state : State, state ∈ U := by decide

private def checkSubset (source target : StateSet) : Bool :=
  source.all (fun s => decide (s ∈ target))

private theorem subset_of_check {source target : StateSet}
    (accepted : checkSubset source target = true) : source ⊆ target := by
  intro s hs
  exact of_decide_eq_true ((List.all_eq_true.mp accepted) s hs)

def CertificateAt (m : Nat) (source guard target : StateSet) : Prop :=
  zeroRun m source ⊆ guard ∧ image false guard ⊆ guard ∧ twoOnes guard ⊆ target

abbrev Certificate := CertificateAt 9

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem certificate_U : Certificate U D0 A := by
  exact ⟨subset_of_check (by decide), subset_of_check (by decide), subset_of_check (by decide)⟩

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem certificate_A : Certificate A D1 B := by
  exact ⟨subset_of_check (by decide), subset_of_check (by decide), subset_of_check (by decide)⟩

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem certificate_B : Certificate B D2 B := by
  exact ⟨subset_of_check (by decide), subset_of_check (by decide), subset_of_check (by decide)⟩

/-- A forward-closed guard extends a finite check to every longer zero run. -/
theorem zero_run_then_two_ones_from {m : Nat} {source guard target : StateSet}
    (certificate : CertificateAt m source guard target) (n : Nat) (long : m ≤ n) :
    twoOnes (zeroRun n source) ⊆ target := by
  obtain ⟨base, closed, pulse⟩ := certificate
  have length : m + (n - m) = n := by omega
  rw [← length, zeroRun_add]
  have inside := zeroRun_stays base closed (n - m)
  exact (image_mono true (image_mono true inside)).trans pulse

theorem zero_run_then_two_ones {source guard target : StateSet}
    (certificate : Certificate source guard target) (n : Nat) (long : 9 ≤ n) :
    twoOnes (zeroRun n source) ⊆ target :=
  zero_run_then_two_ones_from certificate n long

theorem long_run_transitions (n : Nat) (long : 9 ≤ n) :
    twoOnes (zeroRun n U) ⊆ A ∧
    twoOnes (zeroRun n A) ⊆ B ∧
    twoOnes (zeroRun n B) ⊆ B :=
  ⟨zero_run_then_two_ones certificate_U n long,
    zero_run_then_two_ones certificate_A n long,
    zero_run_then_two_ones certificate_B n long⟩

theorem B_forces_site_one : ∀ state : State, state ∈ B → readSite state 1 = true := by
  decide

/-- The post-block invariant when the zero runs may have length eight. -/
def K : StateSet := fromMask 0xbf0000004b000000

abbrev H : StateSet := B
def L : StateSet := fromMask 0x000000004b000000

private def guard8U : StateSet := fromMask 0xe08fff330e00304b
private def guard8A : StateSet := fromMask 0x000bff0300000000

def afterBlock (n : Nat) (source : StateSet) : StateSet := twoOnes (zeroRun n source)

def SameStates (a b : StateSet) : Prop := a ⊆ b ∧ b ⊆ a

theorem zeroRun_mono (n : Nat) {a b : StateSet} (ab : a ⊆ b) : zeroRun n a ⊆ zeroRun n b := by
  induction n with
  | zero => exact ab
  | succ n ih => exact image_mono false ih

theorem afterBlock_mono (n : Nat) {a b : StateSet} (ab : a ⊆ b) :
    afterBlock n a ⊆ afterBlock n b :=
  image_mono true (image_mono true (zeroRun_mono n ab))

section EightZeroInputs

set_option maxRecDepth 8192
set_option maxHeartbeats 2000000

theorem certificate8_U : CertificateAt 8 U guard8U A := by
  exact ⟨subset_of_check (by decide), subset_of_check (by decide), subset_of_check (by decide)⟩

theorem certificate8_A : CertificateAt 8 A guard8A K := by
  exact ⟨subset_of_check (by decide), subset_of_check (by decide), subset_of_check (by decide)⟩

theorem certificate8_H : CertificateAt 8 H D1 H := by
  exact ⟨subset_of_check (by decide), certificate_A.2.1, certificate_A.2.2⟩

theorem K_subset_A : K ⊆ A := subset_of_check (by decide)
theorem H_subset_K : H ⊆ K := subset_of_check (by decide)
theorem L_subset_K : L ⊆ K := subset_of_check (by decide)

theorem after_block_at_least_eight (n : Nat) (long : 8 ≤ n) :
    afterBlock n U ⊆ A ∧ afterBlock n A ⊆ K ∧
      afterBlock n K ⊆ K ∧ afterBlock n H ⊆ H ∧ afterBlock n L ⊆ K := by
  have stepU := zero_run_then_two_ones_from certificate8_U n long
  have stepA := zero_run_then_two_ones_from certificate8_A n long
  have stepH := zero_run_then_two_ones_from certificate8_H n long
  exact ⟨stepU, stepA, (afterBlock_mono n K_subset_A).trans stepA,
    stepH, (afterBlock_mono n (L_subset_K.trans K_subset_A)).trans stepA⟩

theorem K_goes_to_H_at_least_nine (n : Nat) (long : 9 ≤ n) : afterBlock n K ⊆ H :=
  (afterBlock_mono n K_subset_A).trans (long_run_transitions n long).2.1

theorem block8_U : SameStates (afterBlock 8 U) A :=
  ⟨subset_of_check (by decide), subset_of_check (by decide)⟩

theorem block8_A : SameStates (afterBlock 8 A) K :=
  ⟨subset_of_check (by decide), subset_of_check (by decide)⟩

theorem block8_twice_U : SameStates (afterBlock 8 (afterBlock 8 U)) K :=
  ⟨(afterBlock_mono 8 block8_U.1).trans block8_A.1,
    block8_A.2.trans (afterBlock_mono 8 block8_U.2)⟩

theorem block8_K : SameStates (afterBlock 8 K) K :=
  ⟨subset_of_check (by decide), subset_of_check (by decide)⟩

theorem block8_H : SameStates (afterBlock 8 H) H :=
  ⟨subset_of_check (by decide), subset_of_check (by decide)⟩

theorem block8_L : SameStates (afterBlock 8 L) K :=
  ⟨subset_of_check (by decide), subset_of_check (by decide)⟩

theorem K_branch_partition : ∀ s : State, s ∈ K ↔ s ∈ H ∨ s ∈ L := by decide

theorem K_branch_sizes : K.length = 11 ∧ H.length = 7 ∧ L.length = 4 := by decide

theorem K_branch_by_site_one : ∀ s : State, s ∈ K →
    (s ∈ H ↔ readSite s 1 = true) ∧ (s ∈ L ↔ readSite s 1 = false) := by
  decide

theorem K_forces_sites_two_three : ∀ s : State, s ∈ K →
    readSite s 2 = true ∧ readSite s 3 = true := by
  decide

theorem zero_orbits_fixed :
    SameStates (zeroRun 11 U) (zeroRun 10 U) ∧
      SameStates (zeroRun 12 A) (zeroRun 11 A) ∧
      SameStates (zeroRun 12 K) (zeroRun 11 K) := by
  exact ⟨⟨subset_of_check (by decide), subset_of_check (by decide)⟩,
    ⟨subset_of_check (by decide), subset_of_check (by decide)⟩,
    ⟨subset_of_check (by decide), subset_of_check (by decide)⟩⟩

end EightZeroInputs

/-- Equality of reachable state sets at two successive zero ticks persists. -/
theorem zero_orbit_stays_fixed (source : StateSet) (m n : Nat) (long : m ≤ n)
    (fixed : SameStates (zeroRun (m + 1) source) (zeroRun m source)) :
    SameStates (zeroRun n source) (zeroRun m source) := by
  have length : m + (n - m) = n := by omega
  rw [← length, zeroRun_add]
  induction n - m with
  | zero => exact ⟨List.Subset.refl _, List.Subset.refl _⟩
  | succ k ih =>
    exact ⟨(image_mono false ih.1).trans fixed.1, fixed.2.trans (image_mono false ih.2)⟩

end Rule30.Strip
