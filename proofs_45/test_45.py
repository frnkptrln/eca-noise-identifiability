"""Tests for PROOF_45.md.  Run: python3 -m pytest proofs_45/test_45.py -q   (about 10 s, needs gcc)

The larger runs are in out/ (made by run_all.sh); here the same programs run on smaller rings, the tables and the displayed words of the document are
read from it and compared with the rule, and the theorem is compared with older data of the repository.
"""
import csv, itertools, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
import rule45
from rule45 import F, bits, codes, image_of_block, period, word


def read(*path):
    with open(os.path.join(HERE, *path), encoding='utf-8') as fh:
        return fh.read()


DOC = read('PROOF_45.md')


def test_one_step():
    for n in range(3, 12):
        rule45.check_one_step(n)
    for a in range(1, 5):                                                           # the text of (2)
        assert image_of_block(a, 1)[:a] == (1,) + (0,) * (a - 1)
    assert '1^a -> 1 0^(a-1),      0 -> 1,      00 -> 00,      0^b -> 0 1^(b-2) 0  (b >= 3)' in DOC


def test_the_words_in_the_proof_of_lemma_2():
    """Every "word -> word" in Section 2 is the image of a block, and the sentences "a block ... becomes ..." agree with it."""
    part = DOC[DOC.index('## 2. '):DOC.index('## 3. ')]
    arrows = re.findall(r'\b(1[01]+) -> ([01]+)', part)
    assert len(arrows) == 11
    for w, y in arrows + re.findall(r'(?:block|and a block) (1[01]*0) becomes ([01]+)', part):
        a = w.index('0')
        assert image_of_block(a, len(w) - a) == word(y), (w, y)
    kinds = {w for w, _ in arrows}
    assert kinds == {'1' * a + '0' * b for a in (1, 2, 3) for b in (1, 2) if (a, b) in ((1, 2), (1, 1), (2, 1), (3, 1))} | {
        '1' * a + '0' * b for a in (1, 2) for b in range(1, 5) if (a, b) != (1, 1)}
    # which images begin or end as the proof says
    ends = lambda s: {w for w, y in arrows if y.endswith(s)}
    begins = lambda s: {w for w, y in arrows if y.startswith(s)}
    assert {w for w in ('100', '10', '110', '1110') if w in begins('100')} == {'100', '1110'}
    assert {w for w in ('100', '10', '110', '1110') if w in ends('0')} == {'100'}
    seven = {'100', '1000', '10000', '110', '1100', '11000', '110000'}
    assert seven & ends('010') == {'1000', '11000'} and seven & begins('101') == {'110', '10000', '1000'} and seven & ends('1') == {'110'}
    assert seven & ends('0110') == {'10000', '110000'}


def test_lemma_2():
    for n in range(3, 15):
        rule45.check_lemma_2(n, rule45.all_images(n))
    assert rule45.check_lemma_2_for_all_n() == [s.strip() for s in read('out', 'rule45.txt').splitlines() if s.startswith('  code')]


def test_the_table_of_T():
    rows = re.findall(r'^\| T_([01]) \| ([01]{2}) \| ([01]{2}) \| ([01]{2}) \| ([01]{2}) \|$', DOC, flags=re.M)
    assert len(rows) == 2
    T = {int(r[0]): dict(zip(('00', '01', '10', '11'), r[1:])) for r in rows}
    for y in (0, 1):
        for a, b in itertools.product((0, 1), repeat=2):
            c, d = T[y]['%d%d' % (a, b)]
            assert int(d) == a and rule45.f[4 * int(c) + 2 * a + b] == y                 # f(x_(i-1), x_i, x_(i+1)) = z_i
    pairs = ('00', '01', '10', '11')

    def after(*word_of_z):                                                          # T_(z_1) T_(z_2) ..., the last one first
        out = []
        for s in pairs:
            for y in reversed(word_of_z):
                s = T[y][s]
            out.append(s)
        return ', '.join(out)
    assert 'T_1 T_0 sends 00, 01, 10, 11 to %s' % after(1, 0) in DOC
    assert 'Phi = T_0 T_0 T_1 sends 00, 01, 10, 11 to %s' % after(0, 0, 1) in DOC
    assert 'Phi = T_0 T_1 T_1 sends them to %s' % after(0, 1, 1) in DOC


