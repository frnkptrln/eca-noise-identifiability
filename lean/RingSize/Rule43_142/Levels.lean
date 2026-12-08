module

public import RingSize.Rule43_142.StatementLevels
public import RingSize.Rule43_142.CorDiv
public import RingSize.TheoremA.Rotation
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
# Rules 43 and 142 on rings with `4 ∤ n`, and the main theorem

Proofs of `W_levels`, `Lemma_levels`, `Corollary_ndiv_k` and `Theorem_main` of `StatementLevels.lean`.

**The proof of `k* = 0` for `4 ∤ n` is not the paper's.** The paper shows that the two levels form the only
closed class `K` of `G_1` (Lemmas `43:lem:slides`, `43:lem:Z`, Theorem `43:thm:levels`), so that `S = K` by
Theorem 2.8, and then reads the codes off states of `K`. Here:

1. some cycle is noise-selected, and by Theorem 2.8 (first sentence) it lies in a closed class of `G_1` that
   consists of noise-selected cycles;
2. by Lemma `43:lem:levels`(d) and (c) this closed class contains a cycle of the lower level and a cycle of
   the upper level (no edge leaves a closed class), so both levels contain a noise-selected cycle;
3. the complement commutes with `F` and preserves the resistance, so by Lemma 2.4 (in its general form) the
   complement of a noise-selected cycle is noise-selected;
4. a state of the lower level has no isolated cell, an interior cell and a wall, so it contains 000 or 111,
   and 001 and 011, or 110 and 100; a state of the upper level has an isolated cell, so it contains 010 or
   101; the complements contain the other codes.

So all eight codes occur in states of noise-selected cycles, and `k* = 0` by Lemma 2.2. This does not show
that `K` is strongly connected, nor `S = K`; it does give `S ⊆ K` (a closed class that contains a
noise-selected cycle meets `K` by (d), and no edge leaves `K` by (b)).

The paper's route is formalized as well, in `Hops.lean`, `Packing.lean`, `Connected.lean` and
`LevelsFull.lean` (`Theorem_levels`, `Corollary_ndiv`); `Theorem_main` does not depend on those files.
-/

public section

namespace RingSize.Rule43_142

open Function RingSize.TheoremA

variable (n : ℕ) [NeZero n]

theorem w_levels : W_levels := by
  intro n hn h4
  unfold wMinus wPlus
  refine ⟨⟨⟨(n - 1) / 4, by omega⟩, by omega, ?_⟩, ⟨⟨(n - 1) / 4 + 1, by omega⟩, by omega, ?_⟩,
    by omega, by omega, by omega⟩
  · rintro w ⟨a, rfl⟩ hw
    omega
  · rintro w ⟨a, rfl⟩ hw
    omega

/-! ### The complement -/

omit [NeZero n] in
theorem cpl_cpl (x : State n) : cpl n (cpl n x) = x := by
  funext i
  exact bit_add_one_add_one _

/-- The complement as a bijection of the states. -/
@[expose] def cplEquiv : State n ≃ State n :=
  ⟨cpl n, cpl n, cpl_cpl n, cpl_cpl n⟩

theorem hammingDist_cpl (x y : State n) : hammingDist (cpl n x) (cpl n y) = hammingDist x y := by
  unfold hammingDist
  congr 1
  ext i
  simp [cpl]

omit [NeZero n] in
theorem contains_cpl (x : State n) (a b c : ZMod 2) (h : Contains n x (a, b, c)) :
    Contains n (cpl n x) (a + 1, b + 1, c + 1) := by
  obtain ⟨i, hi⟩ := h
  obtain ⟨rfl, rfl, rfl⟩ : x (i - 1) = a ∧ x i = b ∧ x (i + 1) = c := by
    simpa [Prod.ext_iff] using hi
  exact ⟨i, rfl⟩

/-! ### Codes at an interior cell, at an isolated cell and at a wall -/

omit [NeZero n] in
theorem interior_code (x : State n) (j : ZMod n) (h : IsInterior n x j) :
    Contains n x (x j, x j, x j) := by
  refine ⟨j, ?_⟩
  rw [← h.1, ← h.2]

