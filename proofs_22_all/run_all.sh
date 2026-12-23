#!/bin/sh
# Writes all files of out/ again (except the timing logs out/batch_*.log of the first run).
# About 50 minutes on one core: the one-flip graphs for n = 37, 38, 39 took about 3, 8 and 18 minutes on the shared
# machine, the flips of out/poor22.txt about 2 minutes, those of out/poor22_165_256.txt about 9 minutes, those of
# out/poor22_more.txt at most 15 minutes.  Memory: a few megabytes, except depth22 (420 MB).
# On the shared machine of the night of 22 December each line was started under
#   nice -n 15 bash -c 'ulimit -v 2500000; timeout 1800 ...'
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
B=$(mktemp -d)
for p in g1neck22 seed22 poor22 sample22 sft_brute depth22; do gcc -O3 -march=native -o "$B/$p" scripts/$p.c; done

# the one-flip graph up to rotation, R(n), K and the codes on K
for n in $(seq 3 39); do "$B/g1neck22" $n out/classes22_$n.txt out/edges22_$n.txt > out/g1neck22_$n.txt; done

# the orbit of a single one
"$B/seed22" 3 320 1 200000000 > out/seed22_3_320.txt
"$B/seed22" 321 4093 4 200000 > out/seed22_quick_321_4093.txt
# the ring sizes n = 1 (mod 4) left undecided by the first line, with larger budgets (about 30 s and 4 minutes)
"$B/seed22" 209 209 1 30000000000 > out/seed22_209.txt
"$B/seed22" 293 317 4 4000000000 > out/seed22_293_317.txt

# Theorem 5: the configurations that avoid a code, and the same allowed words by plain enumeration
for c in 000 111 101; do python3 scripts/poor_sft.py $c 30 > out/poor_sft_$c.txt; done
("$B/sft_brute" 000 2; "$B/sft_brute" 111 7; "$B/sft_brute" 101 14) > out/sft_brute.txt
python3 scripts/check_units.py > out/check_units.txt
python3 scripts/check_preimages.py 20 > out/check_preimages.txt

# Lemma II: the bound of 10 steps for the type U11 (about 420 MB of memory for D = 10), the flips, and small rings
("$B/depth22" 0001011 0; "$B/depth22" 00000101 1; "$B/depth22" 00000101 2; "$B/depth22" 00011011 2
 "$B/depth22" 00001001111 9; "$B/depth22" 00001001111 10) > out/depth22.txt
python3 scripts/check_flip_u11.py > out/check_flip_u11.txt
python3 scripts/basin_depth.py 300000 > out/basin_depth.txt

# Theorem 1, Lemma 3, Proposition 7 by simulation
python3 scripts/check_restriction.py 64 1200 > out/check_restriction.txt
python3 scripts/check_checkerboard.py 200 300 > out/check_checkerboard.txt

# Theorem 8(c): one flip of the cycles that lack a code
"$B/poor22" 12 164 200000000 > out/poor22.txt
"$B/poor22" 165 256 50000000 > out/poor22_165_256.txt
# the pairs (n, type) with a type U8a, U8b, U10, U11 for which the line before found no flip, with a larger budget;
# each pair is stopped after 150 s (then the line says NONE with -1 skipped flips), so this file depends on the machine
: > out/poor22_more.txt
for pair in "165 U11" "176 U11" "187 U11" "192 U8a" "198 U11" "208 U8a"; do
  set -- $pair
  line=$(timeout 150 "$B/poor22" $1 $1 2000000000 $2 | grep -v "^#") || true
  if [ -z "$line" ]; then line="$1 $2 - -1 NONE 0 -1"; fi
  echo "$line" >> out/poor22_more.txt
done

# samples at two ring sizes at which the seed returns
"$B/sample22" 61 200000 20261223 > out/sample22_61.txt
"$B/sample22" 62 200000 20261223 > out/sample22_62.txt

python3 scripts/summary22.py 39 > out/summary22.md
rm -r "$B"
