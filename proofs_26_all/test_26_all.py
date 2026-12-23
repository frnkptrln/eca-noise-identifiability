"""Tests for PROOF_26_all.md.  Run: python3 -m pytest proofs_26_all/test_26_all.py -q   (a few seconds, needs gcc)

The large runs are in out/ (made by run_all.sh); here the same programs run on small rings, and the files in out/ are read.
"""
import csv, os, re, subprocess, sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
import definitions26, wave26


@pytest.fixture(scope='module')
def states26(tmp_path_factory):
    exe = str(tmp_path_factory.mktemp('bin') / 'states26')
    subprocess.run(['gcc', '-O2', '-o', exe, os.path.join(HERE, 'scripts', 'states26.c')], check=True)
    return lambda mode, n: subprocess.run([exe, mode, str(n)], check=True, capture_output=True, text=True).stdout


def out(name):
    return open(os.path.join(HERE, 'out', name)).read()


def test_lemmas_1_to_3(states26):
    for n in range(3, 15):
        assert re.search(r'violations: rule 0, Lemma 1 0, Lemma 2 0, Lemma 3 0 ', states26('lemmas', n)), n


def test_lemma_2_case_of_equality():
    """Formula (3) for every x other than 0; if chi(U u) = chi(u) >= 1, every domain of u contains exactly one source of U u, the first
    one of U u in it; if also p(U u) = p(u), statement (4).  U is computed from the number of the rule."""
    seen = [0, 0]
    for n in range(3, 14):
        for bits in range(1, 2 ** n):
            u = [bits >> i & 1 for i in range(n)]
            D = wave26.domains(u)
            assert (len(D) - n) % 2 == 0, (n, bits)
            w = wave26.rotate(wave26.F(u), 1)
            E = wave26.domains(w)
            if not D or len(E) != len(D):
                continue
            sources = {s for s, _ in E}
            ones = [[(s + k) % n for k in range(l) if w[(s + k) % n]] for s, l in D]
            assert all(o and [c for c in o if c in sources] == o[:1] for o in ones), (n, bits)
            seen[0] += 1
            if sum(l == 1 for _, l in E) != sum(l == 1 for _, l in D):
                continue
            for i in range(len(D)):
                s, l = D[(i + 1) % len(D)]
                if D[i][1] == 1 and not w[s]:                    # D_i short, the source after it killed
                    assert l > 1 and ones[(i + 1) % len(D)] == [(s + l - 1) % n], (n, bits)
                    seen[1] += 1
    assert min(seen) > 1000


def test_theorem_4(states26):
    for n in range(3, 18):
        assert 'violations of Theorem 4: 0;' in states26('cycles', n), n


def test_lemma_8(states26):
    for n in range(3, 18):
        assert 'agreement: yes' in states26('edges', n), n


def test_proposition_5():
    done, bad = wave26.check(400, 40)
    assert done > 150 and bad == []


def test_lemma_7():
    for n in range(3, 20000):
        assert wave26.in_W(n) == bool(wave26.admissible(n)), n
    for k in range(2, 60):
        assert wave26.in_W(2 ** k) == (k % 2 == 1)
    fermat = [2 ** 2 ** e + 1 for e in range(4)]
    for n in range(4, 60000, 2):
        assert wave26.in_W(n) == any((n - 2) % (f * (f - 1)) == 0 for f in fermat), n


def test_theorem_6_from_the_definitions():
    for n in range(3, 10):
        k = definitions26.indices(n)[2]
        assert max(k) == wave26.kstar(n), n
        assert n == 4 or k == definitions26.expected(n), n


def test_theorem_6_against_the_study():
    path = os.path.join(HERE, '..', 'data', 'ring_size', 'mechanisms.csv')
    old = {int(r['n']): int(r['kstar']) for r in csv.DictReader(open(path)) if r['rule'] == '26'}
    assert sorted(old) == list(range(8, 23))
    assert old == {n: wave26.kstar(n) for n in old}


def test_output_files():
    ns = lambda text: [int(m) for m in re.findall(r'n= *(\d+)', text)]
    a = out('lemmas.txt')
    assert ns(a) == list(range(3, 25)) and a.count('violations: rule 0, Lemma 1 0, Lemma 2 0, Lemma 3 0 ') == 22
    a = out('cycles.txt')
    assert ns(a) == list(range(3, 31)) and a.count('violations of Theorem 4: 0;') == 28
    a = out('edges.txt')
    assert ns(a) == list(range(3, 31)) and a.count('agreement: yes') == 28
    a = out('waves.txt')
    assert 'failures: []' in a and 'differences: []' in a and a.count('exceptions: []') == 2
    a = out('definitions.txt')
    assert a.count('Theorem 6: agrees') == 13 and 'DISAGREES' not in a


def test_document_quotes_the_witnesses():
    text = open(os.path.join(HERE, 'PROOF_26_all.md')).read()
    for n, a, p in ((31, 1, 1), (37, 2, 1), (42, 1, 2)):
        assert 'n = %d, a = %d, p = %d:  %s\n' % (n, a, p, ''.join(map(str, wave26.wave(n, a, p)))) in text
    listed = re.search(r'The n <= 130 in W that are not 2 mod 3 are ([\d, ]+)\.', text).group(1)
    assert [int(v) for v in listed.split(',')] == [n for n in range(3, 131) if wave26.in_W(n) and n % 3 != 2]
