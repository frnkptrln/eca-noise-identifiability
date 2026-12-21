"""k_v and k* of rule 26 for small n, straight from the definitions of Section 2 of the paper.

R(C -> .) by 0-1 breadth-first search on all states (a step x -> F(x) + flips costs the number of flips);
gamma(C) = least weight of a spanning in-tree rooted at C, with the weights V(C, C'), by the algorithm of Chu, Liu and Edmonds;
k_v = min over C of [gamma(C) + R(C -> D_v)] - min gamma.  Compared with Theorem 6 of PROOF_26_all.md.
"""
import os, sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wave26 import in_W, kstar, power_of_two


def in_tree(V, root):                       # weight of a cheapest spanning in-tree: every other node gets one edge out
    nodes = list(range(len(V)))
    w = {(a, b): V[a][b] for a in nodes for b in nodes if a != b}
    total = 0
    while True:
        out = {}
        for (a, b), c in w.items():
            if a != root and (a not in out or c < w[a, out[a]]):
                out[a] = b
        total += sum(w[a, b] for a, b in out.items())
        comp, ids, on_cycle = {}, 0, False
        for a in nodes:                     # contract the circuits of the chosen edges
            path, b = [], a
            while b != root and b not in comp and b not in path:
                path.append(b)
                b = out[b]
            if b in path:
                for q in path[path.index(b):]:
                    comp[q] = ids
                ids, on_cycle = ids + 1, True
                path = path[:path.index(b)]
            for q in path:
                comp[q] = ids
                ids += 1
        if not on_cycle:
            return total
        comp[root] = ids
        new = {}
        for (a, b), c in w.items():
            if comp[a] != comp[b]:
                red = c - (w[a, out[a]] if a != root else 0)
                if red < new.get((comp[a], comp[b]), 10 ** 9):
                    new[comp[a], comp[b]] = red
        w, nodes, root = new, list(range(ids + 1)), ids


def indices(n):
    N = 1 << n
    bit = lambda x, i: x >> (i % n) & 1
    F = [sum((26 >> (4 * bit(x, i - 1) + 2 * bit(x, i) + bit(x, i + 1)) & 1) << i for i in range(n)) for x in range(N)]
    codes = [{4 * bit(x, i - 1) + 2 * bit(x, i) + bit(x, i + 1) for i in range(n)} for x in range(N)]
    cycle, number = [-1] * N, 0
    for x in range(N):
        seen, y = {}, x
        while y not in seen and cycle[y] < 0:
            seen[y] = 1
            y = F[y]
        if cycle[y] < 0:
            while cycle[y] < 0:
                cycle[y] = number
                y = F[y]
            number += 1
    on = [-1] * N                           # states on a cycle: y is periodic iff its orbit returns to it
    for x in range(N):
        y = x
        for _ in range(N):
            y = F[y]
            if y == x or cycle[x] < 0:
                break
        if y == x:
            on[x] = cycle[x]
    V, R = [], []
    for c in range(number):
        dA, dB, q = [99] * N, [99] * N, deque()
        for x in range(N):
            if on[x] == c:
                dA[x] = 0
                q.append((0, x, 0))
        while q:
            d, x, layer = q.popleft()
            if layer == 0:
                if d > dA[x]:
                    continue
                if d < dB[F[x]]:
                    dB[F[x]] = d
                    q.appendleft((d, F[x], 1))
            else:
                if d > dB[x]:
                    continue
                if d < dA[x]:
                    dA[x] = d
                    q.appendleft((d, x, 0))
                for j in range(n):
                    y = x ^ 1 << j
                    if d + 1 < dB[y]:
                        dB[y] = d + 1
                        q.append((d + 1, y, 1))
        v = [99] * number
        r = [99] * 8
        for x in range(N):
            if on[x] >= 0:
                v[on[x]] = min(v[on[x]], dA[x])
            for k in codes[x]:
                r[k] = min(r[k], dA[x])
        V.append(v)
        R.append(r)
    gamma = [in_tree(V, c) if number > 1 else 0 for c in range(number)]
    low = min(gamma)
    return number, sum(g == low for g in gamma), [min(gamma[c] + R[c][v] for c in range(number)) - low for v in range(8)]


def expected(n):                            # Theorem 6 and, for n = 2^k >= 8, Proposition 5.8(a)
    if n == 4:
        return None
    return ([0] + [1] * 6 if power_of_two(n) else [0] * 7) + [kstar(n)]


if __name__ == '__main__':
    for n in range(3, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 13):
        m, sel, k = indices(n)
        e = expected(n)
        ok = max(k) == kstar(n) and (e is None or e == k)
        print('n = %2d: %3d cycles, %3d selected, k_000 .. k_111 = %s, k* = %d, n in W: %s, Theorem 6: %s'
              % (n, m, sel, k, max(k), 'yes' if in_W(n) else 'no', 'agrees' if ok else 'DISAGREES'), flush=True)
