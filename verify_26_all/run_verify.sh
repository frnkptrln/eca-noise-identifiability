#!/bin/sh
# Writes the files of verify_26_all/out/ again.  Binaries go to a temporary folder.  Without argument: the short runs (about 6 minutes of one core);
# with "all": also the long ones (cycles26 n = 28..31, the last with 2 GB, flips26 n = 31..37, lowp26 n = 37..42; about 90 minutes of one core) and the
# comparison.  out/mutations.txt comes from: python3 -B mutate_tests.py COPY > out/mutations.txt  (COPY: see the head of that file).
set -e
cd "$(dirname "$0")"; B=$(mktemp -d); mkdir -p out
for f in dump26 lemmas26 cycles26 graph26 kv26 flips26 random26 lowp26; do gcc -O3 -march=native -o "$B/$f" $f.c; done
export PYTHONDONTWRITEBYTECODE=1
python3 xcheck26.py "$B/dump26" > out/xcheck.txt
for n in $(seq 3 24); do "$B/lemmas26" all "$n"; done > out/lemmas_all.txt
for n in $(seq 28 63); do "$B/lemmas26" rnd "$n" 100000 1; done > out/lemmas_random.txt
for n in $(seq 3 27); do "$B/cycles26" "$n"; done > out/cycles.txt
for n in $(seq 3 25); do "$B/graph26" "$n"; done > out/graph.txt
for n in $(seq 3 17); do "$B/kv26" "$n"; done > out/kv.txt
python3 kv_small.py "$B/kv26" 10 > out/kv_small.txt
for n in $(seq 5 63); do "$B/random26" all "$n" 300; done > out/random_all.txt
for n in $(seq 32 63); do "$B/random26" rnd "$n" 20000 1; done > out/random_rnd.txt
python3 waves_own.py 1300 300000 > out/waves_own.txt
python3 gamma26.py "$B/kv26" > out/gamma.txt
python3 remarks26.py > out/remarks.txt
for n in 5 8 11 13 14 16 17 20 22 23 24 26 28 29 30; do "$B/flips26" "$n"; done > out/flips.txt
for n in $(seq 5 36); do for p in 1 2; do "$B/lowp26" "$n" "$p"; done; done > out/lowp.txt
if [ "$1" = all ]; then
  for n in 25 26 27; do "$B/lemmas26" all "$n"; done >> out/lemmas_all.txt
  for n in 28 29 30 31; do "$B/cycles26" "$n"; done >> out/cycles.txt
  for n in 26 27 28; do "$B/graph26" "$n"; done >> out/graph.txt
  for n in 18 19; do "$B/kv26" "$n"; done >> out/kv.txt
  for n in 31 32 33 34 35 36 37; do "$B/flips26" "$n"; done >> out/flips.txt
  for n in 37 38 39 40; do for p in 1 2; do "$B/lowp26" "$n" "$p"; done; done >> out/lowp.txt
  "$B/lowp26" 41 1 >> out/lowp.txt; for q in 0 1; do "$B/lowp26" 41 2 $q 2; done >> out/lowp.txt
  "$B/lowp26" 42 1 >> out/lowp.txt; for q in 0 1 2; do "$B/lowp26" 42 2 $q 3; done >> out/lowp.txt
  python3 compare.py > out/compare.txt
fi
rm -r "$B"
