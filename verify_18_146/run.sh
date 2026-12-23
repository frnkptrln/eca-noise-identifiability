#!/bin/bash
# Repeats the computations of this folder.  About four minutes on one core, less than 1 GB of memory.
# On a shared machine: nice -n 15 bash -c 'ulimit -v 2500000; ./run.sh'
set -e
cd "$(dirname "$0")"
mkdir -p out/necklace
gcc -O3 -march=native -o direct direct.c
gcc -O3 -march=native -o g1 g1.c
gcc -O3 -march=native -o necklace necklace.c
gcc -O3 -march=native -o sample128 sample128.c
./run_direct.sh                                   # out/direct.txt (n = 4..17), out/direct_complements.txt (n = 4..12)
(./direct 18 3; ./direct 146 3) > out/direct_n3.txt
./run_g1.sh                                       # out/g1.txt (n = 4..26, all states)
./run_necklace.sh                                 # out/necklace.txt, out/necklace/classes_N.txt (n = 4..32)
./run_sample128.sh                                # out/sample128.txt (samples at n = 63, 64, 127, 128)
python3 construct.py 4 17 > out/construct.txt              # the induction step of Theorem 12 from every state of every cycle with kinks
python3 construct.py classes 18 32 > out/construct_classes.txt   # and from one state per rotation class (needs out/necklace/)
python3 lemmas.py 12 > out/lemmas.txt             # every statement about single states, n = 3..12; orbits of e_0, e_0 + e_1 up to 130 cells
python3 cor10a.py > out/cor10a.txt                # Corollary 10(a), n = 3, 7, 15
python3 compare_sweep.py > out/compare_sweep.txt  # direct.c against data/fw_sweep.csv and the statements of the document
python3 compare_author.py > out/compare_author.txt  # the stored outputs of the author against the outputs of this folder
python3 numbers.py > out/numbers.txt              # numbers of the document that are in no stored output
# Not repeated here, because they need a private copy of the author's folder (see the report, Section 5):
#   out/author_tests.txt   (pytest on proofs_18_146/test_18_146.py, no cache files written)
#   out/run_all_diff.txt   (the author's run_all.sh in a copy, diff -r against proofs_18_146/out)
#   out/mutations.txt      (mutations.py COPY: changed numbers in a copy of the document, the author's tests run in the copy)
#   out/compare_edges.txt  (run_edges.sh DIR NMIN NMAX, then compare_edges.py DIR 4 32: the edge lists of big18.c and necklace.c)
