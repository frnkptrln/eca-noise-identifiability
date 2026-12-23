#!/bin/sh
# queue10.sh -- verification session: after queue9.sh, an independent sample at n = 61 and n = 62 (Section 9.4).
cd "$(dirname "$0")"
while [ ! -f out/flips_208.done ]; do sleep 5; done
(timeout 600 ./sample_flips 61 300000 91 100000; timeout 600 ./sample_flips 62 300000 91 100000) > out/sample_flips_61_62.txt 2> out/sample_flips.err
echo done > out/sample_flips.done
