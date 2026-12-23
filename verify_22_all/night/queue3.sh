#!/bin/sh
# queue3.sh -- verification session: after queue2.sh, the seed for n = 1 (mod 4), 321..4093, at most 200000 steps
# (the range and the budget of the author's out/seed22_quick_321_4093.txt), with my program seed.c (compiled with MW=64).
cd "$(dirname "$0")"
while [ ! -f out/queue2.done ]; do sleep 5; done
timeout 1500 ./seed64 321 4093 200001 1 4 > out/seed_quick_321_4093.txt 2> out/seed_quick.err
echo done > out/seed_quick.done
