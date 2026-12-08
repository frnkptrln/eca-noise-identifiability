module

public import RingSize.Rule43_142.StatementLevels

/-!
# Rules 43 and 142 on rings with `4 ∤ n`: slides, Theorem `43:thm:levels`, Corollary `43:cor:ndiv`; statements

This file contains only definitions and statements. The proofs are in `RingSize/Rule43_142/Hops.lean`,
`Packing.lean`, `Connected.lean` and `LevelsFull.lean`. Source: `paper/ring_size_paper.tex`, subsection
"Rules 43 and 142", paragraph "Rings with `4 ∤ n`": Lemma `43:lem:slides`, Lemma `43:lem:Z`,
Theorem `43:thm:levels` and Corollary `43:cor:ndiv`.

**Lemma `43:lem:slides` and Lemma `43:lem:Z` are not stated in the paper's words.** The paper describes the
normal forms by the lengths of the runs of a state and names an explicit state `z`; the Lean files have no
notion of a run. `Lemma_slides` and `Lemma_Z` below say the same in terms of interior and isolated cells; the
doc comments give the translation. Theorem `43:thm:levels` and Corollary `43:cor:ndiv` are stated as in the
paper.
-/

@[expose] public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

/-- Paper, before Lemma `43:lem:slides`: "A slide is a single flip that leads from a periodic state to a
periodic state with the same wall count." `Slides n f y z` says that a sequence of slides (of length `≥ 0`)
leads from `y` to `z`. -/
inductive Slides (n : ℕ) [NeZero n] (f : LocalRule) : State n → State n → Prop
  | refl (y : State n) : Slides n f y y
  | step {y z : State n} (j : ZMod n) :
      y ∈ periodicPts (globalMap n f) → TheoremA.flip n y j ∈ periodicPts (globalMap n f) →
      wallCount n (TheoremA.flip n y j) = wallCount n y → Slides n f (TheoremA.flip n y j) z →
      Slides n f y z

