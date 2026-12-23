#!/bin/sh
# run.sh -- verification of proofs_22_all/PROOF_22_all.md: compiles the programs into a private directory and writes
# the files of out/ again.  These are the commands of the night of 23 December 2026, in one place; there they were
# started one at a time, each as   nice -n 15 bash -c 'ulimit -v 2500000; timeout SECONDS ...'   (the scripts that
# sequenced them are kept in night/; they expect the compiled programs in this folder).
# Time on one core of the shared machine: about 45 minutes (neck_graph 423 s, 475 s, 788 s for n = 37, 38, 39; the
# two seed tables about 17 minutes; the flips of 9.3 about 2 minutes; the nine flips at n = 208 about 6 minutes).
# Memory: below 500 MB (depth_walks at D = 10; cycles_all at n = 24).
# The script was not run as a whole.  Nothing is written outside out/ and directories made by mktemp -d.
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
A=../proofs_22_all/out
B=$(mktemp -d)
for p in cycles_all seed flip depth_walks neck_graph check_edges sample_classes sample_flips; do gcc -O3 -march=native -o "$B/$p" $p.c; done
gcc -O3 -march=native -DMW=64 -o "$B/seed64" seed.c
gcc -O3 -march=native -DFASTREL -o "$B/neck_graph_fast" neck_graph.c

# 1. all 2^n states, n = 3..24: cycles, codes, preimages and trees of the cycles that lack a code
for n in $(seq 3 24); do "$B/cycles_all" $n > out/cycles_$n.txt; done
python3 compare_cycles.py > out/compare_cycles.txt

# 2. the seed: n = 1 (mod 4) with 1.5 * 10^9 steps, all n = 3..320 with 2 * 10^8 steps, and the range of the second file
"$B/seed" 5 321 1500000000 1 4 > out/seed_1mod4_5_321.txt
"$B/seed" 3 320 200000000 > out/seed_3_320_cap2e8.txt
python3 compare_seed.py > out/compare_seed.txt
"$B/seed64" 321 4093 200001 1 4 > out/seed_quick_321_4093.txt
python3 compare_seed_quick.py > out/compare_seed_quick.txt
python3 seed_2k_minus_3.py > out/seed_2k_minus_3.txt

# 3. Theorem 5 (c), (d), (e) for every ring (the search for 001 does not end; see the report, Section 3)
python3 poor_walks.py 000 111 101 > out/poor_walks.txt
python3 compare_words.py > out/compare_words.txt
# the same with the rule that a window is the image of a window (all eight codes)
(python3 poor_walks_back.py 15 001 100 011 110 010; python3 poor_walks_back.py 35 000 111 101) > out/poor_walks_back.txt

# 4. Lemma II and Lemma I for every ring; the trees by backward enumeration
for D in 8 9 10; do "$B/depth_walks" 00001001111 $D; done > out/depth_walks_u11.txt
"$B/depth_walks" 00001111001 10 > out/depth_walks_u11_mirror.txt
(for w in 01 0011 0001011 0001101 00000011 0000001001 00001001111; do "$B/depth_walks" $w 0 || true; done) > out/depth_walks_lemma_I.txt 2>&1
python3 u11_trees.py > out/u11_trees.txt

# 5. plain simulations: Theorem 1, Lemma 2, Proposition 7, Theorem 6, Lemma I, the table of types, the eleven flips
python3 small_checks.py > out/small_checks.txt

# 6. the stored flips of 9.3, followed again
python3 make_flips_in.py > out/flips_in.txt
"$B/flip" 3000000000 < out/flips_in.txt > out/flips_recheck.txt
python3 compare_flips.py > out/compare_flips.txt

# 7. cycles up to rotation and the one-flip graph of classes, n = 3..39
for n in $(seq 3 37); do "$B/neck_graph" $n > out/neck_graph_$n.txt; done
for n in 38 39; do "$B/neck_graph_fast" $n > out/neck_graph_$n.txt; done
python3 compare_graph.py > out/compare_graph.txt
for n in $(seq 3 39); do "$B/check_edges" $n $A/classes22_$n.txt $A/edges22_$n.txt; done > out/check_edges_3_39.txt
python3 check_edges_summary.py > out/check_edges_summary.txt
("$B/sample_classes" 38 $A/classes22_38.txt 2000000 20261223; "$B/sample_classes" 39 $A/classes22_39.txt 2000000 20261223) > out/sample_classes_38_39.txt

# 8. the numbers of the document against the author's stored outputs; a part of the author's run_all.sh in a private copy
python3 check_numbers.py > out/check_numbers.txt
sh rerun_subset.sh > out/rerun_subset.txt
(cd .. && python3 -m pytest proofs_22_all/test_22_all.py -q -p no:cacheprovider) > out/author_tests.txt 2>&1

# 9. Section 9.4: an own sample at n = 61, 62 (the rerun of the author's samples is in night/queue8.sh)
("$B/sample_flips" 61 300000 91 100000; "$B/sample_flips" 62 300000 91 100000) > out/sample_flips_61_62.txt

# 10. outside the verification: nine flips at n = 208 for the type U8a
printf '208 00000011 6\n208 00001001 0\n208 00001001 1\n208 00001001 4\n208 00001001 5\n208 00111111 0\n208 00111111 2\n208 00111111 3\n208 00111111 4\n' > out/flips_208_in.txt
"$B/flip" 1200000000 < out/flips_208_in.txt > out/flips_208.txt
