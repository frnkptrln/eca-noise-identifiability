# Verification: the Lean statements of Section "Rules 43 and 142" against the paper

Reader: Claude, in a session separate from the one that wrote the Lean files. 8 December 2026.

Branch `lean-43-142`, on top of 18a4a6b, with the new files uncommitted. I checked the five statement files
`lean/RingSize/Rule43_142/Statement.lean` (St), `StatementCrystal.lean` (SC), `StatementHeal.lean` (SH),
`StatementLevels.lean` (SL) and `StatementSlides.lean` (SS), their 27 statements and their definitions, against
`paper/ring_size_paper.tex`, subsection `sec:43` (l. 600–1026) and Setting (l. 176–327). I also checked
`lean/AxiomCheckRule43_142.lean` and the new last section of `lean/README.md` (l. 629–887), in particular its 19
"Differences from the paper". "l." without a file name is a line of the paper. "TA" is
`lean/RingSize/TheoremA/Statement.lean`. I did not change any `.lean` file, the paper or the README.

## Summary

None of the 27 statements is WRONG TARGET, STRONGER/DIFFERENT in a harmful way, or WEAKER beyond what the README
states. 23 say what the paper says. Two keep the paper's content and differ in form (`Lemma_slides`, `Lemma_Z`).
For both, the Lean statement is at least as strong as anything the paper's later proofs take from the lemma. The
one gap is the clause "z has no isolated cell and w walls" of `43:lem:Z`, which is not stated. The README says so,
and Python confirms the clause for n = 5..15. `RotZ_spec` is a check of a definition and `Corollary_ndiv_k` is an
extra statement that is not in the paper; both are correct as stated. `Theorem_main` says exactly what the paper's
Theorem `43:thm:main` says: both cases, both rules, and the "iff".

Mechanically everything is clean. There is no `sorry`, `axiom`, `decide`, `native_decide`, `set_option`, `unsafe`
or `implemented_by`. `lake build` replays without error. The axiom check prints exactly the README's output, with
only `propext`, `Classical.choice` and `Quot.sound`. `lean/wip/` is not imported.

An independent Python model reproduces every checked conclusion of the main statements for n = 4..16 (`Lemma_slides`
for n = 3..10), with 320 checks and 0 failures. It agrees with all 34 records of rules 43 and 142 in
`data/fw_sweep.csv`. That includes `S = K` for 4 ∤ n, compared through `n_stable`, which the README says was not
compared.

Findings are wording only (W1–W3 below).

## Method

1. I read each statement file line by line next to the paper. I unfolded the definitions down to Mathlib: from TA
   `globalMap`, `ruleOfNumber`, `Code`, `Contains`, `D`, `flip`, `resistance`, `R`, `pathRes`, `IsCycle`, `Cyc`,
   `EndsOn`, `Vc`/`VE`, `G1`, `Reach`, `IsClosedClass`, `IsInTree`, `treeWeight`, `gamma`, `gammaMin`, `Sel`,
   `numCycles`, `kIndex`, `kStar`; `rot` from `StatementRotation.lean`; `State` and `e` from
   `RingSize/Statement.lean`; Mathlib's `periodicPts`, `hammingNorm`, `IsLeast`, `Set.ncard`,
   `Relation.ReflTransGen`.
2. The new files define no new version of any of these. Each of them is used from `RingSize.TheoremA` / `RingSize`.
   I grepped for definitions of `rot`, `e`, `cpl`, `delta`, `P`, `Q`, `X` and `level` outside the statement files
   and found no shadowing. The definitions of "cycle", "selected", K-index `k_v`, `k*`, resistance and `G_1` are
   therefore the ones checked in `VERIFICATION_lean_theorem_a.md` and the two rule-154 reports. They match Setting
   2.1–2.4 (l. 179–251).
3. I read the proof of `ndivFor` (`Levels.lean` l. 282 ff.) to check the README's account of the shorter route.
4. Python: `verify_lean_43_142/model.py`, written from the paper and the Lean definitions, with no repository code.
   Details are in section E.

## A. Statements (verdicts)

