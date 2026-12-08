# Verification of `proofs_open_35_22/`: class 35 (Theorem 35, Corollary 35) and class 22 (partial)

Worktree `/home/claude/wt-open-a`, branch `open-cases-a`, 8 December 2026, 13:58 to 14:10 CET. Objects:
`proofs_open_35_22/PROOF_35.md` (P35), `proofs_open_35_22/PROOF_22.md` (P22), `README.md` and `CONJECTURE_35.md`
of that directory. Definitions: `paper/ring_size_paper.tex`, Section `sec:setting` (read first). Own code and
outputs: `verify_open_35_22/`. No existing file was changed; nothing was committed.

## 0. Verdict

* **Theorem 35: PROVED.** Every lemma (1 to 12) and every step of Sections 4 and the Corollary was re-derived by hand
  from the rule table and found correct, including the two steps the author flagged (Lemma 5, Lemma 11). No ERROR,
  no GAP that affects a statement. The findings are wording and labelling only (W1 to W4, Section 4).
* **Corollary 35 (rules 49, 59, 115): PROVED.** Conjugation argument correct; rule numbers recomputed.
* **P22:** every statement labelled PROVED (22.1 to 22.8) is correct; everything that depends on R(n) is labelled
  conditional (22.9) or computed (22.10, R(n)), in the table, in the proofs and in `README.md`. One attribution
  nit (W5).
* **Own computation** (no import of the author's code): rule 35 from the definitions, n = 3..18 (exact potentials
  by Chu-Liu/Edmonds for n <= 12); structural checks of every numbered claim, all states, n = 3..20; sampled to
  n = 64. All agree with Theorem 35 and with `data/ring_size/mechanisms.csv` (n = 8..18).
* **Author's outputs reproduced:** all nine scripts rerun; 8 of 9 output files byte-identical, the ninth
  (`check22_graph.txt`) differs only in four wall-clock timings.

## 1. What has to be shown, and whether P35 uses the paper's notions

From `eq:kv`: k_v = min over all cycles C of [gamma(C) + R(C -> D_v)] - gamma_min, k* = max_v k_v. With
`lem:kzero`, "k* = 1 iff 3 | n" (and k* = 0 otherwise) needs: (i) Sel; (ii) if 3 | n, a code v that no state of a
selected cycle contains (k_v >= 1), and for every such v a selected state one flip of which contains v (k_v <= 1);
(iii) if 3 does not divide n, every code is contained in a selected cycle. P35 obtains Sel from Theorem A
(`thm:A`), whose only hypothesis is that G1 has a unique closed class; P35 proves exactly that hypothesis (Part 3,
via Lemma 8) and then uses the conclusion as stated (Sel = K, gamma_min = m - 1). G1 is used through `lem:edge`
(both directions as stated in the paper); k_v only through `lem:kzero` (both halves as stated). The rule number
convention (bit 2^(4a+2b+c)), the rotation sigma, codes, "contains", resistance and noise model in P35 Section 0
match the paper verbatim. No different notion of "selected" or of k_v is used. Rule 35 = 00100011: f = 1 on
000, 001, 101, i.e. (0.1); checked.

## 2. Line-by-line review of P35

