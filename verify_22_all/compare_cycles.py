#!/usr/bin/env python3
"""compare_cycles.py -- verification session.  My out/cycles_N.txt (all states, n = 3..24) against data/fw_sweep.csv
(n = 4..20) and the author's out/g1neck22_N.txt."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(here, '..')
fw = {int(r['n']): r for r in csv.DictReader(open(os.path.join(R, 'data', 'fw_sweep.csv'))) if r['rule'] == '22'}
bad = []; poor_n = []
for n in range(3, 25):
    L = open(os.path.join(here, 'out', f'cycles_{n}.txt')).read().splitlines()
    m = dict(t.split('=') for t in L[0].split())
    g = dict(l.strip().split('=', 1) for l in open(os.path.join(R, 'proofs_22_all', 'out', f'g1neck22_{n}.txt')) if '=' in l)
    if m['cycles'] != g['cycles'] or m['periodic_states'] != g['periodic_states']: bad.append((n, 'author'))
    if n in fw and int(fw[n]['cycles']) != int(m['cycles']): bad.append((n, 'fw_sweep'))
    s = dict(t.split('=') for t in L[1].split()[1:])
    if (s['ends_on_zero'] == '1') != (g['zero_alone'] == '1'): bad.append((n, 'seed'))
    if int(m['poor_nonzero']) > 0: poor_n.append(n)
print("cycles and periodic states, n = 3..24, against the author's g1neck22_N.txt, and cycles against fw_sweep.csv (n = 4..20); seed returns iff zero alone: deviations:", bad if bad else "none")
print("ring sizes n <= 24 with a cycle other than {0} that lacks a code:", poor_n)
