### Table 1. Exhaustive tests (`scripts/06_check_122.py` -> `out/06_check_122.json`)

| test | statement tested | range | cases | violations |
|---|---|---|---|---|
| P1a | Lemma C1(a): isolated one -> 1 0 1 one step later | n = 3..18, all states | 1114111 | 0 |
| P1b | Lemma C1(b): isolated one in F y has zeros at distance 0, 2 and an isolated parent at distance 1 in y | n = 3..18, all states | 835587 | 0 |
| P1c | Lemma C1(c): child j+1 (j-1) of an isolated one j is isolated iff y_(j+3) = 0 (y_(j-3) = 0) | n = 3..18, all states | 1114111 | 0 |
| P2 | Lemma C2: number of chains does not increase | n = 3..18, all states | 523890 | 0 |
| P2b | child sets and Lemma C2(c): child sets: sizes m - 1 + l + r, disjoint, union = I(F y); equal chain numbers => chains of F y = child sets | n = 3..14, all states with an isolated one | 26516 | 0 |
| P3 | Lemma C3: a shrinking end stays shrinking | n = 3..18, all states | 557026 | 0 |
| P4 | Lemma C4: every state except 1^n contains 010 or has a flip containing 010 | n = 3..18, all states | 524264 | 0 |
| TC | Theorem C: every periodic state with 010 is a checkerboard state | n = 3..24, all states | 24744 | 0 |
| TD | Corollary C5 against the repository: 010 on the closed class iff n even and the checkerboard is in it; mechanisms.csv: k_010 = 1 at odd n | n = 5..22 (ring.g1) and the rule-122 rows of mechanisms.csv (n = 8..22) | 33 | 0 |

### Table 2. Periodic states of rule 122 that contain 010 (TC), all 2^n states

| n | periodic states | periodic states with 010 | of these not a checkerboard |
|---|---|---|---|
| 3 | 1 | 0 | 0 |
| 4 | 7 | 2 | 0 |
| 5 | 11 | 0 | 0 |
| 6 | 9 | 2 | 0 |
| 7 | 1 | 0 | 0 |
| 8 | 31 | 2 | 0 |
| 9 | 73 | 0 | 0 |
| 10 | 83 | 2 | 0 |
| 11 | 89 | 0 | 0 |
| 12 | 193 | 2 | 0 |
| 13 | 287 | 0 | 0 |
| 14 | 199 | 2 | 0 |
| 15 | 101 | 0 | 0 |
| 16 | 559 | 2 | 0 |
| 17 | 1123 | 0 | 0 |
| 18 | 1233 | 2 | 0 |
| 19 | 1293 | 0 | 0 |
| 20 | 2987 | 2 | 0 |
| 21 | 5335 | 0 | 0 |
| 22 | 4315 | 2 | 0 |
| 23 | 2301 | 0 | 0 |
| 24 | 4513 | 2 | 0 |

### Table 3. Closed classes of G1 for rule 122 by the repository code `proofs_94_26/ring.py` (TD)

| n | cycles | closed classes | codes missing on the closed class | checkerboard cycle in the closed class | {0} in the closed class |
|---|---|---|---|---|---|
| 5 | 6 | 1 | [2] | - | yes |
| 6 | 5 | 1 | [1, 3, 4, 6, 7] | yes | yes |
| 7 | 1 | 1 | [1, 2, 3, 4, 5, 6, 7] | - | yes |
| 8 | 8 | 1 | [] | yes | yes |
| 9 | 19 | 1 | [2] | - | yes |
| 10 | 27 | 1 | [2] | no | no |
| 11 | 25 | 1 | [2] | - | no |
| 12 | 21 | 1 | [] | yes | yes |
| 13 | 29 | 1 | [2] | - | yes |
| 14 | 46 | 1 | [1, 3, 4, 6, 7] | yes | yes |
| 15 | 51 | 1 | [1, 2, 3, 4, 5, 6, 7] | - | yes |
| 16 | 80 | 1 | [] | yes | yes |
| 17 | 120 | 1 | [2] | - | yes |
| 18 | 167 | 1 | [2] | no | no |
| 19 | 229 | 1 | [2] | - | no |
| 20 | 289 | 1 | [] | yes | yes |
| 21 | 379 | 1 | [2] | - | yes |
| 22 | 466 | 1 | [] | yes | yes |

### Table 4. `data/ring_size/mechanisms.csv`, rule 122 (TD)

| n | k* | k_c for the codes 000..111 | k_010 |
|---|---|---|---|
| 8 | 0 | 0-0-0-0-0-0-0-0 | 0 |
| 9 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 10 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 11 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 12 | 0 | 0-0-0-0-0-0-0-0 | 0 |
| 13 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 14 | 1 | 0-1-0-1-1-0-1-1 | 0 |
| 15 | 1 | 0-1-1-1-1-1-1-1 | 1 |
| 16 | 0 | 0-0-0-0-0-0-0-0 | 0 |
| 17 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 18 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 19 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 20 | 0 | 0-0-0-0-0-0-0-0 | 0 |
| 21 | 1 | 0-0-1-0-0-0-0-0 | 1 |
| 22 | 0 | 0-0-0-0-0-0-0-0 | 0 |

### Table 5. The orbit of a single one on odd rings (`scripts/09_seed_122_odd.py` -> `out/09_seed_122_odd.json`)

Odd ring sizes tested: 304 (all odd n = 3..601 and 1023, 2047, 4095, 8191). Ring sizes where the explicit form of Lemma S fails at some step: S1 none, S2 none. Ring sizes with F^(n-1)(e_0) = 1^n: 3, 7, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095, 8191 (test S3, "exactly the n = 2^k - 1, and then F^n(e_0) = 0": violations none). All single flips of 0 followed to their cycle at n = 3, 7, 15: all end in 0: True.
