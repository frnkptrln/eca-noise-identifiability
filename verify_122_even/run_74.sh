#!/bin/sh
# an attempt at n = 74, which the document leaves undecided: the backward search of the basin of 0 (basin.c, 128-bit),
# stop at the first hit, time limit 1750 s.  The program prints only at its end; an empty file means: not decided.
cd "$(dirname "$0")"
s=$(date +%s)
nice -n 15 bash -c "ulimit -v 2500000; timeout 1750 ./basin128 74 1 0 > out/basin_74.txt"
echo "n=74 stopfirst exit=$? seconds=$(( $(date +%s) - s )) ended $(TZ=Europe/Berlin date +%H:%M:%S)" >> out/run_basin.log
