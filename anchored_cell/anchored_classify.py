"""Exact finite-horizon census of elementary CA, observed at one anchored site.

A test sets x(0)=1 and chooses the remaining initial cells freely. It reads
only the value at position 0 after a positive number of synchronous updates.
Every word of length 2*t+1 can be extended by zeros to a finite seed.
"""

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product


def local_observation(rule, word):
    """Output at the tip of an odd-width binary light cone, left to right."""
    row = tuple(word)
    if not 0 <= rule < 256:
        raise ValueError("rule must be between 0 and 255")
    if len(row) % 2 != 1 or any(bit not in (0, 1) for bit in row):
        raise ValueError("an odd, nonempty binary word is required")
    while len(row) > 1:
        row = tuple(
            (rule >> (4 * left + 2 * middle + right)) & 1
            for left, middle, right in zip(row, row[1:], row[2:])
        )
    return row[0]


@lru_cache(maxsize=None)
def test_words(time, max_extra=None, anchor=1):
    """Inputs for one observation time, optionally limiting extra black cells."""
    return tuple(
        surroundings[:time] + (anchor,) + surroundings[time:]
        for surroundings in product((0, 1), repeat=2 * time)
        if max_extra is None or sum(surroundings) <= max_extra
    )


def code(rule, time, anchor=1, max_extra=None):
    """Pack a rule's responses into one integer, bit i for test_words()[i]."""
    return sum(
        local_observation(rule, word) << i
        for i, word in enumerate(test_words(time, max_extra, anchor))
    )


def partition(horizon, max_extra=None, anchor=1):
    """Partition all 256 rules using all permitted tests at times 1..horizon."""
    if horizon < 0 or (max_extra is not None and max_extra < 0) or anchor not in (0, 1):
        raise ValueError("invalid observation settings")
    groups = [tuple(range(256))]
    for time in range(1, horizon + 1):
        refined = []
        for group in groups:
            if len(group) == 1:
                refined.append(group)
                continue
            by_output = defaultdict(list)
            for rule in group:
                by_output[code(rule, time, anchor, max_extra)].append(rule)
            refined.extend(tuple(rules) for rules in by_output.values())
        groups = refined
    return tuple(sorted(groups))


PERSISTENT_PAIRS = ((1, 51), (156, 157), (178, 179), (198, 199))
BLACK_PERSISTENT = tuple(rule for rule in range(256) if rule & 204 == 204)


def verify_census():
    baseline = partition(3)
    non_singletons = tuple(group for group in baseline if len(group) > 1)
    assert set(non_singletons) == set(PERSISTENT_PAIRS + (BLACK_PERSISTENT,))
    assert Counter(map(len, baseline)) == {1: 232, 2: 4, 16: 1}
    counts = tuple(len(partition(time)) for time in (1, 2, 3))
    assert counts == (16, 199, 237)
    counts_by_budget = tuple(len(partition(3, max_extra=k)) for k in range(5))
    assert counts_by_budget == (8, 162, 234, 236, 237)
    assert partition(3, max_extra=4) == baseline
    assert (76, 77) in partition(3, max_extra=3)
    assert [local_observation(rule, (1, 1, 1, 1, 1)) for rule in (76, 77)] == [0, 1]
    assert any(0 in group and 2 in group for group in partition(2))
    assert [local_observation(rule, (0, 0, 0, 1, 0, 0, 1)) for rule in (0, 2)] == [0, 1]
    return counts, counts_by_budget, non_singletons


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="print every non-singleton class")
    args = parser.parse_args()
    times, budgets, groups = verify_census()
    print("Cumulative classes through times 1, 2, 3:", times)
    print("Classes by time 3 with 0, 1, 2, 3, 4 extra black cells:", budgets)
    if args.list:
        for group in groups:
            print(" ".join(str(rule) for rule in group))
