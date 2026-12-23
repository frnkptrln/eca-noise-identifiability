"""compare73.py -- my outputs (out/) against the author's (proofs_73/out/, proofs_open_c/out/g1/) and against the numbers in PROOF_73.md; and what his list of flips covers.   usage: compare73.py"""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, "..", "proofs_73"); rd = lambda *p: open(os.path.join(*p), encoding="utf-8").read()
g = {}
for l in rd(H, "out", "graph73.txt").split("\n"):
    m = re.match(r"n=(\d+): cycles (\d+), .*?T-cycles (\d+), SCCs (\d+), closed classes (\d+); closed class: size (-?\d+), T-cycles in it (\d+), tight in it (\d+), codes (\d) of 8, uniform cycle in it (\d); "
                 r"e_0 ends on the uniform cycle (\d), 1\+e_0 (\d); Lemma 2: cycles (\d+), flips \(i\) (\d+), \(ii\) (\d+), one more wall (\d+), two more (\d+); windows of length 4: (\d+); contradictions (\d+)", l)
    if m: v = list(map(int, m.groups())); g[v[0]] = dict(zip("m T scc closed K TK tK codes U e0 e1 L2 i ii one two w4 bad".split(), v[1:]))
assert sorted(g) == list(range(3, 31))
r = rd(A, "out", "rule73.txt")
L2 = {int(a): (int(b), int(c)) for a, b, c in re.findall(r"Lemma 2: n = (\d+), (\d+) cycles, (\d+) of them", r)}
assert all(L2[n] == (g[n]["m"], g[n]["L2"]) for n in L2); print(f"Lemma 2, rule73.txt: cycles and cycles with a flip to more walls agree for n = {min(L2)}..{max(L2)}")
OF = {int(a): (int(b), int(c), d.split()) for a, b, c, d in re.findall(r"one-flip graph: n = (\d+), (\d+) cycles, one closed class with (\d+); codes missing on it: (.*)", r)}
kv = {int(a): list(map(int, b.split())) for a, b in re.findall(r"^n=(\d+): .*k_v \(000\.\.111\) =([ \d]+);", rd(H, "out", "kv73.txt"), re.M)}
for n, (m, k, miss) in OF.items():
    assert (m, k) == (g[n]["m"], g[n]["K"]) and g[n]["closed"] == 1 and 8 - (0 if miss == ["none"] else len(miss)) == g[n]["codes"]
    assert [format(v, "03b") for v in range(8) if kv[n][v]] == ([] if miss == ["none"] else miss)
