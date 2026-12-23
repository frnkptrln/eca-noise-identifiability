"""basin_depth.py -- rule 22: the states whose orbits end on a cycle of type U8a, U8b, U10 or U11 (PROOF_22_all.md,
Section 11, item 4), on small rings: their number and the largest number of steps that such a state needs to reach
the cycle.  The states are found backwards from the cycle, by enumeration of all preimages of a state (the rule
determines the next cell of a preimage from two cells and the image, except after two ones).
The search stops when more than LIMIT states have been found; the line then gives the depth reached.
Usage: python3 basin_depth.py LIMIT
"""
import sys

TYPES = [('U8b', ['00000101', '00011011'], (8, 16, 24, 32, 40)), ('U11', ['00001001111'], (11, 22, 33, 44, 55)),
         ('U8a', ['00000011', '00001001', '00111111'], (8, 16, 24, 32)), ('U10', ['0000001001', '0000111111'], (10, 20, 30))]


def f(a, b, c):
    return 1 if a + b + c == 1 else 0


def step(x):
    n = len(x)
    return tuple(f(x[i - 1], x[i], x[(i + 1) % n]) for i in range(n))


def preimages(q):
    n, out = len(q), []
    for y0 in (0, 1):
        for y1 in (0, 1):
            stack = [(2, [y0, y1])]
            while stack:
                i, y = stack.pop()
                if i == n:
                    if f(y[n - 2], y[n - 1], y[0]) == q[n - 1] and f(y[n - 1], y[0], y[1]) == q[0]:
                        out.append(tuple(y))
                    continue
                for c in (0, 1):
                    if f(y[i - 2], y[i - 1], c) == q[i - 1]:
                        stack.append((i + 1, y + [c]))
    return out


def basin(words, n, limit):
    cyc = set()
    for w in words:
        x = tuple(int(ch) for ch in w * (n // len(w)))
        for r in range(n):                                  # all rotations: all cycles of the type
            y = x[r:] + x[:r]
            while y not in cyc:
                cyc.add(y); y = step(y)
    seen, frontier, depth = set(cyc), list(cyc), 0
    while frontier:
        nxt = []
        for q in frontier:
            for y in preimages(q):
                if y not in seen:
                    seen.add(y); nxt.append(y)
        frontier = nxt
        if nxt:
            depth += 1
        if len(seen) > limit:
            return len(cyc), len(seen), depth, False
    return len(cyc), len(seen), depth, True


def main():
    limit = int(sys.argv[1])
    print("type  n  states_on_the_cycles_of_the_type  states_that_end_on_them  largest_number_of_steps  complete")
    for name, words, ns in TYPES:
        for n in ns:
            c, b, d, done = basin(words, n, limit)
            print(name, n, c, b if done else 'more than %d' % limit, d if done else 'at least %d' % d, done)
            sys.stdout.flush()


if __name__ == '__main__':
    main()