| Statement (file:line) | Paper | Verdict |
|---|---|---|
| `Rule_table` (St:120) | table l. 605–609 | FAITHFUL. All 16 values were compared, and the bits of 142 = 10001110₂ and 43 = 00101011₂ check out. |
| `Lemma_R` (St:130) | `43:lem:R` | FAITHFUL (`1 - b` in `ZMod 2`). |
| `WallCount_even` (St:139) | "Walls" l. 624 | FAITHFUL, for every n ≥ 1. |
| `Delta_cpl_flip` (St:144) | l. 625, `43:eq:flip` | FAITHFUL. |
| `Isolated_interior_iff` (St:152) | l. 634 | FAITHFUL. The run remarks on l. 635–636 are not stated (README "Not formalized"). |
| `Rule184_226_local` (St:159) | l. 639–642 | FAITHFUL. 184 = codes {011, 100, 101, 111} and 226 = {001, 101, 110, 111} were checked against `g_184`, `g_226`. |
| `G226_refl` (St:166) | l. 642 | FAITHFUL. |
| `Lemma_wall` (St:172) | `43:lem:wall` | FAITHFUL. |
| `Lemma_cons` (St:184) | `43:lem:cons` | FAITHFUL WITH STATED DEVIATION (item 5). |
| `Lemma_flip` (St:198) | `43:lem:flip` | FAITHFUL WITH STATED DEVIATION (items 1 and 4). n ≥ 2 includes the paper's n ≥ 3. "−2" is written `w' + 2 = w`. The README's claim that the statement is false for n = 1 is right: the only cell is interior and both wall counts are 0. |
| `Lemma_pairs` (St:215) | `43:lem:pairs` | FAITHFUL WITH STATED DEVIATION (item 3). The four translates were checked: `P(d)−1` ↔ `i+1 ∈ P(d)` and so on. The cardinal equations are written without subtraction, which is exact. |
| `Lemma_pww` (St:238) | `43:lem:pww` | FAITHFUL. `σ = rot`, `σ⁻¹ = rotInv`, and the four cases match. |
| `Lemma_per_ab` (St:254) | `43:lem:per`(a),(b) | FAITHFUL WITH STATED DEVIATION (item 8). The "iff" for σ and the complement covers σ⁻¹. |
| `RotZ_spec` (St:269) | none (a check of `rotZ`) | Correct check. It quantifies over every n including n = 0 (W1). |
| `Lemma_per_c` (St:278) | `43:lem:per`(c) | FAITHFUL WITH STATED DEVIATION (item 9). It is not vacuous: `C = orbit u` exists because u is periodic, and `Cbar` exists because the statement also asserts that ū is periodic. "The cycle of u" is unique, so "∀ C ∋ u" says the same as the paper. |
| `Lemma_half` (SC:42) | `43:lem:half` | FAITHFUL (items 1, 10). `n/2` is exact for even n. "Contain only the codes" is one-directional, as in the paper. |
| `Theorem_crystal` (SC:87, `CrystalFor` SC:66) | `43:thm:crystal` | FAITHFUL WITH STATED DEVIATION (items 11, 12). It is not vacuous: the first conjunct asserts `IsCycle X`, so a `CX` exists. (2) has the hypothesis "all states of C have w walls", which every cycle satisfies by `Lemma_cons`. The path has k edges with `2w + 4k = n` or `2w = n + 4k`, which is `k = |w − n/2|/2` without division. `G1` edges have V = 1, so consecutive cycles differ (V(C, C) = 0). Including C = X is harmless. |
| `Corollary_div` (SC:105, `CorDivFor` SC:93) | `43:cor:div` | FAITHFUL (item 11). All eight `k_v` match in the order of `Code`, and `m − 1` is natural subtraction with m ≥ 1. It is non-vacuous only together with `Theorem_crystal`(1) (W2). |
| `Proposition_heal` (SH:25) | `43:prop:heal` | FAITHFUL WITH STATED DEVIATION (item 13). `IsLeast` also asserts that τ exists. Rule 43: left → 1, right → n/2 − 1. Rule 142: the reverse, as in the paper. For n = 4, n/2 − 1 = 1, as on l. 882. |
| `W_levels` (SL:37) | l. 890–892 | FAITHFUL WITH STATED DEVIATION (item 14; η omitted). `2⌊(n−1)/4⌋` was checked by hand for n = 5, 6, 7, 9, 10, 11. The natural subtraction `n − 1` is harmless because n ≥ 5. |
| `Lemma_levels` (SL:74, `LevelsFor` SL:56) | `43:lem:levels` | FAITHFUL WITH STATED DEVIATION (item 15). (a)–(d) match; (b) has both sentences. |
| `Corollary_ndiv_k` (SL:96) | not a paper statement | Correct as stated, and the README labels it as not the paper's. It is used only for the shorter route. |
| `Theorem_main` (SL:102) | `43:thm:main` | FAITHFUL, word for word: n ≥ 4, `4∣n → k* = 1`, `4∤n → k* = 0`, and `k* = 1 ↔ 4∣n`, each for rules 43 and 142. |
| `Lemma_slides` (SS:69, `Slides` SS:29, `SlidesFor` SS:37) | `43:lem:slides` | FAITHFUL WITH STATED DEVIATION (item 18). See B.1. |
| `Lemma_Z` (SS:87, `ZFor` SS:73) | `43:lem:Z` | FAITHFUL WITH STATED DEVIATION (item 19): stronger in its main clause, but it lacks the clause about z. See B.2. |
| `Theorem_levels` (SS:98) | `43:thm:levels` | FAITHFUL. `IsClosedClass` includes non-emptiness. |
| `Corollary_ndiv` (SS:112) | `43:cor:ndiv` | FAITHFUL. |

Traps I looked for and did not find:

* Vacuous `∀ CX`, `∀ C Cbar` or `∀ y`: each is inhabited, by `IsCycle X`, by the periodicity of u and ū, and by
  non-empty instances in Python.
* A weakened "iff": `Lemma_pww`, `Lemma_per_ab`(a), `Lemma_half` and `Theorem_main` all keep "iff".
* Quantifier order.
* Ring-size ranges: 4 ≤ n ∧ 4∣n; 5 ≤ n ∧ ¬4∣n; 3 ≤ n for slides.
* Natural subtraction: `n/2 − 1` under 4∣n, `n − 1` under n ≥ 5, `numCycles − 1`, and `kIndex` (exact by
  `KIndex_subtraction_exact`).
* `ZMod n` at n = 0 or 1: only `RotZ_spec` admits n = 0, and it is true there.
* The orientation of σ, σ⁻¹ and `Contains` codes `(x_{i−1}, x_i, x_{i+1})`.

## B. The three announced deviations

**B.1 `Lemma_slides`(a), (b).** `Slides` is the reflexive-transitive closure of single slides, and each step
requires both states periodic and equal wall counts, which is the paper's definition of a slide (l. 920). Consider
the normal form in (a): q is interior, and every interior p ≠ q has p + 1 interior. Then the interior cells form an
arc ending at q, or the whole ring (the constant state). In a state without an isolated cell, the interior cells of
different runs are separated by run boundaries. So all interior cells lie in one run of length ≥ 3, and every other
run has length exactly 2. These are the run lengths (n − 2w + 2, 2, …, 2). For (b), with no interior cell the runs
have lengths 1 and 2, and the isolated cells are the runs of length 1. An arc of isolated cells gives
(2, …, 2, 1, …, 1).

The hypotheses differ only at the edges:
* Lean (a) needs an interior cell q. It misses the paper's case n = 2w with no interior cell, which is already in
  normal form, and it adds w = 0.
* Lean (b) needs an isolated cell, which is equivalent to w > n/2 when there is no interior cell. It adds w = n.

Lean also fixes where the long run (or the block of 1-runs) ends, at a cell q of one's choice. The paper only says
"read from some cell on", so Lean is stronger here (W3). Step 1 of `43:thm:levels` needs (a) for states with w_-
walls, which have an interior cell by `43:lem:levels`(a), so the hypothesis is met. Step 2 uses (b) under the same
condition. The README is accurate. **At least as strong as needed.**

**B.2 `Lemma_Z`.** Lean states that for *every* y without an isolated cell and with w_- walls, the cycles of y and ȳ
reach each other in `G_1`, with paths of length 0 allowed. By `43:lem:levels`(a) and `Lemma_per_ab`(a), these y are
exactly the states of lower-level cycles. So the statement is "every lower-level cycle is mutually reachable with
its complement", which contains the paper's case y = z. The paper's clause "z has no isolated cell and w walls" is
not in the library. `wip/Rule43_142_Levels.lean` defines `zState`, and I checked it against l. 952: η + 2 zeros,
then `(1100)^((w−2)/2) 11`. It states the clause without a proof. Python confirms the clause for n = 5..15, 4 ∤ n.
`43:thm:levels` uses only the reachability between Z and Z̄, and the Lean statement gives it for every
lower-level cycle. **Stronger than needed. The missing clause is listed in the README ("Not formalized") and in the
doc comment.**

**B.3 `Theorem_main` by a shorter route.** The proof does not matter for the statement, which is word for word the
paper's (table A). I read `ndivFor` (`Levels.lean` l. 282–). It goes as the README says:
* by Theorem 2.8, part 1, some selected cycle lies in a closed class of selected cycles;
* by `43:lem:levels`(d) and (c) that class contains a cycle of each level;
* `sel_cpl` makes the complement of a selected cycle selected;
* the codes are read off a lower-level state (interior cell, no isolated cell, a wall) and an upper-level state
  (isolated cell), with their complements.

The full route is also proved (`Theorem_levels`, `Corollary_ndiv`), so the paper's chain exists in Lean as well.

## C. The 19 listed differences

| Item | Accurate? |
|---|---|
| 1 Ring sizes | Yes, except that `RotZ_spec` is for every n ≥ 0, not n ≥ 1 (W1). `Rule_table`, `Lemma_R` and `Rule184_226_local` have no n. |
| 2 `hammingNorm` | Yes. |
| 3 P, Q, N, N′ | Yes. |
| 4 `Lemma_flip` in ℕ | Yes. |
| 5 `Lemma_cons` | Yes. |
| 6 Rules 184/226 | Yes; checked bit by bit. |
| 7 `periodicPts` | Yes. |
| 8 `Lemma_per_ab` | Yes. |
| 9 `Lemma_per_c` | Yes. |
| 10 `x̂`, X | Yes. |
| 11 the cycle X | Yes. See W2 for `Corollary_div` taken alone. |
| 12 `Theorem_crystal`(2) | Yes. |
| 13 `Proposition_heal` | Yes. |
| 14 `w_-`, `w_+` | Yes. |
| 15 Levels | Yes. |
| 16 `Theorem_main` | Yes. |
| 17 "For both rules" | Yes. |
| 18 `Lemma_slides` | Yes. It does not mention that Lean fixes the position q (W3). |
| 19 `Lemma_Z` | Yes. |

Unlisted differences, all harmless and wording only:
* **W1.** `RotZ_spec` (St:269) has `∀ (n : ℕ)` without `NeZero`, so it includes n = 0. The file header (St:20–22)
  and README item 1 say "every n ≥ 1". The statement is true and is only a check of a definition.
* **W2.** `Corollary_div` (SC:105) quantifies over every `CX` with `CX.1 = X` and does not itself assert that X is a
  cycle. It is non-vacuous only through `Theorem_crystal`(1), and README item 11 says that. This is the same
  pattern as finding 1 of `VERIFICATION_lean_rule154_full.md`. A sentence in the doc comment of `CorDivFor` would
  close it.
* **W3.** `Lemma_slides`(a), (b) put the end of the long run, or of the block of 1-runs, at a chosen cell q. This is
  stronger than "read from some cell on". The Lean forms also cover the constant state (a) and the alternating
  state with w = n (b), which the paper excludes. Item 18 mentions only that the hypotheses were replaced.

## D. Mechanical checks

* I grepped all 18 files in `RingSize/Rule43_142/` and `AxiomCheckRule43_142.lean`. There is no `sorry`, `admit`,
  `axiom`, `native_decide`, `decide`, `unsafe`, `implemented_by`, `extern`, `opaque`, `set_option`, `instance`,
  `attribute` or `notation`. What remains:
  * two tactic `macro`s (`bits3`, `bits4`, `Bits.lean` l. 104, 111), which do case splits;
  * `open Classical in` and one `noncomputable def mu` in `Packing.lean` l. 44–105, a termination measure inside a
    proof.

  None of these touches a statement.
* `lake build` (`LEAN_NUM_THREADS=2`; no other build was running) ended with `Build completed successfully (3110
  jobs).`, exit 0, and printed no warning or error. Log: `verify_lean_43_142/lake_build.log`.
* `lake env lean -j2 AxiomCheckRule43_142.lean` exited 0. It has 27 `#check (thm : Stmt)` lines, each giving a
  theorem with the `def … : Prop` of the same name, so the type is that constant and not a restated type. The 27
  `#print axioms` lines print only `[propext, Quot.sound]` or `[propext, Classical.choice, Quot.sound]`, with no
  `sorryAx` and no `Lean.ofReduceBool`. The output is identical, line for line, to the block in README l. 833–886
  (diffed). Log: `verify_lean_43_142/axiom_check.log`.
