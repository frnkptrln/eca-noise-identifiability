#!/bin/bash
# Rerun of the author's scripts (copied unchanged from proofs_open_94_122/scripts) into rerun_author/p/out.
cd "$(dirname "$0")/p"
date
python3 scripts/01_reproduce_repo.py 24            > out/01_reproduce_repo.log
python3 scripts/02_check_lemmas.py 20 24           > out/02_check_lemmas.log
rm -f out/03_basin_backward.jsonl
python3 scripts/03_basin_backward.py $(seq 5 40) 44 48 56 > out/03_basin_backward.log
python3 scripts/04_structured_large_n.py           > out/04_structured_large_n.log
python3 scripts/05_chain_pow2.py 8 14 20 26 32 38 56 104 128 512 2048 8192 > out/05_chain_pow2.log
python3 scripts/06_check_122.py 18 24              > out/06_check_122.log
python3 scripts/07_doubled_cycles_in_K.py          > out/07_doubled_cycles_in_K.log
python3 scripts/09_seed_122_odd.py 601             > out/09_seed_122_odd.log
python3 scripts/08_make_tables.py
date
