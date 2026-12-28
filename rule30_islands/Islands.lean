import Doublet
import IslandCertificate

namespace Rule30.Islands
open Rule30.Strip Rule30.Doublet Rule30.IslandCertificate

/-- The block beginning at this boundary is a motif followed by its own zero gap. -/
def blockWord (m : Motif) (q : Nat) := m.word ++ List.replicate q false

def boundary (start : Nat) (motif : Nat → Motif) (gap : Nat → Nat) : Nat → Nat
  | 0 => start
  | k+1 => boundary start motif gap k + (blockWord (motif k) (gap k)).length

/-- The given bits occur in order, starting at time `t`. -/
def Reads (c : Nat → Bool) : Nat → List Bool → Prop
  | _, [] => True
  | t, b::bs => c t = b ∧ Reads c (t+1) bs

def Word (c : Nat → Bool) (start : Nat) (motif : Nat → Motif) (gap : Nat → Nat) : Prop :=
  ∀ k, Reads c (boundary start motif gap k) (blockWord (motif k) (gap k))

private theorem reads_take {c : Nat → Bool} (xs : List Bool) (t n : Nat)
    (h : Reads c t xs) : Reads c t (xs.take n) := by
  induction xs generalizing t n with
  | nil => simp [Reads]
  | cons b bs ih =>
    cases n with
    | zero => trivial
    | succ n => exact ⟨h.1, ih (t+1) n h.2⟩

private theorem reads_drop {c : Nat → Bool} (xs : List Bool) (t n : Nat)
    (hn : n ≤ xs.length) (h : Reads c t xs) : Reads c (t+n) (xs.drop n) := by
  induction xs generalizing t n with
  | nil => simp_all [Reads]
  | cons b bs ih =>
    cases n with
    | zero => exact h
    | succ n =>
      have rem := ih (t+1) n (by simpa using hn) h.2
      simpa only [List.drop_succ_cons, show t+(n+1)=t+1+n by omega] using rem

private theorem reads_append {c : Nat → Bool} (xs ys : List Bool) (t : Nat)
    (hx : Reads c t xs) (hy : Reads c (t+xs.length) ys) : Reads c t (xs ++ ys) := by
  induction xs generalizing t with
  | nil => exact hy
  | cons b bs ih =>
    refine ⟨hx.1, ih (t+1) hx.2 ?_⟩
    simpa only [List.length_cons, show t+(bs.length+1)=t+1+bs.length by omega] using hy

private theorem path (r : Run) (input : List Bool) (t : Nat) (source : StateSet)
    (at_start : r.state t ∈ source) (bits : Reads r.center t input) :
    r.state (t+input.length) ∈ runWord input source := by
  induction input generalizing t source with
  | nil => exact at_start
  | cons b bs ih =>
    have step : r.state (t+1) ∈ image b source := by
      rw [r.step, bits.1]; exact transition_mem_image at_start
    have after := ih (t+1) (image b source) step bits.2
    simpa only [List.length_cons, runWord_cons, show t+(bs.length+1)=t+1+bs.length by omega] using after

private theorem end_block (r : Run) (a : Nat) (m : Nat → Motif) (q : Nat → Nat)
    (w : Word r.center a m q) (k : Nat) {s target : StateSet}
    (cert : afterIsland (m k) (q k) s ⊆ target) (initial : r.state (boundary a m q k) ∈ s) :
    r.state (boundary a m q (k+1)) ∈ target := by
  apply cert
  rw [afterIsland_eq_runWord]
  exact path r _ _ s initial (w k)

private theorem anchored (r : Run) (a : Nat) (m : Nat → Motif) (q : Nat → Nat)
    (long : ∀ k, 9 ≤ q k) (w : Word r.center a m q) (k : Nat) :
    r.state (boundary a m q (k+3)) ∈ Stable := by
  induction k with
  | zero =>
    have h1 := end_block r a m q w 0 (reaches_stage1 _ _ (long 0)) (all_mem_U _)
    have h2 := end_block r a m q w 1 (reaches_stage2 _ _ (long 1)) h1
    exact end_block r a m q w 2 (reaches_stable _ _ (long 2)) h2
  | succ k ih => exact end_block r a m q w (k+3) (stays_stable _ _ (long _)) ih

