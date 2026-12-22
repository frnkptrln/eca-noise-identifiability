"""Tests for PROOF_30.md.  Run: python3 -m pytest proofs_30/test_30.py -q   (about 10 s, needs gcc)

The larger runs are in out/ (made by run_all.sh); here the same programs run on smaller rings, and the tables and the displayed words of the document
are read from it and compared with the rule.
"""
import itertools, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
import rule30
from rule30 import F, PAIRS, T, image_of_block, word


def read(*path):
    with open(os.path.join(HERE, *path), encoding='utf-8') as fh:
        return fh.read()


DOC = read('PROOF_30.md')
LEMMA_2 = DOC[DOC.index('## 2. '):DOC.index('## 3. ')]


def test_one_step():
    for n in range(3, 12):
        rule30.check_one_step(n)
    assert '1^a -> 1 0^(a-1),      0 -> 0,      00 -> 11,      0^b -> 1 0^(b-2) 1  (b >= 3)' in DOC


def test_the_words_in_the_proof_of_lemma_2():
    """Every "word -> word", every "block ... becomes ..." and every "image ..." with exponents is what one step gives."""
    arrows = re.findall(r'\b(1[01]+) -> ([01]+)', LEMMA_2)
    assert {w for w, _ in arrows} == {'10', '110', '100', '1100', '11100'}
    for w, y in arrows + re.findall(r'(?:[Bb]lock) (1[01]*0) becomes ([01]+)', LEMMA_2) + re.findall(r'and a block (1[01]*0) becomes ([01]+)', LEMMA_2):
        a = w.index('0')
        assert image_of_block(a, len(w) - a) == word(y), (w, y)

    def value(text, a, b):                                                         # "1 0^(a-1) 1 0^(b-2) 1" for given a and b
        out = ''
        for part in re.findall(r'[01]+(?:\^(?:\([ab]-\d\)|[ab]))?', text):
            base, _, power = part.partition('^')
            out += base[:-1] + base[-1] * (eval(power, {'a': a, 'b': b}) if power else 1)
        return word(out)
    general = [(1, None, '1^a 0', '1 0^a', 1), (None, 3, '1 0^b', '1 1 0^(b-2) 1', None), (None, None, '1^a 00', '1 0^(a-1) 11', 2),
               (None, 3, '1^a 0^b', '1 0^(a-1) 1 0^(b-2) 1', None), (None, 3, '1 1 0^b', '1 0 1 0^(b-2) 1', None)]
    for _, _, block, image, _ in general:
        for a, b in itertools.product(range(1, 9), range(3, 9)):
            w = value(block, a, b)
            zeros = w.count(0)
            assert image_of_block(len(w) - zeros, zeros) == value(image, a, b)
        assert image in LEMMA_2 and block in LEMMA_2
    for kind, block, image in re.findall(r'^\| ([PURS]) \| ([^|,]+?)(?:, [^|]*)? \| ([^|]+?) \|$', LEMMA_2, flags=re.M):
        for a, b in itertools.product(range(3, 10), range(4, 10)):
            w = value(block, a, b)
            assert image_of_block(w.index(0), len(w) - w.index(0)) == value(image, a, b), kind


def test_the_borders_of_the_images():
    """The numbers of ones at the ends of the images in the case v = 101, and the lengths of the runs that the three bullets and (6) name."""
    image = {'P': {image_of_block(1, 2)}, 'U': {image_of_block(1, b) for b in range(4, 12, 2)}, 'R': {image_of_block(a, 2) for a in range(3, 12, 2)},
             'S': {image_of_block(a, b) for a in range(3, 12, 2) for b in range(4, 12, 2)}}
    first = {k: {(w + (0,)).index(0) for w in v} for k, v in image.items()}
    last = {k: {(w[::-1] + (0,)).index(0) for w in v} for k, v in image.items()}
    assert (first, last) == ({'P': {3}, 'U': {2}, 'R': {1}, 'S': {1}}, {'P': {3}, 'U': {1}, 'R': {2}, 'S': {1}})
    run = lambda x, y, p=0: min(last[x]) + 3 * p + min(first[y])
    odd = {(x, p, y) for x in 'URS' for y in 'URS' for p in (0, 1) if run(x, y, p) % 2}
    before = lambda t: t[1] == 0 and t[2] in 'RS' or t[0] in 'RS' and t[2] in 'RS' or t[0] in 'RS' and t[1] == 0           # what (5) leaves
    assert {t for t in odd if before(t)} == {('R', 0, 'R'), ('R', 0, 'S'), ('S', 1, 'R'), ('S', 1, 'S'), ('S', 0, 'U')}
    assert run('R', 'R') == run('R', 'S') == 3 and run('S', 'R', 1) == run('S', 'S', 1) == 5


