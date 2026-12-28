"""Verify finite inductive certificates for black-anchored all-time equivalence."""

from collections import defaultdict
from functools import lru_cache
from itertools import product

from anchored_classify import BLACK_PERSISTENT, PERSISTENT_PAIRS, partition


# Class representatives, next member, width, expected size of closed language.
CERTIFICATES = (
    (1, 51, 2, 16),
    (156, 157, 4, 176),
    (178, 179, 3, 42),
    (198, 199, 4, 176),
)


def closed_language(rule, other, width):
    """Overapproximate all width-cell histories and reject any unsafe symbol.

    A symbol packs (initial bit, current bit under rule, current bit under
    other) into 4*initial + 2*current_rule + current_other. Only 0 and 7
    occur at time zero. We never discard old blocks. Any actual output block
    comes from a width+2 input word whose three width-blocks overlap.
    """
    if width < 2:
        raise ValueError("block width must be at least two")

    @lru_cache(maxsize=None)
    def advance(left, middle, right):
        first_input = ((left & 2) << 1) | (middle & 2) | ((right & 2) >> 1)
        second_input = ((left & 1) << 2) | ((middle & 1) << 1) | (right & 1)
        return (middle & 4) | (((rule >> first_input) & 1) << 1) | ((other >> second_input) & 1)

    blocks = set(product((0, 7), repeat=width))
    while True:
        extensions = defaultdict(list)
        for block in blocks:
            extensions[block[:-1]].append(block[-1])

        outputs = set()
        for block in blocks:
            for a in extensions[block[1:]]:
                extended = block + (a,)
                for b in extensions[extended[2:]]:
                    word = extended + (b,)
                    output = tuple(advance(l, m, r) for l, m, r in zip(word, word[1:], word[2:]))
                    if 5 in output or 6 in output:
                        raise ValueError(f"unsafe overapproximation for {rule}/{other} at width {width}")
                    outputs.add(output)
        if outputs <= blocks:
            return frozenset(blocks)
        blocks.update(outputs)


def verify_all_time():
    """Join the finite separation census with a sound all-time upper bound."""
    expected = set(PERSISTENT_PAIRS + (BLACK_PERSISTENT,))
    assert {group for group in partition(3) if len(group) > 1} == expected
    for rule in BLACK_PERSISTENT:
        assert all((rule >> p) & 1 for p in (2, 3, 6, 7))

    results = []
    for rule, other, width, expected_size in CERTIFICATES:
        language = closed_language(rule, other, width)
        assert len(language) == expected_size
        results.append((rule, other, width, len(language)))
    return tuple(results)


if __name__ == "__main__":
    for r, s, width, size in verify_all_time():
        print(f"Rules {r}/{s}: closed width-{width} language, {size} blocks, no disagreement at an initially black site.")
    print("All 16 black-persistent rules agree at every initially black site.")
