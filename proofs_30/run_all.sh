#!/bin/sh
# Writes all files of out/ again. About five minutes on one core, four of them for n = 48.
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
B=$(mktemp -d); gcc -O3 -march=native -o "$B/orbit30" scripts/orbit30.c; gcc -O3 -march=native -o "$B/g1ring" ../proofs_open_c/scripts/g1ring.c
python3 scripts/rule30.py > out/rule30.txt
"$B/orbit30" 3 5 6 10 12 20 24 40 48 > out/orbit30.txt
python3 ../proofs_open_c/scripts/direct.py 30 3 4 5 6 7 8 | grep -v '^  cycle\|^  V matrix' > out/direct30.txt
for n in $(seq 3 24); do "$B/g1ring" 30 $n; done | grep '^rule\|^n=\|^cycles\|^closed' | paste -sd ' ' | sed 's/ rule=/\nrule=/g' > out/g1_30.txt
rm -r "$B"
