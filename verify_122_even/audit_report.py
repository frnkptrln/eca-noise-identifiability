#!/usr/bin/env python3
"""audit_report.py -- verifying session.  Every number that the report quotes from an output of this folder (or from
the stored sweep) is read from its file here and looked up in the text of the report."""
import csv, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, '..')
rep = open(os.path.join(REPO, 'VERIFICATION_122_even.md'), encoding='utf-8').read()
def val(fn, key):
    for l in open(os.path.join(HERE, 'out', fn)).read().splitlines():
        if l.startswith(key + '='):
            return l.split('=', 1)[1].split()[0]
    raise KeyError((fn, key))
bad = 0
def need(text, where):
    global bad
    ok = str(text) in rep
    bad += not ok
    print('%-7s %s  <- %s' % ('ok' if ok else 'MISSING', text, where))
for n in (34, 42, 50, 66):
    need(val('basin_%d.txt' % n, 'rotation_classes_of_basin'), 'basin_%d.txt classes' % n)
    need(val('basin_%d.txt' % n, 'states_of_basin'), 'basin_%d.txt states' % n)
    assert val('basin_%d.txt' % n, 'hits') == '0' and val('basin_%d.txt' % n, 'undecided') == '0'
need(val('basin_66.txt', 'flips_tested'), 'basin_66.txt flips')
need(val('basin_50.txt', 'flips_tested'), 'basin_50.txt flips')
need(val('basin_34_allflips.txt', 'flips_tested'), 'basin_34_allflips.txt flips')
need(val('basin_42_allflips.txt', 'flips_tested'), 'basin_42_allflips.txt flips')
need(val('basin_nf_50.txt', 'flips_tested'), 'basin_nf_50.txt flips')
for fn in ('basin_34_allflips.txt', 'basin_42_allflips.txt', 'basin_nf_34.txt', 'basin_nf_42.txt', 'basin_nf_50.txt'):
    assert val(fn, 'hits') == '0' and val(fn, 'undecided') == '0', fn
assert val('basin_nf_42.txt', 'flips_tested') == val('basin_42_allflips.txt', 'flips_tested')
assert val('basin_64.txt', 'rotation_classes_of_basin') == '2' and val('basin_64.txt', 'hits') != '0'
need(val('full_26.txt', 'basin_of_zero_states'), 'full_26.txt basin of 0'); assert val('basin_26.txt', 'states_of_basin') == val('full_26.txt', 'basin_of_zero_states')
for k in ('cycles', 'edges'):
    need(val('g1own_42.txt', k), 'g1own_42.txt ' + k)
need('32380', 'g1own_42.txt closed class'); assert 'size=32380 codes=0134567 zero_in=0 cb_in=0' in open(os.path.join(HERE, 'out', 'g1own_42.txt')).read()
need(val('g1own_rev_42.txt', 'cycles_with_path_to_one_cycle_of_a_closed_class'), 'g1own_rev_42.txt')
for n in (10, 18, 26, 34, 42):
    assert val('g1own_rev_%d.txt' % n, 'cycles_with_path_to_one_cycle_of_a_closed_class') == val('g1own_rev_%d.txt' % n, 'cycles')
need(val('g1own_36.txt', 'census_rotation_classes'), 'g1own_36.txt census classes'); need(val('g1own_36.txt', 'census_states'), 'g1own_36.txt census states')
for n in range(4, 38, 2):
    assert val('g1own_%d.txt' % n, 'census_complete') == '1' and val('g1own_%d.txt' % n, 'forward_and_backward_edge_sets_equal') == '1' and val('g1own_%d.txt' % n, 'roots_with_wrong_periodic_preimage_count') == '0', n
for n in range(4, 46, 2):
    assert val('g1own_%d.txt' % n, 'closed_classes') == '1' and val('g1own_%d.txt' % n, 'all_periodic_states_without_010_except_CB') == '1', n
for n in range(4, 28, 2):
    assert val('full_%d.txt' % n, 'FAILS') == '0' and val('full_%d.txt' % n, 'closed_classes') == '1', n
# own programs against each other, even n = 4..26
for n in range(4, 28, 2):
    assert val('basin_%d.txt' % n, 'states_of_basin') == val('full_%d.txt' % n, 'basin_of_zero_states'), n
    assert (val('basin_%d.txt' % n, 'hits') == '0') == (val('full_%d.txt' % n, 'Z(n)') == '1') == (n in (10, 18)), n
    for k in ('cycles', 'periodic_states', 'edges', 'sccs', 'closed_classes', 'in_degree_of_zero', 'cycles_with_path_to_zero', 'in_degree_of_cb',
              'out_degree_of_zero', 'out_degree_of_cb', 'rotation_classes_of_cycles'):
        assert val('g1own_%d.txt' % n, k) == val('full_%d.txt' % n, k), (n, k)
    f = [l for l in open(os.path.join(HERE, 'out', 'full_%d.txt' % n)).read().splitlines() if l.startswith('closed_class:')]
    g = [l for l in open(os.path.join(HERE, 'out', 'g1own_%d.txt' % n)).read().splitlines() if l.startswith('closed_class:')]
    assert f == g, n
