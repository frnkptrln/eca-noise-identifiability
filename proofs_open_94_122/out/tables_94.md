### Table 1. Exhaustive tests of the lemmas (`scripts/02_check_lemmas.py` -> `out/02_check_lemmas.json`)

| test | statement tested | range | cases | violations |
|---|---|---|---|---|
| L1 | Lemma 1: odd run -> 101 at the middle after (L-1)/2 steps | n = 3..20, all states | 8301231 | 0 |
| L2 | Lemma 2: flip of a non-constant even-run state has an odd run of zeros | even n = 4..24 | 359832 | 0 |
| L3 | Lemma 3: x + e_j without 101 => Occ(x) in {}, {j}, {j-1}, {j+1}, {j-1,j+1} | n = 4..20, all (x, j) | 3330979 | 0 |
| L4 | Lemma 4 (brute force): entry pairs (y periodic with 101, orbit of y + e_j never shows 101) = the list of Lemma 4 | n = 8..24, brute force over all states | 17 | 0 |
| L4w | Lemma 4 (the twelve words): y has its single 101 at the cell 0 and F^2 y = y; y + e_j equals the stated word z and has no 101; rows that lead to a 101: an odd run exists (in z; in the rows (beta, 1), (beta, n-1) of n = 6k+5 none in z and a run of five ones in F z; in the rows (alpha, 1), (beta, n-1) of n = 6k+2 a run of exactly three ones) and a 101 appears within 4n steps; entry rows: all runs even and no 101 within 4n steps. NOT checked by the script: the cell positions of the witnesses (checked by hand by the verifier, VERIFICATION_open_94_122.md, Section 2.2) | k = 1..200 (n = 6k+5 and n = 6k+2) | 2400 | 0 |
| L0 | Lemma 2 and the flips of 0 (brute force): every flip of a periodic state without 101 leads to a 101 | n = 8..24, brute force | 79328 | 0 |
| L5 | Lemma 5: F on doubled words; orbit ends in 0 iff v is invariant under the shift by 2^e | even n = 4..24, all v, p = 0, 1 | 8188 | 0 |
| L6 | Lemma 6: v1, v2, Z, Z' and: F^t Z = 0 for some t <= 4n iff n = 6k+2 is a power of two; no 101 within 4n steps | k = 2..683 (n = 14..4100); identities for k <= 400 | 682 | 0 |

L4, per ring size (pairs (y, j): y periodic with a 101, the orbit of y + e_j never shows a 101):

| n | periodic states | periodic states without 101 | entry pairs found | entry pairs of Lemma 4 |
|---|---|---|---|---|
| 8 | 43 | 1 | 32 | 32 |
| 9 | 58 | 1 | 0 | 0 |
| 10 | 158 | 31 | 0 | 0 |
| 11 | 144 | 1 | 0 | 0 |
| 12 | 348 | 31 | 0 | 0 |
| 13 | 404 | 1 | 0 | 0 |
| 14 | 871 | 127 | 56 | 56 |
| 15 | 1189 | 1 | 0 | 0 |
| 16 | 1723 | 1 | 0 | 0 |
| 17 | 3112 | 1 | 0 | 0 |
| 18 | 4998 | 511 | 0 | 0 |
| 19 | 7677 | 1 | 0 | 0 |
| 20 | 12498 | 511 | 80 | 80 |
| 21 | 18988 | 1 | 0 | 0 |
| 22 | 33388 | 2047 | 0 | 0 |
| 23 | 48301 | 1 | 0 | 0 |
| 24 | 80116 | 511 | 0 | 0 |

L6: ring sizes n = 6k + 2 <= 4100 at which F^t Z = 0 for some t <= 4n, with t: n = 32 (t = 16), n = 128 (t = 64), n = 512 (t = 256), n = 2048 (t = 1024).

### Table 2. The one-flip graph computed from all states with the repository code (`scripts/01_reproduce_repo.py`, uses `proofs_94_26/ring.py` -> `out/01_reproduce_repo.json`)