omit [NeZero n] in
theorem isolated_code (x : State n) (j : ZMod n) (h : IsIsolated n x j) :
    Contains n x (x j + 1, x j, x j + 1) := by
  refine ⟨j, ?_⟩
  rw [bit_eq_add_one _ _ h.1, bit_eq_add_one _ _ h.2]

theorem bit_wall (a b c : ZMod 2) (h1 : b + c ≠ 0) (h2 : ¬ (b ≠ a ∧ b ≠ c)) : a = b ∧ c = b + 1 := by
  revert h1 h2
  bits3 a b c

theorem bit_wall' (a b c : ZMod 2) (h1 : a + b ≠ 0) (h2 : ¬ (b ≠ a ∧ b ≠ c)) : c = b := by
  revert h1 h2
  bits3 a b c

omit [NeZero n] in
theorem wall_codes (x : State n) (h : NoIsolated n x) (i : ZMod n) (hi : delta n x i ≠ 0) :
    Contains n x (x i, x i, x i + 1) ∧ Contains n x (x i, x i + 1, x i + 1) := by
  have hi' : x i + x (i + 1) ≠ 0 := hi
  obtain ⟨e1, e2⟩ := bit_wall (x (i - 1)) (x i) (x (i + 1)) hi' (h i)
  have h' := h (i + 1)
  unfold IsIsolated at h'
  rw [add_sub_cancel_right] at h'
  have e3 := bit_wall' (x i) (x (i + 1)) (x (i + 1 + 1)) hi' h'
  constructor
  · refine ⟨i, ?_⟩
    rw [e1, e2]
  · refine ⟨i + 1, ?_⟩
    rw [add_sub_cancel_right, e3, e2]

/-! ### Lemma `43:lem:levels` -/

variable {n} in
theorem below_half {f : LocalRule} (hg : Good n f) (x : State n)
    (hper : x ∈ periodicPts (globalMap n f)) (hw : 2 * wallCount n x < n) :
    (∃ j, IsInterior n x j) ∧ NoIsolated n x := by
  have hc := card_P_add n (delta n x)
  have hw' : hammingNorm (delta n x) = wallCount n x := rfl
  have hpos : 0 < (Q n (delta n x)).card := by omega
  obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
  have hint : IsInterior n x (i + 1) := by
    rw [(isolated_interior_iff n x (i + 1)).2, add_sub_cancel_right]
    exact hi
  refine ⟨⟨i + 1, hint⟩, ?_⟩
  rcases hg.per x hper with h | h
  · exact h
  · exact absurd hint (h (i + 1))

variable {n} in
theorem above_half {f : LocalRule} (hg : Good n f) (x : State n)
    (hper : x ∈ periodicPts (globalMap n f)) (hw : n < 2 * wallCount n x) :
    (∃ j, IsIsolated n x j) ∧ NoInterior n x := by
  have hc := card_P_add n (delta n x)
  have hw' : hammingNorm (delta n x) = wallCount n x := rfl
  have hpos : 0 < (P n (delta n x)).card := by omega
  obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
  have hiso : IsIsolated n x (i + 1) := by
    rw [(isolated_interior_iff n x (i + 1)).1, add_sub_cancel_right]
    exact hi
  refine ⟨⟨i + 1, hiso⟩, ?_⟩
  rcases hg.per x hper with h | h
  · exact absurd hiso (h (i + 1))
  · exact h