| item | verdict | notes |
|---|---|---|
| (0.1) | CONFIRMED | recomputed from 35 = 32 + 2 + 1 |
| Lemma 1 (run map, (2.1)) | CONFIRMED (proof complete; positions checked n = 3..14, run count n = 3..18) | first cell of a 0-run: (1,0,x_{c+1}) -> [q_i = 1]; other cells (0,0,*) -> 1. kappa = 1 and q = 1 needs the two neighbours of the 0 to be distinct from it, true for n >= 3 |
| Lemma 2 (S, F^2 = sigma) | CONFIRMED (n = 3..18 exhaustive, sampled to 64) | start of run i of F^2 x = s_{i+1} + 1, length p_{i+1}; index shift harmless |
| Lemma 3 (W, F = sigma^{-1}; S ∩ W = crystal) | CONFIRMED (n = 3..18) | S_i = s_{i+1} - 1 checked for q_i = 1 and 2 |
| Lemma 4 | CONFIRMED | Q_i = 1 iff (p_{i+1}, q_{i+1}) = (1,1) |
| Lemma 5 (periodic states) | CONFIRMED (n = 3..18, every state) | see 2.1 |
| Lemma 6 (a)-(d) | CONFIRMED (n = 3..18) | (b): n = kappa + c + 2(kappa - c); (d) at 3 kappa = n the end cycle is the crystal, in S and W |
| Lemma 7 | CONFIRMED | two distinct boundary indicators for n >= 3 |
| Lemma 8 (down) | CONFIRMED (n = 3..18) | 101-flip at kappa = 1 gives 1^n (kappa 0), covered; x^(t) stay in S |
| Lemma 9 (up) | CONFIRMED (n = 3..18) | q_i = 2 forces p_i >= 2, and Q_{i-1}(Fx) = p_i + 1 >= 3 |
| Lemma 10 (S-levels) | CONFIRMED; levels strongly connected *inside* the level, n = 3..18 | s_1 never moves since (b) is not applied to run kappa; q_kappa = n - 3 kappa + 2 |
| Lemma 11 (hop) | CONFIRMED (every W-state with c >= 1 and every block 100, n = 3..18: 1 640 hops; random hops n = 19..64 within the 2 598 samples of `v35_sample.py`) | see 2.2 |
| Lemma 12 (W-levels) | CONFIRMED (n = 3..18, inside the level) | gap bookkeeping: the 10 at j_t moving back h blocks gives g_{t-1} - h, g_t + h; checked by hand |
| Thm 35.1, 35.2 | CONFIRMED (n = 3..18 exhaustive) | |
| Thm 35.3 (unique closed class K = {kappa <= ceil(n/3)}, Sel = K, gamma_min = m - 1, complement = W-words with c >= a0 + 3) | CONFIRMED; Sel and gamma_min from the definitions n = 3..18, necklace count n = 3..18 | K ⊂ L: at 3 kappa = n the state may be in S, but then it is the crystal, in W; L ⊂ K: k - 1 < ceil(n/3) gives 3(k - 1) < n |
| Thm 35.4 (all k_v) | CONFIRMED from the definitions n = 3..18 | e_0 codes need n >= 4 (000 at cell 2; 011, 110 of F e_0), stated; n = 3 separately: k = 1 exactly on 011, 101, 110 (Edmonds) |
| Corollary 35 | CONFIRMED (rules 49, 59, 115 from the definitions, n = 3..15; Edmonds n <= 11) | reflection: g(a,b,c) = f(c,b,a); complement: g = 1 - f(1-a,1-b,1-c); codes map, D_v -> D_{phi(v)}, H invariant. k_101 = 1 for 49, k_010 = 1 for 59, 115 at 3 | n, n >= 6; at n = 3 the complemented set {001, 010, 100} |

### 2.1 Lemma 5, Claim(d) (flagged by the author)

Checked index by index. With Lemma 1's numbering (run i of Fy lies in 0-run i of y): (B) I(Fy) = I(y) - 1 uses (A)
for y, valid because c is constant on the cycle. Induction step at the pair j - d - 1 = (p, q) of y:
P_{j-1-d}(y') = max(q - 1, 1) = 1 gives q <= 2; P_{j-2-d}(y'') = max(Q'_{j-2-d} - 1, 1) with
Q'_{j-2-d}(y') = p_{j-1-d}(y) + [q_{j-1-d}(y) >= 2] = p + [q >= 2], so p + [q >= 2] <= 2; with (A) for q = 1 this
gives (p, q) in {(1,1), (1,2)}. The hypothesis is applied to y' and y'' at j - 1 in I(y') and j - 2 in I(y''),
both legitimate as Claim(d) quantifies over all periodic states. d = kappa - 1 covers all indices mod kappa,
including wrap-around. Complete.

### 2.2 Lemma 11, the hop (flagged by the author)

