"""Tests for PROOF_122_even.md.  Run: python3 -m pytest proofs_122_even/test_122_even.py -q   (a few seconds, needs gcc)

The larger runs are in out/ (made by run_all.sh). Here the statements of the document are tested from the rule on
small rings with code of this file (pure Python, all 2^n states where a statement is about all states), the C programs
are run on small rings and compared with brute force and with the stored one-flip graphs of proofs_open_c/, and the
stored outputs are compared with the statements and with the tables of the document.
"""
import glob, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'scripts'))
import make_summary


# ---------------------------------------------------------------- the rule, from its number
def F(x, n):
    y = 0
    for i in range(n):
        a, b, c = (x >> ((i - 1) % n)) & 1, (x >> i) & 1, (x >> ((i + 1) % n)) & 1
        if (122 >> (4 * a + 2 * b + c)) & 1:
            y |= 1 << i
    return y


def codes(x, n):
    return {(((x >> ((i - 1) % n)) & 1), (x >> i) & 1, (x >> ((i + 1) % n)) & 1) for i in range(n)}


def rot(x, a, n):
    a %= n
    return ((x << a) | (x >> (n - a))) & ((1 << n) - 1) if a else x


def T(n):
    return 1 | 2 | (1 << (n - 1))


def cb_odd(n):
    return sum(1 << i for i in range(1, n, 2))


def limit(x, n):
    """(mu, lambda, a state of the cycle): transient length and period of the orbit of x."""
    seen = {}
    t = 0
    while x not in seen:
        seen[x] = t
        x = F(x, n)
        t += 1
    return seen[x], t - seen[x], x


def cycle(x, n):
    out = [x]
    y = F(x, n)
    while y != x:
        out.append(y)
        y = F(y, n)
    return out


def rule90(a, N):
    return rot(a, 1, N) ^ rot(a, N - 1, N)


def doubled(a, t, n):
    """The right-hand side of Theorem 2: Y_j = a(|j|) if |j| = t+1 (mod 2), a(|j|+1) otherwise, j = -m+1..m."""
    m, N = n // 2, n + 2
    y = 0
    for j in range(-m + 1, m + 1):
        i = abs(j) if (abs(j) - (t + 1)) % 2 == 0 else abs(j) + 1
        if (a >> (i % N)) & 1:
            y |= 1 << (j % n)
    return y


EVEN = list(range(4, 42, 2))


# ---------------------------------------------------------------- Lemma 1
def test_lemma1_all_states():
    for n in range(4, 15):
        mask = (1 << n) - 1
        for x in range(1 << n):
            if (0, 1, 0) in codes(x, n):
                continue
            y = F(x, n)
            ends = (x ^ rot(x, 1, n)) | (x ^ rot(x, n - 1, n))
            assert y == ends & mask                      # ones exactly at the first and last cells of the runs
            assert (0, 1, 0) not in codes(y, n)          # F maps the states without 010 into themselves


# ---------------------------------------------------------------- Theorem 2 and Corollary 3
def test_theorem2():
    for n in EVEN:
        x, a = T(n), rule90(1, n + 2)                    # A_0 = L e_0 on n + 2 cells
        for t in range(6 * n + 1):
            assert x == doubled(a, t, n), (n, t)
            x, a = F(x, n), rule90(a, n + 2)


