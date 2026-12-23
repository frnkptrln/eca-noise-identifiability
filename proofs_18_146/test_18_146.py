"""Tests for PROOF_18_146.md.  Run: python3 -m pytest proofs_18_146/test_18_146.py -q   (about 20 s, needs gcc)

The larger runs are in out/ (made by run_all.sh).  Here the lemmas are checked by brute force on small rings, the
programs run again on small rings and are compared with the stored outputs, the stored outputs are compared with
data of the repository that do not come from these programs, and the numbers of the document are read from it and
compared with the stored outputs.
"""
import csv, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'scripts'))
import make_table, seeds
from seeds import step


def read(*path):
    with open(os.path.join(HERE, *path), encoding='utf-8') as fh:
        return fh.read()


DOC = read('PROOF_18_146.md')


def general_step(rule, x, n):
    y = 0
    for i in range(n):
        a = (x >> ((i - 1) % n)) & 1; b = (x >> i) & 1; c = (x >> ((i + 1) % n)) & 1
        y |= ((rule >> (4 * a + 2 * b + c)) & 1) << i
    return y


def window(x, i, n):
    return 4 * ((x >> ((i - 1) % n)) & 1) + 2 * ((x >> (i % n)) & 1) + ((x >> ((i + 1) % n)) & 1)


def codes(x, n):
    return {window(x, i, n) for i in range(n)}


def periodic(rule, n):
    s = set(range(1 << n))
    while True:
        t = {step(rule, x, n) for x in s}
        if t == s:
            return s
        s = t


def cycles(rule, n):
    per = periodic(rule, n)
    out, seen = [], set()
    for x in sorted(per):
        if x in seen:
            continue
        c = [x]; y = step(rule, x, n)
        while y != x:
            c.append(y); y = step(rule, y, n)
        seen.update(c); out.append(c)
    return out


def special(n):
    return (n & (n - 1)) == 0 or ((n + 1) & n) == 0


def test_step_is_the_rule():
    for n in range(3, 9):
        for x in range(1 << n):
            for rule in (18, 146, 90):
                assert step(rule, x, n) == general_step(rule, x, n)


def test_lemma1():
    for n in range(3, 13):
        full = (1 << n) - 1
        for x in range(1 << n):
            y18, y146 = step(18, x, n), step(146, x, n)
            assert 7 not in codes(y18, n)                                         # (a)
            for i in range(n):
                if window(y146, i, n) == 7:                                       # (b)
                    assert all((x >> ((i + d) % n)) & 1 for d in (-2, -1, 0, 1, 2))
            assert (y146 == full) == (x == full)                                  # (c)
            if 7 not in codes(x, n):
                assert y146 == y18 and 7 not in codes(y146, n)
        p18, p146 = periodic(18, n), periodic(146, n)                             # (d)
        assert p146 == p18 | {full} and full not in p18
        assert all(7 not in codes(x, n) for x in p18)
        assert sorted(map(sorted, cycles(146, n))) == sorted(map(sorted, cycles(18, n) + [[full]]))


def test_lemma2a():
    for n in range(4, 14):
        full = (1 << n) - 1
        for y in range(full):
            assert n - bin(step(146, y, n)).count('1') >= 2
    assert 3 - bin(step(146, 1, 3)).count('1') == 1      # n = 3 is excluded for this reason


def test_lemma3():
    for n in range(4, 13):
        full = (1 << n) - 1
        for x in range(1, full):
            near = set(codes(x, n))
            for j in range(n):
                near |= codes(x ^ (1 << j), n)
            assert {1, 2, 3, 4, 5, 6} <= near                                      # (i)
        for c in cycles(18, n):
            if c == [0]:
                continue
            for x in c:                                                           # (ii)
                assert any(0 in codes(x ^ (1 << j), n) for j in range(n)) or 0 in codes(x, n)
            assert any(7 in codes(x ^ (1 << j), n) for x in c for j in range(n))  # (iii)


def test_lemma4():
    for N in range(3, 41):
        u, seen, t = 1, set(), 0
        while u not in seen:
            if 2 * t < N:
                assert (u >> t) & 1 and (u >> ((-t) % N)) & 1
            seen.add(u); u = step(90, u, N); t += 1
        assert (0 in seen) == ((N & (N - 1)) == 0)