variable {n} in
theorem levels_b {f : LocalRule} (hg : Good n f) (hn : 5 ≤ n) (h4 : ¬ 4 ∣ n)
    (C : Cyc (globalMap n f)) (hC : C ∈ KLevels n f) (x : State n) (hx : x ∈ C.1) (j : ZMod n)
    (C' : Cyc (globalMap n f)) (hend : EndsOn (globalMap n f) (TheoremA.flip n x j) C') :
    C' ∈ KLevels n f := by
  obtain ⟨⟨-, hlt, -⟩, ⟨-, hgt, -⟩, hpm, -, -⟩ := w_levels n hn h4
  obtain ⟨t, ht⟩ := hend
  have hC' : ∀ y ∈ C'.1, wallCount n y = wallCount n (TheoremA.flip n x j) := by
    intro y hy
    rw [cyc_wall hg C' ht hy, hg.wall]
  have hper := cyc_mem_periodic n _ C hx
  have hflip := lemma_flip n (by omega) x j
  rcases hC with hC | hC
  · have hxw : wallCount n x = wMinus n := hC x hx
    obtain ⟨-, hnoiso⟩ := below_half hg x hper (by omega)
    by_cases hint : IsInterior n x j
    · refine Or.inr fun y hy => ?_
      rw [hC' y hy, hflip.1 hint]
      omega
    · refine Or.inl fun y hy => ?_
      rw [hC' y hy, hflip.2.2 hint (hnoiso j)]
      exact hxw
  · have hxw : wallCount n x = wPlus n := hC x hx
    obtain ⟨-, hnoint⟩ := above_half hg x hper (by omega)
    by_cases hiso : IsIsolated n x j
    · refine Or.inl fun y hy => ?_
      have h1 := hflip.2.1 hiso
      rw [hC' y hy]
      omega
    · refine Or.inr fun y hy => ?_
      rw [hC' y hy, hflip.2.2 (hnoint j) hiso]
      exact hxw

variable {n} in
theorem reach_up {f : LocalRule} (hg : Good n f) (hn : 5 ≤ n) (h4 : ¬ 4 ∣ n) :
    ∀ (k : ℕ) (C : Cyc (globalMap n f)) (w : ℕ), (∀ x ∈ C.1, wallCount n x = w) →
      w + 2 * k = wMinus n → ∃ C' ∈ level n f (wMinus n), Reach (VE n f) C C' := by
  obtain ⟨⟨-, hlt, -⟩, -, -, -, -⟩ := w_levels n hn h4
  intro k
  induction k with
  | zero =>
    intro C w hCw hk
    exact ⟨C, fun x hx => by rw [hCw x hx]; omega, reach_refl _⟩
  | succ k ih =>
    intro C w hCw hk
    obtain ⟨x, hx⟩ := C.nonempty _
    have hxw := hCw x hx
    obtain ⟨C', hG, hC'⟩ := step_up hg (by omega) C x hx (by omega)
    obtain ⟨C'', hC'', hreach⟩ := ih C' (w + 2) (fun y hy => by rw [hC' y hy, hxw]) (by omega)
    exact ⟨C'', hC'', Relation.ReflTransGen.head hG hreach⟩

variable {n} in
theorem reach_down {f : LocalRule} (hg : Good n f) (hn : 5 ≤ n) (h4 : ¬ 4 ∣ n) :
    ∀ (k : ℕ) (C : Cyc (globalMap n f)) (w : ℕ), (∀ x ∈ C.1, wallCount n x = w) →
      w = wPlus n + 2 * k → ∃ C' ∈ level n f (wPlus n), Reach (VE n f) C C' := by
  obtain ⟨-, ⟨-, hgt, -⟩, -, -, -⟩ := w_levels n hn h4
  intro k
  induction k with
  | zero =>
    intro C w hCw hk
    exact ⟨C, fun x hx => by rw [hCw x hx]; omega, reach_refl _⟩
  | succ k ih =>
    intro C w hCw hk
    obtain ⟨x, hx⟩ := C.nonempty _
    have hxw := hCw x hx
    obtain ⟨C', hG, hC'⟩ := step_down hg (by omega) C x hx (by omega)
    obtain ⟨C'', hC'', hreach⟩ :=
      ih C' (w - 2) (fun y hy => by have := hC' y hy; omega) (by omega)
    exact ⟨C'', hC'', Relation.ReflTransGen.head hG hreach⟩

variable {n} in
theorem levelsFor {f : LocalRule} (hg : Good n f) (hn : 5 ≤ n) (h4 : ¬ 4 ∣ n) : LevelsFor n f := by
  obtain ⟨⟨-, hlt, -⟩, ⟨-, hgt, -⟩, hpm, -, -⟩ := w_levels n hn h4
  refine ⟨⟨fun x hper hw => below_half hg x hper (by omega),
    fun x hper hw => above_half hg x hper (by omega)⟩,
    ⟨fun C hC x hx j C' hend => levels_b hg hn h4 C hC x hx j C' hend, ?_⟩, ⟨?_, ?_⟩, ?_⟩
  · intro C hC C' hG
    by_cases hne : C = C'
    · rw [← hne]
      exact hC
    · obtain ⟨x, hx, j, hend⟩ := (VE_eq_one_iff hne).mp hG
      exact levels_b hg hn h4 C hC x hx j C' hend
  · intro C hC
    obtain ⟨x, hx⟩ := C.nonempty _
    have hxw : wallCount n x = wMinus n := hC x hx
    obtain ⟨C', hG, hC'⟩ := step_up hg (by omega) C x hx (by omega)
    exact ⟨C', fun y hy => by rw [hC' y hy]; omega, hG⟩
  · intro C hC
    obtain ⟨x, hx⟩ := C.nonempty _
    have hxw : wallCount n x = wPlus n := hC x hx
    obtain ⟨C', hG, hC'⟩ := step_down hg (by omega) C x hx (by omega)
    exact ⟨C', fun y hy => by have := hC' y hy; omega, hG⟩
  · intro C
    obtain ⟨x, hx⟩ := C.nonempty _
    obtain ⟨a, ha⟩ := wallCount_even n x
    have hCw : ∀ y ∈ C.1, wallCount n y = wallCount n x := fun y hy => cyc_wall hg C hx hy
    have hm : wMinus n = 2 * ((n - 1) / 4) := rfl
    have hp : wPlus n = 2 * ((n - 1) / 4) + 2 := rfl
    rcases le_total a ((n - 1) / 4) with hab | hab
    · obtain ⟨C', hC', hreach⟩ :=
        reach_up hg hn h4 ((n - 1) / 4 - a) C (wallCount n x) hCw (by omega)
      exact ⟨C', Or.inl hC', hreach⟩
    · rcases Nat.eq_or_lt_of_le hab with heq | hlt'
      · obtain ⟨C', hC', hreach⟩ := reach_up hg hn h4 0 C (wallCount n x) hCw (by omega)
        exact ⟨C', Or.inl hC', hreach⟩
      · obtain ⟨C', hC', hreach⟩ :=
          reach_down hg hn h4 (a - ((n - 1) / 4 + 1)) C (wallCount n x) hCw (by omega)
        exact ⟨C', Or.inr hC', hreach⟩

theorem lemma_levels : Lemma_levels :=
  fun n _ hn h4 => ⟨levelsFor (good43 n) hn h4, levelsFor (good142 n) hn h4⟩

/-! ### The codes of the noise-selected cycles -/

variable {n} in
/-- The complement of a state of a noise-selected cycle is a state of a noise-selected cycle. -/
theorem sel_cpl {f : LocalRule} (hg : Good n f) (C : Cyc (globalMap n f)) (hC : C ∈ Sel (VE n f))
    (x : State n) (hx : x ∈ C.1) : ∃ D ∈ Sel (VE n f), cpl n x ∈ D.1 := by
  have hres : ∀ x y : State n,
      resistance n f (cplEquiv n x) (cplEquiv n y) = resistance n f x y := by
    intro x y
    show hammingDist (globalMap n f (cpl n x)) (cpl n y) = hammingDist (globalMap n f x) y
    rw [hg.cplF, hammingDist_cpl]
  obtain ⟨hcyc, -, hinv⟩ := lemma_2_4_general.{0} (State n) (globalMap n f) (resistance n f)
    (cplEquiv n) hg.cplF hres
  have hD : ∀ D : Cyc (globalMap n f), D.1 = cplEquiv n '' C.1 → D ∈ Sel (VE n f) :=
    fun D h => ((hinv C C D D h h).2.2.1).mpr hC
  exact ⟨⟨cplEquiv n '' C.1, hcyc C⟩, hD _ rfl, ⟨x, hx, rfl⟩⟩

variable {n} in
theorem ndivFor {f : LocalRule} (hg : Good n f) (hn : 5 ≤ n) (h4 : ¬ 4 ∣ n) : NdivFor n f := by
  obtain ⟨⟨-, hlt, -⟩, ⟨-, hgt, -⟩, hpm, hge2, -⟩ := w_levels n hn h4
  have hr := resistanceECA n f
  obtain ⟨-, ⟨-, hclosedK⟩, ⟨hcm, hcp⟩, hd⟩ := levelsFor hg hn h4
  -- every noise-selected cycle lies in `K`
  have hsub : Sel (VE n f) ⊆ KLevels n f := by
    intro C hC
    obtain ⟨K', hK', hCK', -⟩ :=
      (theorem_2_8 (State n) (globalMap n f) (resistance n f) hr).1 C hC
    obtain ⟨C', hC', hreach⟩ := hd C
    have hC'K' : C' ∈ K' := reach_mem_of_closed (VE n f) hK'.2.2 hCK' hreach
    exact reach_mem_of_closed (VE n f) hclosedK hC' (hK'.2.1 C' hC'K' C hCK')
  -- a closed class of noise-selected cycles
  have := cyc_nonempty n f
  obtain ⟨C0, hC0⟩ := exists_gammaMin (VE n f)
  have hC0sel : C0 ∈ Sel (VE n f) := hC0
  obtain ⟨Kc, hKc, hC0K, hKsel⟩ :=
    (theorem_2_8 (State n) (globalMap n f) (resistance n f) hr).1 C0 hC0sel
  -- it contains a cycle of each level
  obtain ⟨C1, hC1, hreach⟩ := hd C0
  have hC1K : C1 ∈ Kc := reach_mem_of_closed (VE n f) hKc.2.2 hC0K hreach
  obtain ⟨Dm, hDm, hDmK, Dp, hDp, hDpK⟩ :
      ∃ Dm, Dm ∈ level n f (wMinus n) ∧ Dm ∈ Kc ∧ ∃ Dp, Dp ∈ level n f (wPlus n) ∧ Dp ∈ Kc := by
    rcases hC1 with h | h
    · obtain ⟨Dp, hDp, hG⟩ := hcm C1 h
      exact ⟨C1, h, hC1K, Dp, hDp, hKc.2.2 C1 hC1K Dp hG⟩
    · obtain ⟨Dm, hDm, hG⟩ := hcp C1 h
      exact ⟨Dm, hDm, hKc.2.2 C1 hC1K Dm hG, C1, h, hC1K⟩
  -- a code of a selected state, and the complementary code
  have both : ∀ (C : Cyc (globalMap n f)), C ∈ Sel (VE n f) → ∀ x ∈ C.1, ∀ a b c : ZMod 2,
      Contains n x (a, b, c) → ∀ v : Code, (v = (a, b, c) ∨ v = (a + 1, b + 1, c + 1)) →
        ∃ C ∈ Sel (VE n f), ∃ x ∈ C.1, Contains n x v := by
    intro C hC x hx a b c hcont v hv
    rcases hv with rfl | rfl
    · exact ⟨C, hC, x, hx, hcont⟩
    · obtain ⟨D, hD, hxD⟩ := sel_cpl hg C hC x hx
      exact ⟨D, hD, cpl n x, hxD, contains_cpl n x a b c hcont⟩
  -- a state of the lower level
  obtain ⟨x, hx⟩ := Dm.nonempty _
  have hxw : wallCount n x = wMinus n := hDm x hx
  have hxper := cyc_mem_periodic n _ Dm hx
  obtain ⟨⟨j, hj⟩, hnoiso⟩ := below_half hg x hxper (by omega)
  have hwall : ∃ i, delta n x i ≠ 0 := by
    have hpos : 0 < hammingNorm (delta n x) := by
      have : hammingNorm (delta n x) = wallCount n x := rfl
      omega
    unfold hammingNorm at hpos
    obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
    exact ⟨i, (Finset.mem_filter.mp hi).2⟩
  obtain ⟨i, hi⟩ := hwall
  obtain ⟨hw1, hw2⟩ := wall_codes n x hnoiso i hi
  have hint := interior_code n x j hj
  -- a state of the upper level
  obtain ⟨y, hy⟩ := Dp.nonempty _
  have hyw : wallCount n y = wPlus n := hDp y hy
  have hyper := cyc_mem_periodic n _ Dp hy
  obtain ⟨⟨j', hj'⟩, -⟩ := above_half hg y hyper (by omega)
  have hiso := isolated_code n y j' hj'
  have bx := both Dm (hKsel hDmK) x hx
  have by' := both Dp (hKsel hDpK) y hy
  have codes : ∀ v : Code, ∃ C ∈ Sel (VE n f), ∃ x ∈ C.1, Contains n x v := by
    rintro ⟨p, q, r⟩
    rcases bit_cases p with rfl | rfl <;> rcases bit_cases q with rfl | rfl <;>
      rcases bit_cases r with rfl | rfl
    · exact bx _ _ _ hint _ (by rcases bit_cases (x j) with h | h <;> simp [h, bit_one_add_one])
    · exact bx _ _ _ hw1 _ (by rcases bit_cases (x i) with h | h <;> simp [h, bit_one_add_one])
    · exact by' _ _ _ hiso _ (by rcases bit_cases (y j') with h | h <;> simp [h, bit_one_add_one])
    · exact bx _ _ _ hw2 _ (by rcases bit_cases (x i) with h | h <;> simp [h, bit_one_add_one])
    · exact bx _ _ _ hw2 _ (by rcases bit_cases (x i) with h | h <;> simp [h, bit_one_add_one])
    · exact by' _ _ _ hiso _ (by rcases bit_cases (y j') with h | h <;> simp [h, bit_one_add_one])
    · exact bx _ _ _ hw1 _ (by rcases bit_cases (x i) with h | h <;> simp [h, bit_one_add_one])
    · exact bx _ _ _ hint _ (by rcases bit_cases (x j) with h | h <;> simp [h, bit_one_add_one])
  have h22 := lemma_2_2 n (by omega) f
  exact ⟨hsub, ⟨⟨Dm, hKsel hDmK, hDm⟩, ⟨Dp, hKsel hDpK, hDp⟩⟩, codes,
    fun v => (h22.1 v).mpr (codes v), h22.2.1.mpr codes⟩