| n | cycles | closed classes | in-degree of {0} | {0} in a closed class | edge into {0} predicted (Theorem Z; n = 5, 7: known) | cycles without 101 | of these in K | predicted by Theorem D | agreement |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 11 | 1 | 5 | yes | yes | 1 | 1 | - | yes |
| 6 | 9 | 3 | 0 | no | no | 4 | - | - | yes |
| 7 | 22 | 1 | 7 | yes | yes | 1 | 1 | - | yes |
| 8 | 27 | 1 | 8 | yes | yes | 1 | 1 | - | yes |
| 9 | 31 | 3 | 0 | no | no | 1 | - | - | yes |
| 10 | 73 | 1 | 0 | no | no | 6 | 0 | 0 | yes |
| 11 | 78 | 1 | 0 | no | no | 1 | 0 | - | yes |
| 12 | 147 | 3 | 0 | no | no | 10 | - | - | yes |
| 13 | 209 | 1 | 0 | no | no | 1 | 0 | - | yes |
| 14 | 320 | 1 | 0 | no | no | 10 | 7 | 7 | yes |
| 15 | 509 | 3 | 0 | no | no | 1 | - | - | yes |
| 16 | 747 | 1 | 0 | no | no | 1 | 0 | 0 | yes |
| 17 | 1191 | 1 | 0 | no | no | 1 | 0 | - | yes |
| 18 | 1881 | 3 | 0 | no | no | 40 | - | - | yes |
| 19 | 2832 | 1 | 0 | no | no | 1 | 0 | - | yes |
| 20 | 4513 | 1 | 0 | no | no | 46 | 10 | 10 | yes |
| 21 | 6927 | 3 | 0 | no | no | 1 | - | - | yes |
| 22 | 10827 | 1 | 0 | no | no | 34 | 0 | 0 | yes |
| 23 | 16952 | 1 | 0 | no | no | 1 | 0 | - | yes |
| 24 | 26475 | 3 | 0 | no | no | 70 | - | - | yes |

("of these in K" is given for 3 not dividing n only; "predicted by Theorem D" for even n >= 10 with 3 not dividing n only; the count of cycles without 101 includes {0}.)

### Table 3. The basin of 0 by backward search and all its single flips (`scripts/03_basin_backward.py` -> `out/03_basin_backward.jsonl`)

| n | states in the basin of 0 | levels of the backward search, including level 0 = {0} | pairs (y, j): y periodic, y != 0, orbit of y + e_j ends in 0 | distinct y | number of 101 in these y | Theorem Z predicts an edge | agreement |
|---|---|---|---|---|---|---|---|
| 5 | 2 | 2 | 5 | 5 | 1 | yes | yes |
| 6 | 5 | 3 | 0 | 0 | - | no | yes |
| 7 | 9 | 3 | 21 | 14 | 1 | yes | yes |
| 8 | 38 | 6 | 32 | 16 | 1 | yes | yes |
| 9 | 5 | 3 | 0 | 0 | - | no | yes |
| 10 | 12 | 3 | 0 | 0 | - | no | yes |
| 11 | 13 | 3 | 0 | 0 | - | no | yes |
| 12 | 9 | 3 | 0 | 0 | - | no | yes |
| 13 | 15 | 3 | 0 | 0 | - | no | yes |
| 14 | 23 | 3 | 0 | 0 | - | no | yes |
| 15 | 20 | 3 | 0 | 0 | - | no | yes |
| 16 | 886 | 10 | 0 | 0 | - | no | yes |
| 17 | 36 | 3 | 0 | 0 | - | no | yes |
| 18 | 41 | 3 | 0 | 0 | - | no | yes |
| 19 | 40 | 3 | 0 | 0 | - | no | yes |
| 20 | 56 | 3 | 0 | 0 | - | no | yes |
| 21 | 75 | 3 | 0 | 0 | - | no | yes |
| 22 | 79 | 3 | 0 | 0 | - | no | yes |
| 23 | 94 | 3 | 0 | 0 | - | no | yes |
| 24 | 185 | 6 | 0 | 0 | - | no | yes |
| 25 | 152 | 3 | 0 | 0 | - | no | yes |
| 26 | 171 | 3 | 0 | 0 | - | no | yes |
| 27 | 221 | 3 | 0 | 0 | - | no | yes |
| 28 | 279 | 3 | 0 | 0 | - | no | yes |
| 29 | 321 | 3 | 0 | 0 | - | no | yes |
| 30 | 390 | 3 | 0 | 0 | - | no | yes |
| 31 | 498 | 3 | 0 | 0 | - | no | yes |
| 32 | 409846 | 18 | 128 | 64 | 1 | yes | yes |
| 33 | 709 | 3 | 0 | 0 | - | no | yes |
| 34 | 886 | 3 | 0 | 0 | - | no | yes |
| 35 | 1094 | 3 | 0 | 0 | - | no | yes |
| 36 | 1305 | 3 | 0 | 0 | - | no | yes |
| 37 | 1593 | 3 | 0 | 0 | - | no | yes |
| 38 | 1978 | 3 | 0 | 0 | - | no | yes |
| 39 | 2397 | 3 | 0 | 0 | - | no | yes |
| 40 | 3008 | 6 | 0 | 0 | - | no | yes |
| 44 | 6463 | 3 | 0 | 0 | - | no | yes |
| 48 | 23689 | 10 | 0 | 0 | - | no | yes |
| 56 | 71263 | 6 | 0 | 0 | - | no | yes |

### Table 4. Structured test beyond brute force (`scripts/04_structured_large_n.py` -> `out/04_structured_large_n.json`)