/-- The statement of `Lemma_slides` for one rule `f`. -/
def SlidesFor (n : ℕ) [NeZero n] (f : LocalRule) : Prop :=
  (∀ (y : State n) (j : ZMod n) (C C' : Cyc (globalMap n f)),
      y ∈ periodicPts (globalMap n f) → TheoremA.flip n y j ∈ periodicPts (globalMap n f) →
      wallCount n (TheoremA.flip n y j) = wallCount n y → y ∈ C.1 → TheoremA.flip n y j ∈ C'.1 →
      C = C' ∨ (G1 (VE n f) C C' ∧ G1 (VE n f) C' C)) ∧
  (∀ (x : State n) (q : ZMod n), NoIsolated n x → IsInterior n x q →
      ∃ z, Slides n f x z ∧ NoIsolated n z ∧ wallCount n z = wallCount n x ∧ IsInterior n z q ∧
        ∀ p, IsInterior n z p → p ≠ q → IsInterior n z (p + 1)) ∧
  (∀ (x : State n) (q : ZMod n), NoInterior n x → IsIsolated n x q →
      ∃ z, Slides n f x z ∧ NoInterior n z ∧ wallCount n z = wallCount n x ∧ IsIsolated n z q ∧
        ∀ p, IsIsolated n z p → p ≠ q → IsIsolated n z (p + 1))

/-- Paper, Lemma `43:lem:slides`: "Let `n ≥ 3`. If `y' = y + e_j` is a slide, the cycles of `y` and `y'` are
equal or joined by edges of `G_1` in both directions. Moreover:
(a) if `x` has no isolated cell and `w ≥ 2` walls, a sequence of slides leads from `x` to a state `x*` whose
runs, read from some cell on, have the lengths `(n - 2w + 2, 2, …, 2)`;
(b) if `x` has no interior cell and `w` walls, `n/2 < w < n`, a sequence of slides leads from `x` to a state
`x*` whose runs, read from some cell on, have the lengths `(2, …, 2, 1, …, 1)`, with `n - w` runs of length 2
followed by `2w - n` runs of length 1."
The first sentence is stated as in the paper. **(a) and (b) are stated in terms of interior and isolated
cells, not of runs:**
(a) if `x` has no isolated cell and `q` is an interior cell of `x`, a sequence of slides leads from `x` to a
state `x*` without isolated cell, with the same wall count, in which `q` is interior and every interior cell
other than `q` has an interior cell as right neighbour. (In a state without isolated cell a run of length
`λ` has `λ - 2` interior cells, its inner cells. So in `x*` the interior cells are the inner cells of one run,
and all other runs have length 2: these are the run lengths `(n - 2w + 2, 2, …, 2)`. A state without isolated
cell and without interior cell, which the paper's (a) also covers, is already of this form.)
(b) the same with "isolated" and "interior" exchanged. (In a state without interior cell the runs have length
1 or 2 and the isolated cells are the runs of length 1; in `x*` they are consecutive cells: these are the run
lengths `(2, …, 2, 1, …, 1)`.)
That the wall counts of `x` and `x*` agree is part of the statement; the paper has it in the definition of a
slide. -/
def Lemma_slides : Prop :=
  ∀ (n : ℕ) [NeZero n], 3 ≤ n → SlidesFor n (ruleOfNumber 43) ∧ SlidesFor n (ruleOfNumber 142)

/-- The statement of `Lemma_Z` for one rule `f`. -/
def ZFor (n : ℕ) [NeZero n] (f : LocalRule) : Prop :=
  ∀ y : State n, NoIsolated n y → wallCount n y = wMinus n →
    ∀ C Cbar : Cyc (globalMap n f), y ∈ C.1 → cpl n y ∈ Cbar.1 →
      Reach (VE n f) C Cbar ∧ Reach (VE n f) Cbar C

/-- Paper, Lemma `43:lem:Z` (for `n ≥ 5`, `4 ∤ n`, `w = w_-`): "The state `z` [`= 0^(η+2) (1100)^((w-2)/2) 11`]
has no isolated cell and `w` walls; let `Z` be its cycle. For both rules there is a directed path in `G_1`
from `Z` to the cycle of the complement of `z`, or the two cycles are equal; and likewise in the other
direction."
**Stated here for every state of the lower level in place of the one state `z`**, which is not defined in
Lean: if `y` has no isolated cell and `w_-` walls, `C` is a cycle that contains `y` and `Cbar` a cycle that
contains the complement of `y`, then there are directed paths of `G_1` from `C` to `Cbar` and back (a path
may have length 0, which is the case of equal cycles). The paper's lemma is the case `y = z`, given that `z`
has no isolated cell and `w_-` walls; that part of the paper's lemma is not stated. -/
def Lemma_Z : Prop :=
  ∀ (n : ℕ) [NeZero n], 5 ≤ n → ¬ 4 ∣ n → ZFor n (ruleOfNumber 43) ∧ ZFor n (ruleOfNumber 142)

/-- The statement of `Theorem_levels` for one rule `f`. -/
def LevelsThmFor (n : ℕ) [NeZero n] (f : LocalRule) : Prop :=
  IsClosedClass (VE n f) (KLevels n f) ∧
  (∀ C : Cyc (globalMap n f), ∃ C' ∈ KLevels n f, Reach (VE n f) C C') ∧
  (∀ K, IsClosedClass (VE n f) K → K = KLevels n f)

/-- Paper, Theorem `43:thm:levels`: "Let `n ≥ 5` and `4 ∤ n`. For both rules `K` is a closed class of `G_1`,
every cycle has a directed path into `K`, and `K` is the only closed class." -/
def Theorem_levels : Prop :=
  ∀ (n : ℕ) [NeZero n], 5 ≤ n → ¬ 4 ∣ n →
    LevelsThmFor n (ruleOfNumber 43) ∧ LevelsThmFor n (ruleOfNumber 142)

/-- The statement of `Corollary_ndiv` for one rule `f`. -/
def NdivFullFor (n : ℕ) [NeZero n] (f : LocalRule) : Prop :=
  Sel (VE n f) = KLevels n f ∧
  gammaMin (VE n f) = numCycles (globalMap n f) - 1 ∧
  (∀ v : Code, ∃ C ∈ KLevels n f, ∃ x ∈ C.1, Contains n x v) ∧
  (∀ v : Code, kIndex n f v = 0) ∧
  kStar n f = 0

/-- Paper, Corollary `43:cor:ndiv`: "Let `n ≥ 5`, `4 ∤ n`. For both rules `S = K` and `γ_min = m - 1`; every
code occurs in a state of a cycle of `K`; `k_v = 0` for all `v`; and `k* = 0`." -/
def Corollary_ndiv : Prop :=
  ∀ (n : ℕ) [NeZero n], 5 ≤ n → ¬ 4 ∣ n →
    NdivFullFor n (ruleOfNumber 43) ∧ NdivFullFor n (ruleOfNumber 142)

end RingSize.Rule43_142

end
