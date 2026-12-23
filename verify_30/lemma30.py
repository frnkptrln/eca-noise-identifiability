"""lemma30.py -- finite computations that decide Lemma 2 and Lemma 3 of PROOF_30.md for EVERY n at once, and the words and tables that stand in the text.
(A) Lemma 2: a cycle C on which the code v never occurs is a set of n-periodic sequences x with v absent from x, F x, F^2 x, ...  For d = 0, 1, 2, ... let G_d be the graph whose nodes are the words of 2d + 2 cells and whose edges are
    the words of 2d + 3 cells in which v does not occur in x, F x, ..., F^d x (as far as these are determined by the word).  Every state of C is a closed walk in G_d.  Nodes without successor or predecessor are removed.  As soon as every
    strongly connected component is a single circuit, the states of C are periodic repetitions of the words of these circuits; those that are periodic under F and whose whole orbit avoids v are then the only ones, for every n.
(B) Lemma 3: the monoid of all products of T_0 and T_1 that contain the factor T_1 T_0 (z not constant): no cycle longer than 2; the cycles of T_0 and of T_1; the product T_0 T_1 for the alternating states and all its powers.
(C) the table of T_0, T_1, the products and the images of the blocks in the text, the rule numbers of the mirror image and of the complements.          usage: lemma30.py PATH_OF_PROOF_30.md"""
import itertools, re, sys
f = [(30 >> v) & 1 for v in range(8)]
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
    exp = {0: ["00111", "01"], 1: ["01"], 2: ["00111"], 3: ["01"], 4: ["01"], 5: ["000010011111", "00111"], 6: ["01"], 7: ["01"]}[v]
    assert good == sorted(exp + (["0"] if v else [])), (v, good)
print("(A) so for every n >= 3 a cycle that lacks a code is {0}, an alternating state, Q or a cycle of rotations of w; and w lacks 101 only")
P = list(itertools.product((0, 1), repeat=2))
def T(y): return tuple(P.index(((y + (a or b)) % 2, a)) for a, b in P)         # as a map on the indices of 00, 01, 10, 11
T0, T1 = T(0), T(1); mul = lambda g, h: tuple(g[h[i]] for i in range(4))        # g after h
def cyc(g):
    out = set()
    for i in range(4):
        j = i
        for _ in range(8): j = g[j]
        k = g[j]; o = [j]
        while k != j: o.append(k); k = g[k]
        q = o.index(min(o)); out.add(tuple(o[q:] + o[:q]))
    return sorted(out)
seed = mul(T1, T0); mon = {seed}; todo = [seed]
while todo:
    g = todo.pop()
    for t in (T0, T1):
        for h in (mul(t, g), mul(g, t)):
            if h not in mon: mon.add(h); todo.append(h)
show = lambda g: " ".join("".join(map(str, P[i])) for i in g); nm = lambda c: "->".join("".join(map(str, P[i])) for i in c)
print(f"(B) products with the factor T_1 T_0: {len(mon)} different maps; longest cycle of any of them {max(len(c) for g in mon for c in cyc(g))}"); assert max(len(c) for g in mon for c in cyc(g)) == 2
print("(B) cycles of T_0:", ", ".join(map(nm, cyc(T0))), "; cycles of T_1:", ", ".join(map(nm, cyc(T1)))); assert [len(c) for c in cyc(T0)] == [1, 1] and [len(c) for c in cyc(T1)] == [3]
g = mul(T0, T1); print("(B) T_1 T_0:", show(seed), "| T_0 T_1:", show(g), "; cycles of T_0 T_1:", ", ".join(map(nm, cyc(g)))); assert [nm(c) for c in cyc(g)] == ["10"]
t = open(sys.argv[1], encoding="utf-8").read()
for name, g in (("T_0", T0), ("T_1", T1)):
    row = re.search(r"^\| %s \| (\d\d) \| (\d\d) \| (\d\d) \| (\d\d) \|$" % name, t, re.M).groups(); assert list(row) == show(g).split(); print(f"(C) table row {name}: {' '.join(row)} ok")
m = re.search(r"T_1 T_0 sends 00, 01, 10, 11 to (\d\d), (\d\d), (\d\d), (\d\d)\.", t); assert list(m.groups()) == show(seed).split()
m = re.search(r"Phi = T_0 T_1 sends 00, 01, 10, 11 to (\d\d), (\d\d), (\d\d), (\d\d)\.", t); assert list(m.groups()) == show(mul(T0, T1)).split(); print("(C) the two products in the text: ok")
im = lambda b: "".join(map(str, Fw((0,) + tuple(map(int, b)) + (1,)))); line = next(l for l in t.split("\n") if l.startswith("    10 -> 10,")); pairs = re.findall(r"(1+0+) -> ([01]+)", line); assert len(pairs) == 5, pairs
for b, w in pairs: assert im(b) == w, (b, w, im(b))
for b, w in re.findall(r"block (1+0+) becomes ([01]+)", t): assert im(b) == w, (b, w); pairs.append((b, w))
for b, w in (("111110000", "100001001"), ("100", "111"), ("11100", "10011")): assert im(b) == w
def expand(s, a, b): return re.sub(r"([01])\^(\w|\(\w-\d\))", lambda m: m.group(1) * eval(m.group(2), {"a": a, "b": b}), s).replace(" ", "")
one = " ".join(t.split()); n_ = 0
gen = [("1^a 00", "1 0^(a-1) 11", 1, 2), ("1^a 0^b", "1 0^(a-1) 1 0^(b-2) 1", 1, 3), ("1 0^b", "1 1 0^(b-2) 1", 1, 3), ("1 1 0^b", "1 0 1 0^(b-2) 1", 1, 3)]
for l, r, a0, b0 in gen:
    assert f"{l} -> {r}" in one, (l, r)
    for a in range(a0, 9):
        for b in range(b0, 9): assert im(expand(l, a, b)) == expand(r, a, b), (l, r, a, b); n_ += 1
for a in range(1, 9): assert im("1"*a + "0") == "1" + "0"*a
assert "The image of 1^a 0 is 1 0^a" in one and "The image of 1^a 00 is 1 0^(a-1) 11" in one and "a block 1 0^b with b >= 3 becomes 1 1 0^(b-2) 1" in one
print("(C) images of blocks in the text:", ", ".join(f"{b} -> {w}" for b, w in pairs), "; general ones:", "; ".join(f"{l} -> {r}" for l, r, _, _ in gen), f"({n_} cases), 1^a 0 -> 1 0^a: ok")
rows = re.findall(r"^\| ([PURS]) \| (1[^|,]*?0(?:\^b|0)?)(?:, [^|]*)? \| ([^|]+?) \|$", t, re.M); assert [r[0] for r in rows] == list("PURS")
for k, l, r in rows:
    for a in (3, 5, 7):
        for b in (4, 6, 8): assert im(expand(l, a, b)) == expand(r, a, b), (k, l, r)
print("(C) the four kinds P, U, R, S and their images: ok")
mirror = sum(f[4*(v & 1) + (v & 2) + (v >> 2)] << v for v in range(8)); comp = sum((1 - f[7-v]) << v for v in range(8)); fm = [(mirror >> v) & 1 for v in range(8)]; both = sum((1 - fm[7-v]) << v for v in range(8))
assert (mirror, comp, both) == (86, 135, 149); print("(C) mirror image 86, complement 135, complement of the mirror image 149: ok")
for v in range(8): a, b, c = v >> 2, v >> 1 & 1, v & 1; assert f[v] == (a + (b or c)) % 2
print("(C) formula (1): ok")
