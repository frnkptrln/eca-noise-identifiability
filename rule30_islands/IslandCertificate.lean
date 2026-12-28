import StripCertificate

namespace Rule30.IslandCertificate
open Rule30.Strip

inductive Motif where
  | doublet
  | oneGap
  | twoGap
  | paired
  deriving DecidableEq

def Motif.word : Motif → List Bool
  | .doublet => [true, true]
  | .oneGap => [true, false, true, true]
  | .twoGap => [true, false, false, true, true]
  | .paired => [true, true, false, true, true]

def runWord : List Bool → StateSet → StateSet
  | [], source => source
  | b :: bs, source => runWord bs (image b source)

theorem runWord_cons (b : Bool) (bs : List Bool) (source : StateSet) :
    runWord (b :: bs) source = runWord bs (image b source) := rfl

theorem runWord_append (a b : List Bool) (source : StateSet) :
    runWord (a ++ b) source = runWord b (runWord a source) := by
  induction a generalizing source with
  | nil => rfl
  | cons d a ih => exact ih (image d source)

theorem runWord_replicate_false (n : Nat) (source : StateSet) :
    runWord (List.replicate n false) source = zeroRun n source := by
  induction n generalizing source with
  | zero => rfl
  | succ n ih =>
    rw [List.replicate_succ, runWord_cons, ih]
    change zeroRun n (zeroRun 1 source) = zeroRun (n + 1) source
    rw [← zeroRun_add, Nat.add_comm]

def afterIsland (m : Motif) (q : Nat) (source : StateSet) : StateSet :=
  zeroRun q (runWord m.word source)

theorem afterIsland_eq_runWord (m : Motif) (q : Nat) (source : StateSet) :
    afterIsland m q source = runWord (m.word ++ List.replicate q false) source := by
  rw [runWord_append, runWord_replicate_false]
  rfl

def Stage1 : StateSet := fromMask 0xe08fff130e00304b
def Stage2 : StateSet := fromMask 0xe00bff0300000000
def Stable : StateSet := fromMask 0x000bff0000000000

private def checkSubset (source target : StateSet) : Bool :=
  source.all (fun s => decide (s ∈ target))

private theorem subset_of_check {source target : StateSet}
    (accepted : checkSubset source target = true) : source ⊆ target := by
  intro s hs
  exact of_decide_eq_true ((List.all_eq_true.mp accepted) s hs)

def Supports (source target : StateSet) : Prop :=
  image false target ⊆ target ∧ ∀ m : Motif, afterIsland m 9 source ⊆ target

section FiniteMasks
set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

theorem stage_sizes : Stage1.length = 28 ∧ Stage2.length = 16 ∧ Stable.length = 11 := by decide

private theorem support1 : Supports U Stage1 := by
  refine ⟨subset_of_check (by decide), ?_⟩
  intro m
  cases m <;> exact subset_of_check (by decide)

private theorem support2 : Supports Stage1 Stage2 := by
  refine ⟨subset_of_check (by decide), ?_⟩
  intro m
  cases m <;> exact subset_of_check (by decide)

private theorem support3 : Supports Stage2 Stable := by
  refine ⟨subset_of_check (by decide), ?_⟩
  intro m
  cases m <;> exact subset_of_check (by decide)

private theorem support4 : Supports Stable Stable := by
  refine ⟨support3.1, ?_⟩
  intro m
  cases m <;> exact subset_of_check (by decide)

end FiniteMasks

theorem afterIsland_mem_of_supports {source target : StateSet} (support : Supports source target)
    (m : Motif) (q : Nat) (long : 9 ≤ q) : afterIsland m q source ⊆ target := by
  have length : 9 + (q - 9) = q := by omega
  unfold afterIsland
  rw [← length, zeroRun_add]
  exact zeroRun_stays (support.2 m) support.1 (q - 9)

theorem reaches_stage1 (m : Motif) (q : Nat) (long : 9 ≤ q) :
    afterIsland m q U ⊆ Stage1 := afterIsland_mem_of_supports support1 m q long

theorem reaches_stage2 (m : Motif) (q : Nat) (long : 9 ≤ q) :
    afterIsland m q Stage1 ⊆ Stage2 := afterIsland_mem_of_supports support2 m q long

theorem reaches_stable (m : Motif) (q : Nat) (long : 9 ≤ q) :
    afterIsland m q Stage2 ⊆ Stable := afterIsland_mem_of_supports support3 m q long

theorem stays_stable (m : Motif) (q : Nat) (long : 9 ≤ q) :
    afterIsland m q Stable ⊆ Stable := afterIsland_mem_of_supports support4 m q long

/-- Site 1 before each input of the motif and immediately after its last input. -/
def Motif.profile : Motif → List Bool
  | .doublet => [true, false, true]
  | .oneGap => [true, false, false, false, false]
  | .twoGap => [true, false, false, true, false, true]
  | .paired => [true, false, true, true, false, false]

def expected (m : Motif) (d : Nat) : Bool := (m.profile[d]?).getD true

def Forced (states : StateSet) (bit : Bool) : Prop :=
  ∀ s ∈ states, readSite s 1 = bit

