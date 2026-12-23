"""Rule 73: Sections 2 to 5 and 7 of PROOF_73.md, tested with the rule itself (its number).

A state is a tuple of n cells.  Usage: python3 rule73.py  (all checks of this file, a few seconds)
"""
import itertools

RULE = 73


def F(x):
    n = len(x)
    return tuple(RULE >> (4 * x[i - 1] + 2 * x[i] + x[(i + 1) % n]) & 1 for i in range(n))


def flip(x, j):
    return x[:j] + (1 - x[j],) + x[j + 1:]


def runs(x):
    """The runs of a state that is not uniform: (first cell, length, symbol), in cyclic order."""
    n = len(x)
    starts = [i for i in range(n) if x[i] != x[i - 1]]
    return [(s, (starts[(k + 1) % len(starts)] - s - 1) % n + 1, x[s]) for k, s in enumerate(starts)]


def uniform(x):
    return len(set(x)) == 1


def walls(x):
    """First cells of the runs of exactly two ones."""
    return [] if uniform(x) else [s for s, l, a in runs(x) if a == 1 and l == 2]


def windows(x):
    """The contents of the windows, one for each wall: the cells after it up to the next wall."""
    n, w = len(x), walls(x)
    return [tuple(x[(s + 2 + i) % n] for i in range((w[(k + 1) % len(w)] - s - 3) % n + 1)) for k, s in enumerate(w)]


def end_cycle(x):
    """The cycle on which the orbit of x ends, as a frozenset of states."""
    seen = {}
    while x not in seen:
        seen[x] = len(seen)
        x = F(x)
    k = seen[x]
    return frozenset(s for s, i in seen.items() if i >= k)


# ---------------------------------------------------------------- Section 2 and Lemma 2

def check_runs(n):
    for x in itertools.product((0, 1), repeat=n):
        y = F(x)
        if uniform(x):
            assert y == tuple(1 - a for a in x)
            continue
        assert 0 in y                                                              # F x = 1 only for x = 0
        for s, l, a in runs(x):
            inner = [y[(s + i) % n] for i in range(1, l - 1)]
            assert inner == [1 - a] * len(inner)
            ends = {y[s], y[(s + l - 1) % n]}
            assert ends == ({0} if a == 0 or l == 1 else {1})
        assert set(walls(x)) <= set(walls(y))


def cycles(n):
    todo, out = {}, []
    for x in itertools.product((0, 1), repeat=n):
        path = []
        while x not in todo:
            todo[x] = -1
            path.append(x)
            x = F(x)
        if todo[x] == -1:                                                          # a new cycle
            c = path[path.index(x):]
            out.append(c)
            k = len(out) - 1
        else:
            k = todo[x]
        for s in path:
            todo[s] = k
    return out, todo


def check_lemma_2(n):
    """Every cycle other than the uniform one that has no wall or a window of length >= 4 has a state and a flip that makes one more wall
    and keeps all others; windows of length 4 do not occur."""
    cs, _ = cycles(n)
    seen = 0
    for c in cs:
        if uniform(c[0]):
            continue
        w = [walls(x) for x in c]
        assert all(a == w[0] for a in w)
        lengths = [len(z) for z in windows(c[0])]
        assert 4 not in lengths
        if not lengths or max(lengths) >= 5:
            assert any(set(walls(x)) < set(walls(flip(x, j))) for x in c for j in range(n)), c[0]
            seen += 1
        else:
            assert all(z in ((0,), (0, 0), (0, 0, 0), (0, 1, 0)) for x in c for z in windows(x))
    return len(cs), seen


# ---------------------------------------------------------------- Lemma 3: the cells between two walls

def G(z):
    """One step of the cells between two walls: the first and the last cell of z stay 0."""
    assert z[0] == z[-1] == 0
    return (0,) + tuple(RULE >> (4 * z[i - 1] + 2 * z[i] + z[i + 1]) & 1 for i in range(1, len(z) - 1)) + (0,)


def end(z):
    seen = []
    while z not in seen:
        seen.append(z)
        z = G(z)
    return seen[seen.index(z):]


def word(s):
    return tuple(int(a) for a in s if a != ' ')


