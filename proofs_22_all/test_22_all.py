"""Tests for PROOF_22_all.md.  Run: python3 -m pytest proofs_22_all/test_22_all.py -q   (about 10 s, needs gcc)

The larger runs are in out/ (made by run_all.sh).  Here the statements of the document are tested again on small
rings with code that does not use the programs of scripts/ (a plain implementation of the definitions), the
programs are run on small inputs and compared with it, the search of Theorem 5 is repeated with a second method for
the strongly connected components, and the stored outputs are compared with the theorems and with older data of the
repository.
"""
import itertools, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
import poor_sft, check_preimages, check_restriction

OUT = os.path.join(HERE, 'out')
REPO = os.path.join(HERE, '..')
NAMES = ['000', '001', '010', '011', '100', '101', '110', '111']
TYPES = {'U2': ['01'], 'U4': ['0011'], 'U7': ['0001011'], "U7'": ['0001101'], 'U8a': ['00000011', '00001001', '00111111'],
         'U8b': ['00000101', '00011011'], 'U10': ['0000001001', '0000111111'], 'U11': ['00001001111'], "U11'": ['00001111001']}
LACK = {'U2': {'000', '001', '011', '100', '110', '111'}, 'U4': {'000', '010', '101', '111'}, 'U7': {'111'}, "U7'": {'111'},
        'U8a': {'101'}, 'U8b': {'111'}, 'U10': {'101'}, 'U11': {'101'}, "U11'": {'101'}}


# ---------- a plain implementation of the definitions (tuples of bits)

def F(x):
    n = len(x)
    return tuple(1 if x[i - 1] + x[i] + x[(i + 1) % n] == 1 else 0 for i in range(n))


def codes(x):
    n = len(x)
    return {NAMES[4 * x[i - 1] + 2 * x[i] + x[(i + 1) % n]] for i in range(n)}


def cycle_of(x):
    """the cycle on which the orbit of x ends, as a frozenset of states"""
    seen = {}
    while x not in seen:
        seen[x] = len(seen); x = F(x)
    cyc, y = [x], F(x)
    while y != x:
        cyc.append(y); y = F(y)
    return frozenset(cyc)


def e(n, j=0):
    return tuple(1 if i == j % n else 0 for i in range(n))


def family(n):
    p2 = lambda k: k >= 1 and k & (k - 1) == 0
    return (p2(n) and n >= 4) or (p2(n + 1) and n >= 3) or (p2(n + 2) and n >= 6)


def necklace(s):
    return min(s[i:] + s[:i] for i in range(len(s)))