Recomputed (i) and (ii) from (2.1): for A(r; v), Q_m = (1 + [m+1 = r]) + [v_{m+1} = 2] = v_{m+1} + [m+1 = r]; if
v_r = 1 the image is W with Q = tau v^(r) (Q_{r-1} = 2); if v_r = 2 it is B(r-1; tau v), defined because
(tau v)_{r-1} = v_r = 2. For B(r; v): P_r = 2, all other P = 1, Q_{r-1} = 1 + [q_r >= 2] = 2 = v_r; image
A(r; tau v). Two steps: A(r; v) -> A(r-1; tau^2 v), (tau^2 v)_{r-1} = v_{r+1}; after 2t steps the entry at r - t is
v_{r+t}; one more step gives tau(tau^{2t} v)^(r-t) = tau^{2t+1} v^(r+t). The flipped state is A(i+1; v) with
v_i = 1 (kappa >= 2 because u_i = 2 and c >= 1); the first index from i+1 on with v = 1 is j (i comes last in that
order). Off-by-one free. Exhaustive check of the stated end cycle for every W-state with c >= 1 and every block
100 for n <= 18, and random hops to n = 64, all agree.

### 2.3 Part 3 and Part 4

Unique closed class: every closed class contains C_0 (Lemma 8), classes are disjoint. Correct. The remark in
Section 7.1 that the value of k* (Part 4) does not need Lemmas 11, 12 is right: K ⊂ L needs only Lemmas 6, 7;
a top-level cycle in K needs only Lemma 9 and the reachability description of K (see W2). Part 4 for 3 | n: no
selected cycle contains 101 (3 kappa <= n), and e_0 + e_2 = 1010...0 contains 101; e_0's cycle is selected
(kappa = 1). n = 3: Sel = {C_0, {100, 010, 001}}, 110 is the flip of 100 at cell 1; recomputed.

## 3. Independent computation

Scripts in `verify_open_35_22/`, written from the paper's definitions and the statements of P35/P22 before any of
the author's scripts or outputs were opened (I had read all of P35 and P22, including their check tables, and the
README; no other file of `proofs_open_35_22/`). No import from the repository or from `proofs_open_35_22/scripts`.

* `v35_direct.py RULE N0 N1 [NV] [NE]`: global map from the rule number; periodic states by iterating the image;
  cycles; **R from the definitions** by an exact shortest-path computation on the full state graph (step x -> y
  costs H(Fx, y); implemented as "min over preimages, then the L1 distance transform on the cube", iterated to a
  fixpoint); the full matrix V(C, C') for n <= NV; G1 = {V = 1} compared with the G1 of `lem:edge` (equal for
  every n checked, i.e. also an independent check of `lem:edge`); gamma: (a) exact Chu-Liu/Edmonds per root for
  n <= NE; (b) for larger n the elementary argument: V >= 1 off the diagonal (checked), so every in-tree weighs
  >= m - 1, with equality at root C iff every cycle reaches C by V = 1 edges; this gives Sel and gamma_min = m - 1
  exactly, without Theorem A, and k_v exactly whenever min_{C in Sel} R(C -> D_v) <= 1 (always the case for rule 35).
* `v35_struct.py N0 N1`: Theorem 35.1-35.3 and Lemmas 1-12 as statements, on all 2^n states; levels strongly
  connected inside the level; hop end cycles; necklace count of the unselected cycles; codes on K.
* `v35_sample.py`: orbit end points, F^2 = sigma / F = sigma^{-1}, 101 iff 3 kappa > n, hops; n = 19..64, 2 598
  samples (evidence only).
* `mutation_test.py`: the structural checker with rule 35 replaced by 43, 49, 34, 33: 250, 210, 145 failed checks
  and one abort; the checks are not vacuous.
* `v22.py`, `v22_line.py`: rule 22 (Section 5).
* `cmp_csv.py`: own results against `data/ring_size/mechanisms.csv`.

Results (files `out_*.txt`):

