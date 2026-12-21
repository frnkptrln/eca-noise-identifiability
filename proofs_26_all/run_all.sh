#!/bin/sh
# Writes all files of out/ again. About 20 minutes on two cores; the runs at n = 29 and 30 take most of it.
set -e
cd "$(dirname "$0")"
gcc -O3 -march=native -o /tmp/states26 scripts/states26.c
(for n in $(seq 3 30); do /tmp/states26 cycles "$n"; done > out/cycles.txt) &
(for n in $(seq 3 24); do /tmp/states26 lemmas "$n"; done > out/lemmas.txt; for n in $(seq 3 30); do /tmp/states26 edges "$n"; done > out/edges.txt) &
wait
python3 scripts/wave26.py 1200 > out/waves.txt
python3 scripts/definitions26.py 15 > out/definitions.txt
