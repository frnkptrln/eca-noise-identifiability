"""Find and independently replay an optimal adaptive three-tick assay.

Each fresh run sets the seven initial sites at positions -3 through 3.
The sensor at 0 starts black. At most four other sites start black. The
decision tree reads all three center bits before choosing the next run.
"""

import argparse
import json
from collections import Counter
from functools import lru_cache

from anchored_classify import partition, test_words
from panel import transcript


popcount = getattr(int, "bit_count", lambda value: bin(value).count("1"))


def bits(outcome):
    return "".join(str(bit) for bit in outcome)


def solve():
    words = test_words(3, max_extra=4)
    classes = partition(3)
    all_classes = (1 << len(classes)) - 1
    fibers = []
    for word in words:
        groups = [0] * 8
        for i, group in enumerate(classes):
            output = int(bits(transcript(group[0], word)), 2)
            groups[output] |= 1 << i
        fibers.append(groups)

    @lru_cache(maxsize=None)
    def choose(candidates, remaining):
        """Return a successful test, -1 for a singleton, or None if impossible."""
        size = popcount(candidates)
        if size == 1:
            return -1
        if size > 8 ** remaining or remaining == 0:
            return None

        # A test partitions candidates by response. All nonempty children
        # must themselves admit a strategy within the remaining budget.
        # Order tests by balance and children by size for speed only.
        options = []
        limit = 8 ** (remaining - 1)
        for index, groups in enumerate(fibers):
            children = [candidates & group for group in groups if candidates & group]
            sizes = [popcount(child) for child in children]
            if len(children) < 2 or max(sizes) > limit:
                continue
            children.sort(key=popcount, reverse=True)
            options.append((max(sizes), sum(n * n for n in sizes), index, children))
        for _, _, index, children in sorted(options):
            if all(choose(child, remaining - 1) is not None for child in children):
                return index
        return None

    def build(candidates, remaining):
        index = choose(candidates, remaining)
        if index == -1:
            return {"rules": list(classes[candidates.bit_length() - 1])}
        assert index is not None
        return {
            "seed": bits(words[index]),
            "outcomes": {
                format(output, "03b"): build(candidates & group, remaining - 1)
                for output, group in enumerate(fibers[index]) if candidates & group
            },
        }

    for depth in range(len(words) + 1):
        if choose(all_classes, depth) is not None:
            return depth, build(all_classes, depth)
    raise AssertionError("using all distinct words is always sufficient")


def verify(tree, depth):
    """Replay the actual automata for every rule, including class nonrepresentatives."""
    groups = partition(3)
    expected = {rule: group for group in groups for rule in group}
    lengths = {}
    for rule in range(256):
        node = tree
        runs = 0
        while "seed" in node:
            word = tuple(map(int, node["seed"]))
            assert len(word) == 7 and word[3] == 1 and sum(word) <= 5
            node = node["outcomes"][bits(transcript(rule, word))]
            runs += 1
        assert tuple(node["rules"]) == expected[rule]
        lengths[expected[rule]] = runs
    assert len(lengths) == 237 and max(lengths.values()) == depth
    return dict(sorted(Counter(lengths.values()).items()))


def two_run_residual():
    """Smallest worst-case number of classes left after two adaptive trials.

    Compute this independently of the tree search. For each initial seed and
    each of its possible outputs, choose the second seed that minimizes the
    largest remaining bucket. The first seed faces its worst first output.
    """
    words = test_words(3, max_extra=4)
    representatives = [group[0] for group in partition(3)]
    outputs = [tuple(transcript(rule, word) for rule in representatives)
               for word in words]

    def best_second_size(candidates):
        return min(max(Counter(second[i] for i in candidates).values())
                   for second in outputs)

    worst_for_first = []
    for first in outputs:
        groups = {}
        for i, result in enumerate(first):
            groups.setdefault(result, []).append(i)
        worst_for_first.append(max(best_second_size(group) for group in groups.values()))
    return min(worst_for_first)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit the full verified tree")
    args = parser.parse_args()
    depth, tree = solve()
    histogram = verify(tree, depth)
    residual = two_run_residual()
    assert residual == 9
    if args.json:
        print(json.dumps(tree, indent=2))
    else:
        print(f"Optimal adaptive worst case: {depth} fresh runs")
        print(f"Initial seed: {tree['seed']}")
        print(f"Observable classes by runs used: {histogram}")
        print(f"Minimum worst-case candidates remaining after two adaptive runs: {residual}")
