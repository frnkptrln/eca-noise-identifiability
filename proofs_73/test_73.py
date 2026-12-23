"""Tests for PROOF_73.md.  Run: python3 -m pytest proofs_73/test_73.py -q   (a few seconds, needs g++)

The larger runs are in out/ (made by run_all.sh); here the same programs run on smaller rings, and the files in out/ are read.
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
import rule73, uniform73


def read(*path):
    with open(os.path.join(HERE, *path), encoding='utf-8') as fh:
        return fh.read()


def test_one_step():
    for n in range(3, 11):
        rule73.check_runs(n)


def test_lemma_2():
    for n in range(5, 13):
        rule73.check_lemma_2(n)


def test_lemma_3():
    rule73.check_moves()


def test_the_table_of_lemma_3_is_the_one_in_the_document():
    text = read('PROOF_73.md')
    rows = re.findall(r'^\| (?:\([a-e]\))? ?\| ([01]+), (\d) \| ([01, ]+) \| (.+) \|$', text, flags=re.M)
    assert len(rows) == 11
    for z, j, orbit, last in rows:
        c = rule73.end(rule73.word(orbit.split(', ')[-1]))
        if last[0] == '{':
            assert {rule73.word(w) for w in last[1:-1].split(', ')} == set(c)
        else:
            assert last == 'windows (%s)' % ','.join(str(len(w)) for w in rule73.windows((1, 1) + c[0]))
        y = rule73.flip(rule73.word(z), int(j) - 1)
        for w in orbit.split(', '):
            assert y == rule73.word(w), (z, j)
            y = rule73.G(y)
        assert rule73.word(z) in rule73.end(rule73.word(z)) and rule73.word(orbit.split(', ')[-1]) in rule73.end(y)
    # the case of opposite phases in (e)
    seq = re.search(r'reads ([01]+) and ([01]+) in turn\. We take a\s+time with ([01]+) and flip the fourth cell: ([01, ]+), and again ([01]+)\. '
                    r'At a time with ([01]+) we flip the seventh cell, and the word is ([01]+): windows \(1,1,2\)', text)
    a, b, c, orbit, again, d, last = [seq[k] for k in range(1, 8)]
    assert b == c and rule73.G(rule73.word(a)) == rule73.word(b) and rule73.G(rule73.word(b)) == rule73.word(a)
    y = rule73.flip(rule73.word(c), 3)
    for w in orbit.split(', ') + [again]:
        assert y == rule73.word(w)
        y = rule73.G(y)
    assert d in orbit and rule73.flip(rule73.word(d), 6) == rule73.word(last) and rule73.G(rule73.word(last)) == rule73.word(last)


def test_the_flips_in_the_script():
    """MOVES of rule73.py has the flips of the table, those for opposite phases and all mirror images."""
    have = {(rule73.word(z), j) for z, j, _ in rule73.MOVES}
    rows = re.findall(r'^\| (?:\([a-e]\))? ?\| ([01]+), (\d) \|', read('PROOF_73.md'), flags=re.M)
    for z, j in [(z, int(j)) for z, j in rows] + [('00011010', 4), ('01101110', 7)]:
        assert (rule73.word(z), j) in have and (rule73.word(z)[::-1], len(z) + 1 - j) in have, (z, j)


def test_theorem_1_and_lemma_4():
    for n in range(3, 13):
        missing = rule73.check_theorem(n)[2]
        assert (missing == []) == (n in (5, 7, 8) or n >= 10)


def test_theorem_1_against_the_graphs_of_december_15():
    """proofs_open_c/out/g1/g1_73_N.txt, computed before this proof: one closed class; all eight codes on it, except at N = 9 (there 111 is missing)."""
    for n in range(8, 31):
        text = read('..', 'proofs_open_c', 'out', 'g1', 'g1_73_%d.txt' % n)
        assert 'rule=73\nn=%d\n' % n in text and 'closed_classes=1\n' in text
        assert re.findall(r'^closed_class_0: .* codes=(\d+)$', text, flags=re.M) == ['0123456' if n == 9 else '01234567'], n


def test_odd_n_and_multiples_of_8():
    for n in range(5, 100, 2):
        uniform73.check_odd(n)
    for n in range(8, 130, 8):
        uniform73.check_multiples_of_8(n)


def test_the_table_H_is_the_one_in_the_document():
    rows = re.findall(r'^\| ([0-3]) \| ([01]) \| ([01]) \| ([01]) \|$', read('PROOF_73.md'), flags=re.M)
    assert [tuple(map(int, r[1:])) for r in rows] == list(uniform73.H)
    f = lambda a, b, c: 73 >> (4 * a + 2 * b + c) & 1
    h = lambda a, r: uniform73.H[a % 4][r % 3]
    for r in range(3):                                                             # formula (6)
        assert all(h(a, r + 1) == f(h(a - 1, r + 1), h(a, r), h(a + 1, r - 1)) for a in range(4))
        assert h(0, r + 1) == f(h(1, r - 1), h(0, r), h(1, r - 1))


def test_odd_states():
    for N in range(2, 10):
        uniform73.check_odd_states(N)


def test_symmetric_states(tmp_path):
    exe = str(tmp_path / 'tree73')
    subprocess.run(['g++', '-O2', '-o', exe, os.path.join(HERE, 'scripts', 'tree73.cpp')], check=True)
    out = subprocess.run([exe, '12', '36', '60'], check=True, capture_output=True, text=True).stdout
    assert re.findall(r'largest depth (\d+); e_0 has a depth: (\w+)', out) == [('7', 'no'), ('8', 'no'), ('8', 'no')]


def test_the_orbit_at_12():
    text = read('PROOF_73.md')
    words = re.search(r'\*n = 12\.\* The orbit of e_0 is ([01, ]+), \.\.\.', text).group(1).split(', ')
    x = rule73.word(words[0])
    for w in words:
        assert x == rule73.word(w)
        x = rule73.F(x)
    assert words[-1] == words[-3]


def test_the_seed_does_not_return():
    for n in range(7, 61):
        s = uniform73.seeds(n)
        x = s[0] if n % 4 == 1 else s[1] if n % 4 == 3 else s[1] if n % 8 == 0 else s[0]
        assert not uniform73.ends_uniform(x, n), n


def test_the_words_of_D_6_and_the_list_of_seeds():
    text = read('PROOF_73.md')
    words = re.search(r'D_6 have one of the words \(([\d ]+) \.\.\. ([\d ]+)\) and \(([\d ]+) \.\.\. ([\d ]+)\), with M/2 periods', text)
    assert [words[k] for k in range(1, 5)] == ['2 4 2 4', '2 4', '1 1 1 3', '1 1 1 3']         # as in check_odd_states
    seeds = re.search(r'The orbit of e_0 ends on the uniform cycle at n = ([\d, ]+) and that of \*\*1\*\* \+ e_0 at n = ([\d, ]+), and at no other n <= 60', text)
    for k in (0, 1):
        assert [int(v) for v in seeds[k + 1].split(',')] == [n for n in range(3, 61) if uniform73.ends_uniform(uniform73.seeds(n)[k], n)]


def test_output_files():
    a = read('out', 'rule73.txt')
    assert 'all states, n = 3..14' in a and [int(v) for v in re.findall(r'one-flip graph: n = (\d+)', a)] == list(range(3, 15))
    assert re.findall(r'Lemma 2: n = (\d+)', a) == [str(v) for v in range(5, 17)]
    for n, m in re.findall(r'one-flip graph: n = (\d+),.*missing on it: (.*)', a):
        assert int(n) < 10 or m == 'none'
    a = read('out', 'uniform73.txt')
    assert 'n odd, 5..401' in a and 'n = 8, 16, ..., 400' in a and 'n even, 8..60' in a
    assert [int(v) for v in re.findall(r'6\.4: n = (\d+)', a)] == list(range(4, 25, 2))
    a = read('out', 'tree73.txt')
    assert re.findall(r'n=(\d+) .*largest depth (\d+); e_0 has a depth: no', a) == [(str(n), '8') for n in (36, 60, 84, 108, 132)]
