## A. The seed (output of seed22)

n = 3..320, at most 200000000 steps per n.
The orbit of e_0 reaches the zero state at n = 3 (time 2), 4 (time 2), 5 (time 5), 6 (time 4), 7 (time 4), 8 (time 4), 14 (time 8), 15 (time 8), 16 (time 8), 30 (time 16), 31 (time 16), 32 (time 16), 61 (time 78), 62 (time 32), 63 (time 32), 64 (time 32), 121 (time 4437), 125 (time 142), 126 (time 64), 127 (time 64), 128 (time 64), 241 (time 1303564), 253 (time 270), 254 (time 128), 255 (time 128), 256 (time 128).
Undecided within the budget: n = 209, 210, 211, 212, 234, 235, 236, 242, 243, 244, 266, 267, 268, 282, 283, 284, 293, 301, 305, 306, 307, 308, 313, 314, 315, 316, 317.
Theorem 1 against this table (n not 1 mod 4, decided n): 218 ring sizes, deviations: none.
Return time at n = 4q-2, 4q-1, 4q equal to 2q: deviations: none.
Triples n = 4q-2, 4q-1, 4q with q = 2..80, all three decided: the same (returns, time or transient, period) at 72, different at 0.
Undecided n = 1 (mod 4): 209, 293, 301, 305, 313, 317; the other undecided n are decided by Theorem 1 (no return).
With larger budgets (seed22_209.txt: 30000000000 steps; seed22_293_317.txt: 4000000000 steps): 209: does not return (transient 238153, period 268435452, codes on the cycle 01234567); 293: does not return (transient 205037536, period 699048, codes on the cycle 01234567); 301: does not return (transient 165414543, period 8176, codes on the cycle 01234567); 313: does not return (transient 237583846, period 192, codes on the cycle 01234567); 317: does not return (transient 174211141, period 192, codes on the cycle 01234567).
Ring sizes at which the orbit does not return and the cycle of the seed lacks a code: none.
n = 1 (mod 4), 321 <= n <= 4093, at most 200000 steps: the orbit reaches the zero state within this budget at n = 509 (time 526), 1021 (time 1038), 2045 (time 2062), 4093 (time 4110); closed without reaching it at 513, 517, 1025, 1029, 2049, 2053; the others are undecided.
n = 2^k - 3: n = 5: returns at time 5 = 2^k + -3, n = 13: does not return, n = 29: does not return, n = 61: returns at time 78 = 2^k + 14, n = 125: returns at time 142 = 2^k + 14, n = 253: returns at time 270 = 2^k + 14, n = 509: returns at time 526 = 2^k + 14, n = 1021: returns at time 1038 = 2^k + 14, n = 2045: returns at time 2062 = 2^k + 14, n = 4093: returns at time 4110 = 2^k + 14.
Against data/ring_size/seed_orbits.csv (rule 22, n = 4..256; returns, transient, period, where both are decided): deviations: none.

## B. The one-flip graph up to rotation (output of g1neck22)

