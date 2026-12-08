module

public import RingSize.Rule43_142.Statement
public import Mathlib.Data.Set.Card

/-!
# Rules 43 and 142 on rings with `4 ∣ n`: statements

This file contains only definitions and statements. The proofs are in `RingSize/Rule43_142/Crystal.lean` and
`RingSize/Rule43_142/CorDiv.lean`. Source: `paper/ring_size_paper.tex`, subsection "Rules 43 and 142",
paragraph "Rings with `4 ∣ n`": Lemma `43:lem:half` (the level `n/2`), Theorem `43:thm:crystal` and
Corollary `43:cor:div`.

"For both rules" is written as a conjunction of the statement for rule 43 and for rule 142; the statement for
one rule `f` is a definition of its own (`CrystalFor`, `CorDivFor`).
-/

@[expose] public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

/-- Paper, "Rings with `4 ∣ n`": `x̂ = (0011)^{n/4}`, "the cells 0, 1 carry 0, the cells 2, 3 carry 1, and so
on". Cell `i` carries `0` iff its representative `i.val` in `{0, …, n - 1}` is `0` or `1` mod 4. (The paper
uses `x̂` only for `4 ∣ n`; then the residue mod 4 of a cell does not depend on the representative.) -/
def xhat (n : ℕ) : State n :=
  fun i => if i.val % 4 < 2 then 0 else 1

/-- Paper, "Rings with `4 ∣ n`": `X`, "the set of the four rotations of `x̂`": `x̂`, `σ x̂`, `σ² x̂`, `σ³ x̂`. -/
def X (n : ℕ) : Set (State n) :=
  {xhat n, rot n (xhat n), rot n (rot n (xhat n)), rot n (rot n (rot n (xhat n)))}

/-- Paper, Lemma `43:lem:half` (the level `n/2`): "Let `n` be even. A state `x` with
`P(δ(x)) = Q(δ(x)) = ∅` exists only if `4 ∣ n`, and these states are then the four states of `X`. If `4 ∣ n`,
the periodic states with wall count `n/2` are exactly the four states of `X`; they form one cycle, on which
`F = σ⁻¹`, and they contain only the codes 001, 011, 110, 100."
The parts are, in this order: existence only if `4 ∣ n`; and for `4 ∣ n`: `X` has four elements; the states
with `P(δ(x)) = Q(δ(x)) = ∅` are the states of `X`; the periodic states with wall count `n/2` are the states
of `X`, for rule 43 and for rule 142; `X` is a cycle of rule 43 and of rule 142; `F = σ⁻¹` on `X` for both
rules; the codes. For every even `n ≥ 2`. -/
def Lemma_half : Prop :=
  ∀ (n : ℕ) [NeZero n], Even n →
    ((∃ x : State n, P n (delta n x) = ∅ ∧ Q n (delta n x) = ∅) → 4 ∣ n) ∧
    (4 ∣ n →
      (X n).ncard = 4 ∧
      (∀ x : State n, (P n (delta n x) = ∅ ∧ Q n (delta n x) = ∅) ↔ x ∈ X n) ∧
      (∀ x : State n, (x ∈ periodicPts (F43 n) ∧ wallCount n x = n / 2) ↔ x ∈ X n) ∧
      (∀ x : State n, (x ∈ periodicPts (F142 n) ∧ wallCount n x = n / 2) ↔ x ∈ X n) ∧
      (IsCycle (F43 n) (X n) ∧ IsCycle (F142 n) (X n)) ∧
      (∀ x ∈ X n, F43 n x = rotInv n x ∧ F142 n x = rotInv n x) ∧
      (∀ x ∈ X n, ∀ v : Code, Contains n x v →
        v = (0, 0, 1) ∨ v = (0, 1, 1) ∨ v = (1, 1, 0) ∨ v = (1, 0, 0)))

/-- The statement of Theorem `43:thm:crystal` for one rule `f`; see `Theorem_crystal`. `CX` is the cycle whose
set of states is `X`: parts (1) to (3) are stated for every cycle `CX` with this set of states, and the first
clause says that `X` is a cycle, so that such a `CX` exists.

