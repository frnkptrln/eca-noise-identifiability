"""Find a smallest fixed panel of initial conditions for the three-tick assay.

All three readouts are collected on each fresh run. The same panel must work
for every rule, using at most four additional initially black sites per run.
"""

from functools import lru_cache
from itertools import combinations, product
from anchored_classify import local_observation, partition, test_words


def transcript(rule, word):
    return tuple(local_observation(rule, word[3 - t:4 + t]) for t in (1, 2, 3))


def constraints(words, representatives):
    rows = [tuple(transcript(rule, word) for word in words) for rule in representatives]
    distinct = {sum(1 << i for i, (x, y) in enumerate(zip(left, right)) if x != y)
                for left, right in combinations(rows, 2)}
    assert 0 not in distinct
    # If two requirements are nested, meeting the smaller one meets both.
    minimal = []
    for mask in sorted(distinct, key=lambda x: (bin(x).count("1"), x)):
        if not any(mask & m == m for m in minimal):
            minimal.append(mask)
    return minimal


def smallest_panel(masks, count):
    coverage = [sum(1 << j for j, mask in enumerate(masks) if mask & (1 << i))
                for i in range(count)]
    options = [[i for i in range(count) if (mask >> i) & 1] for mask in masks]

    @lru_cache(maxsize=None)
    def try_budget(todo, budget):
        if not todo:
            return ()
        if budget == 0:
            return None
        # A collection of disjoint requirements needs one different word each.
        used = 0
        required = 0
        for j, mask in enumerate(masks):
            if todo & (1 << j) and not mask & used:
                used |= mask
                required += 1
        if required > budget:
            return None
        # In every solution at least one choice must cover this requirement.
        first = (todo & -todo).bit_length() - 1
        for i in options[first]:
            suffix = try_budget(todo & ~coverage[i], budget - 1)
            if suffix is not None:
                return (i,) + suffix
        return None

    all_requirements = (1 << len(masks)) - 1
    for budget in range(count + 1):
        result = try_budget(all_requirements, budget)
        if result is not None:
            return result
    raise AssertionError("all candidate words together must distinguish the classes")


def verify():
    words = test_words(3, max_extra=4)
    classes = partition(3)
    requirements = constraints(words, [group[0] for group in classes])
    indices = smallest_panel(requirements, len(words))
    panel = [words[i] for i in sorted(indices)]
    observed = {}
    for rule in range(256):
        fingerprint = tuple(transcript(rule, word) for word in panel)
        observed.setdefault(fingerprint, []).append(rule)
    assert set(map(tuple, observed.values())) == set(classes)
    assert len(panel) == 9
    verify_eight_impossible(words, requirements)
    return ["".join(map(str, word)) for word in panel]


def verify_eight_impossible(words, requirements):
    """Cross-check optimality without the branch-and-bound optimizer.

    These eight genuine rule pairs require disjoint groups of probes. Any
    working panel of size eight must pick one probe from each group.
    """
    pairs = ((76, 77), (214, 215), (212, 213), (0, 32),
             (140, 141), (77, 93), (0, 16), (156, 172))
    groups = []
    seen = set()
    for r, s in pairs:
        group = [i for i, word in enumerate(words) if transcript(r, word) != transcript(s, word)]
        assert group and seen.isdisjoint(group)
        seen.update(group)
        groups.append([1 << i for i in group])
    count = 0
    for choice in product(*groups):
        trial_set = sum(choice)
        assert any(not mask & trial_set for mask in requirements)
        count += 1
    assert count == 211680


if __name__ == "__main__":
    panel = verify()
    print(f"Smallest fixed panel under the stated constraints: {len(panel)} runs")
    for word in panel:
        print(word)