| check | range | result |
|---|---|---|
| rule 35: m, Sel, gamma_min = m - 1, unique closed class = Sel, all k_v, k* from the definitions | n = 3..18 (full V matrix for every n, n = 16 in a separate run; Edmonds n <= 12) | k* = 1 exactly at n = 3, 6, 9, 12, 15, 18; k_101 = 1 the only positive index at n >= 6; n = 3 as stated; `out_v35_direct_rule35*.txt` |
| Theorem 35.1-35.3, Lemmas 1-12 | n = 3..20 all states (run map with positions n <= 14) | ALL OK, `out_v35_struct.txt`, `out_v35_struct_19_20.txt`; at n = 19, 20 the closed class (1160 of 1168, 1929 of 1944 cycles) equals L and matches `n_selected` of `mechanisms.csv` |
| sampled | n = 19..64 | 0 failures, `out_v35_sample.txt` |
| rules 49, 59, 115 from the definitions | n = 3..15 (Edmonds n <= 11) | k* = [3 | n], code 101 resp. 010; `out_v35_direct_conjugates.txt` |
| `mechanisms.csv`, rule 35 (cycles, n_selected, gamma_min, kstar, k_c, cover) | n = 8..18 | 11/11 rows agree, `out_cmp_csv.txt` |
| `mechanisms.csv`, rule 22 (cycles, n_selected, cover, kstar >= 1, gamma_min = m - 1) | n = 8..22 | 15/15 rows agree |

## 4. Wording and labelling findings (no effect on any result)

* **W1** (P35 line 88-89, also README): "Every lemma was in addition checked exhaustively for n = 3..18." The
  table in Section 5 is accurate, the summary is not: Lemma 1 with positions was checked to n = 14, the
  definitions-level computation (Theorem 35.3-35.4 without Theorem A) to n = 13, Corollary 35 to n = 11.
  Suggest: "checked exhaustively for n = 3..18 (Lemma 1 with positions n <= 14; from the definitions n <= 13)".
  (This verification extends the definitions-level check to n = 18.)
* **W2** (P35 Section 7.1): "Parts 1, 2 and 4 do not use Lemmas 11 and 12." True, but the written Part 4 cites
  "Part 3" as a whole ("The cycles with top runs are selected ... (Part 3)"), whose L ⊂ K step uses Lemma 12 at
  n ≡ 1 (mod 3). To make the remark checkable, Part 4 should say: some top-level cycle is reachable from C_0 by
  Lemma 9 alone, hence lies in K = Sel.
* **W3** (P35 Section 5): "The checker was itself tested once ... (not stored)" - unverifiable as written; the
  mutation test here (`out_mutation_test.txt`) is a stored substitute for the structural checks.
* **W4** (P35 line 5-6, `CONJECTURE_35.md`): "written before the proof and before any lemma was checked by a
  script". Only the file time (13:35:21) can be checked, and it is consistent with the claim (`check35_lemmas.py`
  has mtime 13:35, `eca.py` 13:29, which the conjecture says it used); the order of thought cannot be verified.
* **W5** (P22 table row 22.4): "for 2^k this is Proposition R22 of the report". R22 (`report_ring_size.md`, line
  424) proves that the seed returns iff n is a power of two; it does not state the return time 2^(k-1). The time
  is proved in P22's own proof of 22.4 (and follows from R_t = X^{-t}(1+X)^{2t}). Suggest "the return is
  Proposition R22; the time is new here".

## 5. PROOF_22.md

