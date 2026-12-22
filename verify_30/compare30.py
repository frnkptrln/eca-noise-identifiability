"""compare30.py -- my outputs (out/) against the author's (proofs_30/out/), data/fw_sweep.csv, and the numbers in PROOF_30.md.   usage: compare30.py"""
import csv, os, re
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, "..", "proofs_30"); rd = lambda *p: open(os.path.join(*p), encoding="utf-8").read(); d = rd(A, "PROOF_30.md")
g = {}
for l in rd(H, "out", "graph30.txt").strip().split("\n"):
    m = re.match(r"n=(\d+): cycles (\d+), periodic states (\d+) of \d+, longest cycle (\d+); cycles that lack a code (\d+) \(those of Lemma 2\); .*?SCCs (\d+), closed classes (\d+): \[cycles (\d+), with all eight codes (\d+), \{0\} in it (\d), other cycles that lack a code in it (\d+), codes together (all|not all)\]; e_0 ends on \{0\}: (\d); .*; contradictions 0$", l); assert m, l
    g[int(m.group(1))] = dict(zip("m ps long lack scc closed K full Z other codes e0".split(), m.groups()[1:]))
I = lambda n, k: int(g[n][k]); lo, hi = min(g), max(g); assert sorted(g) == list(range(lo, hi+1))
print(f"graph30.txt: n = {lo}..{hi}; one closed class for every n: {all(I(n, 'closed') == 1 for n in g)}; k* = 0 (all codes on the closed class) for all n but {[n for n in g if g[n]['codes'] != 'all']}; a cycle with all eight codes in it for all n but {[n for n in g if not I(n, 'full')]}")
print("special cycles in the closed class: {0} for n =", [n for n in g if I(n, "Z")], "; others that lack a code: n (number) =", [(n, I(n, "other")) for n in g if I(n, "other")])
r = rd(A, "out", "rule30.txt"); L = {int(a): (int(b), int(c)) for a, b, c in re.findall(r"^n = (\d+): (\d+) cycles, (\d+) of them lack", r, re.M)}; assert L and all(L[n] == (I(n, "m"), I(n, "lack")) for n in L)
og = {int(a): (int(b), int(c), e) for a, b, c, e in re.findall(r"^one-flip graph, n = (\d+): (\d+) cycles; closed classes with (\d+) cycles; with a cycle that has all codes: (yes|no)$", r, re.M)}; assert og and all(og[n] == (I(n, "m"), I(n, "K"), "yes" if I(n, "full") else "no") for n in og)
f = [(30 >> v) & 1 for v in range(8)]
def pre(n):
    N = 1 << n; c = [0]*N; M = N-1
    for x in range(N):
        a = (x << 1 | x >> (n-1)) & M; q = (x >> 1 | x << (n-1)) & M; y = 0
        for v in range(8):
            if f[v]: y |= (a if v & 4 else ~a) & (x if v & 2 else ~x) & (q if v & 1 else ~q)
        c[y & M] += 1
    return tuple(c.count(k) for k in range(4))
