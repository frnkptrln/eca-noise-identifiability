#!/bin/sh
# Writes the outputs of this folder again; about two minutes on one core.
set -e
cd "$(dirname "$0")"; B=$(mktemp -d)
g++ -O3 -march=native -o "$B/p" pictures.cpp; "$B/p" 16 > pictures.txt
g++ -O3 -march=native -o "$B/g" g1.cpp; "$B/g" 4 22 > g1.txt
python3 words.py > words.txt
rm -r "$B"
