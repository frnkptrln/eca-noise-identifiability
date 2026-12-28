"""Second computation of the numbers in README.md, written without the other scripts of this folder.

Run: python3 check_own_code.py     (standard library only, a few seconds; the output is in check_own_code.txt)

All starts are evolved at once: the cell at one site is an integer whose bit i is its value in start number i.
"""
from itertools import combinations, product


def starts(horizon, extra=None):
    """Words on the sites -horizon..horizon with a black cell at 0 and at most `extra` further black cells."""
    words = []
    for bits in product((0, 1), repeat=2 * horizon):
        if extra is None or sum(bits) <= extra:
            words.append(bits[:horizon] + (1,) + bits[horizon:])
    return words


def columns(words):
    """One integer per site; its bit i is the cell in start number i."""
    return [int(''.join(str(w[j]) for w in reversed(words)), 2) for j in range(len(words[0]))]


def readings(rule, words, row=None):
    """The cell at 0 after 1, 2, ..., horizon steps, each as one integer over all starts."""
    full = (1 << len(words)) - 1
    row, out = row or columns(words), []
    while len(row) > 1:
        new = []
        for a, b, c in zip(row, row[1:], row[2:]):
            value = 0
            for code in range(8):
                if rule >> code & 1:
                    value |= (a if code & 4 else full ^ a) & (b if code & 2 else full ^ b) & (c if code & 1 else full ^ c)
            new.append(value)
        row = new
        out.append(row[len(row) // 2])
    return tuple(out)


def classes(horizon, extra=None):
    words, found = starts(horizon, extra), {}
    row = columns(words)
    for rule in range(256):
        found.setdefault(readings(rule, words, row), []).append(rule)
    return sorted(found.values())


def outcomes(words, rules):
    """table[test][rule index] = the three readings of that test as a number 0..7."""
    table = [[0] * len(rules) for _ in words]
    for r, rule in enumerate(rules):
        for step, value in enumerate(readings(rule, words)):
            for i in range(len(words)):
                table[i][r] |= (value >> i & 1) << (2 - step)
    return table


def smallest_fixed_plan(table):
    """Fewest tests that separate every pair of classes: exact search for a smallest hitting set."""
    n = len(table[0])
    needs = {sum(1 << t for t, row in enumerate(table) if row[i] != row[j]) for i, j in combinations(range(n), 2)}
    assert 0 not in needs
    minimal = []
    for need in sorted(needs, key=lambda x: bin(x).count('1')):
        if not any(m & need == m for m in minimal):
            minimal.append(need)

    def search(open_needs, budget, banned):
        if not open_needs:
            return []
        disjoint, used = 0, 0
        for need in open_needs:
            if not need & used:
                used |= need
                disjoint += 1
        if disjoint > budget:
            return None
        need = min(open_needs, key=lambda x: bin(x & ~banned).count('1')) & ~banned
        while need:
            test = need & -need
            need ^= test
            rest = search([x for x in open_needs if not x & test], budget - 1, banned)
            if rest is not None:
                return [test.bit_length() - 1] + rest
            banned |= test
            if any(x & ~banned == 0 for x in open_needs):
                return None
        return None

    budget = 1
    while (plan := search(minimal, budget, 0)) is None:
        budget += 1
    return plan


def smallest_adaptive_depth(table):
    """Fewest tests in the worst case if each test may depend on the readings before it: exact search with memory."""
    parts = []
    for row in table:
        by_reading = {}
        for i, value in enumerate(row):
            by_reading[value] = by_reading.get(value, 0) | 1 << i
        parts.append(list(by_reading.values()))
    memory = {}

    def possible(candidates, depth):
        size = bin(candidates).count('1')
        if size <= 1:
            return True
        if size > 8 ** depth:
            return False
        if (candidates, depth) not in memory:
            memory[candidates, depth] = any(
                len(pieces) > 1 and all(possible(p, depth - 1) for p in sorted(pieces, key=lambda p: -bin(p).count('1')))
                for pieces in ([candidates & p for p in part if candidates & p] for part in parts))
        return memory[candidates, depth]

    depth = 0
    while not possible((1 << len(table[0])) - 1, depth):
        depth += 1
    return depth


if __name__ == '__main__':
    counts = [len(classes(t)) for t in range(1, 9)]
    print('classes, any start with a black cell at 0, last reading at step 1..8:', counts)
    assert counts == [16, 199] + [237] * 6
    large = [c for c in classes(3) if len(c) > 1]
    assert large == [c for c in classes(8) if len(c) > 1]
    print('classes with more than one rule:', large)
    for horizon in (3, 6):
        budget = [len(classes(horizon, k)) for k in range(5)]
        print(f'classes with at most 0..4 further black cells, last reading at step {horizon}:', budget)
    assert [76, 77] in classes(6, 3)

    rules = [c[0] for c in classes(3)]
    for name, words in (('at most four further black cells', starts(3, 4)), ('any start', starts(3))):
        table = outcomes(words, rules)
        plan = smallest_fixed_plan(table)
        assert len({tuple(table[t][r] for t in plan) for r in range(len(rules))}) == 237
        print(f'three readings per test, {name} ({len(words)} starts): fixed plan {len(plan)} tests, '
              f'adaptive {smallest_adaptive_depth(table)} tests')

    left = classes(3)
    for test in ('0111101', '0001011', '0001101'):
        word = [tuple(map(int, test))]
        seen = readings(30, word)
        left = [c for c in left if readings(c[0], word) == seen]
        print('rule 30, start', test, 'readings', ''.join(map(str, seen)), 'classes left', len(left), left if len(left) < 4 else '')
    print('rule 86, start 0111101 readings', ''.join(map(str, readings(86, [(0, 1, 1, 1, 1, 0, 1)]))))