pn = {int(a): tuple(map(int, b.split(", "))) for a, b in re.findall(r"^n = (\d+): .*all states, ([\d, ]+) with 0, 1, 2, 3 preimages", r, re.M)}; top = 14; assert all(pn[n] == pre(n) for n in pn if n <= top)
print(f"rule30.txt: cycles and cycles that lack a code n = {min(L)}..{max(L)}, closed classes n = {min(og)}..{max(og)}, numbers of preimages n = {min(pn)}..{top}: agree")
circ = {a: set(b.split()) for a, b in re.findall(r"^  code ([01]{3}), words of length \d+: (.*)$", r, re.M)}; mine = {a: set(re.findall(r"'([01]+)'", b)) for a, b in re.findall(r"^\(A\) v = ([01]{3}): d = \d+ \(words of \d+ cells\): circuits \[(.*?)\]", rd(H, "out", "lemma30.txt"), re.M)}
assert len(circ) == 8 and circ == mine; print("the circuits of the finite graphs of Lemma 2 agree for all eight codes:", sorted(set().union(*mine.values()), key=lambda s: (len(s), s)))
o = {int(a): (int(b), int(c), int(e), s) for a, b, c, e, s in re.findall(r"^rule=30 n=(\d+) cycles=(\d+) closed_classes=(\d+) closed_class_0: scc=\d+ size=(\d+) codes=(\d+)$", rd(A, "out", "g1_30.txt"), re.M)}; assert o and all((o[n][0], o[n][1], o[n][2], o[n][3] == "01234567") == (I(n, "m"), I(n, "closed"), I(n, "K"), g[n]["codes"] == "all") for n in o); print(f"g1_30.txt: cycles, closed classes, size and codes agree for n = {min(o)}..{max(o)}")
s = {int(q["n"]): q for q in csv.DictReader(open(os.path.join(H, "..", "data", "fw_sweep.csv"))) if q["rule"] == "30"}; assert all((int(s[n]["cycles"]), int(s[n]["n_stable"]), int(s[n]["gamma_min"]), int(s[n]["kstar"]) == 0) == (I(n, "m"), I(n, "K"), I(n, "m")-1, g[n]["codes"] == "all") for n in s)
print(f"data/fw_sweep.csv has rule 30 for n = {min(s)}..{max(s)}: cycles, selected cycles, gamma_min and k* = 0 or not agree; k* there:", {n: int(s[n]["kstar"]) for n in s if s[n]["kstar"] != "0"}, "and 0 at the other n; rule 30 in data/ring_size/mechanisms.csv:", any(q["rule"] == "30" for q in csv.DictReader(open(os.path.join(H, "..", "data", "ring_size", "mechanisms.csv")))))
t = rd(H, "out", "kv30.txt"); kv = {int(a): list(map(int, b.split())) for a, b in re.findall(r"^n=(\d+): .*k_v \(000\.\.111\) =([ \d]+);", t, re.M)}; dr = {int(a): list(map(int, b.split(", "))) for a, b in re.findall(r"^rule=30 n=(\d+) .*\n  k_v \(codes 000\.\.111\): \[([\d, ]+)\]", rd(A, "out", "direct30.txt"), re.M)}; assert dr and all(kv[n] == dr[n] for n in dr)
print("k* from the definitions, n = %d..%d:" % (min(kv), max(kv)), {n: max(kv[n]) for n in kv if max(kv[n])}, "and 0 at the other n; k_v at n = 3, 5, 6:", kv[3], kv[5], kv[6], f"; direct30.txt agrees for n = {min(dr)}..{max(dr)}")
for R, perm in ((86, lambda v: (v & 1) << 2 | v & 2 | v >> 2), (135, lambda v: 7 - v), (149, lambda v: 7 - ((v & 1) << 2 | v & 2 | v >> 2))):
    q = {int(a): list(map(int, b.split())) for a, b in re.findall(rf"^rule {R}: n=(\d+): .*k_v \(000\.\.111\) =([ \d]+);", t, re.M)}; assert q and all(q[n][perm(v)] == kv[n][v] for n in q for v in range(8)); print(f"rule {R}: k_v is that of rule 30 at the corresponding code, n = {min(q)}..{max(q)}")