| claim | verdict | notes / own check |
|---|---|---|
| 22.1 | CONFIRMED | singleton without out-edge is a closed class; rotation invariance. Agreement "zero alone iff seed returns" n = 3..23 (`out_v22_graph.txt`) |
| 22.2 | CONFIRMED (t <= 600, line simulation vs R_t computed independently) | odd step: f = a + c iff b(1 + ac) = 0; R_{2s} = R_s(X^2) excludes distance-2 pairs |
| 22.3 | CONFIRMED (n = 3..200, all t with 2t + 1 <= n) | wrap at n = 2t + 3 handled |
| 22.4 | CONFIRMED (all three families, k <= 12, i.e. n <= 4096: dies at exactly t = 2^(k-1); `out_v22_seed.txt`) | re-derived by hand: n = 2T - 1: the wrap neighbour of T - 1 is -(T - 1), an odd cell, window sum 3; n = 2T: cell T has sum 2, ends ±(T-1) sum 2; n = 2T - 2: c_0 = c_L + 2 on the ring, one zero (T - 1) in that gap, three in the others; at T - 1 blocks {c_0, c_0+1}, {c_L-1, c_L}, triples; every cell sum 0, 2 or 3. L = 1 (n = 6) checked by hand. "Exactly": Lemma 22.3 and the displayed state at T - 1 are non-zero. Attribution: W5 |
| 22.5 | CONFIRMED (restatement of R22 re-read) | X^n - 1 | (1+X)^{2t}; the factor 1 + ... + X^{m-1} is odd at X = 1 |
| 22.6 | CONFIRMED (n ≡ 0 mod 4, not a power of two, 12 <= n <= 160: 34 values; all eight codes on C_seed and a state e_p + e_{p+D}; `out_v22_c6.txt`) | choice of j valid (2 is a unit mod m); distinctness of the six resp. twelve cells needs D >= 4 resp. 8 and n - D >= 8, both given |
| 22.7 (a)-(c) | CONFIRMED | uses only the first sentence of Theorem A for (a) |
| 22.8 | CONFIRMED (as implication); n = 4..12 from the definitions with Edmonds; n = 3: k* = 2 (k = 2 on 011, 101, 110) | path 0, e_0, ..., F^3 e_0 of resistance 1; F^3 e_0 = y_3 needs n >= 7, stated |
| 22.9 | CONFIRMED as a conditional statement; labelled "conditional on R(n)" in the table, in the theorem head and in README | (iii) uses Lemma 22.6 + closure; the unconditional remark after the proof ("if the zero state is selected at all, k* = 0") is correct by `lem:closure` |
| R(n) | COMPUTED: reproduced n = 3..23 (max distance to {0}: 2) | n = 24, 25 not recomputed here (author's run reproduced) |
| 22.10 | COMPUTED: reproduced n = 3..23 on G1; Sel = closed class from the definitions n = 3..12 | return set n = 3..64: {3,...,8, 14, 15, 16, 30, 31, 32, 61, 62, 63, 64} as stated |
| rule 151 | not part of the claims (stated as "not checked by a script"); computed here n = 3..12 from the definitions: the complement of the rule-22 values | conjugation argument valid |

"Conditional" labelling: every occurrence of "selected" for general n in P22 and in `proofs_open_35_22/README.md`
is either an implication ("if the zero state is selected alone"), the unconditional 22.7(b), or marked
conditional/computed. No claim labelled PROVED rests on R(n).

## 6. Reproduction of the author's outputs

`verify_open_35_22/rerun_author.sh` runs the nine commands of `proofs_open_35_22/README.md` with output to
`verify_open_35_22/rerun/` (the author's `out/` untouched; PYTHONDONTWRITEBYTECODE set) and diffs: 8 files
identical; `check22_graph.txt` differs only in the bracketed timings of n = 22..25. Every rerun ends in `ALL OK`;
no `FAIL` line in any file. Total 37 s.

## 7. How to rerun this verification

    cd verify_open_35_22
    python3 v35_direct.py 35 3 16 15 12  > out_v35_direct_rule35.txt
    python3 v35_direct.py 35 16 16 16 0  > out_v35_direct_rule35_n16_fullV.txt     # n = 16 with the full V matrix
    python3 v35_direct.py 35 17 18 18 0  > out_v35_direct_rule35_n17_18.txt      # about 2.5 min
    python3 v35_struct.py 3 18           > out_v35_struct.txt
    python3 v35_struct.py 19 20          > out_v35_struct_19_20.txt
    python3 v35_sample.py                > out_v35_sample.txt
    python3 mutation_test.py             > out_mutation_test.txt
    for r in 49 59 115; do python3 v35_direct.py $r 3 15 15 11; done > out_v35_direct_conjugates.txt
    python3 v35_direct.py 22 3 12 12 12  > out_v22_direct.txt
    python3 v35_direct.py 151 3 12 12 12 > out_v151_direct.txt
    python3 v22.py graph 3 23            > out_v22_graph.txt                       # about 45 s
    python3 v22.py seed 12 64            > out_v22_seed.txt
    python3 v22.py c6 160                > out_v22_c6.txt
    python3 v22_line.py                  > out_v22_line.txt
    python3 cmp_csv.py                   > out_cmp_csv.txt
    ./rerun_author.sh                    > out_rerun_author.txt

(`out_v22_direct.txt` also carries one appended line with the exact rule-22 values at n = 3, computed by Edmonds.)

Claude
