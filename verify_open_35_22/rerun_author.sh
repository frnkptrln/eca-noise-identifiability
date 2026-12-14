#!/bin/sh
# Reruns the author's scripts with the commands of proofs_open_35_22/README.md, writing to
# verify_open_35_22/rerun/ instead of ../out (the author's files are not touched), then diffs.
cd "$(dirname "$0")/../proofs_open_35_22/scripts" || exit 1
O=../../verify_open_35_22/rerun
export PYTHONDONTWRITEBYTECODE=1
python3 check35_lemmas.py 18 14        > $O/check35_lemmas.txt
python3 check35_graph.py 18            > $O/check35_graph.txt
python3 check35_direct.py 13 11        > $O/check35_direct.txt
python3 check35_random.py 35           > $O/check35_random.txt
python3 check35_blocks_csv.py          > $O/check35_blocks_csv.txt
python3 crosscheck_repo.py 9           > $O/crosscheck_repo.txt
python3 check22_seed.py 13 160 3000000 > $O/check22_seed.txt
python3 check22_graph.py 25            > $O/check22_graph.txt
python3 check22_direct.py 12           > $O/check22_direct.txt
for f in ../out/*.txt; do b=$(basename $f); if diff -q $f $O/$b >/dev/null; then echo "$b identical"; else echo "$b DIFFERS"; fi; done
