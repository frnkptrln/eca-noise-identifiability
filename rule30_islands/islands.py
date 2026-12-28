#!/usr/bin/env python3
"""Verify a right-column decoder for four Rule 30 input motifs.

The driving column is any concatenation of the words below separated by
at least nine zeros. Starting with the fourth aligned word, the first cell
to the right is determined by the previous four input bits. Its initial
state and the exterior of the strip can be arbitrary.

Run with Python 3.9 or later: python3 islands.py
"""

import json
from functools import lru_cache
from itertools import product


WIDTH = 6
MIN_GAP = 9
WORDS = ('11', '1011', '11011', '10011')
# Bits of x1 at the times occupied by the input word and its first two zeros.
PROFILES = {'11': '1011', '1011': '100001', '11011': '1011001', '10011': '1001011'}
# The last four inputs, oldest first, for which the current x1 equals zero.
ZERO_HISTORIES = {'0001', '0010', '0101', '1001', '1011', '1101'}
STAGE_MASKS = (0xe08fff130e00304b, 0xe00bff0300000000,
               0x000bff0000000000, 0x000bff0000000000)


@lru_cache(maxsize=None)
def next_states(state, center):
    """Step x1,...,x6 under the known input bit, allowing both exterior bits."""
    outcomes = set()
    for outside in (0, 1):
        row = (center,) + state + (outside,)
        outcomes.add(tuple(a ^ (b | c) for a, b, c in zip(row, row[1:], row[2:])))
    return frozenset(outcomes)


def step(states, center):
    return frozenset(y for x in states for y in next_states(x, center))


def block_image(states, word):
    """All start states of the next word, for every gap length q >= MIN_GAP."""
    for bit in word:
        states = step(states, int(bit))
    for _ in range(MIN_GAP):
        states = step(states, 0)
    seen = {}
    image = set()
    q = MIN_GAP
    while states not in seen:
        seen[states] = q
        image.update(states)
        states = step(states, 0)
        q += 1
    # A full subset has repeated under the deterministic zero-input map.
    # Every future subset has therefore already been included.
    return frozenset(image), (seen[states], q)


def state_mask(states):
    """Bit i represents the strip whose binary expansion x1...x6 equals i."""
    return sum(1 << int(''.join(map(str, state)), 2) for state in states)


def verify_profile(states, word):
    history = '0000'  # Known from the preceding gap.
    outputs = []
    for bit in word + '0000':
        expected = int(history not in ZERO_HISTORIES)
        assert {state[0] for state in states} == {expected}
        outputs.append(str(expected))
        states = step(states, int(bit))
        history = history[1:] + bit
    assert history == '0000' and history not in ZERO_HISTORIES
    assert {state[0] for state in states} == {1}
    # All later zeros preserve x1=1. The input history also stays '0000'.
    assert all(0 ^ (1 | x2) == 1 for x2 in (0, 1))
    assert ''.join(outputs) == PROFILES[word] + '11'


def verify():
    states = frozenset(product((0, 1), repeat=WIDTH))
    stages = []
    for expected in STAGE_MASKS:
        by_word = {w: block_image(states, w) for w in WORDS}
        states = frozenset().union(*(image for image, _ in by_word.values()))
        assert state_mask(states) == expected
        stages.append({'size': len(states), 'mask_hex': f'{expected:016x}',
                       'zero_subset_repeats': {w: r for w, (_, r) in by_word.items()}})
    # Equal second-to-last and last masks prove closure after three words.
    assert STAGE_MASKS[-2] == STAGE_MASKS[-1]
    for word in WORDS:
        verify_profile(states, word)
    return {'width': WIDTH, 'minimum_zero_gap': MIN_GAP, 'block_images': stages,
            'x1_during_word_and_first_two_zeros': PROFILES,
            'previous_four_bits_giving_x1_zero': sorted(ZERO_HISTORIES)}


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))
