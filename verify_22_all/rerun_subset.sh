#!/bin/sh
# rerun_subset.sh -- verification session.  Runs a part of the lines of proofs_22_all/run_all.sh in a private copy
# of the author's folder (made with mktemp -d; the author's folder is not written) and compares every file that
# the lines write with the stored file of the same name, byte for byte.  The long lines (g1neck22 for n >= 31,
# seed22 3..320 and the two larger budgets, poor22, sample22) are left out; their results are compared with my
# own programs instead.
# usage: sh rerun_subset.sh > out/rerun_subset.txt
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/../proofs_22_all"
T=$(mktemp -d)
cp -r "$SRC" "$T/p"
# summary22.py reads the repository through ../..: links to the two folders that it reads (read only)
ln -s "$HERE/../data" "$T/data"; ln -s "$HERE/../proofs_open_c" "$T/proofs_open_c"
cd "$T/p"
export PYTHONDONTWRITEBYTECODE=1
mkdir new
B="$T/bin"; mkdir "$B"
for p in g1neck22 seed22 sft_brute depth22; do gcc -O3 -march=native -o "$B/$p" scripts/$p.c; done
cmpf(){ if cmp -s "new/$1" "out/$1"; then echo "identical  $1"; else echo "DIFFERENT  $1"; fi; }
for n in $(seq 3 30); do timeout 300 "$B/g1neck22" $n new/classes22_$n.txt new/edges22_$n.txt > new/g1neck22_$n.txt; cmpf g1neck22_$n.txt; cmpf classes22_$n.txt; cmpf edges22_$n.txt; done
timeout 900 "$B/seed22" 321 4093 4 200000 > new/seed22_quick_321_4093.txt; cmpf seed22_quick_321_4093.txt
for c in 000 111 101; do timeout 900 python3 scripts/poor_sft.py $c 30 > new/poor_sft_$c.txt; cmpf poor_sft_$c.txt; done
(timeout 900 "$B/sft_brute" 000 2; timeout 900 "$B/sft_brute" 111 7; timeout 1200 "$B/sft_brute" 101 14) > new/sft_brute.txt; cmpf sft_brute.txt
timeout 600 python3 scripts/check_units.py > new/check_units.txt; cmpf check_units.txt
timeout 900 python3 scripts/check_preimages.py 20 > new/check_preimages.txt; cmpf check_preimages.txt
("$B/depth22" 0001011 0; "$B/depth22" 00000101 1; "$B/depth22" 00000101 2; "$B/depth22" 00011011 2
 timeout 600 "$B/depth22" 00001001111 9; timeout 600 "$B/depth22" 00001001111 10) > new/depth22.txt; cmpf depth22.txt
timeout 600 python3 scripts/check_flip_u11.py > new/check_flip_u11.txt; cmpf check_flip_u11.txt
timeout 1200 python3 scripts/basin_depth.py 300000 > new/basin_depth.txt; cmpf basin_depth.txt
timeout 1200 python3 scripts/check_restriction.py 64 1200 > new/check_restriction.txt; cmpf check_restriction.txt
timeout 900 python3 scripts/check_checkerboard.py 200 300 > new/check_checkerboard.txt; cmpf check_checkerboard.txt
# the summary from the stored outputs (reads out/, writes to stdout)
timeout 600 python3 scripts/summary22.py 39 > new/summary22.md; cmpf summary22.md
echo "private copy: $T (kept)"