* `lean/wip/Rule43_142_Levels.lean` is not imported by `RingSize.lean`. The library target `RingSize` (lakefile)
  has default roots, so `wip/` is not built.
* `git diff` changes only `lean/README.md` (+272 lines) and `lean/RingSize.lean` (+18 imports). The paper is
  unchanged.

## E. Python model

`verify_lean_43_142/model.py` (outputs in `verify_lean_43_142/out/`):
* States are ints, with bit i = cell i.val.
* F is built from `ruleOfNumber` (bit `4a+2b+c`) and `(Fx)_i = f(x_{i−1}, x_i, x_{i+1})`.
* Cycles are orbits of periodic points.
* R(A → ·) is computed exactly by iterating "pull back through F, then a Hamming distance transform" to a fixed
  point. For n = 4, 5, 6 it was cross-checked against Dijkstra on the complete step graph with weight H(Fx, y), for
  every cycle and every state: 0 mismatches (`crosscheck_R.py`).
* `V(C, C') ≥ 1` off the diagonal was asserted. Hence γ(C) ≥ m − 1, with equality iff every cycle reaches C in
  `G_1`. This gives `Sel` and γ_min = m − 1 directly from the definition, without using Theorem A.
* k_v was computed from the selected cycles. Non-selected cycles contribute ≥ 1, so this is exact whenever the value
  is ≤ 1, which was asserted.
