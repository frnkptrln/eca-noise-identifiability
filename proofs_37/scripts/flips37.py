"""Rule 37: Sections 5 and 6 of PROOF_37.md, tested with the rule itself (its number).

Usage: python3 flips37.py   (about a minute)
States are tuples of cells; a state is written as a cyclic list of runs, for example [(0, 4), (1, 2)].
"""
import itertools
from balls37 import F, plain_picture, quiet, runs, step


def state(rs):
    return tuple(a for a, l in rs for _ in range(l))


def power(x, s):
    for _ in range(s):
        x = F(x)
    return x


def flip(x, j):
    j %= len(x)
    return x[:j] + (1 - x[j],) + x[j + 1:]


def ones(x):
    """The number of runs of ones."""
    return sum(a for _, _, a in runs(x)) if len(set(x)) == 2 else x[0]


def word(s):
    return tuple(int(c) for c in s.replace(' ', ''))


def rotations(x):
    return {x[i:] + x[:i] for i in range(len(x))}


def ends_quiet(x, limit=10 ** 6):
    seen = set()
    while x not in seen and len(seen) < limit:
        if quiet(x):
            return True
        seen.add(x)
        x = F(x)
    return False


# ---------------------------------------------------------------- the table of Section 5: a flip inside a run

def W(*parts):
    """A word from pieces (symbol, length)."""
    return tuple(a for a, l in parts for _ in range(l))


def table_rows(a, a1):
    """Flips in a run of zeros 0^b between 1^a and 1^a1, and in a run of ones between 0^a and 0^a1 (then a, a1 are the lengths of the zeros).
    (kind, parts, time s, the word at that time between the neighbouring runs of the other kind, which the flip has not reached)"""
    Z = [((1, 2), 1, W((0, a + 1), (1, 2), (0, a1 + 3))),
         ((2, 2), 1, W((0, a + 3), (1, 1), (0, a1 + 3))),
         ((1, 4), 2, W((1, a - 1), (0, 3), (1, 1), (0, 3), (1, a1))),
         ((1, 5), 2, W((1, a - 1), (0, 3), (1, 1), (0, 4), (1, a1))),
         ((1, 6), 2, W((1, a - 1), (0, 3), (1, 1), (0, 5), (1, a1))),
         ((2, 3), 3, W((0, a + 2), (1, 1), (0, 3), (1, 1), (0, a1 + 1))),
         ((2, 4), 3, W((0, a + 2), (1, 1), (0, 3), (1, 1), (0, a1 + 2))),
         ((2, 5), 3, W((0, a + 2), (1, 1), (0, 3), (1, 2), (0, a1 + 2)))]
    if a >= 3:
        Z.append(((1, 3), 3, W((0, a + 1), (1, 1), (0, 3), (1, 1), (0, a1 + 1))))
    O = [((1, 1), 2, W((0, a - 1), (1, 1), (0, 3), (1, 1), (0, a1 - 1))),
         ((1, 2), 2, W((0, a - 1), (1, 1), (0, 3), (1, 1), (0, a1))),
         ((1, 3), 2, W((0, a - 1), (1, 1), (0, 3), (1, 2), (0, a1))),
         ((1, 4), 2, W((0, a - 1), (1, 1), (0, 3), (1, 3), (0, a1))),
         ((2, 2), 1, W((1, a - 2), (0, 3), (1, 1), (0, 3), (1, a1 - 2))),
         ((2, 3), 1, W((1, a - 2), (0, 3), (1, 1), (0, 4), (1, a1 - 2)))]
    return Z, O


def check_table():
    """The words of the table, with every neighbouring run from its least length to its least length + 4; the number of runs of ones."""
    rows = 0
    for p, q, u, v in itertools.product(range(5), repeat=4):                      # excesses of the two neighbours and of the runs next to them
        Z, _ = table_rows(2 + p, 2 + q)
        for (l1, l2), s, w in Z:
            left, right = [(0, 4 + u), (1, 2 + p)], [(1, 2 + q), (0, 4 + v)]
            y = state(left + [(0, l1), (1, 1), (0, l2)] + right + [(1, 2)])
            z = power(y, s)
            start = (4 + u) if s % 2 == 0 else (4 + u) - 1                         # the word begins after 0^(4+u), or after its image 1^(2+u)
            assert z[start:start + len(w)] == w, (l1, l2, p, q, u, v)
            rows += 1
        _, O = table_rows(4 + p, 4 + q)
        for (l1, l2), s, w in O:
            left, right = [(1, 2 + u), (0, 4 + p)], [(0, 4 + q), (1, 2 + v)]
            y = state(left + [(1, l1), (0, 1), (1, l2)] + right + [(0, 4)])
            z = power(y, s)
            start = (2 + u) if s % 2 == 0 else (2 + u) + 1
            assert z[start:start + len(w)] == w, ('O', l1, l2, p, q, u, v)
            rows += 1
    return rows


def compositions(total, k):
    for bars in itertools.combinations(range(total + k - 1), k - 1):
        c = (-1,) + bars + (total + k - 1,)
        yield [c[i + 1] - c[i] - 1 for i in range(k)]


def quiet_states(m, r):
    """The quiet states with m runs of ones and total excess r, up to rotation; the first run is a run of zeros."""
    for e in compositions(r, 2 * m):
        yield [(i % 2, e[i] + (2 if i % 2 else 4)) for i in range(2 * m)]