| n | classes | cycles | periodic states | R(n) | largest distance to {0} | cycles in K | zero alone | all codes on K | seed returns | k* |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 1 | 1 | 1 | holds | 0 | 1 | yes | no | yes | see text |
| 4 | 3 | 5 | 7 | holds | 1 | 1 | yes | no | yes | see text |
| 5 | 1 | 1 | 1 | holds | 0 | 1 | yes | no | yes | see text |
| 6 | 2 | 3 | 3 | holds | 1 | 1 | yes | no | yes | see text |
| 7 | 3 | 3 | 15 | holds | 1 | 1 | yes | no | yes | 1 |
| 8 | 5 | 13 | 47 | holds | 1 | 1 | yes | no | yes | 1 |
| 9 | 2 | 10 | 37 | holds | 1 | 10 | no | yes | no | 0 |
| 10 | 5 | 28 | 123 | holds | 1 | 26 | no | yes | no | 0 |
| 11 | 5 | 25 | 122 | holds | 2 | 25 | no | yes | no | 0 |
| 12 | 5 | 23 | 91 | holds | 1 | 19 | no | yes | no | 0 |
| 13 | 2 | 14 | 66 | holds | 1 | 14 | no | yes | no | 0 |
| 14 | 5 | 19 | 185 | holds | 1 | 1 | yes | no | yes | 1 |
| 15 | 3 | 7 | 121 | holds | 1 | 1 | yes | no | yes | 1 |
| 16 | 8 | 45 | 447 | holds | 2 | 1 | yes | no | yes | 1 |
| 17 | 4 | 52 | 715 | holds | 1 | 35 | no | yes | no | 0 |
| 18 | 8 | 84 | 669 | holds | 2 | 82 | no | yes | no | 0 |
| 19 | 7 | 115 | 1065 | holds | 2 | 115 | no | yes | no | 0 |
| 20 | 14 | 170 | 1247 | holds | 2 | 136 | no | yes | no | 0 |
| 21 | 10 | 114 | 981 | holds | 2 | 112 | no | yes | no | 0 |
| 22 | 12 | 108 | 652 | holds | 2 | 104 | no | yes | no | 0 |
| 23 | 7 | 95 | 898 | holds | 2 | 49 | no | yes | no | 0 |
| 24 | 23 | 163 | 6155 | holds | 2 | 155 | no | yes | no | 0 |
| 25 | 12 | 132 | 3651 | holds | 1 | 107 | no | yes | no | 0 |
| 26 | 18 | 208 | 6126 | holds | 1 | 115 | no | yes | no | 0 |
| 27 | 19 | 317 | 11701 | holds | 1 | 92 | no | yes | no | 0 |
| 28 | 28 | 543 | 4697 | holds | 2 | 523 | no | yes | no | 0 |
| 29 | 28 | 672 | 6787 | holds | 1 | 61 | no | yes | no | 0 |
| 30 | 48 | 945 | 18123 | holds | 1 | 1 | yes | no | yes | 1 |
| 31 | 28 | 658 | 3659 | holds | 1 | 1 | yes | no | yes | 1 |
| 32 | 36 | 765 | 11167 | holds | 1 | 1 | yes | no | yes | 1 |
| 33 | 21 | 553 | 10418 | holds | 2 | 474 | no | yes | no | 0 |
| 34 | 30 | 738 | 20505 | holds | 2 | 515 | no | yes | no | 0 |
| 35 | 32 | 958 | 21435 | holds | 2 | 431 | no | yes | no | 0 |
| 36 | 74 | 1830 | 63865 | holds | 2 | 1779 | no | yes | no | 0 |
| 37 | 84 | 2928 | 32672 | holds | 2 | 2739 | no | yes | no | 0 |
| 38 | 121 | 4225 | 50087 | holds | 2 | 4143 | no | yes | no | 0 |
| 39 | 137 | 5279 | 35400 | holds | 2 | 5240 | no | yes | no | 0 |

R(n) holds for every n = 3..39: True.
Zero selected alone (K = {{0}}) exactly where the seed returns, n = 3..39: True.
K = {{0}} at n = 3, 4, 5, 6, 7, 8, 14, 15, 16, 30, 31, 32; at every other n the cycles of K contain all eight codes: True.
Against proofs_open_c/out/g1/g1_22_N.txt, N = 8..30 (cycles, periodic states, size and codes of the closed class): deviations: none.
Against data/fw_sweep.csv, rule 22, n = 4..20 (number of cycles; number of selected cycles = size of K; k* = 1 where K = {{0}} and 0 elsewhere; every k_v at most 1): deviations: none.
Against proofs_open_c/out/r22/dist22.txt, n = 3..30 (cycles, R(n), largest distance, size of K): deviations: none.

## C. Cycles that lack a code, n = 3..39 (from out/classes22_N.txt)