print(f"one-flip graph, rule73.txt: cycles, size of the closed class agree for n = {min(OF)}..{max(OF)}; the codes missing on it are exactly those with k_v > 0 from the definitions (kv73.txt)")
print("k* from the definitions:", ", ".join(f"n={n}: {max(kv[n])}" for n in sorted(kv)))
k9 = {int(a): list(map(int, b.split())) for a, b in re.findall(r"^rule 109: n=(\d+): .*k_v \(000\.\.111\) =([ \d]+);", rd(H, "out", "kv73.txt"), re.M)}
assert k9 and all(k9[n] == kv[n][::-1] for n in k9); print(f"rule 109: k_v is the value of rule 73 at the complementary code, n = {min(k9)}..{max(k9)}")
u = rd(A, "out", "uniform73.txt"); od = {int(a): list(map(int, b.split(","))) for a, b in re.findall(r"6\.4: n = (\d+): odd states by depth: \[([\d, ]+)\]", u)}
me = {2*int(a): (list(map(int, b.split())), int(c)) for a, c, b in re.findall(r"^N=(\d+): .*?failures (\d+); no depth \d+, sizes of D_1\.\. :([ \d]+)", rd(H, "out", "odd73.txt"), re.M)}
assert all(me[n][0] == od[n] and me[n][1] == 0 for n in od); print(f"odd states by depth, uniform73.txt: agree for n = {min(od)}..{max(od)}")
e = rd(H, "out", "brent73.txt"); m = re.search(r"e_0 ends on the uniform cycle for n =([ \d]*); 1 \+ e_0 for n =([ \d]*); undecided (\d+)", e); E0, E1 = ([int(q) for q in m.group(i).split()] for i in (1, 2))
m2 = re.search(r"e_0 at n = \[([\d, ]+)\] , 1 \+ e_0 at n = \[([\d, ]+)\]", u); assert E0 == [int(q) for q in m2.group(1).split(",")] and E1 == [int(q) for q in m2.group(2).split(",")] and m.group(3) == "0"
d = rd(A, "PROOF_73.md"); m3 = re.search(r"ends on the uniform cycle at n = ([\d, ]+) and that of \*\*1\*\* \+ e_0 at n = ([\d, ]+), and at no other n <= 60", d); assert [int(q) for q in m3.group(1).split(",")] == E0 and [int(q) for q in m3.group(2).split(",")] == E1
print("seeds that end on the uniform cycle:", E0, E1, "in the document, in uniform73.txt and in brent73.txt; mine covers", re.search(r"n = (\d+\.\.\d+): e_0", e).group(1)); assert all((g[n]["e0"], g[n]["e1"]) == (n in E0, n in E1) for n in g)
t = {int(a): list(map(int, b.split())) for a, b in re.findall(r"n=(\d+) symmetric odd states by depth: ([\d ]+);", rd(A, "out", "tree73.txt"))}
s = {int(a): list(map(int, b.split())) for a, b in re.findall(r"n=(\d+) \(N = \d+\).*?depth 1, 2, \.\.\.:([ \d]+);", rd(H, "out", "symbrute73.txt"))}
both = sorted(set(t) & set(s)); assert both and all(t[n] == s[n] for n in both) and all(len(t[n]) == 8 for n in t)
print("symmetric odd states by depth, tree73.txt: agree with the search over all symmetric states for n =", both, "; the other n of tree73.txt:", sorted(set(t)-set(both)), "(largest depth 8 there: Part D of sym73.txt)")
c66 = {int(a): (int(b), int(c), int(e9)) for a, b, c, e9 in re.findall(r"type 2-4, N=\d+ \(n=(\d+), k=\d+\): z_7 (\d+), z_8 (\d+), z_9 (\d+);", rd(H, "out", "claim66.txt"))}
assert sorted(c66) == sorted(t) and all(t[n][6] == 2*c66[n][0] and t[n][7] == 2*c66[n][1] and c66[n][2] == 0 for n in t); print("claim66.txt: the symmetric states of depth 7 and 8 over z_6 with 0 in a gap 2 are half of those in tree73.txt (the other half has 0 in a gap 4), none of depth 9, n =", sorted(t))
q = 0
for n in range(8, 31):
    x = rd(H, "..", "proofs_open_c", "out", "g1", f"g1_73_{n}.txt"); f = lambda k: int(re.search(rf"^{k}=(\d+)$", x, re.M).group(1)); c = re.search(r"^closed_class_0: scc=\d+ size=(\d+) codes=(\d+)$", x, re.M)
    assert (f("cycles"), f("sccs"), f("closed_classes"), int(c.group(1)), len(c.group(2))) == (g[n]["m"], g[n]["scc"], g[n]["closed"], g[n]["K"], g[n]["codes"]); q += 1
print(f"graphs of 15 December, proofs_open_c/out/g1/g1_73_n.txt: cycles, components, closed classes, size and codes of the closed class agree for n = 8..30 ({q} files)")
m = re.search(r"at n = 12 it is (\d+) of (\d+)", d); assert (int(m.group(1)), int(m.group(2))) == (g[12]["K"], g[12]["m"]); print("Section 9: 158 of 162 at n = 12: ok")
assert all(g[n]["T"] == g[n]["TK"] == (n if n % 3 else 3) and g[n]["closed"] == 1 and g[n]["codes"] == 8 for n in range(10, 31)); print("n = 10..30: one closed class, all eight codes on it, 3 or n T-cycles, all of them in it")
print("uniform cycle outside the closed class for n =", [n for n in g if not g[n]["U"]], "; cycles outside the closed class for n =", [n for n in g if g[n]["K"] != g[n]["m"]])
print("Lemma 2, all flips of the proof on all cycles, n = 3..30:", sum(x["L2"] for x in g.values()), "cycles,", sum(x["i"]+x["ii"] for x in g.values()), "flips; one more wall", sum(x["one"] for x in g.values()), ", two more walls", sum(x["two"] for x in g.values()),
      "(first at n =", min(n for n in g if g[n]["two"]), "); windows of length 4:", sum(x["w4"] for x in g.values()), "; contradictions", sum(x["bad"] for x in g.values()))
ns = {"__name__": "rule73"}; exec(compile(rd(A, "scripts", "rule73.py"), "rule73.py", "exec"), ns)
have = {(a.replace(" ", ""), j) for a, j, b in ns["MOVES"]}; rows = [(a, int(b)) for a, b in re.findall(r"^\| *(?:\([a-e]\))? *\| *([01]+), (\d+) *\|", d, re.M)] + [("01011000", 4)]; mir = [(a[::-1], len(a)+1-j) for a, j in rows]
print(f"flips of the table and of the opposite phases: {len(rows)}, with mirror images {len(set(rows+mir))}; in MOVES of rule73.py: {len(have)}; not there: rows {[x for x in rows if x not in have]}, mirror images {[x for x in mir if x not in have]}")
src = rd(A, "scripts", "uniform73.py"); lines = [i+1 for i, l in enumerate(src.split("\n")) if "(8)" in l]
print("uniform73.py: '(8)' occurs in the lines", lines, "(a comment line and a docstring), and no assertion computes v_(j-1) != v_j or u_j = u_(j+1) = 0")
