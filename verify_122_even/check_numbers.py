#!/usr/bin/env python3
"""check_numbers.py -- verifying session.  Compares the tables of PROOF_122_even.md with
(a) the author's stored outputs and (b) the outputs of this folder (full_N.txt: all 2^n states, n <= 26;
g1own_N.txt: own graph program; basin_N.txt: own backward search).  Reads files only."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
AUT = os.path.join(HERE, '..', 'proofs_122_even')
doc = open(os.path.join(AUT, 'PROOF_122_even.md'), encoding='utf-8').read().splitlines()

def kv(path):
    d = {}
    if not os.path.exists(path):
        return None
    for line in open(path).read().splitlines():
        if line.startswith('closed_class') and 'size=' in line:
            m = re.search(r'size=(\d+) codes=(\d*)', line)
            d.setdefault('classes', []).append((int(m.group(1)), m.group(2)))
            m = re.search(r'zero_in=(\d) cb_in=(\d)', line)
            if m:
                d['zero_in'], d['cb_in'] = m.group(1), m.group(2)
        elif line.startswith('special_zero'):
            d['zero_in'] = re.search(r'closed=(\d)', line).group(1)
        elif line.startswith('special_cb:'):
            d['cb_in'] = re.search(r'closed=(\d)', line).group(1)
        elif '=' in line and ':' not in line.split('=')[0]:
            k, v = line.split('=', 1)
            d[k] = v
    return d

names = {'0': '000', '1': '001', '2': '010', '3': '011', '4': '100', '5': '101', '6': '110', '7': '111'}
def row_from(d, n):
    size, cds = d['classes'][0]
    missing = ', '.join(names[c] for c in '01234567' if c not in cds) or 'none'
    kstar = 0 if missing == 'none' else 1
    pm = n == 4 or any(n == 2 ** k + s for k in range(3, 8) for s in (2, -2))
    b = bin(n // 2)[2:]
    return [str(n), d['cycles'], d['closed_classes'], str(size), 'yes' if d['zero_in'] == '1' else 'no', 'yes' if d['cb_in'] == '1' else 'no',
            d['in_degree_of_zero'], d['cycles_with_path_to_zero'], d['in_degree_of_cb'], missing, str(kstar), 'yes' if pm else 'no', 'yes' if b == b[::-1] else 'no']

bad = 0
print('== table of Section 7.2 (13 columns) against the author\'s q122_N.txt and against this folder')
start = next(i for i, l in enumerate(doc) if l.startswith('### 7.2'))
end = next(i for i, l in enumerate(doc) if l.startswith('### 7.3'))
for line in doc[start:end]:
    if not re.match(r'\| \d+ \|', line):
        continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    n = int(cells[0])
    a = kv(os.path.join(AUT, 'out', 'q122_%d.txt' % n))
    ra = row_from(a, n) == cells
    mine = kv(os.path.join(HERE, 'out', 'full_%d.txt' % n)) if n <= 26 else None
    src = 'all 2^n states'
    if mine is None:
        mine = kv(os.path.join(HERE, 'out', 'g1own_%d.txt' % n)); src = 'own graph program'
    if mine is None or 'classes' not in mine:
        rm = 'not computed here'
    else:
        rm = 'same (%s)' % src if row_from(mine, n) == cells else 'DIFFERENT (%s): %s' % (src, row_from(mine, n))
        if n >= 28 and 'census_complete' in mine:
            rm += '; census complete=%s, forward = backward edges: %s' % (mine['census_complete'], mine['forward_and_backward_edge_sets_equal'])
        if n <= 26:
            g = kv(os.path.join(HERE, 'out', 'g1own_%d.txt' % n))
            if g and row_from(g, n) != cells:
                rm += '; own graph program DIFFERENT'
    if not ra or 'DIFFERENT' in rm:
        bad += 1
    print('n=%d: document = author\'s output: %s; this folder: %s' % (n, 'yes' if ra else 'NO', rm))

print('== table of Section 7.3 against the author\'s basinz122_N.txt and against basin_N.txt of this folder')
start = end
end = next(i for i, l in enumerate(doc) if l.startswith('### 7.4'))
for line in doc[start:end]:
    if not re.match(r'\| \d+ \|', line):
        continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    n = int(cells[0])
    a = kv(os.path.join(AUT, 'out', 'basinz122_%d.txt' % n))
    if not a or 'no_edge_into_zero' not in a:
        print('n=%d: no finished run of the author (document: %s)' % (n, cells[5])); continue
    full = a['stopped_at_first_hit'] == '0'
    ok = cells[2] == a['rotation_classes_in_basin_of_zero'] and cells[3] == a['states_in_basin_of_zero'] and (cells[4] == 'no') == full \
        and (cells[5].startswith('no cycle')) == (a['no_edge_into_zero'] == '1')
    m = kv(os.path.join(HERE, 'out', 'basin_%d.txt' % n))
    if m is None:
        rm = 'not computed here'
    else:
        mv = m['hits'] == '0' and m['undecided'] == '0'
        rm = 'verdict %s' % ('same' if mv == cells[5].startswith('no cycle') else 'DIFFERENT')
        if full:
            rm += '; classes and states %s' % ('same' if (m['rotation_classes_of_basin'], m['states_of_basin']) == (cells[2], cells[3]) else 'DIFFERENT')
    if not ok or 'DIFFERENT' in rm:
        bad += 1
    print('n=%d: document = author\'s output: %s; this folder: %s' % (n, 'yes' if ok else 'NO', rm))

print('== cycles by number of odd runs (Section 9, first column) against full_N.txt, n <= 26')
for line in doc:
    m = re.match(r'\s+(\d+) \| (.*?) \| (.*)$', line)
    if not m:
        continue
    n = int(m.group(1))
    if n > 26:
        continue
    theirs = {int(k): int(v) for k, v in (it.split(':') for it in m.group(2).split('  '))}
    mine = kv(os.path.join(HERE, 'out', 'full_%d.txt' % n))
    txt = [l for l in open(os.path.join(HERE, 'out', 'full_%d.txt' % n)).read().splitlines() if l.startswith('cycles_by_kappa')][0]
    h = {int(k): int(v) for k, v in (it.split(':') for it in txt.split(':', 1)[1].split())}
    h[0] = h.get(0, 0) + 1; h[n] = h.get(n, 0) + 1          # {0} and CB
    same = h == theirs
    bad += not same
    print('n=%d: %s' % (n, 'same' if same else 'DIFFERENT %s %s' % (h, theirs)))

print('== states without 010 by odd runs, dead/alive (Section 9) against full_N.txt, n = 4..18')
for line in doc:
    m = re.match(r'\s+(\d+) True (.*)$', line)
    if not m:
        continue
    n = int(m.group(1))
    txt = [l for l in open(os.path.join(HERE, 'out', 'full_%d.txt' % n)).read().splitlines() if l.startswith('kinks:')][0]
    same = txt.split(':', 1)[1].split() == m.group(2).split()
    bad += not same
    print('n=%d: %s' % (n, 'same' if same else 'DIFFERENT'))
print('== both columns of the table "cycles by kappa" (Section 9) against chkclasses.txt (from the author\'s class files, own code), n = 4..44')
ck = {}
for l in open(os.path.join(HERE, 'out', 'chkclasses.txt')).read().splitlines():
    if l.startswith('kappa_line: '):
        p = [q.strip() for q in l[len('kappa_line: '):].split('|')]
        ck[int(p[0])] = (p[1].split(), p[2].split())
for line in doc:
    m = re.match(r'\s+(\d+) \| (.*?) \| (.*)$', line)
    if not m:
        continue
    n = int(m.group(1))
    same = n in ck and ck[n] == (m.group(2).split(), m.group(3).split())
    bad += not same
    print('n=%d: %s' % (n, 'same' if same else 'DIFFERENT'))
print('== consequences of Propositions 4, 5 and Theorems 6, 7, Corollary 10 in the own graphs g1own_N.txt (selection by Theorem A, one closed class)')
for n in range(4, 46, 2):
    g = kv(os.path.join(HERE, 'out', 'g1own_%d.txt' % n))
    if g is None or 'max_steps_of_a_single_flip_to_a_stored_state' not in g:
        print('n=%d: no finished run' % n); continue
    size, cds = g['classes'][0]
    pw = (n + 2) & (n + 1) == 0
    zi, ci = g['zero_in'] == '1', g['cb_in'] == '1'
    H = g['cycles_with_path_to_zero'] == g['cycles']
    Zn = g['in_degree_of_zero'] == '0'
    ok = g['closed_classes'] == '1' and g['out_degree_of_zero'] == '1'                                     # Prop 4(b), first sentence
    ok = ok and int(g['in_degree_of_cb']) == (1 + int(g['out_degree_of_cb']) if n % 4 == 0 else 1)          # Prop 4(c)
    if n >= 8:
        ok = ok and zi == ci                                                                              # Thm 7(b), (c)
        if not pw:
            ok = ok and (cds == '01234567') == ci                                                         # Thm 6
        if H:
            ok = ok and zi and ci and ((size == 2 and cds == '025') if pw else cds == '01234567')         # Thm 7(e)
        if Zn:
            ok = ok and n % 8 == 2 and not zi and not ci and cds == '0134567' and g['cycles_with_path_to_zero'] == '1'   # Cor 10, Thm 7(d)
        ok = ok and (H != Zn)                                                                             # dichotomy (conjectured)
    bad += not ok
    print('n=%d: %s (%s)' % (n, 'ok' if ok else 'FAILS', 'H(n)' if H else ('Z(n)' if Zn else 'neither')))
print('differences: %d' % bad)