def test_lemma_2():
    for n in range(3, 17):
        rule30.check_lemma_2(n, rule30.all_images(n))
    assert rule30.check_lemma_2_for_all_n() == [s.strip() for s in read('out', 'rule30.txt').splitlines() if s.startswith('  code')]


def test_the_table_of_T():
    rows = re.findall(r'^\| T_([01]) \| ([01]{2}) \| ([01]{2}) \| ([01]{2}) \| ([01]{2}) \|$', DOC, flags=re.M)
    assert len(rows) == 2
    for y, *values in rows:
        for (a, b), v in zip(PAIRS, values):
            assert T[int(y)][a, b] == word(v) and rule30.f[4 * int(v[0]) + 2 * a + b] == int(y)                             # f(x_(i-1), x_i, x_(i+1)) = z_i

    def after(*word_of_z):                                                          # T_(z_1) T_(z_2) ..., the last one first
        out = []
        for s in PAIRS:
            for y in reversed(word_of_z):
                s = T[y][s]
            out.append('%d%d' % s)
        return ', '.join(out)
    assert 'T_1 T_0 sends 00, 01, 10, 11 to %s.' % after(1, 0) in DOC
    assert 'Phi = T_0 T_1 sends 00, 01, 10, 11 to %s.' % after(0, 1) in DOC
    assert T[1][0, 0] == (1, 0) and T[1][1, 0] == (0, 1) and T[1][0, 1] == (0, 0) and 'is 00 -> 10 -> 01 -> 00' in DOC


def test_lemma_3():
    for n in range(3, 14):
        assert sum(rule30.check_lemma_3(n, rule30.all_images(n))) == 2 ** n


def test_single_flips():
    for n in range(4, 40):
        rule30.check_single_flips(n)


def test_theorem_1():
    for n in range(3, 16):
        _, closed, full = rule30.check_theorem(n, rule30.all_images(n))
        assert all(full) == (n not in (3, 5, 6)) and len(closed) == 1


def test_the_older_program(tmp_path):
    """k* = 0 at every n from 7 to 24, by the program of proofs_open_c; the first lines are computed again."""
    lines = read('out', 'g1_30.txt').splitlines()
    got = {}
    for s in lines:
        m = re.match(r'rule=30 n=(\d+) cycles=(\d+) closed_classes=1 closed_class_0: scc=\d+ size=(\d+) codes=(\d+)$', s)
        got[int(m[1])] = (int(m[2]), int(m[3]), m[4])
    assert sorted(got) == list(range(3, 25)) and {n for n, g in got.items() if g[2] != '01234567'} == {3, 5, 6} and got[24][:2] == (49, 42)
    for n in range(3, 15):
        count, closed, _ = rule30.check_theorem(n, rule30.all_images(n))
        assert (count, closed) == (got[n][0], [got[n][1]])


def test_the_words_of_the_statements():
    """What the tests of this file compute is what the document says."""
    text = ' '.join(DOC.split())
    for words in ('Let n >= 4 be neither of the form 3 * 2^k nor of the form 5 * 2^k with k >= 0. Then every closed class of the one-flip graph G1 contains a cycle whose states contain all eight codes. '
                  'So k_v = 0 for every code v, and k* = 0.',
                  'Then C = {**0**}, or C consists of an alternating state, or C = Q, or C is one of the four cycles of rotations of w.',
                  'If z is not constant, then p(z) = p(x) or p(z) = p(x)/2. If z = **0**, then x = **0** or x = **1**. If z = **1**, then 3 divides n and x is a rotation of (001)^(n/3).',
                  'The only preimage of an alternating state is this state itself.', 'or a state of Q with n >= 10, or a rotation of w. Then p(x + e_j) = n for every cell j.'):
        assert words in text or words.replace('or a state of Q', 'a state of Q') in text, words


