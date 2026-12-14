"""Independent test of Theorem Z(a): the whole basin of the zero state by backward search, then all its single flips.

Usage: python 03_basin_backward.py N [N ...]        (appends to out/03_basin_backward.jsonl; one process)

Uses neither the description of the periodic states nor Lemmas 1 to 6. For the ring size n:
 1. B = set of all states whose orbit ends in 0, by breadth-first search over preimages starting from 0
    (preimages of a state are enumerated cell by cell: given x_(i-1), x_i the rule and the target determine x_(i+1)
    except after 0 1, where both values give 1). The levels are counted.
 2. For every z in B and every cell j: y = z + e_j. An edge C -> {0} of G1 exists iff some such y is periodic and
    not in B (paper, lem:edge: y periodic, y != 0, orbit of y + e_j ends in 0; a periodic state in B is 0 itself).
    y is tested for periodicity by following its orbit until a state repeats.
Output: size of B, depth, number of pairs (z, j) with z + e_j periodic and != 0 (= number of pairs (y, j) that give
an edge into {0}), the distinct states y, and the prediction of Theorem Z ("> 0 iff n in {5, 7, 8} or n = 2^m, m odd").
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r94  # noqa: E402

CAP = 30_000_000


def preimages(t, n):
    """all states s with F s = t."""
    tb = [(t >> i) & 1 for i in range(n)]
    out = []
    for a0 in (0, 1):
        for b0 in (0, 1):
            # cells 0 and 1 are a0, b0; extend cell by cell: the cell i+1 is constrained by the target at cell i
            stack = [(1, a0, b0, a0 | (b0 << 1))]
            while stack:
                i, a, b, acc = stack.pop()      # cells i-1 = a, i = b are fixed; acc holds the cells 0..i
                if i == n - 1:
                    # close the ring: targets at the cells n-1 (neighbours n-2, 0) and 0 (neighbours n-1, 1)
                    if r94.step(acc, n) == t:
                        out.append(acc)
                    continue
                want = tb[i]
                if a == 0 and b == 1:
                    if want == 1:
                        stack.append((i + 1, b, 0, acc))
                        stack.append((i + 1, b, 1, acc | (1 << (i + 1))))
                    continue
                if a == 0 and b == 0:
                    c = want
                else:                           # a = 1: f(1, b, c) = 1 - c
                    c = 1 - want
                stack.append((i + 1, b, c, acc | (c << (i + 1))))
    return out


def pow2_odd(n):
    m = n.bit_length() - 1
    return n == 1 << m and m % 2 == 1


def run(n):
    t0 = time.perf_counter()
    if n <= 12:                                  # self-test of preimages against the table
        F = r94.F_table(n)
        for t in range(0, 1 << n, max(1, (1 << n) // 500)):
            assert sorted(preimages(t, n)) == sorted(int(s) for s in (F == t).nonzero()[0])
    B = {0}
    frontier = [0]
    levels = [1]
    while frontier:
        nxt = []
        for t in frontier:
            for s in preimages(t, n):
                if s not in B:
                    B.add(s)
                    nxt.append(s)
        if nxt:
            levels.append(len(nxt))
        frontier = nxt
        if len(B) > CAP:
            return dict(n=n, aborted=f'basin larger than {CAP}')
    pairs = 0
    ys = set()
    for z in B:
        for j in range(n):
            y = z ^ (1 << j)
            if y in B:                           # not periodic unless y = 0, and y = 0 is the cycle {0} itself
                continue
            if r94.is_periodic(y, n):
                pairs += 1
                ys.add(y)
    pred = n in (5, 7, 8) or pow2_odd(n)
    rec = dict(n=n, n_mod_3=n % 3, n_mod_8=n % 8, basin_size=len(B), basin_levels=levels,
               pairs_y_j_into_zero=pairs, distinct_y=len(ys),
               y_examples=[r94.s2w(y, n) for y in sorted(ys)[:4]],
               y_occurrences_of_101=sorted({len(r94.occ(y, n)) for y in ys}),
               edge_into_zero=pairs > 0, predicted=pred, ok=(pairs > 0) == pred,
               wall_s=round(time.perf_counter() - t0, 1))
    return rec


def main():
    path = os.path.join(HERE, '..', 'out', '03_basin_backward.jsonl')
    for n in [int(a) for a in sys.argv[1:]]:
        rec = run(n)
        print(json.dumps(rec), flush=True)
        with open(path, 'a') as fh:
            fh.write(json.dumps(rec) + '\n')


if __name__ == '__main__':
    main()
