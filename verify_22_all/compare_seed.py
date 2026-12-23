#!/usr/bin/env python3
"""compare_seed.py -- verification session.  Compares my seed tables (out/seed_*.txt, program seed.c) with the
author's stored tables (proofs_22_all/out/seed22_*.txt) and with Theorem 1, Lemma 3/4, and the claims of 9.2."""
import re, sys, os
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, '..', 'proofs_22_all', 'out')
def mine(path):
    d = {}
    for line in open(path):
        m = re.match(r'n=(\d+) RETURN time=(\d+)', line)
        if m: d[int(m.group(1))] = ('ret', int(m.group(2))); continue
        m = re.match(r'n=(\d+) CYCLE length=(\d+) transient=(\d+) codes_mask=(\d+)', line)
        if m: d[int(m.group(1))] = ('cyc', int(m.group(3)), int(m.group(2)), int(m.group(4))); continue
        m = re.match(r'n=(\d+) UNDECIDED', line)
        if m: d[int(m.group(1))] = ('und',)
    return d
def theirs(path):
    d = {}
    for line in open(path):
        if line.startswith('#') or not line.strip(): continue
        f = line.split()
        n, ret = int(f[0]), int(f[1])
        if ret == 1: d[n] = ('ret', int(f[2]))
        elif ret == 0: d[n] = ('cyc', int(f[2]), int(f[3]), 255 if f[4] == '01234567' else -1)
        else: d[n] = ('und',)
    return d
m = {}
for fn in ('seed_3_320_cap2e8.txt', 'seed_1mod4_5_321.txt'):
    p = os.path.join(here, 'out', fn)
    if os.path.exists(p):
        for k, v in mine(p).items():
            if k not in m or m[k][0] == 'und': m[k] = v
t = {}
for fn in ('seed22_3_320.txt', 'seed22_209.txt', 'seed22_293_317.txt'):
    for k, v in theirs(os.path.join(A, fn)).items():
        if k not in t or t[k][0] == 'und': t[k] = v
both = sorted(k for k in m if k in t and 3 <= k <= 320)
dec_both = [k for k in both if m[k][0] != 'und' and t[k][0] != 'und']
dis = [k for k in dec_both if m[k] != t[k]]
print(f"ring sizes 3..320 in both tables: {len(both)}; decided in both: {len(dec_both)}; disagreements (return, time, transient, period, codes): {dis}")
print("undecided in mine (cap 2*10^8, and 1.5*10^9 for n = 1 mod 4):", [k for k in sorted(m) if m[k][0] == 'und' and k <= 320])
print("undecided in the author's (after the larger budgets):", [k for k in sorted(t) if t[k][0] == 'und'])
ret_m = [k for k in sorted(m) if m[k][0] == 'ret' and k <= 320]
print("returns in my table, n <= 320:", ret_m)
claimed = [3, 4, 5, 6, 7, 8, 14, 15, 16, 30, 31, 32, 61, 62, 63, 64, 121, 125, 126, 127, 128, 241, 253, 254, 255, 256]
print("equal to the list of 9.2:", ret_m == claimed)
print("return times at n = 1 (mod 4):", {k: m[k][1] for k in ret_m if k % 4 == 1})
# Theorem 1
fam = {}
k = 2
while 2 ** k - 2 <= 400:
    if k >= 3: fam[2 ** k - 2] = 2 ** (k - 1)
    fam[2 ** k - 1] = 2 ** (k - 1); fam[2 ** k] = 2 ** (k - 1); k += 1
bad = []
for n in sorted(m):
    if n > 320 or n % 4 == 1 or m[n][0] == 'und': continue
    if n in fam:
        if m[n] != ('ret', fam[n]): bad.append(n)
    elif m[n][0] != 'cyc': bad.append(n)
print("Theorem 1 on the decided n not 1 (mod 4) of my table:", "no deviation" if not bad else bad, f"({sum(1 for n in m if n <= 320 and n % 4 != 1 and m[n][0] != 'und')} ring sizes)")
# the three rings 4q-2, 4q-1, 4q: same transient and period where all three decided (remark after Theorem 1)
same = 0; diff = []
for q in range(2, 81):
    tr = [m.get(4 * q - 2), m.get(4 * q - 1), m.get(4 * q)]
    if any(x is None or x[0] == 'und' for x in tr): continue
    if tr[0] == tr[1] == tr[2]: same += 1
    else: diff.append(q)
print(f"q = 2..80 with all three rings decided in my table: {same + len(diff)}; identical outcome, transient and period: {same}; different: {diff}")
# Lemma 4: every cycle of the seed found is rich
poor = [k for k in sorted(m) if m[k][0] == 'cyc' and m[k][3] != 255]
print("non-returning decided n whose seed cycle is not rich (Lemma 4 says none):", poor)
