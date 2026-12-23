#!/usr/bin/env python3
"""make_flips_in.py -- verification session.  Writes the input of flip.c: one line "n word j" for every stored
flip of the author's out/poor22.txt, out/poor22_165_256.txt, out/poor22_more.txt whose kind is Z or R."""
import os
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, '..', 'proofs_22_all', 'out')
k = 0
for fn in ('poor22.txt', 'poor22_165_256.txt', 'poor22_more.txt'):
    for l in open(os.path.join(A, fn)):
        if l.startswith('#') or not l.strip(): continue
        f = l.split()
        if f[4] in ('Z', 'R'):
            print(f[0], f[2], f[3]); k += 1