def test_the_class():
    number = lambda g: sum(g(a, b, c) << (4 * a + 2 * b + c) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    f = lambda a, b, c: rule30.f[4 * a + 2 * b + c]
    assert [number(lambda a, b, c: f(c, b, a)), number(lambda a, b, c: 1 - f(1 - a, 1 - b, 1 - c)), number(lambda a, b, c: 1 - f(1 - c, 1 - b, 1 - a))] == [86, 135, 149]
    assert 'The same holds for rules 86, 135 and 149, the mirror image of rule 30, its complement, and the complement of the mirror image' in DOC


def test_the_orbits_of_section_5(tmp_path):
    exe = str(tmp_path / 'orbit30')
    subprocess.run(['gcc', '-O2', '-o', exe, os.path.join(HERE, 'scripts', 'orbit30.c')], check=True)
    out = read('out', 'orbit30.txt')
    assert subprocess.run([exe, '3', '5', '6', '10', '12', '20', '24'], check=True, capture_output=True, text=True).stdout in out
    got = {}
    for n, name, length, _, period, codes in re.findall(r'n = (\d+), orbit of (.+): cycle of length (\d+) after (\d+) steps, period of its states (\d+), (.+)', out):
        got.setdefault(int(n), {})[name] = (int(length), int(period), codes)
    assert sorted(got) == [3, 5, 6, 10, 12, 20, 24, 40, 48]
    full = lambda n: {name: g[0] for name, g in got[n].items() if g[2] == 'all eight codes'}
    flips = lambda n: {int(name.split('_')[1]): g for name, g in got[n].items() if name != 'e_0'}
    assert {j for j, g in flips(10).items() if g[2] == 'all eight codes' and g[0] == 15} == {0, 2, 3} and all(flips(10)[j][:2] == (5, 5) for j in (1, 4))
    spell = lambda v: '{:,}'.format(v).replace(',', ' ')
    for n in (20, 40):
        assert len(flips(n)) == 5 and {g[2] for g in flips(n).values()} == {'all eight codes'}
        lengths = sorted({g[0] for g in flips(n).values()})
        assert '| %d | - | all end on cycles of length %s or %s with all eight codes |' % (n, ', '.join(map(spell, lengths[:-1])), spell(lengths[-1])) in DOC
    for n in (12, 24):
        l = got[n]['e_0'][0]
        assert len(full(n)) == 13 and set(full(n).values()) == {l}
        assert '| %d | ends on a cycle of length %s with all eight codes | all end on cycles of length %s with all eight codes |' % (n, spell(l), spell(l)) in DOC
    l = got[48]['e_0'][0]
    lengths = [g[0] for g in flips(48).values()]
    assert len(full(48)) == 13 and sorted(lengths) == [185040] * 2 + [l] * 10
    assert '| 48 | ends on a cycle of length %s with all eight codes | ten end on cycles of this length, two on cycles of length 185 040, all with all eight codes |' % spell(l) in DOC
    longest = lambda n: max(g[0] for g in got[n].values())
    assert 23 <= longest(48) / longest(40) < 23.5 and longest(48) * (longest(48) / longest(40)) ** 4 > 10 ** 14 and 'would have more than 10^14 states' in DOC
    assert got[6]['e_0'] == (1, 1, 'the cycle {0}') and got[3]['e_0'] == (1, 1, 'the cycle {0}') and all(g[1] == 5 for g in got[5].values())


def test_the_small_rings():
    """k_v from the definitions at n = 3..8 (proofs_open_c/scripts/direct.py)."""
    got = {int(n): ([int(v) for v in k.split(',')], int(s)) for n, k, s in
           re.findall(r'^rule=30 n=(\d+) .*\n  k_v \(codes 000\.\.111\): \[([\d, ]+)\]  k\*=(\d+)', read('out', 'direct30.txt'), flags=re.M)}
    assert {n: g[1] for n, g in got.items()} == {3: 2, 4: 0, 5: 1, 6: 1, 7: 0, 8: 0}
    assert got[5][0] == [1, 0, 1, 0, 0, 1, 0, 0] and got[6][0] == [0] + [1] * 7
    assert 'k* = 2 at n = 3, and k* = 1 at n = 5 and at n = 6.' in DOC


def test_output_files():
    a = read('out', 'rule30.txt')
    assert [int(n) for n in re.findall(r'^n = (\d+): \d+ cycles, \d+ of them lack a code \(those of Lemma 2\)', a, flags=re.M)] == list(range(3, 21))
    assert [int(n) for n in re.findall(r'^one-flip graph, n = (\d+):', a, flags=re.M)] == list(range(3, 21))
    assert '(1), (2): all states, n = 3..14' in a and 'p(x + e_j) = n: n = 4..60' in a