Part A: 296 ring sizes (n = 8..300 and 512, 1024, 2048); all periodic states with one 101, or with two 101 at distance 2, every cell flipped. Ring sizes where the set of flips that do not lead to a 101 differs from Lemma 4: none. Ring sizes with a flip that ends in 0: [8, 32, 128, 512, 2048]. Ring sizes with flips that end on doubled words other than 0: 46 (all n = 2 mod 6 of the range that are not powers of two: True).

Part B (flips of periodic doubled words; cells 0 and 1, both phases):

| n | half words | mode | cases | violations |
|---|---|---|---|---|
| 8 | 0 | none (n is a power of two) | 0 | 0 |
| 10 | 15 | all | 60 | 0 |
| 12 | 15 | all | 60 | 0 |
| 14 | 63 | all | 252 | 0 |
| 16 | 0 | none (n is a power of two) | 0 | 0 |
| 18 | 255 | all | 1020 | 0 |
| 20 | 255 | all | 1020 | 0 |
| 22 | 1023 | all | 4092 | 0 |
| 24 | 255 | all | 1020 | 0 |
| 26 | 4095 | all | 16380 | 0 |
| 28 | 4095 | all | 16380 | 0 |
| 30 | 16383 | all | 65532 | 0 |
| 32 | 0 | none (n is a power of two) | 0 | 0 |
| 34 | 65535 | all | 262140 | 0 |
| 36 | 65535 | all | 262140 | 0 |
| 38 | 20000 | sample of 20000 | 80000 | 0 |
| 40 | 65535 | all | 262140 | 0 |
| 42 | 20000 | sample of 20000 | 80000 | 0 |
| 44 | 20000 | sample of 20000 | 80000 | 0 |
| 46 | 20000 | sample of 20000 | 80000 | 0 |
| 48 | 65535 | all | 262140 | 0 |
| 56 | 20000 | sample of 20000 | 80000 | 0 |
| 80 | 20000 | sample of 20000 | 80000 | 0 |
| 96 | 20000 | sample of 20000 | 80000 | 0 |
| 120 | 20000 | sample of 20000 | 80000 | 0 |
| 200 | 20000 | sample of 20000 | 80000 | 0 |

### Table 5. The chain of Theorem Z executed (`scripts/05_chain_pow2.py` -> `out/05_chain_pow2.json`)

| n | power of two | y_alpha: one 101, period 2 | z = y_alpha + e_c: all runs even | fate of z within 4n steps | steps to 0 | the other three pairs of Lemma 4 | flips between periodic states from y_alpha to a block word | block word (short, long) |
|---|---|---|---|---|---|---|---|---|
| 8 | yes | yes | yes | zero | 4 | zero (4), zero (3), zero (3) | 2 | (1, 2) |
| 14 | no | yes | yes | open | - | open, open, open | 4 | (1, 4) |
| 20 | no | yes | yes | open | - | open, open, open | 6 | (1, 6) |
| 26 | no | yes | yes | open | - | open, open, open | 8 | (1, 8) |
| 32 | yes | yes | yes | zero | 16 | zero (16), zero (15), zero (15) | 10 | (1, 10) |
| 38 | no | yes | yes | open | - | open, open, open | 12 | (1, 12) |
| 56 | no | yes | yes | open | - | open, open, open | 18 | (1, 18) |
| 104 | no | yes | yes | open | - | open, open, open | 34 | (1, 34) |
| 128 | yes | yes | yes | zero | 64 | zero (64), zero (63), zero (63) | 42 | (1, 42) |
| 512 | yes | yes | yes | zero | 256 | zero (256), zero (255), zero (255) | 170 | (1, 170) |
| 2048 | yes | yes | yes | zero | 1024 | zero (1024), zero (1023), zero (1023) | 682 | (1, 682) |
| 8192 | yes | yes | yes | zero | 4096 | zero (4096), zero (4095), zero (4095) | 2730 | (1, 2730) |

("open" = no 101 and not 0 within 4n steps; z is a doubled word, so no 101 ever appears, and by Lemma 5 it never reaches 0 when n is not a power of two.)

### Table 6. Number of cycles without 101 in K for n = 6k + 2 (`scripts/07_doubled_cycles_in_K.py` -> `out/07_doubled_cycles_in_K.json`); COMPUTED ONLY

| n | n/2 | periodic doubled words | cycles on which the rotations of Z end (= cycles without 101 in K, Theorem D) | transient of Z | period of the cycle of Z |
|---|---|---|---|---|---|
| 14 | 7 | 126 | 7 | 1 | 14 |
| 20 | 10 | 510 | 10 | 2 | 12 |
| 26 | 13 | 8190 | 13 | 1 | 126 |
| 38 | 19 | 524286 | 19 | 1 | 1022 |
| 44 | 22 | 2097150 | 22 | 2 | 124 |
| 56 | 28 | 33554430 | 28 | 4 | 56 |
| 62 | 31 | 2147483646 | 31 | 1 | 62 |
| 68 | 34 | 8589934590 | 34 | 2 | 60 |
