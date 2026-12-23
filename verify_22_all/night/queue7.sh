#!/bin/sh
# queue7.sh -- verification session: after queue6.sh, the author's tests once more, with the output stored.
cd "$(dirname "$0")"
while [ ! -f out/sample_classes.done ]; do sleep 5; done
export PYTHONDONTWRITEBYTECODE=1
(cd .. && timeout 900 python3 -m pytest proofs_22_all/test_22_all.py -q -p no:cacheprovider) > out/author_tests.txt 2>&1
echo done > out/author_tests.done