private def checkForced (states : StateSet) (bit : Bool) : Bool :=
  states.all fun s => readSite s 1 == bit

private theorem forced_of_check {states : StateSet} {bit : Bool}
    (checked : checkForced states bit = true) : Forced states bit := by
  intro s hs
  exact beq_iff_eq.mp (List.all_eq_true.mp checked s hs)

private theorem prefix_checked (m : Motif) : ∀ d : Fin (m.word.length + 1),
    checkForced (runWord (m.word.take d.val) Stable) (expected m d.val) = true := by
  cases m <;> decide

private theorem first_zero_forces_high (m : Motif) :
    Forced (zeroRun 1 (runWord m.word Stable)) true := by
  cases m <;> exact forced_of_check (by decide)

private theorem zero_retains_high (state : State) (right : Bool) (high : readSite state 1 = true) :
    readSite (transition false right state) 1 = true := by
  simpa [bitWithBoundary, high, Bool.xor] using transition_is_local false right state (0 : Fin 6)

private theorem zeroRun_retains_high (n : Nat) {states : StateSet} (high : Forced states true) :
    Forced (zeroRun n states) true := by
  induction n with
  | zero => exact high
  | succ n ih =>
    intro y hy
    obtain ⟨x, hx, right, rfl⟩ := mem_image.mp hy
    exact zero_retains_high x right (ih x hx)

private theorem profile_length (m : Motif) : m.profile.length = m.word.length + 1 := by
  cases m <;> decide

theorem expected_true_after_motif (m : Motif) (d : Nat) (later : m.word.length < d) :
    expected m d = true := by
  have exhausted : m.profile[d]? = none := List.getElem?_eq_none (by rw [profile_length]; omega)
  simp [expected, exhausted]

/-- Every exterior sequence gives the specified site-1 response throughout the block. -/
theorem phase_forced (m : Motif) (q d : Nat) (_long : 9 ≤ q) (phase : d ≤ m.word.length + q) :
    Forced (runWord ((m.word ++ List.replicate q false).take d) Stable) (expected m d) := by
  by_cases early : d ≤ m.word.length
  · rw [List.take_append_of_le_length early]
    exact forced_of_check (prefix_checked m ⟨d, by omega⟩)
  · have later : m.word.length < d := by omega
    have limited : d - m.word.length ≤ q := by omega
    rw [List.take_append, List.take_of_length_le (by omega : m.word.length ≤ d),
      List.take_replicate, Nat.min_eq_left limited, runWord_append, runWord_replicate_false,
      expected_true_after_motif m d later]
    have positive : 1 + (d - m.word.length - 1) = d - m.word.length := by omega
    rw [← positive, zeroRun_add]
    exact zeroRun_retains_high _ (first_zero_forces_high m)

/-- Read four previous center bits in chronological order. -/
def decode4 (window : List Bool) : Bool :=
  !([[false, false, false, true], [false, false, true, false],
      [false, true, false, true], [true, false, false, true],
      [true, false, true, true], [true, true, false, true]].contains window)

/-- The four inputs before phase `d`; the previous gap supplies four zeros. -/
def pastFour (m : Motif) (q d : Nat) : List Bool :=
  (List.replicate 4 false ++ ((m.word ++ List.replicate q false).take d)).drop d

private theorem decoder_prefix_checked (m : Motif) : ∀ d : Fin (m.word.length + 5),
    decode4 (pastFour m 4 d.val) = expected m d.val := by
  cases m <;> decide

/-- The same decoder works for every motif and every phase of every allowed gap. -/
theorem decode4_pastFour (m : Motif) (q d : Nat) (long : 9 ≤ q)
    (phase : d ≤ m.word.length + q) : decode4 (pastFour m q d) = expected m d := by
  by_cases near : d ≤ m.word.length + 4
  · have prefix_eq : (m.word ++ List.replicate q false).take d =
        (m.word ++ List.replicate 4 false).take d := by
      simp only [List.take_append, List.take_replicate]
      rw [Nat.min_eq_left (by omega : d - m.word.length ≤ q),
        Nat.min_eq_left (by omega : d - m.word.length ≤ 4)]
    unfold pastFour
    rw [prefix_eq]
    exact decoder_prefix_checked m ⟨d, by omega⟩
  · have late : m.word.length < d := by omega
    have limited : d - m.word.length ≤ q := by omega
    have pad_length : (List.replicate 4 false ++ m.word).length = 4 + m.word.length := by
      simp <;> omega
    have exhausted : (List.replicate 4 false ++ m.word).drop d = [] :=
      List.drop_eq_nil_of_le (by rw [pad_length]; omega)
    unfold pastFour
    rw [List.take_append, List.take_of_length_le (by omega : m.word.length ≤ d),
      List.take_replicate, Nat.min_eq_left limited, ← List.append_assoc, List.drop_append,
      exhausted, List.nil_append, List.drop_replicate, pad_length, expected_true_after_motif m d late]
    rw [show d - m.word.length - (d - (4 + m.word.length)) = 4 by omega]
    decide

end Rule30.IslandCertificate