def type_of(cyc):
    """the type of a cycle (a set of states), or None"""
    x = next(iter(cyc))
    w = ''.join(map(str, x))
    for name, words in TYPES.items():
        for u in words:
            if len(w) % len(u) == 0 and necklace(w) == necklace(u * (len(w) // len(u))):
                return name
    return None


def graph(n):
    """all cycles and the one-flip graph, from Lemma lem:edge, by enumeration of all states"""
    end = {}
    for x in itertools.product((0, 1), repeat=n):
        end[x] = cycle_of(x) if x not in end else end[x]
    cycles = set(end.values())
    edges = set()
    for C in cycles:
        for y in C:
            for j in range(n):
                z = list(y); z[j] ^= 1
                D = end[tuple(z)]
                if D != C:
                    edges.add((C, D))
    return cycles, edges


def reach(start, edges, backwards=False):
    seen, todo = {start}, [start]
    while todo:
        v = todo.pop()
        for a, b in edges:
            if backwards and b == v and a not in seen:
                seen.add(a); todo.append(a)
            if not backwards and a == v and b not in seen:
                seen.add(b); todo.append(b)
    return seen


SMALL = {n: graph(n) for n in range(3, 15)}


# ---------- Theorem 1, Lemma 3, Lemma 4

def test_theorem_1_on_small_rings():
    for q in range(1, 13):
        N = 4 * q
        y, x1, x2 = e(N), e(N - 1), (e(N - 2) if q >= 2 else None)
        for t in range(150):
            assert tuple(x1[i % (N - 1)] for i in range(-(2 * q - 1), 2 * q)) == tuple(y[i % N] for i in range(-(2 * q - 1), 2 * q))
            assert y[(2 * q) % N] == 0
            if q >= 2:
                assert tuple(x2[i % (N - 2)] for i in range(-(2 * q - 2), 2 * q - 1)) == tuple(y[i % N] for i in range(-(2 * q - 2), 2 * q - 1))
                assert x2[2 * q - 1] == 0
                x2 = F(x2)
            y, x1 = F(y), F(x1)


def test_seed_returns_iff_family_small():
    for n in range(3, 60):
        zero = frozenset([(0,) * n])
        ret = cycle_of(e(n)) == zero
        if n % 4 != 1:
            assert ret == family(n)
        if not ret:                                  # Lemma 4: the cycle of the seed is rich
            assert set().union(*(codes(s) for s in cycle_of(e(n)))) == set(NAMES)


def test_theorem_1_against_stored_seed_table():
    rows = [l.split() for l in open(os.path.join(OUT, 'seed22_3_320.txt')) if not l.startswith('#')]
    assert [int(r[0]) for r in rows] == list(range(3, 321))
    for r in rows:
        n, ret, t = int(r[0]), int(r[1]), int(r[2])
        if n % 4 != 1 and ret != -1:
            assert (ret == 1) == family(n)
            if ret == 1:
                assert t == 2 * ((n + 2) // 4)
        if ret == 0:
            assert r[4] == '01234567'
    assert [int(r[0]) for r in rows if r[1] == '1' and int(r[0]) % 4 == 1] == [5, 61, 121, 125, 241, 253]


def test_script_check_restriction_functions():
    assert check_restriction.step(1, 5) == 0b10011
    assert check_restriction.seed_cycle(12, 1000)[:2] == (2, 4)


# ---------- Theorem 5 and its uses

def test_types_table():
    for name, words in TYPES.items():
        p = len(words[0])
        k = 1
        while k * p < 12:
            k += 1
        x = tuple(int(ch) for ch in words[0] * k)
        cyc = cycle_of(x)
        assert x in cyc
        assert {necklace(''.join(map(str, s))) for s in cyc} == {necklace(u * k) for u in words}
        have = set().union(*(codes(s) for s in cyc))
        assert set(NAMES) - have == LACK[name]
        flips = set()
        for s in cyc:
            for j in range(len(s)):
                z = list(s); z[j] ^= 1
                flips |= codes(tuple(z))
        assert LACK[name] <= flips                                           # Theorem 6
        # Proposition 7(b): in every state two ones are at distance 1, 2 or 3; and on a ring whose number of cells is
        # a multiple of 4 no state has all its ones in one residue class mod 4
        for s in cyc:
            ones = [i for i in range(len(s)) if s[i]]
            assert min(min((a - b) % len(s), (b - a) % len(s)) for a in ones for b in ones if a != b) <= 3
        n4 = p
        while n4 % 4 or n4 < 12:
            n4 += p
        cyc4 = cycle_of(tuple(int(ch) for ch in words[0] * (n4 // p)))
        assert all(len({i % 4 for i in range(n4) if s[i]}) > 1 for s in cyc4)
        if name in ('U7', "U7'", 'U11', "U11'"):                             # Lemma 4
            n = len(x)
            assert not any(tuple(s[(a - i) % n] for i in range(n)) == s for s in cyc for a in range(n))


def test_theorem_5_on_small_rings():
    for n, (cycles, edges) in SMALL.items():
        zero = frozenset([(0,) * n])
        for C in cycles:
            if C == zero:
                continue
            have = set().union(*(codes(s) for s in C))
            ty = type_of(C)
            if have != set(NAMES):
                assert ty is not None and set(NAMES) - have == LACK[ty]
            else:
                assert ty is None
        present = {type_of(C) for C in cycles} - {None}
        assert present == {name for name, words in TYPES.items() if n % len(words[0]) == 0}


def kosaraju(succ, nodes):
    order, seen = [], set()
    for r in nodes:
        if r in seen:
            continue
        seen.add(r); stack = [(r, iter(succ.get(r, ())))]
        while stack:
            v, it = stack[-1]
            for w in it:
                if w not in seen:
                    seen.add(w); stack.append((w, iter(succ.get(w, ())))); break
            else:
                order.append(v); stack.pop()
    pred = {}
    for v, ws in succ.items():
        for w in ws:
            pred.setdefault(w, []).append(v)
    comps, seen = [], set()
    for r in reversed(order):
        if r in seen:
            continue
        comp, todo = {r}, [r]; seen.add(r)
        while todo:
            v = todo.pop()
            for w in pred.get(v, ()):
                if w not in seen:
                    seen.add(w); comp.add(w); todo.append(w)
        comps.append(frozenset(comp))
    return comps


def sft(code, depth):
    prev = None
    for d in range(1, depth + 1):
        m, words = poor_sft.allowed_words(code, d, prev); prev = words
    return m, words


def test_search_of_theorem_5():
    expected = {'000': (2, 19, ['01', '0011']),
                '111': (7, 337, ['0', '01', '011', '0011', '000101', '0001011', '0001101', '00000101', '00011011', '000001010101', '000110101011']),
                '101': (14, 12285, None)}
    brute = {}
    for line in open(os.path.join(OUT, 'sft_brute.txt')):
        f = dict(t.split('=') for t in line.split())
        brute[f['code']] = (int(f['d']), int(f['allowed']), int(f['sum']), int(f['xor']))
    for code, (depth, count, units) in expected.items():
        # one depth less: not all components are circuits
        m0, w0 = sft(code, depth - 1) if depth > 1 else (None, None)
        if w0 is not None:
            assert not all(edges == len(comp) for comp, edges, _ in poor_sft.components(m0, w0))
        m, words = sft(code, depth)
        assert len(words) == count
        x = 0
        for w in words:
            x ^= w
        assert brute[code] == (depth, count, sum(words), x)                 # every word of length m tested by itself (sft_brute.c)
        if m <= 17:                                                          # and again here, in Python
            assert words == [u for u in range(1 << m) if poor_sft.pyramid_ok(u, m, code)]
        comps = poor_sft.components(m, words)
        assert all(edges == len(comp) for comp, edges, _ in comps)
        # the components again, by another algorithm
        mask = (1 << (m - 1)) - 1
        succ = {}
        for w in words:
            succ.setdefault(w >> 1, []).append(w & mask)
        nodes = set(succ) | {v for vs in succ.values() for v in vs}
        ks = [c for c in kosaraju(succ, nodes) if sum(1 for v in c for w in succ.get(v, ()) if w in c) > 0]
        assert {frozenset(comp) for comp, _, _ in comps} == set(ks)
        got = sorted((poor_sft.circuit_word(comp, s, m) for comp, _, s in comps), key=lambda s: (len(s), s))
        if units is not None:
            assert got == units
        # the words whose repetitions are periodic are 0 and the words of the types that lack the code
        periodic = {u for u in got if poor_sft.fate(u, code).startswith('periodic')}
        want = {'0'} | {u for name, ws in TYPES.items() if code in LACK[name] for u in ws}
        assert periodic == want - ({'0'} if code == '000' else set())
        assert all('no state contains the code' in poor_sft.fate(u, code) for u in periodic)


def test_pyramid_against_the_rule():
    # a window of length 2d + 3 of a state determines three consecutive cells of its d-th image
    n, d = 13, 3
    for x in list(itertools.product((0, 1), repeat=n))[::37]:
        rows = [x]
        for _ in range(d):
            rows.append(F(rows[-1]))
        for v in ('000', '101', '111'):
            for i in range(n):
                window = [x[(i + k) % n] for k in range(-(d + 1), d + 2)]
                u = int(''.join(map(str, window)), 2)
                bad = any(tuple(int(ch) for ch in v) == tuple(rows[t][(i + k) % n] for k in (j - 1, j, j + 1))
                          for t in range(d + 1) for j in range(-(d - t), d - t + 1))
                assert poor_sft.pyramid_ok(u, 2 * d + 3, v) == (not bad)


def test_lemma_I():
    for name in ('U2', 'U4', 'U7', "U7'"):
        q = TYPES[name][0]
        assert check_preimages.periodic_preimages(q) == [(len(q), len(q))]
        for k in (1, 2):
            n = k * len(q)
            if 3 <= n <= 14:
                target = tuple(int(ch) for ch in q * k)
                pre = [x for x in itertools.product((0, 1), repeat=n) if F(x) == target]
                assert len(pre) == 1 and cycle_of(pre[0]) == cycle_of(target)
    assert check_preimages.periodic_preimages('00000011') != [(8, 8)]


def test_lemma_II():
    # the stored result, and the program on small inputs
    lines = [dict(t.split('=') for t in l.split()) for l in open(os.path.join(OUT, 'depth22.txt'))]
    got = {(d['word'], int(d['D'])): int(d['violations']) for d in lines}
    assert got[('00001001111', 10)] == 0 and got[('00001001111', 9)] > 0
    assert got[('0001011', 0)] == 0 and got[('00000101', 1)] > 0 and got[('00000101', 2)] == 0 and got[('00011011', 2)] == 0
    with tempfile.TemporaryDirectory() as tmp:
        exe = os.path.join(tmp, 'depth22')
        subprocess.run(['gcc', '-O3', '-o', exe, os.path.join(HERE, 'scripts', 'depth22.c')], check=True)
        for word, D in (('0001011', 0), ('00000101', 1), ('00000101', 2), ('00011011', 2), ('00001001111', 3)):
            out = subprocess.run([exe, word, str(D)], check=True, capture_output=True, text=True).stdout
            d = dict(t.split('=') for t in out.split())
            if (word, D) in got:
                assert int(d['violations']) == got[(word, D)]
            # the same question on small rings with the plain implementation: is there a state w with
            # F^(D+1)(w) on the cycle of the word and F^D(w) not on it
            deeper = False
            for k in (1, 2):
                n = k * len(word)
                if n > 16:
                    continue
                cyc = set()
                x = tuple(int(ch) for ch in word * k)
                for r in range(n):
                    y = x[r:] + x[:r]
                    while y not in cyc:
                        cyc.add(y); y = F(y)
                for w in itertools.product((0, 1), repeat=n):
                    y = w
                    for _ in range(D):
                        y = F(y)
                    if y not in cyc and F(y) in cyc:
                        deeper = True
            if int(d['violations']) == 0:
                assert not deeper
            elif len(word) * 2 <= 16:
                assert deeper
    # the enumeration on small rings: at most 10 steps for U11, exactly 10 on 33 cells
    rows = [l.split() for l in open(os.path.join(OUT, 'basin_depth.txt')) if l.startswith('U11 ')]
    assert [r[1] for r in rows] == ['11', '22', '33', '44', '55'] and all(r[-1] == 'True' and int(r[4]) <= 10 for r in rows)
    assert [int(r[4]) for r in rows if r[1] == '33'] == [10]
    # the eleven flips, on 44 cells: after 10 steps the state is not of type U11 or U11'
    s0 = tuple(int(ch) for ch in '00001001111' * 4)
    a = s0
    for _ in range(10):
        a = F(a)
    u11 = {necklace('00001001111' * 4), necklace('00001111001' * 4)}
    for j in range(11):
        z = list(s0); z[j] ^= 1
        b = tuple(z)
        for _ in range(10):
            b = F(b)
        assert b != a and necklace(''.join(map(str, b))) not in u11
        assert all(min((i - j) % 44, (j - i) % 44) <= 10 for i in range(44) if a[i] != b[i])


# ---------- Proposition 7, Theorems 6, 8, 9 on small rings

def test_proposition_7():
    for n in range(6, 41, 2):
        h = n // 2
        x = tuple(1 if (i % 2 == 0 and i != 0) else 0 for i in range(n))
        for _ in range(h - 2):
            x = F(x)
        s = e(n)
        for _ in range(h):
            s = F(s)
        if n % 4 == 2:
            assert x == s
        else:
            a, b = s, e(n, h)
            for _ in range(40):
                assert x == tuple(u ^ v for u, v in zip(a, b))
                x, a, b = F(x), F(a), F(b)
            if n & (n - 1) == 0:
                assert cycle_of(x) == frozenset([(0,) * n])


def test_theorems_on_small_graphs():
    for n, (cycles, edges) in SMALL.items():
        zero = frozenset([(0,) * n])
        back = reach(zero, edges, backwards=True)
        assert back == cycles                                                # R(n)
        K = reach(zero, edges)
        ret = cycle_of(e(n)) == zero
        assert (K == {zero}) == ret                                          # 22.1, Theorem 9
        have = set().union(*(codes(s) for C in K for s in C))
        if n >= 9 and not ret:
            assert have == set(NAMES)                                        # Theorem 9(ii); Theorem 8 where it applies
        # Theorem 8(a) for every closed set of cycles: K is the only closed class here
        for C in cycles:
            if type_of(C) == 'U2':                                           # Proposition 7(c)
                assert any(a == C and (b == zero or type_of(b) is None) for a, b in edges)


def test_lemma_I_on_small_graphs():
    isolated = ('U2', 'U4', 'U7', "U7'")
    for n, (cycles, edges) in SMALL.items():
        for a, b in edges:
            if type_of(b) in isolated:
                # an edge into such a cycle comes only from a periodic state at Hamming distance 1
                assert any(sum(u != v for u, v in zip(x, y)) == 1 for x in a for y in b)
            if type_of(a) in ('U4', 'U7', "U7'") and n != 14:
                assert type_of(b) not in isolated              # the claim in the proof of Theorem 8
        # no state outside such a cycle is mapped into it
        for C in cycles:
            if type_of(C) in isolated:
                for x in itertools.product((0, 1), repeat=n):
                    assert (F(x) in C) == (x in C)


def test_g1neck22_against_the_plain_implementation():
    with tempfile.TemporaryDirectory() as tmp:
        exe = os.path.join(tmp, 'g1neck22')
        subprocess.run(['gcc', '-O3', '-o', exe, os.path.join(HERE, 'scripts', 'g1neck22.c')], check=True)
        for n, (cycles, edges) in SMALL.items():
            out = subprocess.run([exe, str(n)], check=True, capture_output=True, text=True).stdout
            kv = dict(l.split('=', 1) for l in out.split())
            zero = frozenset([(0,) * n])
            K = reach(zero, edges)
            assert int(kv['cycles']) == len(cycles)
            assert int(kv['periodic_states']) == sum(len(C) for C in cycles)
            assert kv['R'] == '1'
            assert int(kv['K_cycles']) == len(K)
            dist = {zero: 0}; frontier = [zero]
            while frontier:
                nxt = []
                for v in frontier:
                    for a, b in edges:
                        if b == v and a not in dist:
                            dist[a] = dist[v] + 1; nxt.append(a)
                frontier = nxt
            assert int(kv['max_distance_to_zero']) == max(dist.values())
            have = set().union(*(codes(s) for C in K for s in C))
            assert kv['codes_on_K'] == ''.join(str(i) for i, v in enumerate(NAMES) if v in have)


# ---------- the stored outputs

def keyvals(path):
    return dict(l.strip().split('=', 1) for l in open(path) if '=' in l)


def test_stored_graphs():
    for n in range(3, 40):
        kv = keyvals(os.path.join(OUT, 'g1neck22_%d.txt' % n))
        assert kv['R'] == '1' and int(kv['max_distance_to_zero']) <= 2
        ret = family(n) if n % 4 != 1 else n == 5
        assert (kv['zero_alone'] == '1') == ret
        if not ret:
            assert kv['codes_on_K_all'] == '1'
    for n in range(8, 31):
        old = keyvals(os.path.join(REPO, 'proofs_open_c', 'out', 'g1', 'g1_22_%d.txt' % n))
        new = keyvals(os.path.join(OUT, 'g1neck22_%d.txt' % n))
        assert old['cycles'] == new['cycles'] and old['periodic_states'] == new['periodic_states']
        line = [l for l in open(os.path.join(REPO, 'proofs_open_c', 'out', 'g1', 'g1_22_%d.txt' % n)) if l.startswith('closed_class_0:')][0]
        assert 'size=' + new['K_cycles'] + ' ' in line


def test_stored_flips():
    for name, lo, hi in (('poor22.txt', 12, 164), ('poor22_165_256.txt', 165, 256)):
        rows = [l.split() for l in open(os.path.join(OUT, name)) if not l.startswith('#')]
        lens = {'U4': 4, 'U7': 7, 'U8a': 8, 'U8b': 8, 'U10': 10, 'U11': 11}
        assert {(int(r[0]), r[1]) for r in rows} == {(n, ty) for n in range(lo, hi + 1) for ty, p in lens.items() if n % p == 0}
        if name == 'poor22.txt':
            assert all(r[4] in ('Z', 'R') for r in rows)
    # the stored flips at n <= 44, followed here with the plain implementation
    for r in [l.split() for l in open(os.path.join(OUT, 'poor22.txt')) if not l.startswith('#')]:
        n = int(r[0])
        if n > 44:
            continue
        x = [int(ch) for ch in r[2] * (n // len(r[2]))]         # cell i = letter i of the word, as in poor22.c
        assert type_of(cycle_of(tuple(x))) is not None           # the word is a state of a cycle of a type
        x[int(r[3])] ^= 1
        C = cycle_of(tuple(x))
        if r[4] == 'Z':
            assert C == frozenset([(0,) * n])
        else:
            assert type_of(C) is None and C != frozenset([(0,) * n])
            assert set().union(*(codes(s) for s in C)) == set(NAMES)