a = {(int(n), nm): (int(l), int(p), c == "all eight codes") for n, nm, l, p, c in re.findall(r"n = (\d+), orbit of (.+): cycle of length (\d+) after \d+ steps, period of its states (\d+), (.+)", rd(A, "out", "orbit30.txt"))}
b, no = {}, {}
for n, nm, i, l, c, p in re.findall(r"n=(\d+) (.+): ends on cycle no\. (\d+), length (\d+), (all eight codes|NOT all codes), least period of its states (\d+)", rd(H, "out", "orbit30v.txt") + rd(H, "out", "orbit48.txt")):
    n = int(n); key = "e_0" if nm == "e_0" else "(%s)^%d + e_%s" % (("11100", n//5) + (nm[-1],) if nm[0] == "Q" else ("111110000100", n//12) + (nm.split()[-1],)); b[n, key] = (int(l), int(p), c == "all eight codes"); no[n, key] = int(i)
assert set(b) <= set(a) and all(a[k] == b[k] for k in b); print("orbit30.txt: length, period and codes agree for all", len(b), "orbits with n =", sorted({k[0] for k in b}), "; not in my run:", sorted({k[0] for k in a} - {k[0] for k in b}))
for n in sorted({k[0] for k in b}): print(f"  n = {n}: different cycles: {len({no[k] for k in no if k[0] == n})}; e_0 on no. {no[n, 'e_0']} (length {b[n, 'e_0'][0]}); flips at the cells 0, 1, ...: " + ", ".join(f"no. {no[k]} ({b[k][0]})" for k in b if k[0] == n and k[1] != "e_0"))
sp = lambda x: "{:,}".format(x).replace(",", " "); rows = dict((int(x), y) for x, y in re.findall(r"^\| (\d+) \| (.*)$", d, re.M)); fl = lambda n: [b[k] for k in b if k[0] == n and k[1] != "e_0"]
for n in (12, 24): assert {x[0] for x in fl(n)} == {b[n, "e_0"][0]} and rows[n].count(sp(b[n, "e_0"][0]) + " with all eight codes") == 2
for n in (20, 40): assert [int(x.replace(" ", "")) for x in re.findall(r"\d+(?: \d{3})*", rows[n])] == sorted({x[0] for x in fl(n)}) and all(x[2] for x in fl(n))
top = b[48, "e_0"][0]; assert sp(top) in rows[48] and sorted(x[0] for x in fl(48)) == [185040]*2 + [top]*10 and all(x[2] for x in fl(48)) and "ten end on cycles of this length, two on cycles of length 185 040" in rows[48]
q10 = [b[10, f"(11100)^2 + e_{j}"] for j in range(5)]; assert [j for j in range(5) if q10[j][0] == 15 and q10[j][2]] == [0, 2, 3] and [j for j in range(5) if q10[j][:2] == (5, 5)] == [1, 4]; print("Section 5: all lengths, numbers of flips and codes in the table are right; n = 10: the cells 0, 2, 3 end on the cycles no.", [no[10, f"(11100)^2 + e_{j}"] for j in (0, 2, 3)])
l40 = max(x[0] for x in fl(40)); print(f"Section 5: longest cycles {l40} and {top}, factor {top/l40:.2f}; at this rate {top*(top/l40)**4:.1e} at n = 80"); assert re.search(r"42 of 49 are at n = 24", d) and (I(24, "K"), I(24, "m")) == (42, 49); print("Section 7, 42 of 49 at n = 24: right")
fp = re.findall(r"^n=(\d+): flips (\d+), end on an alternating state (\d+); .*contradictions (\d+)$", rd(H, "out", "flips30.txt"), re.M); assert all(x[2] == "0" and x[3] == "0" for x in fp); ends = re.findall(r"^n=(\d+) x=(\d+): flips (\d+), end on \{0\} (\d+), on Q (\d+), on a cycle of w (\d+), on a cycle with all eight codes (\d+)$", rd(H, "out", "flips30.txt"), re.M)
print(f"flips30.txt: n = {fp[0][0]}..{fp[-1][0]}, {sum(int(x[1]) for x in fp)} flips, none ends on an alternating state; on {{0}}:", [(int(x[0]), x[1], int(x[3])) for x in ends if x[3] != "0"], "; on Q:", [(int(x[0]), x[1], int(x[4])) for x in ends if x[4] != "0"], "; on a cycle of w:", [(int(x[0]), x[1], int(x[5])) for x in ends if x[5] != "0"])
st = re.findall(r"^n=(\d+): states (\d+), .*failures (\d+)$", rd(H, "out", "states30.txt"), re.M); assert all(x[2] == "0" for x in st); print(f"states30.txt: n = {st[0][0]}..{st[-1][0]}, {sum(int(x[1]) for x in st)} states, no failure")
