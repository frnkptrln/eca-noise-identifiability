#!/usr/bin/env python3
"""compare_words.py -- verification session.  The words of my search (out/poor_walks.txt) against the units of the
author's out/poor_sft_CODE.txt, for the codes 000, 111, 101."""
import re, os
here = os.path.dirname(os.path.abspath(__file__))
mine = {}; cur = None
for l in open(os.path.join(here, 'out', 'poor_walks.txt')):
    m = re.match(r'code (\d+): stopped at L=(\d+), all components simple cycles: (\w+)', l)
    if m: cur = m.group(1); mine[cur] = {'L': int(m.group(2)), 'simple': m.group(3), 'words': {}}; continue
    m = re.match(r'\s+word\s+(\d+) \(length\s+\d+\): repetition periodic=(\w+)', l)
    if m and cur: mine[cur]['words'][m.group(1)] = (m.group(2) == 'True')
for code in ('000', '111', '101'):
    th = {}; mlen = None
    for l in open(os.path.join(here, '..', 'proofs_22_all', 'out', f'poor_sft_{code}.txt')):
        m = re.match(r'code \d+ depth d=(\d+) window m=(\d+): allowed words (\d+), components with an edge (\d+), all of them circuits: True', l)
        if m: mlen = int(m.group(2))
        m = re.match(r'\s+circuit of length \d+: unit (\d+): (.*)', l)
        if m: th[m.group(1)] = m.group(2).startswith('periodic')
    print(f"code {code}: my window length {mine[code]['L']}, the author's {mlen}; my words {len(mine[code]['words'])}, the author's {len(th)}; the same words: {set(mine[code]['words'])==set(th)}; the same verdict 'periodic' for each: {mine[code]['words']==th}; periodic: {sorted((w for w,p in th.items() if p), key=lambda s:(len(s),s))}")