* Closed classes are the sink components of `G_1`.

The checks, for rules 43 and 142:
* `Lemma_per_ab`(a), for n = 3..16.
* For 4 ∣ n (n = 4, 8, 12, 16): `Theorem_crystal` (1), (2) (a monotone `G_1` path with exactly |w − n/2|/2 edges
  from every cycle) and (3); `Corollary_div` (Sel = {X}, γ_min = m − 1, k = 1-0-1-0-0-1-0-1, k* = 1);
  `Proposition_heal` (all n·4 pairs (x, j), with both cell types present).
* For 4 ∤ n (n = 5..15): `Lemma_levels`(a)–(c); `Theorem_levels` (the closed classes are exactly [K]);
  `Corollary_ndiv` (Sel = K, γ_min = m − 1, all codes in K, k_v = 0); `Lemma_Z` in the Lean form (every state
  without an isolated cell with w_- walls); and the paper's z.
* `Theorem_main` for n = 4..16.
* `Lemma_slides`(a), (b) in the Lean form, by search over the slide graph for every (x, q), n = 3..10.

Result: 320 checks, 0 failures (`out/model_3_12.txt`, `out/model_13_16.txt`). For comparison only, n = 3 gives
k* = 0 for both rules (`out/n3_info.txt`).

`data/fw_sweep.csv`:
* n = 4..16: m, γ_min, `n_stable`, k* and the eight `k_c` agree with the model for every record (26 records).
  For 4 ∤ n, `n_stable` = |K|, so `S = K` is confirmed against the data.
* All 34 records, n = 4..20: they agree with what `Corollary_div`, `Corollary_ndiv` and `Theorem_main` assert,
  with 0 disagreements (`csv_vs_statements.py`, `out/csv_vs_statements.txt`).

## Files

`VERIFICATION_lean_43_142.md` (this report);
`verify_lean_43_142/{model.py, crosscheck_R.py, csv_vs_statements.py, lake_build.log, axiom_check.log}`; and
`verify_lean_43_142/out/{model_3_12.txt, model_13_16.txt, crosscheck_R.txt, csv_vs_statements.txt, n3_info.txt}`.
