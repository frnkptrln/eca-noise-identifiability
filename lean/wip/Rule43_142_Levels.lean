module

public import RingSize

/-!
# UNFINISHED. Not part of the library; not imported by `RingSize.lean`; not built by `lake build`.

Rules 43 and 142: the explicit state `z` of Lemma `43:lem:Z` of `paper/ring_size_paper.tex`.

**Status: one definition and one statement, neither read against the paper by anyone; the statement is not
proved.** The file was compiled once with `lake env lean -j2 wip/Rule43_142_Levels.lean` (no error); since it
is outside the library, a later change of the library can break it without `lake build` noticing.

What is missing. The library proves `Lemma_Z` for every state of the lower level and `Lemma_slides` in terms
of interior and isolated cells (`RingSize/Rule43_142/StatementSlides.lean`). Two things of the paper's wording
are not formalized:

* the explicit state `z = 0^(η+2) (1100)^((w-2)/2) 11` of Lemma `43:lem:Z` and the clause "the state `z` has
  no isolated cell and `w` walls" (`Z_state_props` below, not proved). With it, the paper's Lemma `43:lem:Z`
  would be `Lemma_Z` applied to `zState`;
* the run lengths `(n - 2w + 2, 2, …, 2)` and `(2, …, 2, 1, …, 1)` of Lemma `43:lem:slides`(a), (b): there is
  no definition of a run in the Lean files, so the equivalence between the paper's normal forms and those of
  `Lemma_slides` is argued only in the doc comment of `Lemma_slides`. Nothing is stated here for it.

Nothing in the library depends on this file.
-/

@[expose] public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

/-- NOT CHECKED AGAINST THE PAPER. Paper, Lemma `43:lem:Z`: `z = 0^(η+2) (1100)^((w-2)/2) 11` with `w = w_-`
and `η = n - 2w`: "the cells `0, …, η+1` carry 0; then follow `w - 1` runs of length 2, carrying
`1, 0, …, 1`". Cell `i` is taken through its representative `i.val` in `{0, …, n - 1}`. -/
def zState (n : ℕ) : State n :=
  fun i =>
    if i.val < n - 2 * wMinus n + 2 then 0
    else if (i.val - (n - 2 * wMinus n + 2)) % 4 < 2 then 1 else 0

/-- NOT PROVED. Paper, Lemma `43:lem:Z`, first sentence: "The state `z` has no isolated cell and `w` walls"
(for `n ≥ 5`, `4 ∤ n`, `w = w_-`). -/
def Z_state_props : Prop :=
  ∀ (n : ℕ) [NeZero n], 5 ≤ n → ¬ 4 ∣ n →
    NoIsolated n (zState n) ∧ wallCount n (zState n) = wMinus n

end RingSize.Rule43_142

end