def check_numbers(m, r):
    """Proposition 5 as the proof goes: for each flip inside a run some state of the orbit has at most m runs of ones."""
    flips, latest = 0, 0
    for rs in quiet_states(m, r):
        x = state(rs)
        assert quiet(x) and F(F(x)) == x and ones(x) == m
        for j in range(len(x)):
            z, t = flip(x, j), 0
            while ones(z) > m:
                z, t = F(z), t + 1
                assert t <= (3 * m + 6 if m >= 2 else 20), (rs, j)
            flips, latest = flips + 1, max(latest, t)
    return flips, latest


# ---------------------------------------------------------------- Lemmas 7 and 8

def check_long_orbits(m):
    """The states at the times 3i + 2 as in the proof of Lemma 8: one run 0^7 flipped in the middle, with at most one other run of excess 1, and
    one run 0^8 flipped at its fourth cell."""
    E = lambda i: '11' + '000011' * (m - 1 - i)
    I2 = lambda i: '0111110' if i == 0 else '01111000' + '111000' * (i - 1) + '11110'
    I1 = lambda i: '01111000' + '111000' * i
    y = state([(0, 3), (1, 1), (0, 3)] + [(1, 2), (0, 4)] * (m - 1) + [(1, 2)])
    for i in range(m):
        assert power(y, 3 * i + 2) in rotations(word(E(i) + I2(i)))
    assert ones(power(y, 3 * m + 3)) == m
    y = state([(0, 3), (1, 1), (0, 4)] + [(1, 2), (0, 4)] * (m - 1) + [(1, 2)])
    for i in range(m):
        assert power(y, 3 * i + 2) in rotations(word(E(i) + I1(i)))
    assert ones(power(y, 3 * m + 2)) == m
    for h in range(2 * m - 1):                                                     # the run with excess 1, h = 0 .. 2m - 2
        rs = [(1, 2), (0, 4)] * (m - 1) + [(1, 2)]
        rs[h] = (rs[h][0], rs[h][1] + 1)
        y = state([(0, 3), (1, 1), (0, 3)] + rs)
        i0 = min(h, 2 * m - 2 - h)                                                 # from this i on the run is at an end of E
        for i in range(i0 + 1):                                                    # before that it is in E_i: the runs of E_0 without i runs at each end
            e = [(a, l) if i % 2 == 0 else (1 - a, l + (2 if a else -2)) for a, l in rs[i:len(rs) - i]]
            assert power(y, 3 * i + 2) in rotations(state(e) + word(I2(i)))
        for i in range(i0 + 1, m):
            assert rotations(power(y, 3 * i + 2)) & {word(E(i) + I1(i)), word(E(i) + I1(i))[::-1]}
        if i0 == m - 1:
            assert power(y, 3 * m - 1) in rotations(word('111' + I2(m - 1)))
        assert ones(power(y, 3 * m + 2)) == m


# ---------------------------------------------------------------- Section 6

def check_waves(k):
    """The states w of Section 6 on n = 6k (k >= 2) and n = 6k + 5 (k >= 1) cells: their next three images, and their codes."""
    for text, one, two in (('0000 1 00000 11' + '0000 11' * (k - 2), '0 11 0 1 0 111 0 00' + '0 11 0 00' * (k - 2), '000 111 0000 11' + '0000 11' * (k - 2)),
                           ('000 1 00000 11' + '0000 11' * (k - 1), '0 1 0 1 0 111 0 00' + '0 11 0 00' * (k - 1), '0 1111 0000 11' + '0000 11' * (k - 1))):
        w = word(text)
        n = len(w)
        if n < 11:
            continue
        assert F(w) == word(one) and power(w, 2) == word(two) and power(w, 3) == w[3:] + w[:3] and not quiet(w)
        x, codes = w, set()
        for _ in range(3):
            codes |= {(x[i - 1], x[i], x[(i + 1) % n]) for i in range(n)}
            x = F(x)
        assert len(codes) == 8
    return True


def check_steps_up(n):
    """The path of Section 6: excess is moved one cell at a time; with T >= 7 one flip and two steps give one more run of ones."""
    x = (1,) + (0,) * (n - 1)
    assert power(x, 2) == tuple(1 if i in (0, 1, n - 1) else 0 for i in range(n)) and quiet(power(x, 2))
    m = 1
    while n - 6 * m >= 7:
        T = n - 6 * m
        rest = [(1, 2), (0, 4)] * (m - 1) + [(1, 2)]
        y = power(state([(0, 5), (1, 1), (0, T - 2)] + rest), 2)
        assert quiet(y) and ones(y) == m + 1 and y in rotations(state([(0, 4), (1, 3), (0, T - 3)] + rest))
        m += 1
    return n - 6 * m


if __name__ == '__main__':
    print('table of Section 5: %d words (excesses 0..4 of four neighbouring runs)' % check_table())
    for n in range(8, 41):
        if n % 6 not in (0, 5):
            print('n = %d: %d flips of quiet states with %d runs of ones; at most %d steps until there are at most that many' % (
                (n,) + (lambda f: (f[0], n // 6, f[1]))(check_numbers(n // 6, n % 6))), flush=True)
    for m in range(2, 21):
        check_long_orbits(m)
    print('Lemma 8: m = 2..20, every place of the run with excess 1')
    for k in range(1, 30):
        check_waves(k)
    print('Section 6: the states w on 6k (k = 2..29) and 6k + 5 (k = 1..29) cells')
    print('Section 6: the way up, n = 11..100; excess left:', sorted({(n % 6, check_steps_up(n)) for n in range(11, 101)}))
