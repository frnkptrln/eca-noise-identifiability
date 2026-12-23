#!/usr/bin/env python3
"""numbers.py -- is every number of PROOF_18_146.md in a stored output file of the author?
Lists every integer of at least three digits that occurs in the document (outside file names and rule numbers) and
says in which files of proofs_18_146/out it occurs as a whole number; numbers that occur in no stored output are
listed at the end, to be looked at by hand."""
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, '..', 'proofs_18_146')
doc = open(os.path.join(A, 'PROOF_18_146.md'), encoding='utf-8').read()
files = {}
for root, _, fs in os.walk(os.path.join(A, 'out')):
    for f in fs:
        p = os.path.join(root, f)
        files[os.path.relpath(p, A)] = set(re.findall(r'\d+', open(p).read()))
skip = {'146', '183', '182', '111', '000', '001', '010', '011', '100', '101', '110', '2026', '1984'}
found, missing = {}, {}
for ln, line in enumerate(doc.split('\n'), 1):
    text = re.sub(r'`[^`]*`', '', line)            # file names and code
    for m in re.finditer(r'(?<![\w.^-])\d{3,}(?![\w^])', text):
        num = m.group(0)
        if num in skip: continue
        where = sorted(f for f, s in files.items() if num in s)
        (found if where else missing).setdefault(num, []).append(ln)
        if where: found[num + '@files'] = where[:3]
print('numbers of at least three digits in the document (rule numbers and codes left out):', len([k for k in found if '@' not in k]) + len(missing))
print('in a stored output file:', len([k for k in found if '@' not in k]))
print('in no stored output file (number: lines of the document):')
for k, v in sorted(missing.items(), key=lambda t: t[1][0]): print(f'  {k}: lines {v}')
