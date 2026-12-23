#!/bin/sh
# queue9.sh -- verification session: after queue8.sh.  Not part of the verification: the one pair of 9.3 that the
# document leaves open, n = 208 with the type U8a.  Flips that the author's attempts did not reach (the cell 6 of
# 00000011 and one flip per mirror pair of the two other words of the type), at most 1.2 * 10^9 steps each.
cd "$(dirname "$0")"
while [ ! -f out/rerun_samples.done ]; do sleep 5; done
printf '208 00000011 6\n208 00001001 0\n208 00001001 1\n208 00001001 4\n208 00001001 5\n208 00111111 0\n208 00111111 2\n208 00111111 3\n208 00111111 4\n' > out/flips_208_in.txt
timeout 1700 ./flip 1200000000 < out/flips_208_in.txt > out/flips_208.txt 2> out/flips_208.err
echo "exit=$?" > out/flips_208.done
