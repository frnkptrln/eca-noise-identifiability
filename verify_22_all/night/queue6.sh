#!/bin/sh
# queue6.sh -- verification session: after queue5.sh, random states at n = 38 and 39 against the author's lists of classes.
cd "$(dirname "$0")"
while [ ! -f out/u11_trees.done ]; do sleep 5; done
(timeout 600 ./sample_classes 38 ../proofs_22_all/out/classes22_38.txt 2000000 20261223; timeout 600 ./sample_classes 39 ../proofs_22_all/out/classes22_39.txt 2000000 20261223) > out/sample_classes_38_39.txt 2> out/sample_classes.err
echo done > out/sample_classes.done