st = open(os.path.join(HERE, 'out', 'selftest.txt')).read()
assert st.count('disagreements of periodic() 0, disagreements of preimages() 0') == 22 and st.count('exit=0') == 22 and st.count('both builds give the stored output') == 12 and 'DIFFERENT' not in st
a42 = open(os.path.join(HERE, 'out', 'g1own_42.txt')).read().splitlines()
r42 = open(os.path.join(HERE, 'out', 'g1own_rev_42.txt')).read().splitlines()
assert [l for l in r42 if not l.startswith('cycles_with_path_to_one_cycle')] == a42          # the second run at n = 42 repeats every line of the first
ft = dict((l.split()[3], l.split()[1]) for l in open(os.path.join(HERE, 'out', 'author_file_times.txt')).read().splitlines())
assert ft['q122.c'] == '02:19:23' and ft['q122_42.txt'] == '01:50:17' and ft['q122_44.txt'] == '02:16:25' and ft['q122_40.txt'] == '01:46:09' and ft['basin122_42.txt'] == '02:02:46'
assert all(ft['q122_%d.txt' % n] == '01:43:23' for n in range(4, 32, 2)) and all(ft['q122_%d.txt' % n] < ft['q122.c'] for n in range(4, 46, 2))
for t in ('02:19:23', '01:43:23', '01:50:17', '02:16:25', '01:46:09', '02:02:46'):
    need(t, 'author_file_times.txt')
sk = open(os.path.join(HERE, 'out', 'sample_keys_62.txt')).read()
assert 'starts_ending_on_zero=1623' in sk and 'classes_counted_as_in_sample122=341' in sk and 'classes_counted_exactly=341' in sk and 'largest_period_met=13454' in sk \
    and 'starts_ending_on_other_cycles=377' in sk and 'of_these_on_cycles_with_more_than_4096_states=6' in sk \
    and 'classes_with_a_single_flip_that_leads_to_the_all_ones_state=341' in sk and 'classes_without_one_found=0' in sk
# the stored sweep
rows = [r for r in csv.DictReader(open(os.path.join(REPO, 'data', 'fw_sweep.csv'))) if r['rule'] == '122' and int(r['n']) % 2 == 0]
rows.sort(key=lambda r: int(r['n']))
need(', '.join(r['n_stable'] for r in rows), 'fw_sweep.csv n_stable, even n = 4..20')
need(', '.join(r['kstar'] for r in rows), 'fw_sweep.csv kstar, even n = 4..20')
assert all(int(r['gamma_min']) == int(r['cycles']) - 1 for r in rows)
assert [r['n_stable'] for r in rows] == [open(os.path.join(HERE, 'out', 'full_%s.txt' % r['n'])).read().split('closed_class: size=')[1].split()[0] for r in rows]
# thm2, prop12, chkclasses, witnesses, tests, reruns
t = [l.split() for l in open(os.path.join(HERE, 'out', 'thm2.txt')).read().splitlines()[1:-1]]
assert len(t) == 61 and all(r[2] == r[3] == r[4] == r[5] == '1' for r in t) and [r[0] for r in t if r[6] == '-1'] == ['104', '116', '120'] and not any(r[6] == '0' or r[7] == '0' or r[8] == '0' for r in t)
need('61 ring sizes', 'thm2.txt'); need('n = 104, 116, 120', 'thm2.txt')
p = open(os.path.join(HERE, 'out', 'prop12.txt')).read().splitlines()
assert p[-1].endswith(': 0') and len(p) == 22 and all(l.split()[2] == l.split()[3] == l.split()[5] == '1' for l in p[1:-1])
c = open(os.path.join(HERE, 'out', 'chkclasses.txt')).read()
assert c.count('check=ok') == 21 and c.count('sampled_orbits_ending_on_a_cycle_not_listed=0') == 21 and 'FAILED' not in c
w = open(os.path.join(HERE, 'out', 'check_witness.txt')).read().splitlines()[-1]
need(re.search(r'witness lines in all: (\d+)', w).group(1) + ' lines', 'check_witness.txt'); assert w.endswith('wrong lines in all: 0')
assert '18 passed' in open(os.path.join(HERE, 'out', 'author_pytest.txt')).read(); need('The 18 tests pass', 'author_pytest.txt')
r = open(os.path.join(HERE, 'out', 'author_rerun.txt')).read()
assert r.count('same as stored') == 25 and 'DIFFERENT' not in r and all('q122 n=%d D=32' % n in r for n in range(4, 44, 2))
assert open(os.path.join(HERE, 'out', 'check_numbers.txt')).read().rstrip().endswith('differences: 0')
log = open(os.path.join(HERE, 'out', 'run_basin.log')).read() + open(os.path.join(HERE, 'out', 'run_g1own.log')).read()
assert 'n=66 exit=0 seconds=33' in log and 'n=36 census=1 exit=0 seconds=589 ended 04:12:58' in log and 'n=50 allflips exit=143 seconds=282' in log
need('33 seconds', 'run_basin.log'); need('04:12:58', 'run_g1own.log'); need('282 seconds', 'run_basin.log')
print('numbers missing in the report: %d' % bad)