MOVES = [   # (the word between the two walls, the cell to flip counted from 1, a word on the cycle that is reached); with all mirror images
    ('0 11 00', 2, '01110'), ('00 11 0', 4, '01110'), ('01110', 2, '00 11 0'), ('01110', 4, '0 11 00'),                          # (a)
    ('000 11 0', 3, '011110'), ('0 11 000', 4, '011110'), ('011110', 4, '0 11 010'), ('011110', 3, '010 11 0'),                    # (b)
    ('00 11 00', 3, '000 11 0'), ('00 11 00', 4, '0 11 000'),                                                                      # (c)
    ('000 11 00', 5, '0001000'), ('00 11 000', 3, '0001000'), ('0 11 0 11 0', 4, '0001000'),                                       # (d)
    ('0001000', 5, '000 11 00'), ('0001000', 3, '00 11 000'), ('0100010', 3, '0 11 0 11 0'), ('0100010', 5, '0 11 0 11 0'),
    ('000 11 000', 4, '0 11 01000'), ('0 11 01000', 6, '0 11 0 11 00'), ('000 11 000', 5, '00010 11 0'), ('00010 11 0', 3, '00 11 0 11 0'),   # (e)
    ('000 11 010', 4, '0 11 01110'), ('0 11 01110', 7, '0 11 0 11 00'), ('010 11 000', 5, '01110 11 0'), ('01110 11 0', 2, '00 11 0 11 0')]


def check_moves():
    for a, j, b in MOVES:
        z = word(a)
        assert word(a) in end(z), a                                                # a is periodic
        assert word(b) in end(flip(z, j - 1)), (a, j, b)
    # and on whole rings: the same cells between two walls, and a rest in which nothing else changes
    for a, j, b in MOVES:
        for rest in ('11', '11 0 11', '11 00 11 0 11'):
            x, y = word(a + rest), word(b + rest)
            c = end_cycle(flip(x, j - 1))
            assert y in c, (a, rest)


# ---------------------------------------------------------------- the one-flip graph: Lemma 4 and Theorem 1

def one_flip_graph(n):
    cs, at = cycles(n)
    edges = [set() for _ in cs]
    for k, c in enumerate(cs):
        for x in c:
            for j in range(n):
                edges[k].add(at[flip(x, j)])
        edges[k].discard(k)
    return cs, edges


def closed_classes(edges):
    def reach(k):
        seen, stack = {k}, [k]
        while stack:
            for b in edges[stack.pop()]:
                if b not in seen:
                    seen.add(b)
                    stack.append(b)
        return seen
    out, done = [], set()
    for k in range(len(edges)):
        if k in done:
            continue
        r = reach(k)
        while True:                                                                # go down to a closed class
            smaller = next((s for s in (reach(b) for b in r) if len(s) < len(r)), None)
            if smaller is None:
                break
            r = smaller
        if r not in out:
            out.append(r)
        done |= {k}
        if len(out) == 1 and all(b in r or b in done for b in range(len(edges))):
            break
        done |= r
    return out


def codes(x):
    n = len(x)
    return {4 * x[i - 1] + 2 * x[i] + x[(i + 1) % n] for i in range(n)}


def is_T(c):
    """A tight cycle with at most one window whose length is not 1."""
    w = [len(z) for z in windows(c[0])] if not uniform(c[0]) else []
    return bool(w) and max(w) <= 3 and sum(l > 1 for l in w) <= 1


def check_theorem(n):
    cs, e = one_flip_graph(n)
    cl = closed_classes(e)
    assert len(cl) == 1
    k = cl[0]
    t = {i for i, c in enumerate(cs) if is_T(c)}
    have = set().union(*(codes(x) for i in k for x in cs[i]))
    if n >= 10:
        assert t and t <= k and have == set(range(8))
        assert len(t) == (3 if n % 3 == 0 else n)
    return len(cs), len(k), sorted(set(range(8)) - have)


if __name__ == '__main__':
    for n in range(3, 15):
        check_runs(n)
    print('Section 2 (runs, walls): all states, n = 3..14')
    for n in range(5, 17):
        a, b = check_lemma_2(n)
        print('Lemma 2: n = %d, %d cycles, %d of them with an edge to more walls' % (n, a, b))
    check_moves()
    print('Lemma 3: %d flips between two walls, each also on three rings' % len(MOVES))
    for n in range(3, 15):
        a, b, m = check_theorem(n)
        print('one-flip graph: n = %d, %d cycles, one closed class with %d; codes missing on it: %s' % (n, a, b, ' '.join(format(v, '03b') for v in m) or 'none'))