def test_lemma_3():
    for n in range(3, 13):
        assert rule45.check_lemma_3(n, rule45.all_images(n)) == (0 if n % 2 else 2 ** (n // 2))
    for n in range(6, 40, 3):
        rule45.check_period_3(n)


def test_when_the_period_is_halved():
    """Section 5: p(F x) = p(x)/2 iff p(x) is even and x vanishes on one parity class and is antisymmetric under half the period on the other."""
    for n in range(4, 15):
        for x in range(1 << n):
            w = bits(x, n)
            p = period(w)
            special = p % 2 == 0 and any(not any(w[c::2]) and all(w[i] != w[(i + p // 2) % n] for i in range(1 - c, n, 2)) for c in (0, 1))
            assert (2 * period(F(w)) == p) == special, (n, w)


def test_theorem_1():
    for n in range(4, 13):
        _, _, full = rule45.check_theorem(n, rule45.all_images(n))
        assert all(full) == (n not in (4, 8))


def test_theorem_1_against_older_data():
    for n in [n for n in range(8, 31) if n != 29]:
        with open(os.path.join(HERE, '..', 'proofs_open_c', 'out', 'g1', 'g1_45_%d.txt' % n), encoding='utf-8') as fh:
            closed = re.findall(r'closed_class_\d+: scc=\d+ size=(\d+) codes=(\d+)', fh.read())
        assert len(closed) == 1 and closed[0][1] == ('07' if n == 8 else '01234567'), n
        if n in (24, 30):
            assert closed[0][0] == {24: '4409', 30: '23525'}[n]
    with open(os.path.join(HERE, '..', 'data', 'ring_size', 'mechanisms.csv'), encoding='utf-8') as fh:
        k = {int(r['n']): int(r['kstar']) for r in csv.DictReader(fh) if r['rule'] == '45' and r['kstar']}
    assert set(k) >= set(range(8, 21)) and all(v == (1 if n == 8 else 0) for n, v in k.items())


def test_which_cycles_are_selected():
    """Section 7: at which n from 4 to 30 the closed class is not the set of all cycles (n = 29 from the verification)."""
    listed = re.search(r'For n = ([\d, ]+) and (\d+) it is not all cycles \(for example 4409 of 4411 at n = 24 and 23525 of 23528 at n = 30\)', DOC)
    listed = {int(v) for v in listed[1].split(',')} | {int(listed[2])}
    sizes = {}
    for n in range(4, 8):
        count, closed, _ = rule45.check_theorem(n, rule45.all_images(n))
        sizes[n] = (sum(closed), count)
    for n in [n for n in range(8, 31) if n != 29]:
        with open(os.path.join(HERE, '..', 'proofs_open_c', 'out', 'g1', 'g1_45_%d.txt' % n), encoding='utf-8') as fh:
            text = fh.read()
        sizes[n] = (int(re.search(r'^closed_class_0: scc=\d+ size=(\d+)', text, flags=re.M)[1]), int(re.search(r'^cycles=(\d+)', text, flags=re.M)[1]))
    assert {n for n, (a, b) in sizes.items() if a != b} == listed and sizes[24] == (4409, 4411) and sizes[30] == (23525, 23528)


def test_the_words_of_the_statements():
    """What the tests of this file compute is what the document says."""
    for words in ('(a) If n is not a power of two, every closed class of the one-flip graph G1 contains a cycle whose states contain all eight codes. So k_v = 0 for every code v, and k* = 0.',
                  'or the cycle {**0**, **1**} is the only noise-selected cycle; then k_000 = k_111 = 0, k_v = 1 for the six other codes, and k* = 1',
                  'The second case can only occur if the orbit of e_0 and that of **1** + e_0 both end on {**0**, **1**}.',
                  'Then C = {**0**, **1**}, or 3 divides n and C consists of a state of A or is B.',
                  '(a) p(F x) = p(x) or p(F x) = p(x)/2, for every state x.', 'A state of A or B has exactly one preimage, namely the one on its cycle.',
                  'Then p(x + e_0) = n.'):
        assert words in DOC, words
    assert ('p(F x) = p(x)/2 holds iff p(x) is even, x vanishes on all cells of one parity and x_(i+p(x)/2) = 1 + x_i on the cells of the other '
            '(for p(x) = 2 these are the two alternating states)') in ' '.join(DOC.split())


def test_the_class():
    number = lambda g: sum(g(a, b, c) << (4 * a + 2 * b + c) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    f = lambda a, b, c: rule45.f[4 * a + 2 * b + c]
    assert [number(lambda a, b, c: f(c, b, a)), number(lambda a, b, c: 1 - f(1 - a, 1 - b, 1 - c)), number(lambda a, b, c: 1 - f(1 - c, 1 - b, 1 - a))] == [101, 75, 89]
    assert 'The same holds for rules 101, 75 and 89, the mirror image of rule 45, its complement, and the complement of the mirror image' in DOC
    assert number(lambda a, b, c: 1 - (154 >> (4 * c + 2 * b + a) & 1)) == 45       # the mirror image of rule 154, then the complement


def test_the_orbits_of_section_5(tmp_path):
    exe = str(tmp_path / 'orbit45')
    subprocess.run(['gcc', '-O2', '-o', exe, os.path.join(HERE, 'scripts', 'orbit45.c')], check=True)
    out = read('out', 'orbit45.txt')
    assert subprocess.run([exe, '4', '8', '16'], check=True, capture_output=True, text=True).stdout in out
    got = {(int(n), s): (int(l), int(t), int(p)) for n, s, l, t, p in
           re.findall(r'n = (\d+), orbit of (e_0|1 \+ e_0): cycle of length (\d+) after (\d+) steps, period of its states (\d+)', out)}
    table = DOC[DOC.index('| n | orbit of e_0'):DOC.index('For n = 64')]
    clean = table.replace('**', '')
    assert got[4, 'e_0'][2] == got[4, '1 + e_0'][2] == 1 and '| 4 | ends on {0, 1} | ends on {0, 1} | 1:' in clean
    assert '| 8 | ends on {0, 1} after %d steps | ends on {0, 1} after %d steps | 1' % (got[8, 'e_0'][1], got[8, '1 + e_0'][1]) in clean and got[8, 'e_0'][2] == 1
    for n in (16, 32):
        a, b = got[n, 'e_0'], got[n, '1 + e_0']
        spell = lambda v: '{:,}'.format(v).replace(',', ' ')
        text, line = {16: ('the same cycle after %s steps', 'the two cycles are the same'),
                      32: ('reaches this cycle, moved by one cell, after %s steps', 'the second cycle is the first one moved by 1 cell, and not the same')}[n]
        assert '| %d | reaches a cycle of length %s after %s steps | %s | 0 |' % (n, spell(a[0]), spell(a[1]), text % spell(b[1])) in clean
        assert 'n = %d, %s\n' % (n, line) in out
        assert a[2] == b[2] == n and a[0] == b[0]
    assert all(10 ** 7 < got[n, s][0] + got[n, s][1] < 2 * 10 ** 8 for n in (32, 36) for s in ('e_0', '1 + e_0'))


def test_n_64():
    """Section 5: the link in the orbit of 1 + e_0 at n = 64, from the recorded states; the recomputation of all stretches is in out/n64/verify.txt."""
    G = lambda x: ((x << 1 | x >> 63) ^ (x | ~(x >> 1 | x << 63))) & (2 ** 64 - 1)
    for _ in range(2000):                                                           # formula (1) on 64 cells, against the rule
        x = int.from_bytes(os.urandom(8), 'little')
        w = bits(x, 64)
        assert bits(G(x), 64) == F(w)
    states = {}
    link = None
    for line in read('out', 'n64', 'log.txt').splitlines():
        p = line.split()
        if p[0] == 's' and p[1] == '1':
            assert int(p[2], 16) == 2 ** 64 - 2                                     # 1 + e_0
        if p[0] == 'm' and p[1] == '1':
            states.setdefault('list', []).append((int(p[2]), int(p[3], 16)))
        if p[0] == 'l' and p[1] == '1':
            link = (int(p[2]), int(p[3], 16), int(p[4]), int(p[5]))
    marks = states['list']
    s, x, k2, i2 = link
    assert k2 == 1 and len(marks) == 2620 and (s, marks[i2][0]) == (5720088039685, 113385433744)
    z1, z2 = G(x), G(marks[i2][1])
    rot = [j for j in range(64) if ((z2 << j | z2 >> (64 - j)) & (2 ** 64 - 1)) == z1]
    assert rot == [26] and z2 not in (0, 2 ** 64 - 1)
    v = read('out', 'n64', 'verify.txt')
    assert 'segments: 0 wrong of 2621.' in v and 'VERIFIED: F^5720088039686(x0) is the rotation by 26 cells of F^113385433745(x0), and not constant' in v
    assert 'F^(5 720 088 039 686)(**1** + e_0) is a rotation of F^(113 385 433 745)(**1** + e_0)' in ' '.join(DOC.split())
    assert '| 64 | not decided; followed for 5.7 * 10^12 steps | becomes periodic up to rotation and is never constant (see below) | 0 |' in DOC


def test_the_third_run_at_n_64():
    """Section 5: the third run at n = 64 (23 December 2026, scripts/verify64r.c).  The record out/n64/record3.txt has one line "ok" for each of the 2621 stretches of the orbit of 1 + e_0, with the steps and the end
    state that out/n64/log.txt has for it; the output says that all of them were computed in one start; and the map, the loop of a stretch and the comparison are the same lines in verify64r.c and verify64.c.
    The record shows which stretches were finished, not that they were computed: its lines hold nothing that is not in the log."""
    pts, link = [], None
    for line in read('out', 'n64', 'log.txt').splitlines():
        p = line.split()
        if p[0] == 's' and p[1] == '1':
            pts.append((0, int(p[2], 16)))
        if p[0] == 'm' and p[1] == '1' and (int(p[2]), int(p[3], 16)) != pts[-1]:
            pts.append((int(p[2]), int(p[3], 16)))
        if p[0] == 'l' and p[1] == '1':
            link = (int(p[2]), int(p[3], 16))
    pts.append(link)
    assert len(pts) == 2622 and all(a[0] < b[0] for a, b in zip(pts, pts[1:]))
    rec = [line.split() for line in read('out', 'n64', 'record3.txt').splitlines()]
    assert len(rec) == 2621 and all(len(r) == 5 and r[0] == 'ok' for r in rec)
    assert sorted(int(r[1]) for r in rec) == list(range(2621))                      # every stretch once
    for r in rec:
        q = int(r[1])
        assert (int(r[2]), int(r[3]), int(r[4], 16)) == (pts[q][0], pts[q + 1][0], pts[q + 1][1])
    v = read('out', 'n64', 'verify.txt')
    run3 = v[v.index('# Run 3'):]
    assert 'WRONG' not in v
    assert '\nsegments: 0 wrong of 2621 (2621 computed in this start, 0 in earlier starts, by the record). Link:' in run3
    assert '\nVERIFIED: F^5720088039686(x0) is the rotation by 26 cells of F^113385433745(x0), and not constant' in run3
    old, new = read('scripts', 'verify64.c'), read('scripts', 'verify64r.c')
    for piece in ('static inline u G(u x){ return (x<<1|x>>63)^(x|~(x>>1|x<<63)); }\n',
                  '    u x=X[q],n=S[q+1]-S[q]; for(u t=0;t<n;t++){ x=G(x); }\n',
                  'if(x!=X[q+1]){ bad++; printf("WRONG segment %ld: step %llu to %llu\\n",q,(unsigned long long)S[q],(unsigned long long)S[q+1]); } done++; stepsdone+=n;',
                  'if(G(r)!=slow(r)){ printf("formula wrong\\n"); return 1; }'):
        assert old.count(piece) == 1 and new.count(piece) == 1
    assert 'in one start of `scripts/verify64r.c`' in DOC and 'Again no stretch differs' in DOC


def test_output_files():
    a = read('out', 'rule45.txt')
    assert [int(n) for n in re.findall(r'^n = (\d+): \d+ cycles, \d+ of them lack a code \(those of Lemma 2\)', a, flags=re.M)] == list(range(3, 19))
    assert [int(n) for n in re.findall(r'^one-flip graph, n = (\d+):', a, flags=re.M)] == list(range(4, 15))
    assert '(1), (2): all states, n = 3..14' in a and 'n = 6, 9, ..., 60' in a
