"""lemma45.py -- finite computations that decide Lemma 2 and Lemma 3 of PROOF_45.md for EVERY n at once, and the words and tables that stand in the text.
(A) Lemma 2: a cycle C on which the code v never occurs is a set of n-periodic sequences x with v absent from x, F x, F^2 x, ...  For d = 0, 1, 2, ... let G_d be the graph whose nodes are the words of 2d + 2 cells and whose edges are
    the words of 2d + 3 cells in which v does not occur in x, F x, ..., F^d x (as far as these are determined by the word).  Every state of C is a closed walk in G_d.  Nodes without successor or predecessor are removed.  As soon as every
    strongly connected component is a single circuit, the states of C are periodic repetitions of the words of these circuits; those that are periodic under F and whose whole orbit avoids v are then the only ones, for every n.
(B) Lemma 3(a): the monoid of all products of T_0 and T_1 (maps on four pairs): no cycle of length 3 or 4 in any product, so l <= 2 for every z and every n.  Lemma 3(b): the products for 001 and 011 and all their powers.
(C) the table of T_0, T_1, the images of the blocks in Section 2, the rule numbers of the mirror image and of the complements.          usage: lemma45.py PATH_OF_PROOF_45.md"""
import itertools, re, sys
f = [(45 >> v) & 1 for v in range(8)]
def Fw(w): return tuple(f[4*w[i-1] + 2*w[i] + w[i+1]] for i in range(1, len(w)-1))
def Fc(w): return tuple(f[4*w[i-1] + 2*w[i] + w[(i+1) % len(w)]] for i in range(len(w)))
def has(w, v): return any(4*w[i] + 2*w[i+1] + w[i+2] == v for i in range(len(w)-2))
def hasc(w, v): return any(4*w[i-1] + 2*w[i] + w[(i+1) % len(w)] == v for i in range(len(w)))
def edge(W, v):
    while len(W) >= 3:
        if has(W, v): return False
        W = Fw(W)
    return True
def essential(v, d):
    succ = {}
    for W in itertools.product((0, 1), repeat=2*d+3):
        if edge(W, v): succ.setdefault(W[:-1], []).append(W[1:])
    while True:
        have = {b for a in succ for b in succ[a]}; new = {a: [b for b in succ[a] if b in succ] for a in succ if a in have}; new = {a: s for a, s in new.items() if s}
        if new == succ: return succ
        succ = new
def sccs(succ):
    idx, low, st, on, out, c = {}, {}, [], set(), [], [0]
    def go(a):
        idx[a] = low[a] = c[0]; c[0] += 1; st.append(a); on.add(a)
        for b in succ[a]:
            if b not in idx: go(b); low[a] = min(low[a], low[b])
            elif b in on: low[a] = min(low[a], idx[b])
        if low[a] == idx[a]:
            q = []
            while True:
                b = st.pop(); on.discard(b); q.append(b)
                if b == a: break
            out.append(q)
    for a in succ:
        if a not in idx: go(a)
    return [q for q in out if len(q) > 1 or q[0] in succ[q[0]]]
sys.setrecursionlimit(10**5)
def least(w): return min(w[i:] + w[:i] for i in range(len(w)))
def periodic_avoiding(w, v):                     # is the periodic sequence with the word w on a cycle of F all of whose states avoid v ?
    x = tuple(w); seen = [x]
    while True:
        if len(x) >= 1 and hasc(x * 3, v): return False, None
        x = Fc(x * 3)[:len(x)]
        if x == seen[0]: return True, len(seen)
        if x in seen: return False, None
        seen.append(x)
result = {}
for v in range(8):
    for d in range(0, 7):
        s = essential(v, d); q = sccs(s); simple = all(all(sum(b in set(c) for b in s[a]) == 1 for a in c) for c in q)
        if simple: break
    words = []
    for c in q:
        inside = set(c); a = c[0]; w = []; b = a
        while True:
            w.append(b[0]); b = next(t for t in s[b] if t in inside)
            if b == a: break
        words.append(least(tuple(w)))
    good = sorted("".join(map(str, w)) for w in words if periodic_avoiding(w, v)[0]); result[v] = good
    # can a closed walk use two circuits?  no: they lie in different strongly connected components
    print(f"(A) v = {v:03b}: d = {d} (words of {2*d+3} cells): circuits {sorted(''.join(map(str, w)) for w in words)}; on a cycle of F that avoids v: {good}")
    exp = {"0", "1"} if v not in (0, 7) else set()
    if v in (1, 4, 2): exp |= {"011"}
    if v in (3, 6, 5): exp |= {"001"}
    if v == 0: exp |= {"001", "011"}
    if v == 7: exp |= {"001", "011"}
    assert set(good) == (exp if v not in (1, 4, 2, 3, 6, 5) else exp), (v, good, exp)
