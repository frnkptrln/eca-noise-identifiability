#!/bin/sh
# Writes all files of out/ again. About ten seconds on one core.
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
B=$(mktemp -d); gcc -O3 -march=native -o "$B/orbit45" scripts/orbit45.c
python3 scripts/rule45.py > out/rule45.txt
"$B/orbit45" 4 8 16 32 12 20 24 28 36 > out/orbit45.txt
rm -r "$B"
