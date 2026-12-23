"""Tests of the statements of PROOF_30.md.  The rule enters by its number.  Usage: python3 rule30.py > ../out/rule30.txt   (about 40 seconds)

A state is an integer, bit i is the cell i; a word is a tuple, written in the order of the cells.
"""
import itertools

RULE = 30
f = [RULE >> v & 1 for v in range(8)]                               # v = 4a + 2b + c, a is the left neighbour


def F(x):
    """One step on a cyclic word."""
    n = len(x)
    return tuple(f[4 * x[i - 1] + 2 * x[i] + x[(i + 1) % n]] for i in range(n))


def word(s):
    return tuple(int(c) for c in s)


def bits(x, n):
    return tuple(x >> i & 1 for i in range(n))


def number(x):
    return sum(b << i for i, b in enumerate(x))


def codes(x):
    n = len(x)
    return {4 * x[i - 1] + 2 * x[i] + x[(i + 1) % n] for i in range(n)}


def period(x):
    n = len(x)
    return next(p for p in range(1, n + 1) if n % p == 0 and x[p:] + x[:p] == x)


def blocks(x):
    """The blocks 1^a 0^b of a word that is not constant: (first cell, a, b)."""
    n = len(x)
    starts = [i for i in range(n) if x[i] == 1 and x[i - 1] == 0]
    out = []
    for i, j in zip(starts, starts[1:] + [starts[0] + n]):
        a = next(k for k in range(1, n) if x[(i + k) % n] == 0)
        out.append((i, a, j - i - a))
    return out


def image_of_block(a, b):
    """Formula (2)."""
    return (1,) + (0,) * (a - 1) + ((0,) if b == 1 else (1, 1) if b == 2 else (1,) + (0,) * (b - 2) + (1,))


def cycle_of(x):
    """The cycle on which the orbit of the word x ends, as a frozenset."""
    seen = {}
    while x not in seen:
        seen[x] = len(seen)
        x = F(x)
    start = seen[x]
    return frozenset(w for w, t in seen.items() if t >= start)


def check_one_step(n):
    """(1) and (2) on all states."""
    for x in itertools.product((0, 1), repeat=n):
        y = F(x)
        assert y == tuple(x[i - 1] ^ (x[i] | x[(i + 1) % n]) for i in range(n))
        if 0 < sum(x) < n:
            for i, a, b in blocks(x):
                assert tuple(y[(i + k) % n] for k in range(a + b)) == image_of_block(a, b)


def rotations(x):
    return {x[i:] + x[:i] for i in range(len(x))}


Q, W = word('11100'), word('111110000100')