theorem corollary_ndiv_k : Corollary_ndiv_k :=
  fun n _ hn h4 => ⟨ndivFor (good43 n) hn h4, ndivFor (good142 n) hn h4⟩

/-! ### Theorem `43:thm:main` -/

variable {n} in
theorem kStar_div {f : LocalRule} (hg : Good n f) (h4 : 4 ∣ n) : kStar n f = 1 :=
  (corDivFor hg h4 ⟨X n, X_cycle hg h4⟩ rfl).2.2.2.2

variable {n} in
theorem kStar_ndiv {f : LocalRule} (hg : Good n f) (hn : 4 ≤ n) (h4 : ¬ 4 ∣ n) : kStar n f = 0 := by
  have hn5 : 5 ≤ n := by
    rcases Nat.eq_or_lt_of_le hn with h | h
    · exact absurd ⟨1, by omega⟩ h4
    · exact h
  exact (ndivFor hg hn5 h4).2.2.2.2

theorem theorem_main : Theorem_main := by
  intro n _ hn
  have key : ∀ {f : LocalRule}, Good n f → (kStar n f = 1 ↔ 4 ∣ n) := by
    intro f hg
    constructor
    · intro h1
      by_contra h4
      have h0 := kStar_ndiv hg hn h4
      omega
    · exact kStar_div hg
  exact ⟨⟨fun h4 => ⟨kStar_div (good43 n) h4, kStar_div (good142 n) h4⟩,
    fun h4 => ⟨kStar_ndiv (good43 n) hn h4, kStar_ndiv (good142 n) hn h4⟩⟩,
    ⟨key (good43 n), key (good142 n)⟩⟩

end RingSize.Rule43_142

end
