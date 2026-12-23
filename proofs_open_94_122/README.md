# proofs_open_94_122: two open cases of the ring-size paper

Written 8 December 2026 in the worktree `wt-open-b` (branch `open-cases-b`). All files in this folder are new; no
existing file of the repository was changed. Nothing was committed at the time of writing; the folder has since been
merged into the repository.

Independent verification: `VERIFICATION_open_94_122.md` in the repository root (8 December 2026): all theorems confirmed,
no error; its points V1 to V6 (wording, labels, one missing sentence in Lemma 4) are applied in the two proof files and
in two table labels of `scripts/08_make_tables.py`. n = 64 (rule 94) was not independently recomputed (the verifier's
run was killed for memory) and rests on the proof.

Note of 23 December 2026, added by Claude: since 15 December 2026 the number of rotations of C_Z for rule 94 (n/2 when
n = 2 (mod 6) is not a power of two) and the rings n = 3, 4 are proved in `proofs_open_c/PROOF_94.md` (Theorem R;
Propositions S3, S4). "the count n/2 is COMPUTED ONLY" below describes the state of 8 December 2026 (second readings
`SECOND_READING_94_zero_8.md`, O1, and `SECOND_READING_open_c_94.md`, O3, in the repository root).

## What is here

| file | content |
|---|---|
| `PROOF_94_zero_8.md` | Rule 94. Theorem Z: for n >= 8 a G1 edge enters {0} iff n = 2^m with m odd; hence for 3 not dividing n the zero cycle lies in the closed class K iff n = 2^m, m odd (n = 8, 32, 128, ...; n = 5, 7 are the known small cases). Theorem D: which cycles without 101 lie in K (none for n = 4 mod 6; the rotations of one explicit cycle for n = 2 mod 6). All PROVED, given Theorem `94:thm:main`(ii) of the paper. |
| `PROOF_122.md` | Rule 122. Theorem C: for every n >= 3 a periodic state that contains 010 is a checkerboard state. Corollary: k_010 = 1 and k* >= 1 on every odd ring; on even rings k* = 0 requires the checkerboard cycle to be selected. PROVED (given `lem:kzero` of the paper). Proposition S: at n = 2^k - 1 a single one dies after exactly n steps, so {0} is a closed class of G1 (PROVED). Whether the checkerboard is selected at even n stays OPEN. |
| `CONJECTURE_94_dated.md` | the statements for rule 94 as written down before any script existed (8 December 2026, 13:31 CET) |
| `scripts/` | all checks (Python 3, numpy; `01` and the comparison part of `06` also import the repository's `proofs_94_26/ring.py`, which needs scipy) |
| `out/` | outputs of the scripts; `out/tables_94.md` and `out/tables_122.md` are copied verbatim into the two proof files |

## Rerun

One process each; run from this folder. Times are those of the last full rerun on the session's machine (2 shared
cores), measured with `date`; memory below 2 GB (the largest tables are 2^24 states).

```
python3 scripts/01_reproduce_repo.py 24            > out/01_reproduce_repo.log        # 2 s; G1 from all states, n = 5..24 (repo code)
python3 scripts/02_check_lemmas.py 20 24           > out/02_check_lemmas.log          # 27 s; Lemmas 1-6, exhaustive
rm -f out/03_basin_backward.jsonl
python3 scripts/03_basin_backward.py $(seq 5 40) 44 48 56 > out/03_basin_backward.log # 228 s, most of it n = 32 (basin of 0: 409846 states)
python3 scripts/04_structured_large_n.py           > out/04_structured_large_n.log    # 21 s; n = 8..300, 512, 1024, 2048
python3 scripts/05_chain_pow2.py 8 14 20 26 32 38 56 104 128 512 2048 8192 > out/05_chain_pow2.log   # 12 s
python3 scripts/06_check_122.py 18 24              > out/06_check_122.log             # 2 s; rule 122
python3 scripts/07_doubled_cycles_in_K.py          > out/07_doubled_cycles_in_K.log   # < 1 s
python3 scripts/09_seed_122_odd.py 601             > out/09_seed_122_odd.log          # 14 s; rule 122, single seed on odd rings
python3 scripts/08_make_tables.py                                                     # builds out/tables_94.md, out/tables_122.md
```

Every script prints `ALL OK` / `ALL PASS` / `ALL PREDICTIONS OK` on its last line when no test fails (03 prints one JSON
record per n with the field `ok`; 07 only counts). `03_basin_backward.py` appends to `out/03_basin_backward.jsonl`
(delete the file before a full rerun).

## Status at a glance

* Rule 94, {0} in K for 8 | n, n >= 16: **decided and PROVED**: in K iff n is a power of two with odd exponent.
  The paper's "computed: not in K at n = 16" is confirmed (16 = 2^4); the first ring size >= 16 with {0} in K is n = 32.
* Rule 94, cycles without 101 in K ({0} and the cycles of doubled words): **PROVED** description (Theorem D); the count
  n/2 is COMPUTED ONLY.
* Rule 122: **PROVED** k* >= 1 for all odd n, and {0} is a closed class at n = 2^k - 1; even n **OPEN** (reduced to: is
  the checkerboard cycle selected); uniqueness of the closed class at n = 2^k - 1 **OPEN** beyond n = 15 (trivial at n = 3, computed at
  n = 7, 15).
* Weakest steps are named in Section 6 of `PROOF_94_zero_8.md` and Section 5 of `PROOF_122.md`.
