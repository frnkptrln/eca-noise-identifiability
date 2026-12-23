#!/usr/bin/env python3
"""u11_trees.py -- verification session, own program.
The tree of all states whose orbit ends on the cycle of the repetition of 00001001111, on rings of 11, 22, ..., NMAX
cells, built backwards from the eleven states of the cycle by enumerating preimages (a preimage is fixed by two
neighbouring cells, except that after two ones over a zero of the image the next cell is free).
Lemma II says that the height is at most 10 on every ring.  Also for the other types (heights for information)."""
import sys
def preimages(y, n):
    """all x in {0,1}^n (tuple) with F(x) = y on the ring"""
    out = []
    for x0 in (0, 1):
        for x1 in (0, 1):
            # x[i+1] from x[i-1], x[i], y[i], i = 1..n-2 ; then check cells n-1 and 0
            stack = [(1, [x0, x1])]
            while stack:
                i, x = stack.pop()
                if i == n - 1:
                    # check cell n-1: (x[n-2], x[n-1], x[0]) and cell 0: (x[n-1], x[0], x[1])
                    if ((x[n-2] + x[n-1] + x[0] == 1) == (y[n-1] == 1)) and ((x[n-1] + x[0] + x[1] == 1) == (y[0] == 1)):
                        out.append(tuple(x))
                    continue
                s = x[i-1] + x[i]
                if y[i] == 1:
                    if s == 2: continue
                    stack.append((i + 1, x + [1 - s]))
                else:
                    if s == 0: stack.append((i + 1, x + [0]))
                    elif s == 1: stack.append((i + 1, x + [1]))
                    else:
                        stack.append((i + 1, x + [0])); stack.append((i + 1, x + [1]))
    return out
def F(x):
    n = len(x); return tuple(1 if x[i-1] + x[i] + x[(i+1) % n] == 1 else 0 for i in range(n))
def tree(word, n, cap=400000):
    x = tuple(int(ch) for ch in word * (n // len(word)))
    cyc = [x]; y = F(x)
    while y != x: cyc.append(y); y = F(y)
    cs = set(cyc); level = list(cyc); depth = 0; total = len(cyc); seen = set(cyc)
    while level:
        nxt = []
        for s in level:
            for p in preimages(s, n):
                if p not in seen:
                    seen.add(p); nxt.append(p)
        if not nxt: break
        depth += 1; total += len(nxt); level = nxt
        if total > cap: return len(cyc), total, depth, False
    return len(cyc), total, depth, True
if __name__ == '__main__':
    print("word n states_of_the_cycle states_that_end_on_it height complete")
    for word, ns in (('00001001111', range(11, 100, 11)), ('00001111001', (11, 22, 33)), ('0001011', (7, 14, 21, 28)), ('0011', (4, 8, 12, 16, 20)), ('01', (4, 6, 8, 10, 12)),
                     ('00000101', (8, 16, 24, 32)), ('00000011', (8, 16)), ('0000001001', (10, 20))):
        for n in ns:
            c, tot, d, comp = tree(word, n)
            print(word, n, c, tot, d, comp, flush=True)