Part (2) says: for a cycle `C` all of whose states have wall count `w` (every cycle has such a `w`, by
`Lemma_cons`) there are a number `k`, cycles `c 0 = C, c 1, …, c k = X` and numbers `u 0 = w, u 1, …, u k`
such that all states of `c i` have wall count `u i`, each `c i → c (i + 1)` is an edge of `G_1`, and either
`w + 2k = n/2` and `u (i + 1) = u i + 2` for all `i < k`, or `w = n/2 + 2k` and `u (i + 1) + 2 = u i` for all
`i < k`. So the path has `k = |w - n/2| / 2` edges and the wall count moves by 2 per edge towards `n/2`. The
equations are written without division: `2w + 4k = n` and `2w = n + 4k`. (The paper states (2) for `C ≠ X`;
for `C = X` the statement holds with `k = 0`.) -/
def CrystalFor (n : ℕ) [NeZero n] (f : LocalRule) : Prop :=
  (IsCycle (globalMap n f) (X n) ∧ (X n).ncard = 4) ∧
  ∀ CX : Cyc (globalMap n f), CX.1 = X n →
    ((∀ x ∈ X n, ∀ j : ZMod n, EndsOn (globalMap n f) (TheoremA.flip n x j) CX) ∧
      (∀ C' : Cyc (globalMap n f), ¬ G1 (VE n f) CX C') ∧
      (∀ C' : Cyc (globalMap n f), C' ≠ CX → 2 ≤ VE n f CX C')) ∧
    (∀ (C : Cyc (globalMap n f)) (w : ℕ), (∀ x ∈ C.1, wallCount n x = w) →
      ∃ (k : ℕ) (c : ℕ → Cyc (globalMap n f)) (u : ℕ → ℕ),
        c 0 = C ∧ c k = CX ∧ u 0 = w ∧
        (∀ i ≤ k, ∀ x ∈ (c i).1, wallCount n x = u i) ∧
        ((2 * w + 4 * k = n ∧ ∀ i < k, G1 (VE n f) (c i) (c (i + 1)) ∧ u (i + 1) = u i + 2) ∨
          (2 * w = n + 4 * k ∧ ∀ i < k, G1 (VE n f) (c i) (c (i + 1)) ∧ u (i + 1) + 2 = u i))) ∧
    (IsClosedClass (VE n f) {CX} ∧ ∀ K, IsClosedClass (VE n f) K → K = {CX})

/-- Paper, Theorem `43:thm:crystal`: "Let `n ≥ 4` and `4 ∣ n`. For both rules:
(1) `X` is a cycle of length 4, and for every state `x` of `X` and every cell `j` the orbit of `x + e_j` ends
on `X`. Hence no edge of `G_1` leaves `X`, and `V(X, C') ≥ 2` for every cycle `C' ≠ X`.
(2) Every cycle `C ≠ X` has a directed path to `X` in `G_1` with exactly `|w(C) - n/2| / 2` edges; along the
path the wall count moves by 2 per edge towards `n/2`.
(3) `{X}` is the only closed class of `G_1`."
See `CrystalFor` for the form of the three parts. -/
def Theorem_crystal : Prop :=
  ∀ (n : ℕ) [NeZero n], 4 ≤ n → 4 ∣ n →
    CrystalFor n (ruleOfNumber 43) ∧ CrystalFor n (ruleOfNumber 142)

/-- The statement of Corollary `43:cor:div` for one rule `f`; see `Corollary_div`. `CX` is the cycle whose set
of states is `X`; that `X` is a cycle is part of `Theorem_crystal`. -/
def CorDivFor (n : ℕ) [NeZero n] (f : LocalRule) : Prop :=
  ∀ CX : Cyc (globalMap n f), CX.1 = X n →
    Sel (VE n f) = {CX} ∧
    gammaMin (VE n f) = numCycles (globalMap n f) - 1 ∧
    (kIndex n f (0, 0, 1) = 0 ∧ kIndex n f (0, 1, 1) = 0 ∧
      kIndex n f (1, 0, 0) = 0 ∧ kIndex n f (1, 1, 0) = 0) ∧
    (kIndex n f (0, 0, 0) = 1 ∧ kIndex n f (0, 1, 0) = 1 ∧
      kIndex n f (1, 0, 1) = 1 ∧ kIndex n f (1, 1, 1) = 1) ∧
    kStar n f = 1

/-- Paper, Corollary `43:cor:div`: "Let `n ≥ 4`, `4 ∣ n`. For both rules `S = {X}` and `γ_min = m - 1`;
`k_v = 0` for `v ∈ {001, 011, 100, 110}` and `k_v = 1` for `v ∈ {000, 010, 101, 111}`; and `k* = 1`." -/
def Corollary_div : Prop :=
  ∀ (n : ℕ) [NeZero n], 4 ≤ n → 4 ∣ n →
    CorDivFor n (ruleOfNumber 43) ∧ CorDivFor n (ruleOfNumber 142)

end RingSize.Rule43_142

end
