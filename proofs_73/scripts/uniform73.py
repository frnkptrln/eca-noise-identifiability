"""Rule 73, Section 6 of PROOF_73.md: the uniform cycle {0, 1} has an edge to another cycle, for every n >= 7.

Usage: python3 uniform73.py  (all checks of this file, about 70 seconds)
"""
import itertools

RULE = 73


def step(x, n):                                                                    # cell i is bit i
    m = (1 << n) - 1
    l, r = (x << 1 | x >> (n - 1)) & m, (x >> 1 | x << (n - 1)) & m                # left and right neighbour of each cell
    y = 0
    for v in range(8):
        if RULE >> v & 1:
            y |= (l if v & 4 else ~l) & (x if v & 2 else ~x) & (r if v & 1 else ~r)
    return y & m


def ends_uniform(x, n, limit=10 ** 7):
    """Does the orbit of x end on {0, 1}?  Brent's cycle search."""
    m = (1 << n) - 1
    if x in (0, m):
        return True
    a, b, p, k = x, step(x, n), 1, 1
    while a != b:
        if b in (0, m):
            return True
        if p == k:
            a, p, k = b, 2 * p, 0
        b = step(b, n)
        k += 1
        limit -= 1
        assert limit, (n, 'limit')
    return False


def seeds(n):
    return 1, (1 << n) - 2                                                         # e_0 and 1 + e_0


# ---------------------------------------------------------------- 6.1 and 6.2

