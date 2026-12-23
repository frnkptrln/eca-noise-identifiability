"""check_preimages.py -- rule 22: the preimages of the states of the cycles of Theorem 5 (PROOF_22_all.md).

Lemma I of the document: a state of a cycle of type U2, U4, U7 or U7' has exactly one preimage, on every ring.
Two checks.
(1) For every ring at once: for a word q of length p, the spatially periodic preimages of the repetition of q are
    the closed walks of the graph with the nodes (i mod p, a, b) (a, b = the preimage at the cells i, i + 1) and the
    edges (i, a, b) -> (i + 1, b, c) for which the rule maps (a, b, c) to q_(i+1).  The program lists the strongly
    connected components that have an edge; if there is exactly one and it is a circuit of length p, the repetition
    of q has exactly one preimage on every ring on which it exists.
(2) Brute force on the rings of at most NMAX cells: the number of preimages of the repetition of q.
Usage: python3 check_preimages.py NMAX
"""
import itertools
import sys

TYPES = [('U2', '01'), ('U4', '0011'), ('U7', '0001011'), ("U7'", '0001101'), ('U8a', '00000011'), ('U8a', '00001001'), ('U8a', '00111111'),
         ('U8b', '00000101'), ('U8b', '00011011'), ('U10', '0000001001'), ('U10', '0000111111'), ('U11', '00001001111'), ("U11'", '00001111001')]


def f(a, b, c):
    return 1 if a + b + c == 1 else 0


def step(x):
    n = len(x)
    return tuple(f(x[i - 1], x[i], x[(i + 1) % n]) for i in range(n))


def periodic_preimages(q):
    """(number of components with an edge, list of (nodes, edges) of them)"""
    p = len(q)
    nodes = [(i, a, b) for i in range(p) for a in (0, 1) for b in (0, 1)]
    succ = {v: [] for v in nodes}
    for (i, a, b) in nodes:
        for c in (0, 1):
            if f(a, b, c) == int(q[(i + 1) % p]):
                succ[(i, a, b)].append(((i + 1) % p, b, c))
    reach = {}
    for v in nodes:
        seen, stack = set(), [v]
        while stack:
            w = stack.pop()
            for z in succ[w]:
                if z not in seen:
                    seen.add(z); stack.append(z)
        reach[v] = seen
    comps, done = [], set()
    for v in nodes:
        if v in done or v not in reach[v]:
            continue
        comp = {w for w in reach[v] if v in reach[w]}
        done |= comp
        edges = sum(1 for w in comp for z in succ[w] if z in comp)
        comps.append((len(comp), edges))
    return comps


def main():
    nmax = int(sys.argv[1])
    print("type  word  components_with_an_edge(nodes,edges)  unique_preimage_on_every_ring  preimages_on_small_rings(n:count)")
    ok = True
    for name, q in TYPES:
        comps = periodic_preimages(q)
        unique = comps == [(len(q), len(q))]
        counts = []
        k = 1
        while k * len(q) <= nmax:
            n = k * len(q)
            if n >= 3:
                target = tuple(int(ch) for ch in q * k)
                cnt = sum(1 for x in itertools.product((0, 1), repeat=n) if step(x) == target)
                counts.append("%d:%d" % (n, cnt))
                if unique and cnt != 1:
                    ok = False
            k += 1
        if name in ('U2', 'U4', 'U7', "U7'") and not unique:
            ok = False
        print(name, q, comps, unique, ' '.join(counts))
    print("the four types U2, U4, U7, U7' have a unique preimage, and the brute force agrees:", ok)


if __name__ == '__main__':
    main()
