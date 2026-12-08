module

public import RingSize.Rule43_142.StatementSlides
public import RingSize.Rule43_142.Connected
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142 on rings with `4 ∤ n`: Lemmas `43:lem:slides`, `43:lem:Z`, Theorem `43:thm:levels`,
Corollary `43:cor:ndiv`

Proofs of `Lemma_slides`, `Lemma_Z`, `Theorem_levels` and `Corollary_ndiv` of `StatementSlides.lean`, from
`packing` (`Packing.lean`), `lower_cpl` and `levels_connected_for` (`Connected.lean`).
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

variable {n} in
theorem Slides.trans {f : LocalRule} {a b c : State n} (h1 : Slides n f a b) (h2 : Slides n f b c) :
    Slides n f a c := by
  induction h1 with
  | refl => exact h2
  | step j hy hy' hw _ ih => exact Slides.step j hy hy' hw (ih h2)

variable {n} in
theorem slidesFor {f : LocalRule} (hg : Good n f) (hn : 3 ≤ n) : SlidesFor n f := by
  refine ⟨?_, ?_, ?_⟩
  · intro y j C C' _ _ _ hC hC'
    by_cases h : C = C'
    · exact Or.inl h
    · exact Or.inr ((lemma_2_3 n f C C' h).2.2 y hC j hC')
  · intro x q hx hq
    obtain ⟨z, hR, hL, hw, -, hzq, hpk⟩ :=
      packing n hn (NoIsolated n) (IsInterior n) (hopSys_lower n hn) (Slides n f)
        Slides.refl (fun _ _ _ h1 h2 => Slides.trans h1 h2)
        (fun y hy p hp hp1 => by
          obtain ⟨hL, hw, -, -⟩ := hop_lower n hn y hy p hp hp1
          exact Slides.step (p + 1) (hg.per' y (Or.inl hy)) (hg.per' _ (Or.inl hL)) hw (Slides.refl _))
        q _ x hx hq le_rfl
    exact ⟨z, hR, hL, hw, hzq, hpk⟩
  · intro x q hx hq
    obtain ⟨z, hR, hL, hw, -, hzq, hpk⟩ :=
      packing n hn (NoInterior n) (IsIsolated n) (hopSys_upper n hn) (Slides n f)
        Slides.refl (fun _ _ _ h1 h2 => Slides.trans h1 h2)
        (fun y hy p hp hp1 => by
          obtain ⟨hL, hw, -, -⟩ := hop_upper n hn y hy p hp hp1
          exact Slides.step (p + 1) (hg.per' y (Or.inr hy)) (hg.per' _ (Or.inr hL)) hw (Slides.refl _))
        q _ x hx hq le_rfl
    exact ⟨z, hR, hL, hw, hzq, hpk⟩

theorem lemma_slides : Lemma_slides :=
  fun n _ hn => ⟨slidesFor (good43 n) hn, slidesFor (good142 n) hn⟩

theorem lemma_Z : Lemma_Z :=
  fun n _ hn h4 =>
    ⟨fun y hy hyw => lower_cpl (good43 n) (rots43 n) hn h4 y hy hyw,
      fun y hy hyw => lower_cpl (good142 n) (rots142 n) hn h4 y hy hyw⟩

variable {n} in
theorem levelsThmFor {f : LocalRule} (hg : Good n f) (hr : Rots n f) (hn : 5 ≤ n) (h4 : ¬ 4 ∣ n) :
    LevelsThmFor n f := by
  obtain ⟨-, ⟨-, hb⟩, -, hd⟩ := levelsFor hg hn h4
  have hconn := levels_connected_for hg hr hn h4
  have hne : (KLevels n f).Nonempty := by
    obtain ⟨C⟩ := cyc_nonempty n f
    obtain ⟨C', hC', -⟩ := hd C
    exact ⟨C', hC'⟩
  refine ⟨⟨hne, hconn, hb⟩, hd, ?_⟩
  intro K hK
  obtain ⟨⟨C, hC⟩, hsc, hcl⟩ := hK
  obtain ⟨C', hC', hreach⟩ := hd C
  have hC'K : C' ∈ K := reach_mem_of_closed (VE n f) hcl hC hreach
  ext a
  constructor
  · intro ha
    exact reach_mem_of_closed (VE n f) hb hC' (hsc C' hC'K a ha)
  · intro ha
    exact reach_mem_of_closed (VE n f) hcl hC'K (hconn C' hC' a ha)

theorem theorem_levels : Theorem_levels :=
  fun n _ hn h4 =>
    ⟨levelsThmFor (good43 n) (rots43 n) hn h4, levelsThmFor (good142 n) (rots142 n) hn h4⟩

variable {n} in
theorem ndivFullFor {f : LocalRule} (hg : Good n f) (hr : Rots n f) (hn : 5 ≤ n) (h4 : ¬ 4 ∣ n) :
    NdivFullFor n f := by
  obtain ⟨hclosed, -, huniq⟩ := levelsThmFor hg hr hn h4
  obtain ⟨hSel, hgam⟩ := (theorem_2_8 (State n) (globalMap n f) (resistance n f)
    (resistanceECA n f)).2 (KLevels n f) hclosed huniq
  obtain ⟨-, -, hcodes, hk, hkstar⟩ := ndivFor hg hn h4
  refine ⟨hSel, hgam, fun v => ?_, hk, hkstar⟩
  obtain ⟨C, hC, x, hx, hv⟩ := hcodes v
  rw [hSel] at hC
  exact ⟨C, hC, x, hx, hv⟩

theorem corollary_ndiv : Corollary_ndiv :=
  fun n _ hn h4 =>
    ⟨ndivFullFor (good43 n) (rots43 n) hn h4, ndivFullFor (good142 n) (rots142 n) hn h4⟩

end RingSize.Rule43_142

end
