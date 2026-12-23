"""poor_sft.py -- rule 22: the configurations on Z all of whose images F^t, 0 <= t <= d, avoid a given code.

For a code v and a depth d let X(v, d) be the set of w in {0,1}^Z such that none of w, Fw, ..., F^d w contains v.
A word u of length m = 2d + 3 is *allowed* if the pyramid over u (row 0 = u, row t+1 = the rule applied to row t,
two cells shorter) has no v in the rows 0..d.  w lies in X(v, d) iff every window of length m of w is allowed.
The graph G(v, d) has the words of length m - 1 as nodes and the allowed words of length m as edges (from the
first m - 1 letters to the last m - 1 letters).  Every w in X(v, d) that is periodic in space is a closed walk of
G(v, d), so it runs inside one strongly connected component.  The program computes the strongly connected
components that contain an edge and reports, for each of them, whether it is a single directed circuit; if all of
them are, the configurations of X(v, d) that are periodic in space are exactly the repetitions of the words read
along these circuits.

If a state x of a ring of n >= 3 cells lies on a cycle of rule 22 none of whose states contains v, its periodic
lift to Z lies in X(v, d) for every d.

Usage: python3 poor_sft.py CODE DMAX        (CODE one of 000, 101, 111, ...; tries d = 1..DMAX and stops at the
first d at which all components are circuits)
"""
import sys


def pyramid_ok(u, m, code, tmin=0):
    """the pyramid over the word u of length m (an integer, first letter = highest bit): no row t >= tmin contains code"""
    a, b, c = (int(ch) for ch in code)
    row, length, t = u, m, 0
    while length >= 3:
        left, mid, right = row >> 2, row >> 1, row
        full = (1 << (length - 2)) - 1
        if t >= tmin:
            hit = (left if a else ~left) & (mid if b else ~mid) & (right if c else ~right) & full
            if hit:
                return False
        row = (left ^ mid ^ right) & ~(left & mid & right) & full
        length -= 2; t += 1
    return True


def allowed_words(code, d, previous=None):
    """the allowed words of length m = 2d + 3, as a sorted list of integers.
    previous = the allowed words of depth d - 1 (length m - 2), if known: a word of length m is allowed iff its
    three windows of length m - 2 are allowed at depth d - 1 and the top row of its pyramid (three cells) is not
    the code."""
    m = 2 * d + 3
    if previous is None:
        return m, [u for u in range(1 << m) if pyramid_ok(u, m, code)]
    prev = set(previous)
    mm = m - 2
    mask = (1 << mm) - 1
    out = []
    for w in previous:
        for l in (0, 1):
            for r in (0, 1):
                u = (l << (m - 1)) | (w << 1) | r
                if (u >> 2) in prev and (u & mask) in prev and pyramid_ok(u, m, code, tmin=d):
                    out.append(u)
    return m, sorted(out)


def components(m, words):
    """strongly connected components with at least one edge, of the graph on (m-1)-words"""
    mask = (1 << (m - 1)) - 1
    succ = {}
    for w in words:
        succ.setdefault(w >> 1, []).append(w & mask)
    nodes = set(succ)
    for vs in succ.values():
        nodes.update(vs)
    # iterative Tarjan
    index, low, onstack, stack, comps = {}, {}, set(), [], []
    counter = 0
    for root in nodes:
        if root in index:
            continue
        work = [(root, iter(succ.get(root, ())))]
        index[root] = low[root] = counter; counter += 1
        stack.append(root); onstack.add(root)
        while work:
            v, it = work[-1]
            advanced = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = counter; counter += 1
                    stack.append(w); onstack.add(w)
                    work.append((w, iter(succ.get(w, ()))))
                    advanced = True
                    break
                elif w in onstack:
                    low[v] = min(low[v], index[w])
            if advanced:
                continue
            work.pop()
            if work:
                p = work[-1][0]
                low[p] = min(low[p], low[v])
            if low[v] == index[v]:
                comp = []
                while True:
                    w = stack.pop(); onstack.discard(w); comp.append(w)
                    if w == v:
                        break
                comps.append(comp)
    out = []
    for comp in comps:
        cs = set(comp)
        edges = sum(1 for v in comp for w in succ.get(v, ()) if w in cs)
        if edges > 0:
            out.append((comp, edges, succ))
    return out


def circuit_word(comp, succ, m):
    """the word read along a directed circuit: one letter per node (its last letter)"""
    cs = set(comp)
    start = min(comp)
    v, letters = start, []
    while True:
        nxt = [w for w in succ.get(v, ()) if w in cs]
        v = nxt[0]
        letters.append(str(v & 1))
        if v == start:
            break
    s = ''.join(letters)
    # least rotation, for a canonical form
    return min(s[i:] + s[:i] for i in range(len(s)))


def step_ring(x, n):
    full = (1 << n) - 1
    l = ((x << 1) | (x >> (n - 1))) & full
    r = ((x >> 1) | (x << (n - 1))) & full
    return (l ^ x ^ r) & ~(l & x & r) & full


def ring_codes(x, n):
    return {((x >> ((i - 1) % n)) & 1, (x >> i) & 1, (x >> ((i + 1) % n)) & 1) for i in range(n)}


def fate(unit, code):
    """the orbit of the repetition of the unit on the ring of p = len(unit) cells (3p cells if p < 3):
    'cycle without the code' if the state is periodic and no state of its cycle contains the code"""
    reps = 1 if len(unit) >= 3 else 3
    word = unit * reps
    n = len(word)
    x0 = int(word, 2)
    seen, x = {}, x0
    while x not in seen:
        seen[x] = len(seen); x = step_ring(x, n)
    if x != x0:
        return 'not periodic (the orbit ends on the cycle of ' + format(x, '0%db' % n) + ')'
    v = tuple(int(ch) for ch in code)
    y, bad = x0, False
    for _ in range(len(seen)):
        bad = bad or (v in ring_codes(y, n)); y = step_ring(y, n)
    return 'periodic, cycle of length %d, %s' % (len(seen), 'some state contains the code' if bad else 'no state contains the code')


def main():
    code, dmax = sys.argv[1], int(sys.argv[2])
    prev = None
    for d in range(1, dmax + 1):
        m, words = allowed_words(code, d, prev)
        prev = words
        comps = components(m, words)
        simple = all(edges == len(comp) for comp, edges, _ in comps)
        print(f"code {code} depth d={d} window m={m}: allowed words {len(words)}, components with an edge {len(comps)}, all of them circuits: {simple}")
        if simple:
            units = sorted((circuit_word(comp, succ, m) for comp, edges, succ in comps), key=lambda s: (len(s), s))
            for s in units:
                print(f"   circuit of length {len(s)}: unit {s}: {fate(s, code)}")
            return
        else:
            big = sorted((len(comp), edges) for comp, edges, _ in comps if edges != len(comp))
            print("   components that are not circuits (nodes, edges):", big[:6], '...' if len(big) > 6 else '')
    print("no depth up to DMAX gives circuits only")


if __name__ == '__main__':
    main()
