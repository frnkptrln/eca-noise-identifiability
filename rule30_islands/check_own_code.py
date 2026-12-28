"""Second computation of the finite part of README.md, written without islands.py.

Run: python3 check_own_code.py     (standard library only, about a second; the output is in check_own_code.txt)

1. The strip of six cells right of the centre, driven by the four words with a minimum gap; the cell beyond the strip is free.
2. The same decoder on long random right halves, driven by random words and gaps: no strip and no sets of states.
3. The two facts about the single black cell that the last step of the proof uses.
"""
import random
from itertools import product

WORDS = ('11', '1011', '10011', '11011')


def step(states, centre):
    new = set()
    for s in states:
        for free in (0, 1):
            row = (centre,) + s + (free,)
            new.add(tuple(row[i - 1] ^ (row[i] | row[i + 1]) for i in range(1, 7)))
    return frozenset(new)


def read(states, word):
    for bit in word:
        states = step(states, int(bit))
    return states


def after_gap(states, minimum):
    """Union over all gaps of at least `minimum` zeros. The sequence of sets repeats, so finitely many suffice."""
    for _ in range(minimum):
        states = step(states, 0)
    union, seen = set(), set()
    while states not in seen:
        seen.add(states)
        union |= states
        states = step(states, 0)
    return union


def strip(minimum):
    """Sizes of the sets at the starts of successive words, and the neighbour for each four preceding centre bits."""
    states, sizes = frozenset(product((0, 1), repeat=6)), []
    while True:
        new = frozenset().union(*(after_gap(read(states, w), minimum) for w in WORDS))
        sizes.append(len(new))
        if new == states:
            break
        states = new
    decoder = {}
    for word in WORDS:
        now, past = states, '0000'
        for bit in word:
            decoder.setdefault(past, set()).update(s[0] for s in now)
            now, past = step(now, int(bit)), (past + bit)[-4:]
        seen = set()
        while (now, past) not in seen:
            seen.add((now, past))
            decoder.setdefault(past, set()).update(s[0] for s in now)
            now, past = step(now, 0), (past + '0')[-4:]
    return sizes, decoder


def random_drives(decoder, runs, width=300, words=14):
    """From the fourth word on, compare the neighbour with the decoder. Bit i of `right` is the cell at i + 1."""
    rng, compared = random.Random(30), 0
    for _ in range(runs):
        right, centre, fourth = rng.getrandbits(width), '', 0
        for k in range(words):
            fourth = len(centre) if k == 3 else fourth
            centre += rng.choice(WORDS) + '0' * (9 + min(int(rng.expovariate(0.3)), 40))
        for t, bit in enumerate(centre):
            if t >= fourth:
                assert {right & 1} == decoder[centre[t - 4:t]]
                compared += 1
            beyond = right | rng.getrandbits(1) << width
            right = ((right << 1 | int(bit)) ^ (right | beyond >> 1)) & ((1 << width) - 1)
    return compared


if __name__ == '__main__':
    for minimum in range(6, 13):
        sizes, decoder = strip(minimum)
        unique = all(len(v) == 1 for v in decoder.values())
        print(f'minimum gap {minimum:2d}: states at the starts of the words {sizes}, neighbour fixed by four centre bits: {unique}')
        if minimum == 9:
            nine = decoder
            assert unique and sizes == [28, 16, 11, 11]
    zero = sorted(k for k, v in nine.items() if v == {0})
    print('neighbour 0 after', zero, '; neighbour 1 after', sorted(k for k, v in nine.items() if v == {1}))
    three = {}
    for past, value in nine.items():
        three.setdefault(past[1:], set()).update(value)
    print('three centre bits would be enough:', all(len(v) == 1 for v in three.values()))
    print('random right halves:', random_drives(nine, 2000), 'comparisons, no difference')

    row = {0: 1}
    for t in range(1, 401):
        get = lambda p: row.get(p, 0)
        new = {p: get(p - 1) ^ (get(p) | get(p + 1)) for p in range(-t, t + 1)}
        assert new[-t] == 1 and all(get(p - 1) == new[p] ^ (get(p) | get(p + 1)) for p in new)
        row = new
    print('single black cell, 400 steps: the left front is black, and each cell follows from its two right neighbours in time')