def special(n):
    """The cycles named in Lemma 2."""
    out = {frozenset({(0,) * n})}
    if n % 2 == 0:
        out |= {frozenset({word(w) * (n // 2)}) for w in ('01', '10')}
    if n % 5 == 0:
        out.add(frozenset(rotations(Q * (n // 5))))
    if n % 12 == 0:
        w = W * (n // 12)
        out |= {frozenset(w[i + 4 * j:] + w[:i + 4 * j] for j in range(3)) for i in range(4)}
    return out


def all_images(n):
    return [number(F(bits(x, n))) for x in range(1 << n)]


def cycles_from(step):
    """All cycles of a map given as a list, and for every state the number of its cycle."""
    where, cycles = [-1] * len(step), []
    for s in range(len(step)):
        path, x = [], s
        while where[x] == -1:
            where[x] = -2
            path.append(x)
            x = step[x]
        if where[x] == -2:
            i = path.index(x)
            cycles.append(path[i:])
            c = len(cycles) - 1
        else:
            c = where[x]
        for y in path:
            where[y] = c
    return cycles, where


def check_lemma_2(n, step):
    cycles, _ = cycles_from(step)
    lacking = set()
    for c in cycles:
        have = set()
        for x in c:
            have |= codes(bits(x, n))
            if len(have) == 8:
                break
        else:
            lacking.add(frozenset(bits(x, n) for x in c))
    assert lacking == special(n), n
    return len(cycles), len(lacking)


T = [{(a, b): (y ^ (a | b), a) for a in (0, 1) for b in (0, 1)} for y in (0, 1)]
PAIRS = list(itertools.product((0, 1), repeat=2))


def fixed_pairs(z):
    """The pairs that come back after going once around the ring by (7); each of them is a preimage of z."""
    out = 0
    for s in PAIRS:
        t = s
        for i in range(len(z) - 1, -1, -1):
            t = T[z[i]][t]
        out += t == s
    return out


def check_lemma_3(n, step):
    """All states: (a), (b), and the number of preimages by the pairs of (7).  Returns the numbers of states with 0, 1, 2, 3 preimages."""
    p = [period(bits(x, n)) for x in range(1 << n)]
    full, count = (1 << n) - 1, [0] * (1 << n)
    for x, z in enumerate(step):
        count[z] += 1
        if z == 0:
            assert x in (0, full)
        elif z == full:
            assert n % 3 == 0 and bits(x, n) in rotations(word('001') * (n // 3))
        else:
            assert p[z] == p[x] or 2 * p[z] == p[x]
    assert all(fixed_pairs(bits(z, n)) == count[z] for z in range(1 << n))
    if n % 2 == 0:
        for w in ('01', '10'):
            z = number(word(w) * (n // 2))
            assert step[z] == z and count[z] == 1
    return [count.count(k) for k in range(4)]


def check_single_flips_of_all_states(n):
    """p(x) < n implies p(x + e_j) = n, for all states."""
    p = [period(bits(x, n)) for x in range(1 << n)]
    assert all(p[x] == n or all(p[x ^ 1 << j] == n for j in range(n)) for x in range(1 << n)), n


def check_single_flips(n):
    """p(x + e_j) = n for the states x of the cycles of Lemma 2, but for n = 5 and Q."""
    for c in special(n):
        if n == 5 and len(c) == 5:
            continue
        for x in c:
            assert all(period(x[:j] + (1 - x[j],) + x[j + 1:]) == n for j in range(n)), n


def words_without(v, length):
    """All words of this length in which the code v occurs neither in the word nor in its images, as far as the word determines them."""
    ok = {2: set(itertools.product((0, 1), repeat=2)),
          3: {w for w in itertools.product((0, 1), repeat=3) if 4 * w[0] + 2 * w[1] + w[2] != v}}
    for l in range(4, length + 1):
        ok[l] = {w + (b,) for w in ok[l - 1] for b in (0, 1) if w[1:] + (b,) in ok[l - 1]
                 and tuple(f[4 * p + 2 * q + r] for p, q, r in zip(w, w[1:], w[2:] + (b,))) in ok[l - 2]}
    return ok[length]


def circles(words):
    """The closed paths of the graph whose edges are the words (from the word without its last letter to the word without its first one).
    Returns the list of simple circles, or None if there are other closed paths."""
    out = {}
    for w in words:
        out.setdefault(w[:-1], set()).add(w[1:])
    alive = set(out)
    while True:                                                     # take away what lies on no two-sided infinite path
        targets = {b for a in alive for b in out[a]}
        new = {a for a in alive if a in targets and any(b in alive for b in out[a])}
        if new == alive:
            break
        alive = new
    reach = {}
    for a in alive:
        seen, todo = set(), [a]
        while todo:
            for b in out[todo.pop()]:
                if b in alive and b not in seen:
                    seen.add(b)
                    todo.append(b)
        reach[a] = seen
    found = set()
    for a in alive:
        if a not in reach[a]:
            continue
        same = {b for b in reach[a] if a in reach[b]}
        nxt = [b for b in out[a] if b in same]
        if len(nxt) != 1:
            return None
        c, b = [a[0]], nxt[0]
        while b != a:
            c.append(b[0])
            nxt = [d for d in out[b] if d in same]
            if len(nxt) != 1:
                return None
            b = nxt[0]
        found.add(min(''.join(map(str, c[i:] + c[:i])) for i in range(len(c))))
    return sorted(found, key=lambda s: (len(s), s))


def check_lemma_2_for_all_n():
    lines = []
    for v in range(8):
        length = {0: 9, 7: 9, 5: 13}.get(v, 7)
        found = circles(words_without(v, length))
        assert found is not None and set(found) <= {'0', '1', '01', '001', '00001', '00111', '000010011111'}, (v, found)
        for w in found:                                             # the periodic ones among them
            x = y = word(w) * (1 if len(w) > 2 else 6)
            for _ in range(30):
                y = F(y)
            if w in ('0', '01', '00111', '000010011111'):
                assert y == x
            else:                                                   # the others never return: they become constant or a state of Q
                z, seen = F(x), set()
                while z not in seen:
                    assert z != x
                    seen.add(z)
                    z = F(z)
                assert y in rotations(Q) if w == '00001' else y == (0,) * len(x)
        lines.append('code %d%d%d, words of length %d: %s' % (v >> 2, v >> 1 & 1, v & 1, length, ' '.join(found)))
    return lines


def excepted(n):
    """Is n = 3 * 2^k or 5 * 2^k?"""
    while n % 2 == 0:
        n //= 2
    return n in (3, 5)


def check_theorem(n, step):
    """The whole one-flip graph: every closed class has a cycle with all eight codes if n is neither 3 * 2^k nor 5 * 2^k."""
    cycles, where = cycles_from(step)
    edges = [{where[x ^ 1 << j] for x in c for j in range(n)} - {i} for i, c in enumerate(cycles)]
    back = [set() for _ in cycles]
    for a, e in enumerate(edges):
        for b in e:
            back[b].add(a)

    def reach(graph, a):
        seen, todo = {a}, [a]
        while todo:
            for b in graph[todo.pop()]:
                if b not in seen:
                    seen.add(b)
                    todo.append(b)
        return seen
    left, closed = set(range(len(cycles))), []
    while left:
        a = min(left)
        while True:                                                 # go down to a closed class
            down = reach(edges, a)
            b = next((b for b in down if a not in reach(edges, b)), None)
            if b is None:
                break
            a = b
        closed.append(down)
        left -= reach(back, a)
    full = [any(set().union(*(codes(bits(x, n)) for x in cycles[c])) == set(range(8)) for c in k) for k in closed]
    if n >= 4 and not excepted(n):
        assert all(full)
    return len(cycles), [len(k) for k in closed], full


if __name__ == '__main__':
    for n in range(3, 15):
        check_one_step(n)
    print('(1), (2): all states, n = 3..14')
    print('Lemma 2 for all n: closed paths in the graphs of the words without a code')
    for line in check_lemma_2_for_all_n():
        print('  ' + line)
    for n in range(3, 21):
        step = all_images(n)
        c, l = check_lemma_2(n, step)
        text = 'n = %d: %d cycles, %d of them lack a code (those of Lemma 2)' % (n, c, l)
        if n <= 16:
            text += '; Lemma 3: all states, %s with 0, 1, 2, 3 preimages' % ', '.join(map(str, check_lemma_3(n, step)))
        print(text, flush=True)
        print('one-flip graph, n = %d: %d cycles; closed classes with %s cycles; with a cycle that has all codes: %s' % ((n,) + (lambda r: (
            r[0], ', '.join(map(str, r[1])), ', '.join('yes' if g else 'no' for g in r[2])))(check_theorem(n, step))), flush=True)
    for n in range(3, 17):
        check_single_flips_of_all_states(n)
    print('p(x) < n implies p(x + e_j) = n: all states, n = 3..16')
    for n in range(4, 61):
        check_single_flips(n)
    print('p(x + e_j) = n for the states of Lemma 2: n = 4..60')
