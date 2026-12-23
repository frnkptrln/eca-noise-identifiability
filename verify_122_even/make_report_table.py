#!/usr/bin/env python3
"""make_report_table.py -- verifying session.  The table of the own one-flip graphs (out/g1own_N.txt, n >= 28) for the
report, with a comparison of every common number with the author's q122_N.txt, and the start states of both programs."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
AUT = os.path.join(HERE, '..', 'proofs_122_even', 'out')
names = {'0': '000', '1': '001', '2': '010', '3': '011', '4': '100', '5': '101', '6': '110', '7': '111'}
def kv(path):
    d = {}
    for line in open(path).read().splitlines():
        if line.startswith('closed_class') and 'size=' in line:
            m = re.search(r'size=(\d+) codes=(\d*)', line); d.setdefault('classes', []).append((m.group(1), m.group(2)))
            m = re.search(r'zero_in=(\d) cb_in=(\d)', line)
            if m: d['zero_in'], d['cb_in'] = m.group(1), m.group(2)
        elif line.startswith('special_zero'): d['zero_in'] = re.search(r'closed=(\d)', line).group(1)
        elif line.startswith('special_cb:'): d['cb_in'] = re.search(r'closed=(\d)', line).group(1)
        elif line.startswith('census_rotation_classes'): d['census_classes'] = line.split('=')[1].split()[0]
        elif line.startswith('census_states'): d['census_states'] = line.split('=')[1].split()[0]
        elif '=' in line and ':' not in line.split('=')[0]:
            k, v = line.split('=', 1); d[k] = v
    return d
keys = ['cycles', 'periodic_states', 'edges', 'sccs', 'closed_classes', 'in_degree_of_zero', 'cycles_with_path_to_zero', 'in_degree_of_cb',
        'out_degree_of_zero', 'out_degree_of_cb', 'rotation_classes_of_cycles', 'zero_in', 'cb_in']
print('| n | cycles | periodic states | edges | components | closed classes | cycles of K | {0} and CB in K | codes missing on K | in-degree of {0} | cycles with a path to {0} | census | equal to the author\'s output |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
notes = []
for n in range(4, 46, 2):
    p = os.path.join(HERE, 'out', 'g1own_%d.txt' % n)
    if not os.path.exists(p): continue
    d = kv(p)
    if 'max_steps_of_a_single_flip_to_a_stored_state' not in d: continue        # the run did not end
    pc = os.path.join(HERE, 'out', 'g1own_%d_census.txt' % n)        # a second run with the census, in a file of its own
    if os.path.exists(pc):
        dc = kv(pc)
        if 'max_steps_of_a_single_flip_to_a_stored_state' in dc and 'census_complete' in dc:
            assert all(dc[k] == d[k] for k in d if k != 'classes') and dc['classes'] == d['classes'], n   # every line of the first run is in the second
            d = dc
    a = kv(os.path.join(AUT, 'q122_%d.txt' % n))
    same = all(d[k] == a[k] for k in keys) and d['classes'] == a['classes']
    notes.append('n=%d: start states own %s, author %s (difference %d); own run ended: yes; equal to the author: %s' % (n, d['start_states'], a['start_states'], int(a['start_states']) - int(d['start_states']), same))
    if n < 28: continue
    size, cds = d['classes'][0]
    missing = ', '.join(names[c] for c in '01234567' if c not in cds) or 'none'
    if 'census_complete' in d:
        cen = 'complete: %s classes, %s states; edges forward = backward' % (d['census_classes'], d['census_states']) if d['census_complete'] == '1' and d['forward_and_backward_edge_sets_equal'] == '1' else 'FAILED'
    else:
        cen = 'not run'
    print('| %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (n, d['cycles'], d['periodic_states'], d['edges'], d['sccs'], d['closed_classes'], size,
          'both' if d['zero_in'] == d['cb_in'] == '1' else ('neither' if d['zero_in'] == d['cb_in'] == '0' else 'ONE'), missing, d['in_degree_of_zero'], d['cycles_with_path_to_zero'], cen, 'yes' if same else 'NO'))
print()
print('\n'.join(notes))
