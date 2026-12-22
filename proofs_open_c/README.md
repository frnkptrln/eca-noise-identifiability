# proofs_open_c — open cases of the ring-size paper: rules 94, 26, 122 (proofs), classes 22, 37, 45, 73 (computed)

Written 2026-12-15 on branch `open-cases-c` (based on `main`). All files in this folder are new; nothing else in the
repository was changed; nothing is committed. The open cases are those of the paper update in the open pull request
(branch `paper-open-cases-update`, `paper/ring_size_paper.tex`, Subsections 6.2 "Open cases" and 6.3 "Further
statements"); results of the paper are cited by label and, in brackets, by their number there.

## Statements and status

| file | statement | status | range checked by computation |
|---|---|---|---|
| `PROOF_94.md` | **Theorem R**: for n = 6k + 2 >= 8 not a power of two, sigma^(n/2) C_Z = C_Z and there are exactly **n/2** distinct rotations of C_Z; C_Z = {0} for n a power of two | **PROVED** (all n; no result of the paper used) | dynamics: 27 ring sizes n = 6k+2 <= 200; algebra of the proof: all 162 such n <= 1000 that are not powers of two |
| `PROOF_94.md` | **Corollary R**: number of cycles with empty frozen set in K (n >= 8, 3 not dividing n): n/2 (n = 2 mod 6, not a power of two), 1 = {0} (n = 2^m, m odd), 0 otherwise | **PROVED**, given Theorem D of `proofs_open_94_122/PROOF_94_zero_8.md` (which rests on Theorem `94:thm:main`(ii) [3.43]) | whole G1, n = 8..29 (15 ring sizes) |
| `PROOF_94.md` | **Propositions S3, S4**: n = 3: Sel = {{000}}, gamma_min = 3, k* = 1; n = 4: Sel = the two checkerboards, gamma_min = 2, k* = 1 | **PROVED** (by hand, with Lemmas 2.2, 2.3, Theorem 2.8) | from the definitions without Theorem A, n = 3, 4 |
| `PROOF_94.md` | **Corollary S**: rule 94, every n >= 3: k* = 1 iff 3 \| n or n = 4 | **PROVED** (S3, S4, Theorem 3.43) | - |
| `PROOF_26.md` | **Theorem 26.1**: even n = 2 (mod 6), not a power of two: a carrier word lies in K, **k* = 0** | **PROVED**, given Proposition `26:prop:even` [5.9] | whole G1 at n = 14, 20, 26; search finds the carrier at n = 38 (at n = 32, a power of two outside Theorem 26.1, the carrier found is that of Proposition `26:prop:indices` [5.8](c)) (corrected after verification, VERIFICATION_open_c.md, finding V8) |
| `PROOF_26.md` | Lemmas 26.2, 26.3, 26.4: reductions (a cycle with 111 lies in K iff an edge enters one from a cycle without 111; at n = 2^k, k_111 = 1 iff (i) a state F^t(e_0) + e_j or (ii) a flip of a domain state leads to a cycle with 111; chi criterion) | **PROVED**, given proved results of the paper: for 26.2 Proposition `26:prop:even` [5.9]; for 26.3 Theorem `26:thm:main` [5.7], Proposition `26:prop:indices` [5.8], Lemmas `26:lem:parity` [5.6], `26:lem:kinds` [B.2], `26:lem:domaingamma` [B.5]; for 26.4 Lemmas `26:lem:chi` [5.3], 5.6, B.2 and Lemmas 26.2, 26.3. "Given" names a dependency on a proved result, not an open hypothesis, here and for Theorem 26.1 (corrected after verification, VERIFICATION_open_c.md, finding V7) | - |
| `PROOF_26.md` | even n <= 30 not powers of two: a cycle with 111 lies in K exactly at n = 14, 20, 22, 26; every entering edge starts at a domain cycle | **COMPUTED** | even n = 6..30 (n = 28, 30 new) |
| `PROOF_26.md` | n = 64: (i) of Lemma 26.3 fails (exact, 2112 states); no instance of (ii) found | (i) **COMPUTED**; (ii) **SAMPLED** (265.6 million flips) | k* at n = 64 stays **OPEN**; Conjecture 26.10: k* = 2 at n = 4^j |
| `PROOF_26.md` | n = 34, 36, 40, 42, 46: no edge into a cycle with 111 found | **SAMPLED** | 6.8 to 9.2 million flips each |
| `PROOF_122.md` | **Lemma 122.1**: every cycle other than {0}, CB and the two (1110)^(n/4)-cycles has a state with the codes 011 and 100 | **PROVED** (all n >= 3) | every cycle, n = 3..30 |
| `PROOF_122.md` | **Theorem 122.3**: k_v <= 1 for every code and every n >= 3; **k* = 1 for every odd n**; for even n, k* = 0 iff the selected cycles carry all eight codes | **PROVED**, given Theorem `122:thm:checker` [6.7], Corollary `122:cor:k` [6.8], Lemmas 2.2, 2.6, Lemma S of `proofs_open_94_122/PROOF_122.md` (corrected after verification, VERIFICATION_open_c.md, finding V12), Lemma R1 of `PROOF_154.md` | k_v from the definitions n = 3..10; per cycle n = 3..30 |
| `PROOF_122.md` | n = 30: G1 has the single closed class {{0}, CB}; Sel = {{0}, CB}, k* = 1. n = 24, 26, 28: CB in K, k* = 0 | **COMPUTED** (with Theorem 2.8) | n = 3..30 |
| `PROOF_122.md` | even n: at which n is CB selected | **OPEN** | computed n <= 30: CB selected except at n = 10, 18 |
| `COMPUTED_22_37_45_73.md` | rule 22: R(n) holds for n = 3..30 (distance <= 2); zero selected alone exactly at n = 3..8, 14, 15, 16, 30; k* = 1 at n = 30 | **COMPUTED** | n = 3..30 (n = 26..30 new) |
| `COMPUTED_22_37_45_73.md` | class 37: k* = 0 iff n = 0, 5 (mod 6), for n = 8..30 | **COMPUTED**; for all n **CONJECTURED** | n = 8..30 |
| `COMPUTED_22_37_45_73.md` | class 45: k* = 0 at every n = 9..30 (odd n proved); k* >= 1 only at n = 4, 8 among 4..30 | **COMPUTED** (even n); for all even n >= 10 **CONJECTURED** | n = 8..30 (n = 29 not computed) |
| `COMPUTED_22_37_45_73.md` | class 73: k* = 0 at every n = 10..30; k* >= 1 only at n = 4, 6, 9 among 4..30 | **COMPUTED**; for all n >= 10 **CONJECTURED** | n = 8..30 |

Note of 22 December 2026, added by Claude: rule 26 is settled for every n >= 3 in `proofs_26_all/PROOF_26_all.md`, class 73 for every
n >= 10 (k* = 0) in `proofs_73/PROOF_73.md`, class 37 for every n >= 8 (k* = 0 iff n = 0 or 5 (mod 6)) in `proofs_37/PROOF_37.md`, and
class 45 for every n >= 4 that is not a power of two (k* = 0) in `proofs_45/PROOF_45.md`.

What remains open of the paper's list (state of 15 December 2026): rule 26 at n = 2^k with even k >= 6 and at even n = 0, 4 (mod 6) that are not
powers of two (except computed n <= 30); class 122 at even n (selection of CB); classes 22, 37, 73 for all n, and
class 45 for even n >= 10 (at odd n rule 45 is a bijection, so k* = 0 is proved there) (corrected after verification, VERIFICATION_open_c.md, finding V15).

## Files

| file | content |
|---|---|
| `PROOF_94.md` | Theorem R, Corollary R, Propositions S3, S4, Corollary S, checks, weakest steps |
| `PROOF_26.md` | Theorem 26.1, Lemmas 26.2 to 26.4, computed tables (n <= 30, n = 64 searches), what is open |
| `PROOF_122.md` | Lemmas 122.1, 122.2, Theorem 122.3, computed table n = 23..30 |
| `COMPUTED_22_37_45_73.md` | computed extension to n = 30 for classes 22, 37, 45, 73, with conjectures |
| `scripts/g1ring.c` | all 2^n states: cycles, G1 (Lemma 2.3) with a witness per edge, Tarjan SCC, closed classes, codes per cycle |
| `scripts/r26search.c` | rule 26 on rings up to 64 cells without enumeration: orbits of states F^t(e_0) + e_j, of flips of domain states (random or structured), of random states |
| `scripts/check94_rotations.py` | Theorem R: by dynamics (stabiliser of C_Z) and by the algebra of the proof |
| `scripts/count94_doubled.py` | Corollary R against the whole G1 |
| `scripts/direct.py` | gamma, Sel, k_v, k* from the definitions (0-1 search for V, Edmonds' algorithm for gamma), small n, no Theorem A |
| `scripts/analyze26.py` | rule 26: types of the cycles, chi, edges into cycles with 111 with replayed witnesses |
| `scripts/check122.py` | Lemma 122.1 and Theorem 122.3 cycle by cycle; Lemma S as used |
| `scripts/dist22.py` | rule 22: R(n) and the G1 distance to {0} |
| `scripts/make_summary.py` | `out/summary_g1.md`, with the comparison against `data/ring_size/mechanisms.csv` (105 of 105 rows agree) |
| `scripts/run_all.sh` | reruns everything |
| `out/g1/g1_R_N.txt` | summary of G1 for rule R on N cells (rules 22, 26, 37, 45, 73, 94, 122; N = 8..30, rule 122 from N = 3; rule 45 without N = 29) (corrected after verification, VERIFICATION_open_c.md, finding V15) |
| `out/summary_g1.md` | one table of all of them |
| `out/r94/`, `out/r26/`, `out/r122/`, `out/r22/` | outputs of the checks named in the documents |

## How to rerun

    cd proofs_open_c/scripts && bash run_all.sh ../..

gcc and Python 3 (networkx for `direct.py` only); one process at a time; about 15 minutes on two shared cores (estimated from the single runs); at n = 30 the
label array alone takes 4 GB of memory, plus the lists of cycles and edges, and about 1 GB of scratch files in `$SCRATCH` (default `/tmp/proofs_open_c_scratch`).
Every checking script ends with `ALL OK` when nothing failed. The scripts read the repository only for comparison
(`data/ring_size/mechanisms.csv`, in `make_summary.py`); nothing is imported from `code/`.

Computing was done in the cloud container of this session (Claude Science's compute tool), not on a local machine.

Claude