| n | classes other than {0} that lack a code: type (codes missing; distance to {0}; in K) |
|---|---|
| 3 | none |
| 4 | U4 (000,010,101,111; 1; not in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 5 | none |
| 6 | U2 (000,001,011,100,110,111; 1; not in K) |
| 7 | U7 (111; 1; not in K); U7 (111; 1; not in K) |
| 8 | U8a (101; 1; not in K); U8b (111; 1; not in K); U4 (000,010,101,111; 1; not in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 9 | none |
| 10 | U10 (101; 1; in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 11 | U11 (101; 2; in K); U11 (101; 2; in K) |
| 12 | U4 (000,010,101,111; 1; not in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 13 | none |
| 14 | U7 (111; 1; not in K); U7 (111; 1; not in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 15 | none |
| 16 | U8a (101; 1; not in K); U8b (111; 1; not in K); U4 (000,010,101,111; 2; not in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 17 | none |
| 18 | U2 (000,001,011,100,110,111; 2; not in K) |
| 19 | none |
| 20 | U10 (101; 2; in K); U4 (000,010,101,111; 2; not in K); U2 (000,001,011,100,110,111; 2; not in K) |
| 21 | U7 (111; 2; not in K); U7 (111; 2; not in K) |
| 22 | U11 (101; 2; not in K); U11 (101; 2; not in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 23 | none |
| 24 | U8a (101; 2; in K); U8b (111; 1; not in K); U4 (000,010,101,111; 2; not in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 25 | none |
| 26 | U2 (000,001,011,100,110,111; 1; not in K) |
| 27 | none |
| 28 | U7 (111; 1; not in K); U7 (111; 1; not in K); U4 (000,010,101,111; 2; not in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 29 | none |
| 30 | U10 (101; 1; not in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 31 | none |
| 32 | U8a (101; 1; not in K); U8b (111; 1; not in K); U4 (000,010,101,111; 1; not in K); U2 (000,001,011,100,110,111; 1; not in K) |
| 33 | U11 (101; 1; not in K); U11 (101; 1; not in K) |
| 34 | U2 (000,001,011,100,110,111; 2; not in K) |
| 35 | U7 (111; 2; not in K); U7 (111; 2; not in K) |
| 36 | U4 (000,010,101,111; 2; not in K); U2 (000,001,011,100,110,111; 2; not in K) |
| 37 | none |
| 38 | U2 (000,001,011,100,110,111; 2; not in K) |
| 39 | none |

Edges of classes from a cycle of type U4 or U7 to a cycle of type U2, U4 or U7, n = 9..39 without 14: none.
Every class that lacks a code is a repetition of one of the words of Theorem 5: True.
At every n the types found are exactly those whose word length divides n: True.

## D. One flip of a cycle that lacks a code (output of poor22), and k* = 0 by Theorem 8

n = 12..164, first file (at most 200000000 steps per flip): pairs (n, type) with the word length dividing n: 127; a flip found whose orbit ends in the zero state: 18; on a cycle with more than 11 rotations: 109; none found: no pair. Longest orbit used: 134547133 steps (n = 161, U7).
n = 165..256, second file (at most 50000000 steps per flip): pairs (n, type) with the word length dividing n: 78; a flip found whose orbit ends in the zero state: 3; on a cycle with more than 11 rotations: 51; none found: 165:U11, 168:U7, 175:U7, 176:U11, 182:U7, 187:U11, 192:U8a, 196:U7, 198:U11, 203:U7, 208:U8a, 209:U11, 210:U7, 217:U7, 220:U11, 224:U7, 231:U7, 231:U11, 232:U4, 238:U7, 242:U11, 245:U7, 252:U7, 253:U11. Longest orbit used: 33554655 steps (n = 220, U4).
Third file (the pairs with a type U8a, U8b, U10 or U11 left open by the second file, at most 2000000000 steps per flip): found: 192:U8a (R, 440389723 steps); none found: 165:U11, 176:U11, 187:U11, 198:U11, 208:U8a.

Ring sizes 40..256: 217. The seed returns at 14 of them: 61, 62, 63, 64, 121, 125, 126, 127, 128, 241, 253, 254, 255, 256. Seed undecided (n = 1 mod 4): none.
The seed does not return at 203 of them. k* = 0 by Theorem 8(b) (neither 8 nor 10 divides n) at 162; by Theorem 8(c) with the flips of the files for the types U8a, U8b, U10 at 40; not settled, because no flip was found for a type: 208 (U8a).
So k* = 0 at every n with 40 <= n <= 207 at which the seed does not return.

Theorem 8 against the exhaustive computation, n = 12..39 (where it gives k* = 0, the closed class contains all codes): deviations: none.

all comparisons passed: True
