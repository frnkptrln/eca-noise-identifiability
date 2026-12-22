"""Tests for PROOF_37.md.  Run: python3 -m pytest proofs_37/test_37.py -q   (about 15 s, needs g++)

The larger runs are in out/ (made by run_all.sh); here the same programs run on smaller rings, the tables and the displayed words of the document are
read from it and compared with the rule, and the theorem is compared with older data of the repository.
"""
import csv, itertools, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
import balls37, flips37
from balls37 import F, quiet
from flips37 import flip, ones, power, rotations, state, word


def read(*path):
    with open(os.path.join(HERE, *path), encoding='utf-8') as fh:
        return fh.read()


DOC = read('PROOF_37.md')


def expand(s, **values):
    """A word of the document: '0^(a+1) 11 0^(a'+3)', '(0 11 0 00)^(k-2)', with the values of the letters."""
    s = s.replace("a'", 'c').replace(' ', '')
    out, i = '', 0
    while i < len(s):
        if s[i] == '(':
            j = s.index(')', i)
            piece, i = s[i + 1:j], j + 1
        else:
            piece, i = s[i], i + 1
        if i < len(s) and s[i] == '^':
            if s[i + 1] == '(':
                j = s.index(')', i)
                times, i = eval(s[i + 2:j], {}, values), j + 1
            else:
                times, i = eval(s[i + 1], {}, values), i + 2
            piece *= times
        out += piece
    return word(out)


def test_one_step_on_runs():
    for n in range(3, 13):
        for x in itertools.product((0, 1), repeat=n):
            if len(set(x)) == 1:
                continue
            y = F(x)
            for s, l, a in balls37.runs(x):
                got = tuple(y[(s + i) % n] for i in range(l))
                want = ((1,) if l == 1 else (0, 0) if l == 2 else (0,) + (1,) * (l - 2) + (0,)) if a == 0 else ((1,) if l == 1 else (0,) * l)
                assert got == want
            if quiet(x):
                assert quiet(y) and F(y) == x
                codes = {(x[i - 1], x[i], x[(i + 1) % n]) for i in range(n)}
                assert (0, 1, 0) not in codes and (1, 0, 1) not in codes


def test_pictures():
    for n in range(3, 13):
        balls37.check(n)


def test_table_of_section_5():
    rows = re.findall(r"^\| ([ZO])(\d)(\d) \| ([01 ]+?)(?:, a >= 3)? \| (\d) \|(.*?)\| (.*?) \|$", DOC, flags=re.M)
    assert [k + p + q for k, p, q, *_ in rows] == ['Z12', 'Z13', 'Z22', 'Z14', 'Z23', 'Z15', 'Z24', 'Z33', 'Z16', 'Z25', 'Z34', 'O11', 'O12', 'O13', 'O22', 'O14', 'O23']
    for kind, p, q, run, s, shown, _ in rows:
        p, q, s, z, shown = int(p), int(q), int(s), kind == 'Z', shown.strip()
        assert word(run) == ((0,) * p + (1,) + (0,) * q if z else (1,) * p + (0,) + (1,) * q)
        if not shown:
            continue
        least = 2 if z else 4
        for e, g, u, v in itertools.product(range(3), repeat=4):
            a, c = least + e, least + g
            if (kind, p, q) == ('Z', 1, 3) and a == 2:
                continue
            outer = (6 - least)                                                    # the runs after the neighbours: zeros if the flipped run is one of zeros
            x = [(1 - z, outer + u), (int(z), a)] + [(i, 1) for i in word(run)] + [(int(z), c), (1 - z, outer + v), (int(z), least)]
            y = power(state(x), s)
            n = len(y)
            w = expand(shown, a=a, c=c)
            first = outer + u if s % 2 == 0 else outer + u + (-1 if z else 1)
            assert y[first:first + len(w)] == w, (kind, p, q, a, c)
            last = first + len(w)
            assert last == n - least - outer - v + (0 if s % 2 == 0 else 1 if z else -1)    # it ends where the next run has not been reached


def test_z13_with_a_2():
    for b1, c, a1, extra in itertools.product((4, 5, 6), (4, 5), (2, 3, 4), (0, 1)):
        x = [(0, b1), (1, 2), (0, 5), (1, a1), (0, c), (1, 2)] + [(0, 4), (1, 2)] * extra
        y = flip(state(x), b1 + 2 + 1)
        m = 3 + extra
        z = power(y, 4)
        w = (0,) * (b1 - 1) + word('1111 01010') + (1,) * (a1 - 1) + (0,) * c + (1, 1)
        assert z[:len(w)] == w and z[len(w):] == state(x)[len(w):]                  # nothing else changes
        assert ones(F(z)) == m
    for b1, a1 in itertools.product((4, 5, 6), (2, 3, 4)):                          # m = 2: the run to the left is also the one to the right
        x = state([(0, b1), (1, 2), (0, 5), (1, a1)])
        z = power(flip(x, b1 + 3), 4)
        assert z == (0,) * (b1 - 1) + word('1111 01010') + (1,) * (a1 - 1) and ones(F(z)) == 2


def test_lemma_6():
    for n in range(5, 19):
        for x in itertools.product((0, 1), repeat=n) if n < 15 else (state(r) for r in lemma_6_states(n)):
            if len(set(x)) == 1 or x[0] or not x[-1]:
                continue
            r = balls37.runs(x)
            z = [(l, r[k - 1][1], r[(k + 1) % len(r)][1]) for k, (_, l, a) in enumerate(r) if a == 0]
            if min(l for l, _, _ in z) >= 3 and not any(l == 3 and p > 1 and q > 1 for l, p, q in z) and (3, 1, 1) in z and ones(x) > 1:
                assert ones(power(x, 2)) < ones(x), x


