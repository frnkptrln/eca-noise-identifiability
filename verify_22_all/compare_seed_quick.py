#!/usr/bin/env python3
"""compare_seed_quick.py -- verification session.  My out/seed_quick_321_4093.txt against the author's
out/seed22_quick_321_4093.txt (n = 1 mod 4, 321..4093, at most 200000 steps)."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, '..', 'proofs_22_all', 'out')
m = {}
for l in open(os.path.join(here, 'out', 'seed_quick_321_4093.txt')):
    r = re.match(r'n=(\d+) RETURN time=(\d+)', l)
    if r: m[int(r.group(1))] = ('ret', int(r.group(2))); continue
    r = re.match(r'n=(\d+) CYCLE length=(\d+) transient=(\d+) codes_mask=(\d+)', l)
    if r: m[int(r.group(1))] = ('cyc', int(r.group(3)), int(r.group(2)), int(r.group(4))); continue
    r = re.match(r'n=(\d+) UNDECIDED', l)
    if r: m[int(r.group(1))] = ('und',)
t = {}
for l in open(os.path.join(A, 'seed22_quick_321_4093.txt')):
    if l.startswith('#'): continue
    f = l.split(); n = int(f[0])
    t[n] = ('ret', int(f[2])) if f[1] == '1' else (('cyc', int(f[2]), int(f[3]), 255 if f[4] == '01234567' else -1) if f[1] == '0' else ('und',))
ns = sorted(set(m) & set(t))
both = [n for n in ns if m[n][0] != 'und' and t[n][0] != 'und']
print(f"ring sizes in both files: {len(ns)} (expected {len(range(321, 4094, 4))}); decided in both: {len(both)}; disagreements: {[n for n in both if m[n] != t[n]]}")
print("returns in mine:", {n: m[n][1] for n in ns if m[n][0] == 'ret'})
print("returns in the author's:", {n: t[n][1] for n in ns if t[n][0] == 'ret'})
print("closed without return in mine:", [n for n in ns if m[n][0] == 'cyc'], "; in the author's:", [n for n in ns if t[n][0] == 'cyc'])
print("decided in mine only:", [n for n in ns if m[n][0] != 'und' and t[n][0] == 'und'], "; in the author's only:", [n for n in ns if m[n][0] == 'und' and t[n][0] != 'und'])