private theorem len_block (m : Motif) (q : Nat) : (blockWord m q).length = m.word.length+q := by
  simp [blockWord]

private theorem response (r : Run) (a : Nat) (m : Nat → Motif) (q : Nat → Nat)
    (long : ∀ k, 9 ≤ q k) (w : Word r.center a m q) (k d : Nat)
    (phase : d ≤ (blockWord (m (k+3)) (q (k+3))).length) :
    nextColumn r (boundary a m q (k+3)+d) = expected (m (k+3)) d := by
  have p := path r _ _ Stable (anchored r a m q long w k) (reads_take _ _ d (w (k+3)))
  rw [List.length_take, Nat.min_eq_left phase] at p
  exact phase_forced _ _ _ (long _) (by rwa [len_block] at phase) _ p

private theorem covers (a : Nat) (m : Nat → Motif) (q : Nat → Nat)
    (long : ∀ k, 9 ≤ q k) (n : Nat) : ∃ k d : Nat,
    boundary a m q 3 + n = boundary a m q (k+3) + d ∧ d < (blockWord (m (k+3)) (q (k+3))).length := by
  have pos (j : Nat) : 0 < (blockWord (m j) (q j)).length := by rw [len_block]; have := long j; omega
  induction n with
  | zero => exact ⟨0,0,rfl,pos 3⟩
  | succ n ih =>
    obtain ⟨k,d,eq,hd⟩ := ih
    by_cases h : d+1 < (blockWord (m (k+3)) (q (k+3))).length
    · exact ⟨k,d+1,by omega,h⟩
    · refine ⟨k+1,0,?_,pos _⟩
      change boundary a m q 3 + (n+1) =
        (boundary a m q (k+3) + (blockWord (m (k+3)) (q (k+3))).length) + 0
      omega

private theorem previous_zeros {c : Nat → Bool} (a : Nat) (m : Nat → Motif) (q : Nat → Nat)
    (long : ∀ k, 9 ≤ q k) (w : Word c a m q) (k : Nat) :
    Reads c (boundary a m q (k+1)-4) (List.replicate 4 false) ∧ 4 ≤ boundary a m q (k+1) := by
  let n := (m k).word.length + (q k - 4)
  have big := long k
  have offset : n ≤ (blockWord (m k) (q k)).length := by rw [len_block]; dsimp [n]; omega
  have eq : boundary a m q (k+1)-4 = boundary a m q k + n := by
    change boundary a m q k + (blockWord (m k) (q k)).length - 4 = _
    rw [len_block]; dsimp [n]; omega
  have prev := reads_drop _ _ n offset (w k)
  have suffix : (blockWord (m k) (q k)).drop n = List.replicate 4 false := by
    rw [blockWord, List.drop_append, List.drop_eq_nil_of_le (by dsimp [n]; omega),
      List.nil_append, List.drop_replicate]
    congr 1; dsimp [n]; omega
  rw [suffix, ← eq] at prev
  refine ⟨prev, ?_⟩
  change 4 ≤ boundary a m q k + (blockWord (m k) (q k)).length
  rw [len_block]; omega

/-- The four bits read in chronological order beginning at `t`. -/
def window (c : Nat → Bool) (t : Nat) : List Bool := [c t, c (t+1), c (t+2), c (t+3)]

private theorem reads_four {c : Nat → Bool} (t : Nat) (xs : List Bool) (hl : xs.length = 4)
    (h : Reads c t xs) : window c t = xs := by
  match xs with
  | [b₀,b₁,b₂,b₃] => simp only [window, h.1, h.2.1, h.2.2.1, h.2.2.2.1]
  | [] | [_] | [_,_] | [_,_,_] | _::_::_::_::_::_ => simp at hl

