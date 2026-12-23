# proofs_open_35_22 — open cases of the ring-size paper: class 35 (solved), class 22 (partial)

Written 2026-12-08 on branch `open-cases-a`. All files in this directory are new; nothing else in the
repository was changed.

Note of 23 December 2026, added by Claude: R(n) has since been computed for n = 3..30, see
`proofs_open_c/COMPUTED_22_37_45_73.md` (15 December 2026); for n >= 31 it is open. "computed for n = 3..25 and OPEN
beyond" below describes the state of 8 December 2026 (second reading `SECOND_READING_22.md` in the repository root, O3).

## Result

* **Class 35** (`PROOF_35.md`): for rule 35 and every ring size n >= 3, `k* = 1` if `3 | n` and `k* = 0`
  otherwise, with the selected set, `gamma_min` and all `k_v` (Theorem 35); the same `k*` for rules 49,
  59, 115 (Corollary 35). PROVED for all n; lemmas (except the equality clause of Lemma 4 and Lemma 6(d)) checked exhaustively for n <= 18 (Lemma 1 with
  positions n <= 14; Theorem 35.3–4 from the definitions n <= 13; Corollary 35 n <= 11).
  `CONJECTURE_35.md` is the statement as written before the proof.
* **Class 22** (`PROOF_22.md`): partial. Proved: the single flip of the zero state dies for
  n = 2^k - 2, 2^k - 1, 2^k; for these n `{0}` is a closed class of the one-flip graph; if the zero
  state is selected alone then `k* = 1` (n >= 7); for `4 | n`, not a power of two, the zero state is
  not selected alone. A part of the rest is reduced to the statement R(n) ("every cycle reaches {0} by
  one-flip steps"), computed for n = 3..25 and OPEN beyond.

## Files

| file | content |
|---|---|
| `CONJECTURE_35.md` | conjecture for class 35, dated, written before the proof |
| `PROOF_35.md` | Theorem 35, Corollary 35, lemmas, proofs, checks, status table, weakest steps |
| `PROOF_22.md` | statements 22.1–22.10 with status, proofs, checks, what is open |
| `scripts/eca.py` | self-contained toolkit: rule table, cycles, one-flip graph, closed classes |
| `scripts/direct.py` | `gamma`, Sel, `k_v`, `k*` from the definitions of the paper, without Theorem A |
| `scripts/check35_lemmas.py` | Lemmas 1–7 of `PROOF_35.md` on all states, without the equality clause of Lemma 4 and Lemma 6(d) |
| `scripts/check35_graph.py` | Lemmas 8–12 and Theorem 35.3 on the whole one-flip graph; comparison with `data/ring_size/mechanisms.csv` |
| `scripts/check35_direct.py` | Theorem 35.3–4 and Corollary 35 from the definitions |
| `scripts/check35_random.py` | sampled checks of Lemmas 1 (number of runs), 4 (c does not increase), 6(d), 11 for n up to 128 |
| `scripts/check35_blocks_csv.py` | Theorem 35 row by row against `data/ring_size/rule35_blocks.csv`, n = 8..22 |
| `scripts/crosscheck_repo.py` | `scripts/direct.py` against the repository's `code/ring_size/verify_mech.py` (imported read-only), n = 4..9 |
| `scripts/check22_seed.py` | Lemmas 22.2–22.6: the orbit of the single flip; comparison with `data/ring_size/seed_orbits.csv` |
| `scripts/check22_graph.py` | rule 22: cycles, one-flip graph, R(n), closed class, codes; comparison with `mechanisms.csv` |
| `scripts/check22_direct.py` | rule 22 from the definitions, n <= 12 |
| `out/*.txt` | the outputs of the runs below |

## How to rerun

Python 3 with numpy and networkx (networkx only for `direct.py`). Single process; the largest run
(`check22_graph.py 25`) needs about 1.7 GB of memory and 10 s, the longest (`check35_direct.py`) about
35 s. From the repository root:

    cd proofs_open_35_22/scripts
    python3 check35_lemmas.py 18 14        > ../out/check35_lemmas.txt
    python3 check35_graph.py 18            > ../out/check35_graph.txt
    python3 check35_direct.py 13 11        > ../out/check35_direct.txt
    python3 check35_random.py 35           > ../out/check35_random.txt
    python3 check35_blocks_csv.py          > ../out/check35_blocks_csv.txt
    python3 crosscheck_repo.py 9           > ../out/crosscheck_repo.txt
    python3 check22_seed.py 13 160 3000000 > ../out/check22_seed.txt
    python3 check22_graph.py 25            > ../out/check22_graph.txt
    python3 check22_direct.py 12           > ../out/check22_direct.txt

Every script prints one line per check, ending in `OK` or `FAIL`, and `ALL OK` as its last line if no
check failed. The scripts read three files of the repository for comparison only
(`data/ring_size/mechanisms.csv`, `rule35_blocks.csv`, `seed_orbits.csv`); only `crosscheck_repo.py`
imports from `code/` (`verify_mech.py`, read-only, without writing bytecode).

Claude