def lemma_6_states(n):
    """Cyclic words with runs of zeros of length 3..6 and runs of ones of length 1..3."""
    def rec(left, rs):
        if left == 0:
            yield rs
        for b, a in itertools.product(range(3, 7), range(1, 4)):
            if b + a <= left:
                yield from rec(left - a - b, rs + [(0, b), (1, a)])
    yield from rec(n, [])


def test_displays_of_lemma_7():
    block = re.search(r'\*Proof\.\* The symbol of a cell after three steps.*?In the last lines', DOC, flags=re.S).group(0)
    lines = [l.strip() for l in block.splitlines() if re.match(r'^ {4}[01]', l)]
    assert len(lines) == 8
    columns = [re.split(r' {4,}', l) for l in lines]
    shown = [[c[k] for c in columns[:4]] for k in range(3)] + [[c[k] for c in columns[4:]] for k in range(2)]
    for k, d in enumerate(shown):
        w = [word(l) for l in d]
        assert len({len(v) for v in w}) == 1
        for t in range(3):
            left = (1, 0, 1)[t]                                                     # the cell to the left; the one to the right likewise
            z = (left,) + w[t] + (left,)
            assert tuple(37 >> (4 * z[i - 1] + 2 * z[i] + z[i + 1]) & 1 for i in range(1, len(z) - 1)) == w[t + 1], (k, t)
        spaced = [tuple(len(p) for p in l.split()) for l in d]
        assert len(set(spaced)) == 1


def test_lemmas_7_and_8():
    for m in range(2, 9):
        flips37.check_long_orbits(m)


def test_proposition_5():
    for n in range(13, 29):
        if n % 6 not in (0, 5):
            flips37.check_numbers(n // 6, n % 6)


def test_section_6():
    lines = re.findall(r'^    n = 6k(?: \+ 5)?: +(.*)$', DOC, flags=re.M)
    assert len(lines) == 2
    for text, w, (k0, add) in zip(lines, re.findall(r'w = ([01 ]+ \(0000 11\)\^\(k-\d\)) +for', DOC), ((2, 0), (1, 5))):
        one, two = re.split(r', {2,}', text.replace(',   and w moved', ',    and w moved'))[:2]
        for k in range(k0, 7):
            x = expand(w, k=k)
            assert len(x) == 6 * k + add
            assert F(x) == expand(one, k=k) and power(x, 2) == expand(two, k=k) and power(x, 3) == x[3:] + x[:3]
    for k in range(1, 9):
        flips37.check_waves(k)
    for n in range(11, 60):
        flips37.check_steps_up(n)


def test_every_quiet_state_with_all_flips(tmp_path):
    exe = str(tmp_path / 'quiet37')
    subprocess.run(['g++', '-x', 'c', '-O2', '-o', exe, os.path.join(HERE, 'scripts', 'quiet37.c')], check=True)
    out = subprocess.run([exe, '8', '46'], check=True, capture_output=True, text=True).stdout
    rows = re.findall(r'^n = (\d+) = .*: (\d+) flips, (\d+) of them', out, flags=re.M)
    assert [int(n) for n, _, _ in rows] == list(range(8, 47))
    assert all((int(b) == 0) == (int(n) % 6 not in (0, 5)) for n, _, b in rows)
    assert read('out', 'quiet37.txt').startswith(out)


def test_theorem_1_against_older_data():
    root = os.path.join(HERE, '..')
    with open(os.path.join(root, 'data', 'ring_size', 'mechanisms.csv'), newline='') as fh:
        k = {int(r['n']): int(float(r['kstar'])) for r in csv.DictReader(fh) if r['rule'] == '37'}
    assert sorted(k) == list(range(8, 23)) and all(v == int(n % 6 not in (0, 5)) for n, v in k.items())
    for n in range(8, 31):
        with open(os.path.join(root, 'proofs_open_c', 'out', 'g1', 'g1_37_%d.txt' % n), encoding='utf-8') as fh:
            text = fh.read()
        assert 'rule=37\nn=%d\n' % n in text and 'closed_classes=1\n' in text
        size, codes = re.search(r'^closed_class_0: scc=\d+ size=(\d+) codes=(\d+)$', text, flags=re.M).groups()
        assert codes == ('01234567' if n % 6 in (0, 5) else '013467'), n
        if n % 6 not in (0, 5):                                                    # the remark at the end of Section 8
            m, r = divmod(n, 6)
            count = lambda j: n * choose(n - 4 * j - 1, 2 * j - 1) // (2 * j)
            assert int(size) == count(m) + (0 if r == 4 else count(m - 1) if m > 1 else 1), n


def choose(a, b):
    import math
    return math.comb(a, b)


def test_output_files():
    a = read('out', 'balls37.txt')
    assert [int(v) for v in re.findall(r'^n = (\d+): all states', a, flags=re.M)] == list(range(3, 17))
    a = read('out', 'flips37.txt')
    assert 'table of Section 5: 9250 words' in a and 'Lemma 8: m = 2..20' in a and 'n = 11..100' in a and '6k (k = 2..29) and 6k + 5 (k = 1..29)' in a
    assert [int(v) for v in re.findall(r'^n = (\d+): \d+ flips', a, flags=re.M)] == [n for n in range(8, 41) if n % 6 not in (0, 5)]
    a = read('out', 'quiet37.txt')
    assert [int(v) for v in re.findall(r'^n = (\d+) =', a, flags=re.M)] == list(range(8, 71))