def check_odd(n):
    """Odd n >= 5: the orbit of the seed named in the proof gets a wall at time (n - 3)/2."""
    x = seeds(n)[0 if n % 4 == 1 else 1]
    has_wall = lambda x: any(all((x >> (i + k) % n & 1) == b for k, b in enumerate((0, 1, 1, 0))) for i in range(n))
    for t in range((n - 3) // 2 + 1):
        assert has_wall(x) == (t == (n - 3) // 2), (n, t)
        x = step(x, n)


H = ((1, 0, 0), (1, 0, 1), (0, 0, 0), (0, 1, 1))                                   # H[a][r]: a = |i| mod 4, r = (t - |i|) mod 3


def formula(n, t):
    """The state F^t(1 + e_0) as Lemma 6 gives it, for t <= n/2 - 3."""
    x = 0
    for i in range(-(n // 2) + 1, n // 2 + 1):
        a, r = abs(i), t - abs(i)
        v = (t % 2 == 0) if r < 0 else (t % 2 == 1) if r == 0 else 0 if r == 1 else H[a % 4][r % 3]
        x |= int(v) << i % n
    return x


def check_multiples_of_8(n):
    x = seeds(n)[1]
    for t in range(n // 2 - 2):
        assert x == formula(n, t), (n, t)
        if t < n // 2 - 3:
            x = step(x, n)
    y = x
    orbit = []
    for _ in range(3):
        orbit.append(y)
        y = step(y, n)
    assert y == x and len(set(orbit)) == 3 and not any(z in (0, (1 << n) - 1) for z in orbit)


# ---------------------------------------------------------------- 6.3 and 6.4: odd states, gap words, preimages

def is_odd_state(x, n):
    c = [x >> i & 1 for i in range(n)]
    b = [i for i in range(n) if c[i] != c[i - 1]]
    return bool(b) and all((q - p) % 2 for p, q in zip(b, b[1:] + [b[0] + n]))


def odd_states(N):
    """All odd states on n = 2N cells whose runs of ones begin on even cells: u_j on the cell 2j, v_j on 2j + 1, v_j <= u_j u_(j+1)."""
    for u in range(1, 1 << N):
        free = [j for j in range(N) if u >> j & 1 and u >> (j + 1) % N & 1]
        for s in itertools.product((0, 1), repeat=len(free)):
            if u == (1 << N) - 1 and all(s):
                continue
            yield sum((u >> j & 1) << 2 * j for j in range(N)) | sum(b << 2 * j + 1 for j, b in zip(free, s))


def gap_word(x, N):
    """The gaps between consecutive marks (even cells with a one), from the first mark on: 'J' for a joined gap of length 1."""
    m = [j for j in range(N) if x >> 2 * j & 1]
    out = []
    for a, b in zip(m, m[1:] + [m[0] + N]):
        out.append('J' if b - a == 1 and x >> 2 * a + 1 & 1 else b - a)
    return m, out


def preimages_by_the_rule(y, N):
    m, g = gap_word(y, N)
    k = len(g)
    for s in itertools.product((0, 1), repeat=k):
        if k == 1 and s[0] or any(s[i] and s[(i + 1) % k] for i in range(k)):                                          # (R1)
            continue
        near = [(s[i - 1], s[i], s[(i + 1) % k]) for i in range(k)]
        if any(g[i] == 'J' and any(near[i]) for i in range(k)) or any(g[i] == 1 and not any(near[i]) for i in range(k)):   # (R2), (R3)
            continue
        x = (1 << 2 * N) - 1
        for i in range(k):                                                          # gap i begins at the mark m[i]
            for j in range(m[i], m[i] + (1 if g[i] == 'J' else g[i])):
                if not s[i]:
                    x &= ~(1 << 2 * (j % N) + 1)
            if not s[i - 1] and not s[i]:
                x &= ~(1 << 2 * m[i])                                               # an empty mark
        yield x


def cyclic(word):
    """The least rotation of a word, as a name for the cyclic word."""
    w = [str(a) for a in word]
    return min(' '.join(w[i:] + w[:i]) for i in range(len(w)))


def check_odd_states(N):
    """(7), (8), Lemma 7 and the words of Lemma 8, against all odd states on 2N cells whose runs of ones begin on even cells."""
    n, full = 2 * N, (1 << 2 * N) - 1
    pre, depth = {}, {}
    for x in odd_states(N):
        assert is_odd_state(x, n)
        y = step(x, n)
        c, e = [x >> i & 1 for i in range(n)], [y >> i & 1 for i in range(n)]
        assert all(e[2 * j] == (not c[2 * j] or c[2 * j - 1] != c[2 * j + 1]) and e[2 * j + 1] == (not c[2 * j] and not c[(2 * j + 2) % n]) for j in range(N))   # (8)
        assert y != full and (y == 0) == (cyclic(gap_word(x, N)[1]) == ' '.join(['1'] * N))
        assert y == 0 or is_odd_state(y, n) and all(i % 2 == 0 for i in range(n) if y >> i & 1 and not y >> (i - 1) % n & 1)   # the same class
        pre.setdefault(y, set()).add(x)
    for y in odd_states(N):
        assert set(preimages_by_the_rule(y, N)) == pre.get(y, set())
    level, d, out = pre.get(0, set()), 1, []
    while level:
        words = {cyclic(gap_word(x, N)[1]) for x in level}
        out.append(len(level))
        M = N // 3
        if d == 1:
            assert words == {' '.join(['1'] * N)}
        if d == 3:
            assert N % 3 == 0 and words == {' '.join(['3'] * M)}
        if d == 6:
            assert N % 6 == 0 and words == {cyclic([2, 4] * (M // 2)), cyclic([1, 1, 1, 3] * (M // 2))}
        level = set().union(*(pre.get(x, set()) for x in level))
        d += 1
    assert N % 3 == 0 or len(out) <= 2
    assert N % 6 != 3 or len(out) <= 5
    return out


if __name__ == '__main__':
    for n in range(5, 402, 2):
        check_odd(n)
    print('6.1: n odd, 5..401: a wall at time (n - 3)/2')
    for n in range(8, 401, 8):
        check_multiples_of_8(n)
    print('6.2: n = 8, 16, ..., 400: the formula for all t <= n/2 - 3, and period 3 from then on')
    for N in range(2, 13):
        print('6.3, 6.4: n = %d: odd states by depth: %s' % (2 * N, check_odd_states(N)))
    for n in range(8, 61, 2):
        assert not ends_uniform(1 if n % 8 else (1 << n) - 2, n)
    print('6.2, 6.5, 6.6: n even, 8..60: the orbit of the seed named in the proof does not end on {0, 1}')
    print('ends on {0, 1}, n = 3..60: e_0 at n =', [n for n in range(3, 61) if ends_uniform(1, n)], ', 1 + e_0 at n =', [n for n in range(3, 61) if ends_uniform((1 << n) - 2, n)])