def test_corollary3():
    for n in EVEN:
        m = n // 2
        d, x = cb_odd(n) | 1, T(n)
        for _ in range(m - 1):
            d, x = F(d, n), F(x, n)
        assert d == x                                    # (a): F^(m-1)(D_n) = F^(m-1)(T)
        a = 0
        while (n + 2) % (2 << a) == 0:
            a += 1                                       # 2^a is the largest power of two dividing n + 2
        mu, lam, z = limit(T(n), n)
        power_of_two = (n + 2) & (n + 1) == 0
        assert (z == 0) == power_of_two                  # (b)
        assert mu == ((1 << (a - 1)) - 1 if not power_of_two else n // 2)   # (c); for n + 2 = 2^a: m = 2^(a-1) - 1
        assert (mu == 0) == (n % 4 == 0)                 # (d): T is periodic iff 4 | n
        if power_of_two:
            assert (1 << (a - 1)) - 1 == n // 2


def test_special_cases_after_corollary3():
    for k in (3, 4, 5):
        n = 2 ** k
        m, x = n // 2, T(n)
        for _ in range(m - 1):
            x = F(x, n)
        assert x == rot(T(n), m, n)                       # n = 2^k: F^(m-1)(T) = sigma^m T
        n = 2 ** k + 2
        m, x = n // 2, T(n)
        for _ in range(m - 3):
            x = F(x, n)
        assert x == rot(T(n), m, n) ^ ((1 << n) - 1)     # n = 2^k + 2: F^(m-3)(T) is the complement of sigma^m T
        assert F(x, n) == rot(F(T(n), n), m, n)


# ---------------------------------------------------------------- Proposition 4 (all states)
def all_cycles(n):
    """label[x] = index of the cycle on which the orbit of x ends; list of cycles (as lists of states)."""
    label, cycles = {}, []
    for x0 in range(1 << n):
        path, x = [], x0
        while x not in label:
            label[x] = None
            path.append(x)
            x = F(x, n)
        if label[x] is None:
            c = len(cycles)
            cycles.append(cycle(x, n))
        else:
            c = label[x]
        for y in path:
            label[y] = c
    return label, cycles


def test_proposition4_and_theorem7_all_states():
    for n in (4, 6, 8, 10, 12, 14):
        label, cycles = all_cycles(n)
        zero, cb = label[0], label[cb_odd(n)]
        even_cells = sum(1 << i for i in range(0, n, 2))
        for x in range(1 << n):                           # (a) the basin of CB
            one_sublattice = x != 0 and (x & even_cells == 0 or x & ~even_cells == 0)
            assert (label[x] == cb) == one_sublattice
        omega = label[T(n)]
        into = {t: set() for t in (zero, cb)}
        out = {t: set() for t in (zero, cb)}
        for c, states in enumerate(cycles):
            for y in states:
                for j in range(n):
                    t = label[y ^ (1 << j)]
                    if t != c:
                        if t in into:
                            into[t].add(c)
                        if c in out:
                            out[c].add(t)
        rotations_of_omega = {label[rot(T(n), a, n)] for a in range(n)}
        assert out[zero] == {cb}                          # Lemma R1
        assert out[cb] == rotations_of_omega - {cb}       # Lemma R2 with Corollary 3(a)
        expected = {zero} | (rotations_of_omega if n % 4 == 0 else set())
        assert into[cb] == expected, n                    # (c)
        if n % 4 == 0:                                    # Theorem 7(a): 1^n + e_a lies on the cycle of sigma^a T
            ones = (1 << n) - 1
            for a in range(n):
                y = ones ^ (1 << a)
                assert y in cycles[label[rot(T(n), a, n)]]
            assert rotations_of_omega <= into[zero]


# ---------------------------------------------------------------- Proposition 5
def test_proposition5():
    for n in EVEN:
        if n < 8 or (n + 2) & (n + 1) == 0:
            continue
        mu, lam, z = limit(T(n), n)
        found = set()
        for y in cycle(z, n):
            found |= codes(y, n)
        assert found == {(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)} - {(0, 1, 0)}, n


# ---------------------------------------------------------------- Lemma 8, Proposition 9
def word(w):
    return sum(1 << i for i, c in enumerate(w) if c == '1')


def test_lemma8_and_proposition9():
    import itertools
    for m in (2, 3, 4, 5, 6, 7):
        n = 2 * m
        for y in itertools.product((0, 1), repeat=m):
            x = sum((1 << (2 * i)) | (1 << (2 * i + 1)) for i in range(m) if y[i])
            z = [y[i] ^ y[(i + 1) % m] for i in range(m)]
            dz = sum((1 << (2 * i)) | (1 << (2 * i + 1)) for i in range(m) if z[i])
            assert F(x, n) == rot(dz, 1, n)                       # F(D(y)) = sigma D(Lambda y)
            if m % 2 == 1 and sum(y) % 2 == 0:
                assert limit(x, n)[0] == 0                        # periodic
    for k in range(0, 16):
        n = 8 * k + 6
        x = word('00' + '11110000' * k + '1111')
        b = x ^ (1 << 2)
        assert F(F(b, n), n) == (1 << n) - 1                      # F^2(b) = 1
        if n <= 38:
            assert limit(x, n)[0] == 0                            # x is periodic


# ---------------------------------------------------------------- the C programs on small rings
def build(name):
    exe = os.path.join(tempfile.mkdtemp(), name)
    subprocess.check_call(['gcc', '-O3', '-o', exe, os.path.join(HERE, 'scripts', name + '.c')])
    return exe


def keyvalues(text):
    d = {}
    for line in text.splitlines():
        if line.startswith('closed_class_'):
            m = re.match(r'closed_class_(\d+): (?:scc=\d+ )?size=(\d+) codes=(\d*)', line)
            d.setdefault('classes', []).append((int(m.group(2)), m.group(3)))
        elif '=' in line and ':' not in line.split('=')[0]:
            k, v = line.split('=', 1)
            d[k] = v
    return d


def test_q122_against_stored_graphs():
    """q122 (no array over all states) against the stored outputs of g1ring (all 2^n states), n = 3..22."""
    exe = build('q122')
    for n in range(3, 23):
        stored = keyvalues(open(os.path.join(REPO, 'proofs_open_c', 'out', 'g1', 'g1_122_%d.txt' % n)).read())
        for depth in ('0', '32'):
            got = keyvalues(subprocess.check_output([exe, str(n), '-', '-', depth]).decode())
            for k in ('cycles', 'periodic_states', 'edges', 'sccs', 'closed_classes'):
                assert got[k] == stored[k], (n, k)
            assert sorted(got['classes']) == sorted(stored['classes']), n


def test_basin_programs_small():
    b1, b2 = build('basin122'), build('basinz122')
    for n in (6, 8, 10, 12, 14):
        label, cycles = all_cycles(n)
        zero, cb = label[0], label[cb_odd(n)]
        size0 = sum(1 for x in range(1 << n) if label[x] == zero)
        sizecb = sum(1 for x in range(1 << n) if label[x] == cb)
        periodic = {y for c in cycles for y in c} - {0, cb_odd(n), cb_odd(n) ^ ((1 << n) - 1)}
        hits = sum(1 for x in range(1 << n) if label[x] == zero for j in range(n) if x ^ (1 << j) in periodic)
        o1 = keyvalues(subprocess.check_output([b1, str(n)]).decode())
        o2 = keyvalues(subprocess.check_output([b2, str(n), '1']).decode())
        assert int(o1['basin_of_zero']) == size0 == int(o2['states_in_basin_of_zero'])
        assert int(o1['basin_of_cb']) == sizecb == 2 ** (n // 2 + 1) - 2
        assert (o2['no_edge_into_zero'] == '1') == (hits == 0)
        assert int(o2['periodic_states_outside_P_next_to_basin_of_zero']) > 0 or hits == 0
        # both programs skip the flips that give a checkerboard state (finding V3 of the verification); here they are
        # counted from all states: such a flip lies in the basin of 0 exactly if n + 2 is a power of two (Proposition 4(b))
        cbstates = (cb_odd(n), cb_odd(n) ^ ((1 << n) - 1))
        cb_hits = sum(1 for c in cbstates for j in range(n) if label[c ^ (1 << j)] == zero)
        assert (cb_hits > 0) == ((n + 2) & (n + 1) == 0)


# ---------------------------------------------------------------- the stored outputs
def stored_q122():
    out = {}
    for p in glob.glob(os.path.join(HERE, 'out', 'q122_*.txt')):
        m = re.search(r'q122_(\d+)\.txt$', p)
        if m and int(m.group(1)) % 2 == 0:
            d = make_summary.read(int(m.group(1)))
            if 'closed_classes' in d:
                out[int(m.group(1))] = d
    return out


def test_stored_graphs_and_statements():
    data = stored_q122()
    assert set(range(4, 43, 2)) <= set(data)
    for n, d in data.items():
        assert d['closed_classes'] == '1'
        size, cds = d['classes'][0]
        zero_in, cb_in = d['special_zero']['closed'] == '1', d['special_cb']['closed'] == '1'
        kstar0 = all(str(v) in cds for v in range(8))
        power = (n + 2) & (n + 1) == 0
        if n >= 6:
            assert zero_in == cb_in                                   # Theorem 7
        if n >= 8 and not power:
            assert kstar0 == cb_in                                    # Theorem 6 (Sel = K by Theorem thm:A)
            assert d['out_neighbour_of_cb']['codes'] == '0134567'     # Proposition 5
        if power and n >= 6:
            assert size == 2 and cds == '025'                         # computed: Sel = {{0}, CB}
        orbit = int(d['out_neighbour_of_cb']['orbit'])
        assert int(d['out_degree_of_cb']) == orbit
        assert int(d['in_degree_of_cb']) == (1 + orbit if n % 4 == 0 else 1)      # Proposition 4(c)
        assert d['out_degree_of_zero'] == '1'
        # the dichotomy of Section 7: either every cycle has a path to {0}, or no cycle has an edge into {0}
        all_reach = d['cycles_with_path_to_zero'] == d['cycles']
        none_enters = d['in_degree_of_zero'] == '0'
        assert all_reach != none_enters
        assert zero_in == all_reach
        if n <= 30:                                                   # the stored outputs of the enumeration of all states
            stored = keyvalues(open(os.path.join(REPO, 'proofs_open_c', 'out', 'g1', 'g1_122_%d.txt' % n)).read())
            for k in ('cycles', 'periodic_states', 'edges', 'sccs', 'closed_classes'):
                assert d[k] == stored[k], (n, k)
            assert sorted(d['classes']) == sorted(stored['classes'])


def test_stored_basin_outputs_agree_with_graphs():
    data = stored_q122()
    seen = 0
    for p in glob.glob(os.path.join(HERE, 'out', 'basinz122_*.txt')):
        o = keyvalues(open(p).read())
        if 'no_edge_into_zero' not in o:
            continue                                      # a run that reached its time limit
        n = int(o['n'])
        if n in data and o['no_edge_into_zero'] in ('0', '1'):
            seen += 1
            assert (o['no_edge_into_zero'] == '1') == (data[n]['in_degree_of_zero'] == '0'), n
    assert seen >= 10


def test_ttest_output():
    rows = [l.split() for l in open(os.path.join(HERE, 'out', 'ttest122.txt')).read().splitlines()[1:]]
    assert [int(r[0]) for r in rows] == list(range(4, 124, 2))
    for r in rows:
        n, a, TR, DT, R3, found, mu, mu_thm, lam, zero, zero_thm = (int(v) for v in r[:11])
        assert TR == DT == R3 == 1
        if found:
            assert mu == mu_thm and zero == zero_thm
        if n >= 8 and not zero_thm:
            assert r[11] == '0134567'
            assert r[12] in ('1', '-1') and (r[12] == '1') == (n % 4 != 0)


def document():
    """The text of the document. scripts/mutate_doc.py replaces this function to see which changed numbers the tests notice."""
    with open(os.path.join(HERE, 'PROOF_122_even.md'), encoding='utf-8') as fh:
        return fh.read()


def once(doc, phrase, times=1):
    """A whole phrase of the document, which must stand in it exactly `times` times (finding D1 of the check of the changes)."""
    assert doc.count(phrase) == times, (doc.count(phrase), phrase)


def test_tables_of_the_document():
    doc = document()
    summary = open(os.path.join(HERE, 'out', 'summary_122_even.md'), encoding='utf-8').read()
    for line in summary.splitlines():
        if line.startswith('| ') and line[2].isdigit():
            assert line in doc, line
    import make_tables
    stored = open(os.path.join(HERE, 'out', 'basin_table.md'), encoding='utf-8').read().splitlines()[2:]
    assert stored == make_tables.rows()
    for row in stored:
        assert row in doc, row


def test_numbers_of_the_document():
    doc = document()
    sm = keyvalues(open(os.path.join(HERE, 'out', 'sample122_62.txt')).read())
    # the sample: whole phrases, the one of Section 8 once, the one of row (a) of Section 0 and of Section 7.4 twice
    once(doc, '%s pseudo-random states at n = 62 (seed 1). %s orbits end on {0}. The other orbits end on %s rotation classes of cycles '
              '(largest period met: %s). For %s of them' % (sm['samples'], sm['starts_ending_on_zero'],
              sm['distinct_rotation_classes_of_cycles_other_than_zero'], sm['largest_period_met'], sm['classes_with_an_edge_into_zero_found']))
    once(doc, 'of %s random states, %s end on {0}; the others end on %s rotation classes of cycles' % (
        sm['samples'], sm['starts_ending_on_zero'], sm['distinct_rotation_classes_of_cycles_other_than_zero']), 2)
    assert sm['classes_without_such_an_edge_found'] == '0' and sm['search_not_ended'] == '0'
    rows = [l.split() for l in open(os.path.join(HERE, 'out', 'ttest122.txt')).read().splitlines()[1:]]
    once(doc, '(%d of the 60 ring sizes; not at n = %s)' % (sum(1 for r in rows if r[5] == '1'), ', '.join(r[0] for r in rows if r[5] == '0')))
    for line in open(os.path.join(HERE, 'out', 'kappa_cycles.txt')).read().splitlines():
        assert line.strip() in doc
    for line in open(os.path.join(HERE, 'out', 'kinks122.txt')).read().splitlines():
        assert line.strip() in doc
        if line[0].isdigit():
            assert line.split()[1] == 'True'                          # Lemma 1 and Lemma 11 on every state without 010
    # the two basin programs where both ran to the end
    for n in (10, 18, 34, 42, 50):
        a = keyvalues(open(os.path.join(HERE, 'out', 'basin122_%d.txt' % n)).read())
        b = keyvalues(open(os.path.join(HERE, 'out', 'basinz122_%d.txt' % n)).read())
        assert a['basin_of_zero'] == b['states_in_basin_of_zero']
        assert a['pair_is_source'] == '1' and b['no_edge_into_zero'] == '1' and b['stopped_at_first_hit'] == '0'
    for p in glob.glob(os.path.join(HERE, 'out', 'basin122_*.txt')):
        a = keyvalues(open(p).read())
        assert int(a['basin_of_cb']) == 2 ** (int(a['n']) // 2 + 1) - 2   # Proposition 4(a)
    assert 'all agree: yes' in open(os.path.join(HERE, 'out', 'compare_g1.txt')).read()


# ---------------------------------------------------------------- Section 9: Proposition 12, Corollary 13
def runs_of(x, n):
    """Cyclic list of (value, length) of the runs of a state that is not constant, starting at a wall."""
    bits = [(x >> i) & 1 for i in range(n)]
    k = 0
    while bits[k] == bits[k - 1]:
        k += 1
    bits = bits[k:] + bits[:k]
    out = [[bits[0], 1]]
    for b in bits[1:]:
        if b == out[-1][0]:
            out[-1][1] += 1
        else:
            out.append([b, 1])
    return out


def state_of(runs):
    x, i = 0, 0
    for v, l in runs:
        if v:
            x |= ((1 << l) - 1) << i
        i += l
    return x, i


def smallest_rotation(x, n):
    return min(rot(x, a, n) for a in range(n))


def test_proposition12_all_states():
    for n in range(4, 15):
        full = (1 << n) - 1
        for x in range(1, full):
            if (0, 1, 0) in codes(x, n):
                continue
            y = F(x, n)
            if y in (0, full):
                continue
            rx, ry = runs_of(x, n), runs_of(y, n)
            kx, ky = sum(l & 1 for _, l in rx), sum(l & 1 for _, l in ry)
            assert ky <= kx                                        # Lemma 11
            if kx != ky:
                continue
            xh, N = state_of([(v, l + (l & 1)) for v, l in rx])
            yh, N2 = state_of([(v, l + (l & 1)) for v, l in ry])
            assert N == N2 == n + kx
            assert smallest_rotation(F(xh, N), N) == smallest_rotation(yh, N)


def test_corollary13_against_stored_cycles():
    lines = open(os.path.join(HERE, 'out', 'kappa_cycles.txt')).read().splitlines()[1:]
    assert len(lines) >= 20
    for line in lines:
        n, allc, _ = [p.strip() for p in line.split('|')]
        n = int(n)
        for item in allc.split('  '):
            k, count = (int(v) for v in item.split(':'))
            if k == n:
                assert count == 1                                 # CB
            elif (n + k) & (n + k - 1) == 0:
                assert k == 0 and count == 1                      # only the zero state


def test_prose_numbers_at_42():
    doc = document()
    g = make_summary.read(42)
    once(doc, 'the closed class has %d of the %s cycles' % (g['classes'][0][0], g['cycles']))
    once(doc, '(%s at n = 42)' % g['periodic_states'])
    z = keyvalues(open(os.path.join(HERE, 'out', 'basinz122_42.txt')).read())
    once(doc, '(%s states in\n%s rotation classes at n = 42)' % (z['states_in_basin_of_zero'], z['rotation_classes_in_basin_of_zero']))
    b = keyvalues(open(os.path.join(HERE, 'out', 'basin122_42.txt')).read())
    once(doc, '(%s states, of which %s = 2^22 - 2 in the basin of CB)' % (b['basin_states'], b['basin_of_cb']))
    assert b['pair_is_source'] == '1' and int(b['basin_of_cb']) == 2 ** 22 - 2


def test_prose_numbers_at_50():
    doc = document()
    b = keyvalues(open(os.path.join(HERE, 'out', 'basin122_50.txt')).read())
    once(doc, '(%s states, %s single flips)' % (b['basin_states'], b['single_flips_tested']))
    assert b['pair_is_source'] == '1' and b['truncated'] == '0' and int(b['basin_of_cb']) == 2 ** 26 - 2


def test_whole_basins_of_both_programs():
    """basin122 (all states) and basinz122 without the stop (rotation classes): the same basin of 0, even n = 4..26."""
    for n in range(4, 27, 2):
        a = keyvalues(open(os.path.join(HERE, 'out', 'basin122_%d.txt' % n)).read())
        b = keyvalues(open(os.path.join(HERE, 'out', 'basinzfull122_%d.txt' % n)).read())
        assert b['stopped_at_first_hit'] == '0' and b['truncated'] == '0'
        assert a['basin_of_zero'] == b['states_in_basin_of_zero'], n
        assert (a['pair_is_source'] == '1') == (b['no_edge_into_zero'] == '1')


def test_lists_in_prose():
    """Lists of ring sizes and counts that stand in prose (finding V9 of the verification), against the stored outputs."""
    doc = document()
    summary = open(os.path.join(HERE, 'out', 'summary_122_even.md')).read().splitlines()
    kone = summary[-2].split('= ')[-1]                                  # written by make_summary.py from out/q122_N.txt
    once(doc, 'k* = 1 at n = %s, and k* = 0 at the other n' % kone)
    import make_tables
    z = [r.split('|')[1].strip() for r in make_tables.rows() if 'no cycle other than' in r]
    once(doc, 'So Z(n) holds at n = %s. With Theorem 7(d)' % ', '.join(z))   # from out/basinz122_N.txt
    rows = [l.split() for l in open(os.path.join(HERE, 'out', 'ttest122.txt')).read().splitlines()[1:]]
    once(doc, '; not at n = %s), the number' % ', '.join(r[0] for r in rows if r[5] == '0'))
    sm = keyvalues(open(os.path.join(HERE, 'out', 'sample122_62.txt')).read())
    hist = dict(p.split(':') for p in sm['classes_by_number_of_odd_runs'].split())
    once(doc, 'The classes have 0, 4 or 6 runs of odd length (%s, %s and %s classes). This is a sample' % (hist['0'], hist['4'], hist['6']))
    assert set(hist) == {'0', '4', '6'}
