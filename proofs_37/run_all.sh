#!/bin/sh
# Writes all files of out/ again. About a minute on one core.
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
B=$(mktemp -d); g++ -x c -O3 -march=native -o "$B/quiet37" scripts/quiet37.c
python3 scripts/balls37.py 16 > out/balls37.txt
python3 scripts/flips37.py > out/flips37.txt
"$B/quiet37" 8 70 > out/quiet37.txt
rm -r "$B"