private theorem actual_window (c : Nat → Bool) (a : Nat) (m : Nat → Motif) (q : Nat → Nat)
    (long : ∀ k, 9 ≤ q k) (w : Word c a m q) (k d : Nat)
    (phase : d ≤ (blockWord (m (k+1)) (q (k+1))).length) :
    window c (boundary a m q (k+1)+d-4) = pastFour (m (k+1)) (q (k+1)) d := by
  let b := boundary a m q (k+1)
  let input := blockWord (m (k+1)) (q (k+1))
  have plen : (input.take d).length = d := by rw [List.length_take, Nat.min_eq_left phase]
  obtain ⟨zeros,start⟩ := previous_zeros a m q long w k
  change Reads c (b-4) (List.replicate 4 false) at zeros
  change 4 ≤ b at start
  have tail : Reads c (b-4+(List.replicate 4 false).length) (input.take d) := by
    rw [List.length_replicate, Nat.sub_add_cancel start]; exact reads_take _ _ d (w (k+1))
  have read := reads_append _ _ _ zeros tail
  have length : (List.replicate 4 false ++ input.take d).length = 4+d := by rw [List.length_append, List.length_replicate, plen]
  have past := reads_drop _ _ d (by rw [length]; omega) read
  have start_eq : b-4+d = b+d-4 := by omega
  rw [start_eq] at past
  exact reads_four _ ((List.replicate 4 false ++ input.take d).drop d) (by rw [List.length_drop, length]; omega) past

/-- After three complete blocks the previous four center bits determine the right neighbor,
    for arbitrary motif choices, gap lengths, initial strip state, and exterior input. -/
theorem synchronized (r : Run) (a : Nat) (m : Nat → Motif) (q : Nat → Nat)
    (long : ∀ k, 9 ≤ q k) (w : Word r.center a m q) (t : Nat) (ht : boundary a m q 3 ≤ t) :
    nextColumn r t = decode4 (window r.center (t-4)) := by
  obtain ⟨k,d,decomp,hd⟩ := covers a m q long (t-boundary a m q 3)
  have eq : t = boundary a m q (k+3)+d := by omega
  rw [eq, response r a m q long w k d (Nat.le_of_lt hd),
    actual_window r.center a m q long w (k+2) d (Nat.le_of_lt hd)]
  exact (decode4_pastFour (m (k+3)) (q (k+3)) d (long _) (by rw [len_block] at hd; omega)).symm

/-- Eventual periodicity of the observed column transfers to the adjacent column. -/
theorem periodic_transfer (r : Run) (a : Nat) (m : Nat → Motif) (q : Nat → Nat)
    (long : ∀ k, 9 ≤ q k) (w : Word r.center a m q)
    (periodic : ∃ T P : Nat, 0 < P ∧ ∀ t, T ≤ t → r.center (t+P) = r.center t) :
    PairPeriodic r.center (nextColumn r) := by
  obtain ⟨T,P,pos,h⟩ := periodic
  refine ⟨max T (boundary a m q 3)+4,P,pos,?_⟩
  intro t ht
  refine ⟨h t (by omega),?_⟩
  rw [synchronized r a m q long w (t+P) (by omega), synchronized r a m q long w t (by omega)]
  have same (i : Nat) : r.center (t+P-4+i) = r.center (t-4+i) := by
    rw [show t+P-4+i=t-4+i+P by omega]; exact h _ (by omega)
  exact congrArg decode4 (by simp only [window, same, show r.center (t+P-4)=r.center (t-4) from same 0])

/-- For Rule 30 from the single black seed, a center tail of arbitrary allowed
    islands with at least nine intervening zeros cannot be eventually periodic. -/
theorem seed_aperiodic_of_islands (a : Nat) (m : Nat → Motif) (q : Nat → Nat)
    (long : ∀ k, 9 ≤ q k) (w : Word (fun t => cell t 0) a m q) :
    ¬ ∃ T P : Nat, 0 < P ∧ ∀ t, T ≤ t → cell (t+P) 0 = cell t 0 := by
  intro periodic
  let r := restrictOrbit cell 0 cell_evolves
  have joint := periodic_transfer r a m q long w periodic
  have hright : nextColumn r = fun t => cell t 1 := by
    have first : ∀ a b c d e f : Bool, readSite (pack a b c d e f) 1 = a := by decide
    funext t; exact first _ _ _ _ _ _
  rw [hright] at joint
  exact seed_not_jointly_periodic joint

end Rule30.Islands