def test_lemmas5_and_6():
    for n in range(3, 41):
        z18, t0, _ = seeds.orbit_end(18, 1, n)
        z146, _, _ = seeds.orbit_end(146, 1, n)
        assert z18 == z146 == special(n)
        assert seeds.conj_ok(n)
        if n % 2 == 0:
            d18, _, cyc = seeds.orbit_end(18, 3, n)
            d146, _, cyc146 = seeds.orbit_end(146, 3, n)
            dsp = ((n + 2) & (n + 1)) == 0
            assert d18 == d146 == dsp
            if not dsp and n >= 4:                                                # Lemma 6(c)
                assert any({3, 6} <= codes(s, n) for s in cyc) and any({3, 6} <= codes(s, n) for s in cyc146)
        if special(n) and n % 2 == 1 and n >= 7:                                  # Lemma 5(c)
            for rule in (18, 146):
                x = 1
                for _ in range((n - 1) // 2):
                    x = step(rule, x, n)
                assert {3, 6} <= codes(x, n)
    lines = read('out', 'seeds.txt').split('\n')
    assert lines[-2] == 'all_as_proved 1' and [l.split()[0] for l in lines[:-2]] == [str(n) for n in range(3, 65)]


def test_gap_rule():
    for n in range(4, 12):
        for x in range(1, 1 << n):
            ones = [i for i in range(n) if (x >> i) & 1]
            for k, c in enumerate(ones):
                d = ones[(k + 1) % len(ones)]
                g = (d - c - 1) % n
                if c == d or g < 2:
                    continue
                for rule in (18, 146):
                    y = step(rule, x, n)
                    assert (y >> ((c + 1) % n)) & 1 and (y >> ((d - 1) % n)) & 1
                    assert all(not (y >> ((c + 1 + s) % n)) & 1 for s in range(1, g - 1))


def test_complement():
    for n in range(3, 11):
        full = (1 << n) - 1
        for x in range(1 << n):
            assert general_step(183, x ^ full, n) == step(18, x, n) ^ full
            assert general_step(182, x ^ full, n) == step(146, x, n) ^ full
            m = int(format(x, f'0{n}b')[::-1], 2)                                  # mirror image
            for rule in (18, 146):
                assert int(format(step(rule, m, n), f'0{n}b')[::-1], 2) == step(rule, x, n)


def test_direct_and_sweep():
    """Theorem 2 and Corollary 3 against the definitions (direct.py), and the order of the column k_c"""
    rows = [l.split() for l in read('out', 'direct_check.txt').strip().split('\n')]
    assert rows[-1] == ['agrees_with_theorem', '1']
    assert len(rows) - 1 == 4 * 9
    got = {(int(r[0]), int(r[1])): r for r in rows[:-1]}
    sweep = make_table.read_sweep()
    for rule in (18, 146):
        for n in range(4, 12):
            assert got[(rule, n)][6] == sweep[(rule, n)]['k_c'] and got[(rule, n)][7] == sweep[(rule, n)]['kstar']
            comp = {18: 183, 146: 182}[rule]
            assert got[(comp, n)][6].split('-') == got[(rule, n)][6].split('-')[::-1]
    assert got[(18, 3)][6] == '0-1-1-1-1-1-1-2' and got[(146, 3)][6] == '0-1-1-1-1-1-1-1'
    # the same program again on the smallest rings
    out = subprocess.run([sys.executable, os.path.join(HERE, 'scripts', 'direct_check.py'), '3', '7'], capture_output=True, text=True,
                         check=True).stdout.strip().split('\n')
    assert out[-1] == 'agrees_with_theorem 1'
    for line in out[:-1]:
        r = line.split()
        assert got[(int(r[0]), int(r[1]))] == r


def test_big18_again_and_against_g1ring():
    with tempfile.TemporaryDirectory() as b:
        subprocess.run(['gcc', '-O3', '-march=native', '-o', os.path.join(b, 'big18'), os.path.join(HERE, 'scripts', 'big18.c')], check=True)
        subprocess.run(['gcc', '-O3', '-march=native', '-o', os.path.join(b, 'g1ring'),
                        os.path.join(REPO, 'proofs_open_c', 'scripts', 'g1ring.c')], check=True)
        for n in range(4, 21):
            out = subprocess.run([os.path.join(b, 'big18'), str(n), os.path.join(b, 'c.txt')], capture_output=True, text=True, check=True).stdout
            assert out == read('out', 'big18', f'big18_{n}.txt')
            with open(os.path.join(b, 'c.txt')) as fh:
                assert fh.read() == read('out', 'big18', f'classes_{n}.txt')
            for rule in (18, 146):
                out = subprocess.run([os.path.join(b, 'g1ring'), str(rule), str(n)], capture_output=True, text=True, check=True).stdout
                assert out == read('out', 'g1ring', f'g1_{rule}_{n}.txt')


def test_comparisons():
    lines = make_table.compare()
    assert lines[-1] == 'all_comparisons_agree 1'
    assert lines[0].startswith('fw_sweep.csv: 34 rows') and lines[1].startswith('g1ring.c: 52 runs (rules 18 and 146, n = 4..29)')
    assert read('out', 'table.txt').strip().split('\n')[-len(lines):] == lines
    assert '34 rows' in DOC and '52 runs, n = 4..29' in DOC


def test_states_walked():
    """the number of states that big18 walks is the number of cyclic words of length n without 111"""
    pairs = [(a, b) for a in (0, 1) for b in (0, 1)]
    A = [[int(p[1] == q[0] and not (p[0] and p[1] and q[1])) for q in pairs] for p in pairs]
    P = [[int(i == j) for j in range(4)] for i in range(4)]
    for n in range(1, 33):
        P = [[sum(P[i][k] * A[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
        if n >= 4:
            assert int(make_table.read_big(n)['states_walked']) == sum(P[i][i] for i in range(4))
    assert make_table.read_big(32)['states_walked'] == '294294531' and '294294531' in DOC
    for n in range(4, 15):
        assert make_table.count_no111(n) == sum(1 for x in range(1 << n) if 7 not in codes(x, n))
    assert make_table.count_no111(64) == 86609270976450563 and 'there are 86609270976450563 of them' in DOC


def test_pattern_and_statement_Z():
    for n in range(4, 33):
        b = make_table.read_big(n)
        for rule in (18, 146):
            r = b[rule]
            assert r['every_cycle_has_path_to_zero'] == '1'
            assert (r['edge_leaves_zero'] == '0') == special(n)                   # Lemma 5(c), Theorem 2(e)
            assert (r['cycles_reached_from_zero'] == '1') == special(n)
            assert (r['k_by_theorem'] == '0-1-1-1-1-1-1-2') == special(n)
            assert r['k_by_theorem'].endswith('-2' if special(n) else '-1')
        assert b[146]['edge_enters_ones'] == '0' and b[146]['ones_reached_from_zero'] == '0'
        assert int(b[146]['cycles']) == int(b[18]['cycles']) + 1
    assert [n for n in range(4, 33) if special(n)] == [4, 7, 8, 15, 16, 31, 32]
    assert 'n = 4, 7, 8, 15, 16, 31, 32' in DOC


def test_table_in_document():
    table = make_table.table()
    assert len(table) == 2 + 29
    for line in table:
        assert line in DOC
    assert read('out', 'table.txt').split('\n')[:len(table)] == table
    diff = [n for n in range(4, 33)
            if make_table.read_big(n)[18]['cycles_reached_from_zero'] != make_table.read_big(n)[146]['cycles_reached_from_zero']]
    assert 'at n = ' + ', '.join(map(str, diff)) + ' (column' in DOC
    two = [n for n in range(4, 33) if make_table.read_big(n)[18]['k_by_theorem'] == '0-0-0-1-0-0-1-1']
    assert two == [6, 14, 30] and 'At n = 6, 14 and 30' in DOC


def test_numbers_of_the_document():
    b31, b32 = make_table.read_big(31), make_table.read_big(32)
    assert (b31['cycles_rule18'], b31['periodic_states_rule18'], b31['rotation_classes_rule18']) == ('8540', '170563', '290')
    assert (b32['cycles_rule18'], b32['periodic_states_rule18'], b32['rotation_classes_rule18']) == ('17185', '417997', '770')
    assert 'rule 18 has 8540 cycles with 170563 periodic states in 290 rotation classes' in DOC
    assert '17185 cycles with 417997 periodic states in 770 rotation classes' in DOC
    # Section 6, from out/kinks.txt
    kinks = {}
    cur = None
    noedge = {}
    for line in read('out', 'kinks.txt').strip().split('\n'):
        if line.strip().startswith('no_edge_to_zero:'):
            f = dict(p.split('=') for p in line.split()[1:])
            noedge.setdefault(key, []).append(f)
            continue
        f = dict(p.split('=') for p in line.split())
        if 'rule' in f:
            key = (int(f['n']), int(f['rule']))
            cur = kinks.setdefault((int(f['n']), int(f['rule'])), {'other': int(f['classes_other_than_zero']), 'rows': {}})
        else:
            cur['rows'][int(f['kinks'])] = (int(f['classes']), int(f['with_edge_to_zero']), int(f['with_edge_to_fewer_kinks']))
    for n in (7, 8, 15, 16, 31, 32):
        assert kinks[(n, 18)] == kinks[(n, 146)]
    for n in (15, 31):
        assert all(c == z == f for c, z, f in kinks[(n, 18)]['rows'].values())
    assert {k: v[0] for k, v in kinks[(15, 18)]['rows'].items()} == {3: 4}
    assert {k: v[0] for k, v in kinks[(31, 18)]['rows'].items()} == {3: 156, 5: 107, 11: 26}
    r16 = kinks[(16, 18)]
    assert r16['other'] == 9 and sum(v[1] for v in r16['rows'].values()) == 8 and r16['rows'][8] == (1, 0, 1)
    r32 = kinks[(32, 18)]
    assert r32['other'] == 769
    assert {k: v[0] for k, v in r32['rows'].items()} == {2: 464, 4: 230, 8: 1, 10: 73, 16: 1}
    assert r32['rows'][2] == (464, 464, 464)
    assert sum(v[0] - v[1] for v in r32['rows'].values()) == 4
    assert [k for k, v in r32['rows'].items() if v[2] < v[0]] == [4] and r32['rows'][4][0] - r32['rows'][4][2] == 1
    # the classes without an edge to {0}: period 2, gaps alternately in {0, 1} and {2, 3} (the kind of sample B)
    assert {k: len(v) for k, v in noedge.items()} == {(8, 18): 1, (8, 146): 1, (16, 18): 1, (16, 146): 1, (32, 18): 4, (32, 146): 4}
    for v in noedge.values():
        for f in v:
            g = list(map(int, f['gaps'].split('-')))
            assert f['length'] == '2' and len(g) % 2 == 0
            assert all((a in (0, 1) and b in (2, 3)) or (a in (2, 3) and b in (0, 1)) for a, b in zip(g, g[1:] + g[:1]))
    for text in ('n = 15: 4 classes; n = 31: 156 classes', '5 kinks (n = 31: 107)', '11 kinks (n = 31: 26)',
                 '769 classes other than {**0**}: 464 with 2 kinks, 230 with 4, 1 with 8, 73 with 10, 1 with 16',
                 'Four classes have no edge to {**0**}', '9 classes other than {**0**}; 8 have an edge'):
        assert text in DOC
    # the class of (1100)^4 at n = 16 is the one with 8 kinks
    rows = [l.split() for l in read('out', 'big18', 'classes_16.txt').strip().split('\n')]
    eight = [r for r in rows if r[9] == '8']
    assert len(eight) == 1 and format(int(eight[0][1]), '016b')[::-1] == '1100' * 4


def one_flip_graph(rule, n):
    """the cycles of the rule and the set of edges (a, b) of G1, by labels of all states"""
    cyc = cycles(rule, n)
    label = {}
    for a, c in enumerate(cyc):
        for x in c:
            label[x] = a
    for x0 in range(1 << n):
        path, x = [], x0
        while x not in label:
            path.append(x); x = step(rule, x, n)
        for y in path:
            label[y] = label[x]
    edges = {(a, label[x ^ (1 << j)]) for a, c in enumerate(cyc) for x in c for j in range(n)}
    return cyc, {(a, b) for a, b in edges if a != b}


def reach(edges, start, m):
    seen, todo = {start}, [start]
    while todo:
        a = todo.pop()
        for (p, q) in edges:
            if p == a and q not in seen:
                seen.add(q); todo.append(q)
    return seen


def test_proposition7():
    even, odd = lambda n: sum(1 << i for i in range(0, n, 2)), lambda n: sum(1 << i for i in range(1, n, 2))
    for n in (4, 6, 8, 10, 12):
        for rule in (18, 146):
            cyc, edges = one_flip_graph(rule, n)
            onepar = [a for a, c in enumerate(cyc) if all((x & even(n)) == 0 or (x & odd(n)) == 0 for x in c)]
            zero = [a for a, c in enumerate(cyc) if c == [0]][0]
            assert zero in onepar
            for a in onepar:
                assert set(onepar) <= reach(edges, a, len(cyc))
                assert all(step(rule, x, n) == step(90, x, n) for x in cyc[a])
            if n in (4, 8):
                assert onepar == [zero]
    # the stored class files: kinks = 0 on an even ring means that all ones lie on cells of one parity
    total = 0
    for n in range(4, 33, 2):
        for line in read('out', 'big18', f'classes_{n}.txt').strip().split('\n'):
            f = line.split()
            x = int(f[1])
            if (x & even(n)) == 0 or (x & odd(n)) == 0:
                assert f[9] == '0' and f[5] == f[6] == f[7] == f[8] == '1'
                total += 1
            else:
                assert f[9] != '0'
    assert total == 153 and 'there are 153 rotation classes of cycles on one parity' in DOC


def test_samples():
    blocks, cur = [], None
    for line in read('out', 'sample64.txt').strip().split('\n'):
        if line.startswith('n='):
            cur = dict(p.split('=') for p in line.split()); blocks.append(cur)
        else:
            k, v = line.strip().split('='); cur[k] = v
    assert [(b['n'], b['rule'], b['mode']) for b in blocks] == [(n, r, m) for n in ('63', '64') for r in ('18', '146') for m in ('0', '1')]
    assert 'Sample A: 50000 random states' in DOC and 'Sample B: 50000 random states' in DOC and 'two samples of 50000 states' in DOC
    for b in blocks:
        assert b['count'] == '50000' and b['no_path_found'] == '0' and b['samples_over_the_step_limit'] == '0'
        d1, d2 = int(b.get('depth_1', 0)), int(b.get('depth_2', 0))
        assert d1 + d2 == int(b['classes_searched'])
        assert int(b['samples_ending_on_zero']) + int(b['samples_on_a_class_seen_before']) + int(b['classes_searched']) == 50000
        row = f"| {b['n']} | {b['rule']} | {'AB'[int(b['mode'])]} | {b['samples_ending_on_zero']} | {b['classes_searched']} | {d1} | {d2} | 0 |"
        assert row in DOC
    # the program again, on a ring where all cycles are known: every class it reaches has a path
    with tempfile.TemporaryDirectory() as b:
        subprocess.run(['gcc', '-O3', '-march=native', '-o', os.path.join(b, 'sample64'), os.path.join(HERE, 'scripts', 'sample64.c')], check=True)
        for n in (16, 31, 32):
            for rule in (18, 146):
                for mode in (0, 1):
                    out = subprocess.run([os.path.join(b, 'sample64'), str(n), str(rule), str(mode), '2000', '7'], capture_output=True, text=True,
                                         check=True).stdout
                    assert '  no_path_found=0\n' in out


def test_cover():
    """the classes that sample64 finds at n = 30, 31, 32 are in the list of big18, and they are all of it but {0}"""
    lines = read('out', 'cover.txt').strip().split('\n')
    got = []
    for line, n in zip(lines, (30, 31, 32)):
        f = dict(p.split('=') for p in line.split())
        assert int(f['n']) == n and f['classes_listed_by_big18'] == make_table.read_big(n)['rotation_classes_rule18']
        assert f['sample_A_classes_not_listed'] == '0' and f['sample_B_classes_not_listed'] == '0'
        assert int(f['listed_classes_hit_by_a_sample']) == int(f['classes_listed_by_big18']) - 1
        got.append(f"{f['listed_classes_hit_by_a_sample']} of {f['classes_listed_by_big18']}")
    assert len(lines) == 3 and f'({got[0]}, {got[1]} and {got[2]} classes)' in DOC
    with tempfile.TemporaryDirectory() as b:
        for prog in ('big18', 'sample64'):
            subprocess.run(['gcc', '-O3', '-march=native', '-o', os.path.join(b, prog), os.path.join(HERE, 'scripts', prog + '.c')], check=True)
        for n in (15, 16, 20):
            subprocess.run([os.path.join(b, 'big18'), str(n), os.path.join(b, 'c.txt')], capture_output=True, check=True)
            for mode in (0, 1):
                subprocess.run([os.path.join(b, 'sample64'), str(n), '18', str(mode), '50000', '11', os.path.join(b, f'k{mode}.txt')],
                               capture_output=True, check=True)
            out = subprocess.run([sys.executable, os.path.join(HERE, 'scripts', 'cover.py'), str(n), os.path.join(b, 'c.txt'),
                                  os.path.join(b, 'k0.txt'), os.path.join(b, 'k1.txt')], capture_output=True, text=True, check=True).stdout
            f = dict(p.split('=') for p in out.split())
            assert f['sample_A_classes_not_listed'] == '0' and f['sample_B_classes_not_listed'] == '0'


def test_paths_second_program():
    """sample64, mode 2: a path to {0} from every class of the list of big18 at the special n"""
    blocks, cur = [], None
    for line in read('out', 'paths.txt').strip().split('\n'):
        if line.startswith('n='):
            cur = dict(p.split('=') for p in line.split()); blocks.append(cur)
        else:
            k, v = line.strip().split('='); cur[k] = v
    sizes = paths_sizes()
    assert sizes == [4, 7, 8, 15, 16, 30, 31, 32]                               # the special n up to 32, and n = 30
    assert sorted(set(sizes) - {30}) == [n for n in range(4, 33) if special(n)]
    assert [(int(b['n']), int(b['rule'])) for b in blocks] == [(n, r) for n in sizes for r in (18, 146)]
    assert 'for every class at n = ' + ', '.join(map(str, sizes[:-1])) + f' and {sizes[-1]}, for both rules (`out/paths.txt`)' in DOC
    for b in blocks:
        n, rule = int(b['n']), int(b['rule'])
        classes = int(make_table.read_big(n)['rotation_classes_rule18'])
        assert b['no_path_found'] == '0' and b['samples_ending_on_zero'] == '1' and b['samples_on_a_class_seen_before'] == '0'
        assert int(b['classes_searched']) == classes - 1 + (rule == 146)
        assert sum(int(v) for k, v in b.items() if k.startswith('depth_')) == int(b['classes_searched'])
    by = {(int(b['n']), int(b['rule'])): b for b in blocks}
    assert by[(31, 18)]['depth_1'] == '289' and 'depth_2' not in by[(31, 18)]
    assert (by[(32, 18)]['depth_1'], by[(32, 18)]['depth_2']) == ('765', '4')
    assert 'at n = 31 a single edge for all 289 classes, at n = 32 a single edge for 765 classes and two edges for 4 classes' in DOC
    b30 = by[(30, 18)]
    assert int(b30['depth_1']) + int(b30['depth_2']) == int(make_table.read_big(30)['rotation_classes_rule18']) - 1
    assert f"under rule 18 at n = 30 a single edge for {b30['depth_1']} classes and two edges for {b30['depth_2']} class," in DOC
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['gcc', '-O3', '-march=native', '-o', os.path.join(tmp, 'sample64'), os.path.join(HERE, 'scripts', 'sample64.c')], check=True)
        for n in (4, 7, 8, 15, 16, 30, 31):
            for rule in (18, 146):
                out = subprocess.run([os.path.join(tmp, 'sample64'), str(n), str(rule), '2', '0', '1', os.path.join(HERE, 'out', 'big18', f'classes_{n}.txt')],
                                     capture_output=True, text=True, check=True).stdout
                assert out.strip().split('\n') == [' '.join(f'{k}={v}' for k, v in list(by[(n, rule)].items())[:5])] + \
                    [f'  {k}={v}' for k, v in list(by[(n, rule)].items())[5:]]


def gaps(x, n):
    ones = [i for i in range(n) if (x >> i) & 1]
    return [(ones[(k + 1) % len(ones)] - ones[k] - 1) % n for k in range(len(ones))]


def kappa(x, n):
    return sum(1 for g in gaps(x, n) if g % 2 == 0) if x else 0


def necklace(seq):
    return min(tuple(seq[i:] + seq[:i]) for i in range(len(seq))) if seq else ()


def test_lemma8_and_proposition9():
    for n in range(3, 13):
        for x in range(1, 1 << n):
            g = gaps(x, n)
            y = step(18, x, n)
            long_ = [i for i, h in enumerate(g) if h >= 2]
            if not long_:
                assert y == 0                                                     # Lemma 8(a)
                want = []
            else:                                                                 # Lemma 8(b)
                want = []
                for idx, i in enumerate(long_):
                    nxt = long_[(idx + 1) % len(long_)]
                    block = [g[k % len(g)] for k in range(i + 1, nxt if nxt > i else nxt + len(g))]
                    want += [g[i] - 2, 1 + block.count(0) + 2 * block.count(1)]
                assert necklace(gaps(y, n)) == necklace(want)
                if 7 not in codes(x, n):
                    assert step(146, x, n) == y
            k, ky = kappa(x, n), kappa(y, n)
            assert ky <= k and (y == 0 or (k - ky) % 2 == 0)                      # Lemma 8(c)
            if ky == k:                                                           # Proposition 9
                gu = [h + 1 if h % 2 == 0 else h for h in g]
                N = sum(h + 1 for h in gu)
                assert N == n + k and N % 2 == 0
                u, pos = 0, 0
                for h in gu:
                    u |= 1 << pos; pos += h + 1
                v = step(90, u, N)
                if y == 0:
                    assert v == 0
                else:
                    assert necklace(gaps(v, N)) == necklace([h + 1 if h % 2 == 0 else h for h in gaps(y, n)])


def test_corollary10_and_proposition11():
    def end_cycle(rule, x, n):
        seen, path = {}, []
        while x not in seen:
            seen[x] = len(path); path.append(x); x = step(rule, x, n)
        return path[seen[x]:]
    for n in (3, 7, 15):                                                          # Corollary 10(a)
        for rule in (18, 146):
            assert all(end_cycle(rule, x, n) == [0] for x in range(1, 1 << n) if kappa(x, n) == 1)
            for c in cycles(rule, n):
                if c not in ([0], [(1 << n) - 1]):
                    assert all(kappa(x, n) >= 3 for x in c)
    for n in (6, 14):                                                             # Proposition 11
        ev, od = sum(1 << i for i in range(0, n, 2)), sum(1 << i for i in range(1, n, 2))
        onepar = lambda x: (x & ev) == 0 or (x & od) == 0
        for rule in (18, 146):
            for c in cycles(rule, n):
                if all(onepar(x) for x in c):
                    for x in c:
                        for j in range(n):
                            assert all(onepar(s) for s in end_cycle(rule, x ^ (1 << j), n))
    # stored data: at n = 6, 14, 30 the classes reached from {0} are exactly the classes on one parity (kinks = 0), and
    # at n = 7, 15, 31 every class other than {0} has at least three kinks
    for n in (6, 14, 30):
        rows = [l.split() for l in read('out', 'big18', f'classes_{n}.txt').strip().split('\n')]
        assert all((r[9] == '0') == (r[6] == '1') == (r[8] == '1') for r in rows)
        assert make_table.read_big(n)[18]['k_by_theorem'] == make_table.read_big(n)[146]['k_by_theorem'] == '0-0-0-1-0-0-1-1'
    for n in (7, 15, 31):
        rows = [l.split() for l in read('out', 'big18', f'classes_{n}.txt').strip().split('\n')]
        assert all(int(r[9]) >= 3 for r in rows if r[1] != '0')


def test_theorem12_construction():
    """the construction of the proof of Theorem 12 (scripts/kinkpath.py): stored output and a run on small rings"""
    import kinkpath
    lines = [l.split() for l in read('out', 'kinkpath.txt').strip().split('\n')]
    assert lines[-1] == ['all_ok', '1'] and len(lines) == 2 * 14 + 1
    for rule, n, ncyc, good, most in lines[:-1]:
        assert ncyc == good
        # cycles with kinks: all cycles of rule 18 except those on one parity (n even) and {0}
        rows = [l.split() for l in read('out', 'big18', f'classes_{n}.txt').strip().split('\n')]
        assert int(ncyc) == sum(int(r[3]) for r in rows if r[9] != '0')
    got = []
    for line, (n, count, seed) in zip(read('out', 'kinkpath_sample.txt').strip().split('\n'), ((31, 2000, 1), (32, 1500, 2), (63, 1000, 3), (64, 300, 4))):
        f = dict(p.split('=') for p in line.split())
        assert (int(f['n']), int(f['count']), int(f['seed'])) == (n, count, seed)
        assert f['cycles_with_kinks_tried'] == f['reached_fewer_kinks'] and int(f['nothing_to_do']) + int(f['cycles_with_kinks_tried']) == count
        got.append(f['cycles_with_kinks_tried'])
    assert f'for {got[0]}, {got[1]}, {got[2]} and {got[3]} random states this cycle has kinks' in DOC
    for rule in (18, 146):
        for n in range(4, 12):
            per = kinkpath.periodic_states(18, n)
            for y in per:
                if y and kinkpath.kappa(y, n) >= 1:
                    assert kinkpath.construct(rule, y, n) >= 1


RUN_ALL = read('run_all.sh')
SAMPLE64 = read('scripts', 'sample64.c')


def paths_sizes():
    """the ring sizes of the loop of run_all.sh that writes out/paths.txt"""
    m = re.search(r'for n in ([0-9 ]+); do for r in 18 146; do\n\s+"\$B/sample64" \$n \$r 2 ', RUN_ALL)
    return list(map(int, m.group(1).split()))


def test_numbers_read_from_the_document():
    """Finding V7 of the verification: numbers of the document that the other tests did not read.  Each is taken
    from run_all.sh, from a program or from a stored output, put into the sentence of the document, and looked for."""
    from fractions import Fraction
    words = {1: 'one', 4: 'Four'}

    def rng(pattern):
        return tuple(map(int, re.search(pattern, RUN_ALL).groups()))

    # the kink counts of Section 6 that were checked on the data only
    kinks, key = {}, None
    for line in read('out', 'kinks.txt').strip().split('\n'):
        f = dict(q.split('=') for q in line.split() if '=' in q)
        if 'rule' in f:
            key = (int(f['n']), int(f['rule'])); kinks[key] = {}
        elif 'classes' in f:
            kinks[key][int(f['kinks'])] = (int(f['classes']), int(f['with_edge_to_zero']), int(f['with_edge_to_fewer_kinks']))
    r32, r16 = kinks[(32, 18)], kinks[(16, 18)]
    assert r32[2][0] == r32[2][1] and f'All {r32[2][0]} classes with 2 kinks have an edge to {{**0**}}' in DOC
    assert words[sum(c - z for c, z, f in r32.values())] + ' classes have no edge to {**0**}' in DOC
    (k, n_no), = [(k, c - f) for k, (c, z, f) in r32.items() if f < c]
    assert f'{words[n_no]} class with {k} kinks has no edge to a class with fewer kinks' in DOC
    (k16,) = [k for k, (c, z, f) in r16.items() if z < c]
    assert f'the class of (1100)^4, with {k16} kinks, has not' in DOC
    # the limits and the densities of sample64.c
    stepcap = re.search(r'#define STEPCAP (\d+)', SAMPLE64).group(1)
    expandcap = re.search(r'#define EXPANDCAP (\d+)', SAMPLE64).group(1)
    assert f'within {stepcap} steps; at most {expandcap} cycles are expanded' in DOC
    m = re.search(r'if \(d == 0\) bit = (.+?); else if \(d == 1\) bit = (.+?); else if \(d == 2\) bit = (.+?); else bit = (.+?);', SAMPLE64)
    dens = [str(Fraction(sum(bool(eval(e, {'r': r})) for r in range(8)), 8)) for e in m.groups()]
    assert dens == ['1/2', '1/4', '1/8', '3/4']
    assert 'each cell carrying 1 with probability ' + ', '.join(dens) + ' in turn' in DOC
    assert f'For the density {dens[0]} this probability' in DOC and f'for the densities {dens[1]}, {dens[2]} and {dens[3]} the states' in DOC
    # counts and ranges of run_all.sh
    (cover,) = rng(r'"\$B/sample64" \$n 18 0 (\d+) 20261223 "\$B/keyA')
    assert f'with {cover} states each, under rule 18' in DOC
    (count,) = rng(r'"\$B/sample64" \$n \$r \$m (\d+) 20261223 >> out/sample64.txt')
    assert f'Sample A: {count} random states' in DOC and f'Sample B: {count} random states' in DOC
    a, b = rng(r'python3 scripts/kinkpath.py (\d+) (\d+) > out/kinkpath.txt')
    assert f'for both rules and n = {a}..{b} (`scripts/kinkpath.py`' in DOC and f'both rules, n = {a}..{b}: `out/kinkpath.txt`' in DOC
    for text in (f'on all cycles for n <= {b}. Since then', f'**COMPUTED** for n <= {b}, **SAMPLED**', f'for all cycles with n <= {b} and for sampled cycles'):
        assert text in DOC
    a, b = rng(r'python3 scripts/direct_check.py (\d+) (\d+) > out/direct_check.txt')
    assert f'and n = {a}..{b}: `out/direct_check.txt`' in DOC and f'for n = {a}..{b}: `out/direct_check.txt` lists' in DOC
    assert f'Theorem 2 against `direct.py` for n = 4..{b} (`out/direct_check.txt` also lists n = {a},' in DOC
    assert f'for n = 4..{b} (`out/direct_check.txt`; test' in DOC and f'also `direct.py` for n <= {b} and' in DOC
    a, b = rng(r'python3 scripts/seeds.py (\d+) (\d+) > out/seeds.txt')
    assert f'for n = {a}..{b}, and the identities of Lemmas 5 and 6' in DOC
    a, b = rng(r'for n in \$\(seq (\d+) (\d+)\); do for r in 18 146; do\n\s+"\$B/g1ring"')
    assert f'run for rules 18 and 146, n = {a}..{b}: `out/g1ring/`' in DOC and f'by `g1ring.c` for n = {a}..{b} (Section 8)' in DOC
    assert f'52 runs, n = {a}..{b}' in DOC and len(os.listdir(os.path.join(HERE, 'out', 'g1ring'))) == 2 * (b - a + 1) == 52
    a, b = rng(r'for n in \$\(seq (\d+) (\d+)\); do\n\s+"\$B/big18"')
    for text in (f'for both rules and every n from {a} to {b}, special or not', f'by `big18.c` for n = {a}..{b} and', f'all k_v for {a} <= n <= {b}',
                 f'**COMPUTED** for {a} <= n <= {b}.', f'computed for n <= {b} only (all seven occur)', f'on the even rings from {a} to {b} cells'):
        assert text in DOC
    # places that the check of the changes found unread (its finding D3)
    a18, b18 = a, b
    assert f'(computed for n <= {b18}, in the sense of the row above)' in DOC
    assert f'for every n from {a18} to {b18} (test `test_states_walked`)' in DOC
    assert f'occur on selected cycles. **COMPUTED** for n <= {b18} (in the sense of the sentence above the table)' in DOC
    ks = [m[0] for m in re.findall(r'python3 scripts/kinkpath.py sample (\d+) (\d+) (\d+) >> out/kinkpath_sample.txt', RUN_ALL)]
    assert len(ks) == 4
    assert f'at n = {ks[0]}, {ks[1]}, {ks[2]}, {ks[3]}: `out/kinkpath_sample.txt`' in DOC
    assert f'The same was done at n = {ks[0]}, {ks[1]}, {ks[2]} and {ks[3]} from a state' in DOC
    assert f'for sampled cycles at n = {ks[0]}, {ks[1]}, {ks[2]}, {ks[3]}. Both separate sessions' in DOC
    cs = re.search(r'for n in ([0-9 ]+); do\n\s+"\$B/sample64" \$n 18 0 ', RUN_ALL).group(1).split()
    assert 'at each of n = ' + ', '.join(cs) + ', samples of the kinds A and B' in DOC
    # data/fw_sweep.csv: the ring sizes of the rows for rules 18 and 146
    ns = sorted({n for (rule, n) in make_table.read_sweep()})
    assert ns == list(range(ns[0], ns[-1] + 1))
    for text in (f'with {ns[0]} <= n <= {ns[-1]}, by `data/fw_sweep.csv`', f'from the definitions for n <= {ns[-1]} (`data/fw_sweep.csv`; also',
                 f'all 34 rows for rules 18 and 146, n = {ns[0]}..{ns[-1]}', f'are computed for n <= {ns[-1]} (`data/fw_sweep.csv`), and there the two agree',
                 f'for n = {ns[-1] + 1}..32 from the computed G1',
                 f'from the definitions (n <= {ns[-1]}) and which come from the computed G1 with Theorem 2 (n = {ns[-1] + 1}..{b18})'):
        assert text in DOC
    # limits of the programs, the number of steps of the identities in seeds.py, the ring sizes without an edge to {0}
    assert re.search(r'if \(n < 4 \|\| n > 32\)', read('scripts', 'big18.c')) and '* `big18.c` (n <= 32).' in DOC
    assert re.search(r'if \(n < 4 \|\| n > 64 ', SAMPLE64) and '* `sample64.c` (n <= 64):' in DOC
    assert 'T = 4 * n' in read('scripts', 'seeds.py') and 'for the first 4n steps: `out/seeds.txt`' in DOC
    sizes, key = set(), None
    for line in read('out', 'kinks.txt').strip().split('\n'):
        if line.startswith('n='):
            key = int(line.split()[0].split('=')[1])
        elif line.strip().startswith('no_edge_to_zero:'):
            sizes.add(key)
    sizes = sorted(sizes)
    assert 'at n = ' + ', '.join(map(str, sizes[:-1])) + f' and {sizes[-1]} are of this kind' in DOC
    # n = 3, where Lemma 2 does not apply
    rows = {(r[0], r[1]): r for r in (l.split() for l in read('out', 'direct_check.txt').strip().split('\n')[:-1])}
    r18, r146 = rows[('18', '3')], rows[('146', '3')]
    assert f'rule 18 has k = {r18[6]} and k* = {r18[7]}; rule 146 has k = {r146[6]} and k* = {r146[7]}, because gamma({{**1**}}) = gamma_min + {r146[8]} there' in DOC


def test_rule_numbers():
    f18 = lambda a, b, c: int(b == 0 and a != c)
    f146 = lambda a, b, c: int((b == 0 and a != c) or (a, b, c) == (1, 1, 1))
    f90 = lambda a, b, c: int(a != c)
    num = lambda f: sum(f(a, b, c) << (4 * a + 2 * b + c) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    assert (num(f18), num(f146), num(f90)) == (18, 146, 90)
    comp = lambda f: (lambda a, b, c: 1 - f(1 - a, 1 - b, 1 - c))
    assert (num(comp(f18)), num(comp(f146))) == (183, 182)
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                assert f18(a, b, c) == f18(c, b, a) and f146(a, b, c) == f146(c, b, a)
                if (a, b, c) in ((0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 0, 1)):
                    assert f18(a, b, c) == f146(a, b, c) == f90(a, b, c)            # display (*) of the document


CLAIM_A_NMAX = 11


def test_claim_a():
    """Claim A in the proof of Theorem 12, as a statement about all states without 111 and all flips"""
    assert f'on rings of up to {CLAIM_A_NMAX} cells (test `test_claim_a`)' in DOC
    for n in range(3, CLAIM_A_NMAX + 1):
        for y in range(1, 1 << n):
            if 7 in codes(y, n) or kappa(y, n) == 0:
                continue
            k = kappa(y, n)
            gu = [h + 1 if h % 2 == 0 else h for h in gaps(y, n)]
            N = n + k
            u, pos = 0, 0
            for h in gu:
                u |= 1 << pos; pos += h + 1
            assert pos == N
            flips = [y ^ (1 << m) for m in range(n)]
            flips = [z for z in flips if 7 not in codes(z, n)]
            fewer = any(kappa(z, n) < k for z in flips)
            images = {necklace([h + 1 if h % 2 == 0 else h for h in gaps(z, n)]) for z in flips if z and kappa(z, n) == k}
            for j in range(0, N, 2):
                w = u ^ (1 << j)
                assert fewer or (w and necklace(gaps(w, N)) in images) or (w == 0 and 0 in flips)