print("(A) so for every n >= 3 a cycle that lacks a code is {0,1}, a fixed point (001)^(n/3) or its rotations, or the cycle of (011)^(n/3)")
P = list(itertools.product((0, 1), repeat=2))
def T(y): return tuple(P.index(((y + (a or 1-b)) % 2, a)) for a, b in P)       # as a map on the indices of 00, 01, 10, 11
T0, T1 = T(0), T(1); mul = lambda g, h: tuple(g[h[i]] for i in range(4))        # g after h
mon = {T0, T1}; todo = [T0, T1]
while todo:
    g = todo.pop()
    for t in (T0, T1):
        for h in (mul(t, g), mul(g, t)):
            if h not in mon: mon.add(h); todo.append(h)
def cyc(g):
    out = set()
    for i in range(4):
        j = i
        for _ in range(8): j = g[j]
        k = g[j]; l = 1
        while k != j: k = g[k]; l += 1
        out.add(l)
    return max(out)
print(f"(B) products of T_0 and T_1: {len(mon)} different maps; longest cycle of any of them {max(cyc(g) for g in mon)}; those with a 2-cycle: {sum(cyc(g) == 2 for g in mon)}"); assert max(cyc(g) for g in mon) == 2
import functools
show = lambda g: " ".join("".join(map(str, P[i])) for i in g)
print("(B) T_1 T_0:", show(mul(T1, T0)), "| T_0 T_0 T_1:", show(mul(T0, mul(T0, T1))), "| T_0 T_1 T_1:", show(mul(T0, mul(T1, T1))))
for name, g in (("001", mul(T0, mul(T0, T1))), ("011", mul(T0, mul(T1, T1)))):
    h = g; fix = []
    for k in range(1, 13): fix.append([i for i in range(4) if h[i] == i]); h = mul(g, h)
    assert all(len(q) == 1 and q == fix[0] for q in fix); print(f"(B) z = {name}: every power of Phi has the one fixed point", "".join(map(str, P[fix[0][0]])))
t = open(sys.argv[1], encoding="utf-8").read()
for name, g in (("T_0", T0), ("T_1", T1)):
    row = re.search(r"^\| %s \| (\d\d) \| (\d\d) \| (\d\d) \| (\d\d) \|$" % name, t, re.M).groups(); assert list(row) == show(g).split(); print(f"(C) table row {name}: {' '.join(row)} ok")
m = re.search(r"T_1 T_0 sends 00, 01, 10, 11 to (\d\d), (\d\d), (\d\d), (\d\d)\.", t); assert list(m.groups()) == show(mul(T1, T0)).split()
m = re.search(r"Phi = T_0 T_0 T_1 sends 00, 01, 10, 11 to (\d\d), (\d\d), (\d\d), (\d\d)\.", t); assert list(m.groups()) == show(mul(T0, mul(T0, T1))).split()
m = re.search(r"Phi = T_0 T_1 T_1 sends them to (\d\d), (\d\d), (\d\d), (\d\d)\.", t); assert list(m.groups()) == show(mul(T0, mul(T1, T1))).split(); print("(C) the three products in the text: ok")
im = lambda b: "".join(map(str, Fw((0,) + tuple(map(int, b)) + (1,)))); pairs = re.findall(r"(?<![\w^(])(1+0+) -> ([01]+)", t); assert len(pairs) >= 11
for b, w in pairs: assert im(b) == w, (b, w, im(b))
print("(C) images of blocks in the text:", ", ".join(f"{b} -> {w}" for b, w in pairs), ": ok")
mirror = sum(f[4*(v & 1) + (v & 2) + (v >> 2)] << v for v in range(8)); comp = sum((1 - f[7-v]) << v for v in range(8)); fm = [(mirror >> v) & 1 for v in range(8)]; both = sum((1 - fm[7-v]) << v for v in range(8))
assert (mirror, comp, both) == (101, 75, 89); f154 = [(154 >> v) & 1 for v in range(8)]; assert sum((1 - f154[4*(v & 1) + (v & 2) + (v >> 2)]) << v for v in range(8)) == 45
print("(C) mirror image 101, complement 75, complement of the mirror image 89; rule 45 = complement of the mirror image of rule 154: ok")
for v in range(8): a, b, c = v >> 2, v >> 1 & 1, v & 1; assert f[v] == (a + (b or 1-c)) % 2
print("(C) formula (1): ok")
