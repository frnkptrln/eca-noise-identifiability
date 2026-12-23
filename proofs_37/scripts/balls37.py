"""Rule 37: the pictures of PROOF_37.md, Section 3 (Lemma 2, Lemma 3), on all states of small rings.

Usage: python3 balls37.py [NMAX]   (all states for n = 3..NMAX, default 16; about a minute)
A picture is (P, T): integers P[0] <= ... <= P[N-1] <= P[0] + n and the types T[k] of the intervals k from P[k] to P[k+1]:
'O' (ones on the cells strictly between), 'e' (zeros on the closed interval), 'B' = 010, 'L' = 01, 'R' = 10 on the closed interval.
The images are computed with the rule itself (its number); the rules of Lemma 2 are written here a second time, and the two are compared.
"""
import collections, itertools, sys

RULE = 37
WORDS = {'B': (0, 1, 0), 'L': (0, 1), 'R': (1, 0)}


def F(x):
    n = len(x)
    return tuple(RULE >> (4 * x[i - 1] + 2 * x[i] + x[(i + 1) % n]) & 1 for i in range(n))


def runs(x):
    """The runs of a state that is not constant, as (first cell, length, symbol), in cyclic order."""
    n = len(x)
    s = [i for i in range(n) if x[i] != x[i - 1]]
    return [(a, (s[(k + 1) % len(s)] - a - 1) % n + 1, x[a]) for k, a in enumerate(s)]


def quiet(x):
    return len(set(x)) == 1 or all(l >= (2 if a else 4) for _, l, a in runs(x))


def plain_picture(x):
    r = runs(x)
    k0 = next(k for k, (_, _, a) in enumerate(r) if a == 1)
    r = r[k0:] + [(s + len(x), l, a) for s, l, a in r[:k0]]
    return [s - 1 if a else s for s, _, a in r], ['O' if a else 'e' for _, _, a in r]


def state_of(P, T, n):
    """The state that a picture describes; every cell must be covered exactly once."""
    N, x = len(P), [None] * n
    for k in range(N):
        a, b = P[k], P[k + 1] if k < N - 1 else P[0] + n
        cells, word = (range(a + 1, b), (1,) * (b - a - 1)) if T[k] == 'O' else (range(a, b + 1), WORDS.get(T[k]) or (0,) * (b - a + 1))
        assert b - a >= (1 if T[k] == 'O' else 0) and len(word) == len(cells)
        for i, v in zip(cells, word):
            assert x[i % n] is None
            x[i % n] = v
    assert None not in x
    return tuple(x)


def step(P, T, n):
    """Lemma 2: the picture of F x, or None if F x = 1."""
    N = len(P)
    d = [(P[k + 1] if k < N - 1 else P[0] + n) - P[k] for k in range(N)]
    first = lambda k: 1 if T[k % N] == 'R' else 0                                   # first and last cell of a Z-interval
    last = lambda k: 1 if T[k % N] == 'L' else 0
    left, right = [0] * N, [0] * N                                                 # Z-interval k pushes ball k to the left, ball k + 1 to the right
    for k in range(N):
        if T[k] != 'O':
            zero = T[k] == 'e' and d[k] == 0
            assert not zero or d[k - 1] >= 2 and d[(k + 1) % N] >= 2
            left[k] = int(d[k - 1] >= 2 and (zero or T[k] in 'BL'))
            right[k] = int(d[(k + 1) % N] >= 2 and (zero or T[k] in 'BR'))
            assert not (left[k] or right[k]) or d[k] <= 2                            # (3)
    Q = [P[k] - left[k] + right[k - 1] for k in range(N)]
    new, full = ['O'] * N, []
    for k in range(N):
        if T[k] != 'O':
            continue
        if d[k] >= 3:
            new[k] = 'e'
        elif d[k] == 2:
            a, b = right[k - 1], left[(k + 1) % N]
            if last(k - 1) or first(k + 1):
                assert not (a and b)
                new[k] = 'e'
            elif a and b:
                full.append(k)
            else:
                new[k] = 'R' if a else 'L' if b else 'B'
        else:
            r, l = first(k + 1), last(k - 1)
            y1 = r if T[k - 1] in 'BR' else 1 - r
            y2 = l if T[(k + 1) % N] in 'BL' else 1 - l
            if y1 and y2:
                full.append(k)
            else:
                new[k] = 'R' if y1 else 'L' if y2 else 'e'
    gone = {j % N for k in full for j in (k, k + 1)}
    assert len(gone) == 2 * len(full)
    keep = [k for k in range(N) if k not in gone]
    return ([Q[k] for k in keep], [new[k] for k in keep]) if keep else None


def check(n):
    """All states of n cells: Lemma 2 along the whole orbit, Lemma 3, and which numbers of balls occur in the end."""
    steps = 0
    end = collections.Counter()
    for x0 in itertools.product((0, 1), repeat=n):
        if len(set(x0)) == 1:
            continue
        x, (P, T), seen = x0, plain_picture(x0), set()
        rho = len(P) // 2
        while True:
            assert state_of(P, T, n) == x
            key = tuple(p - P[0] + P[0] % n for p in P), tuple(T)
            if key in seen:
                break
            seen.add(key)
            N, r, x = len(P), step(P, T, n), F(x)
            steps += 1
            if r is None:
                assert set(x) == {1}
                P = []
                break
            P, T = r
            assert len(P) <= N and not any(t == 'e' and (P[k + 1] if k < len(P) - 1 else P[0] + n) == P[k] for k, t in enumerate(T))
        assert quiet(x) if n > 3 * len(P) or n > 6 * rho else True                   # Lemma 3
        end[(len(P), 'quiet' if quiet(x) else 'not quiet')] += 1
    return steps, end


if __name__ == '__main__':
    for n in range(3, (int(sys.argv[1]) if len(sys.argv) > 1 else 16) + 1):
        steps, end = check(n)
        print('n = %d: all states, %d steps of pictures; at the end (number of balls, kind): %s' % (
            n, steps, ', '.join('%d %s: %d' % (N, q, c) for (N, q), c in sorted(end.items()))), flush=True)
