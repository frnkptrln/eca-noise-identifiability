#!/bin/sh
# Writes all files of out/ again. About a minute and a half on one core.
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
B=$(mktemp -d); g++ -O3 -march=native -o "$B/tree73" scripts/tree73.cpp
python3 scripts/rule73.py > out/rule73.txt
python3 scripts/uniform73.py > out/uniform73.txt
"$B/tree73" 36 60 84 108 132 > out/tree73.txt
rm -r "$B"
