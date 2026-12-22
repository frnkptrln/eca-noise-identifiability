"""table73.py -- the words that stand in PROOF_73.md, read from the text and compared with the rule (number 73): the eleven rows of the table of Lemma 3, the orbit for
opposite phases, the orbit of e_0 for n = 12 (6.6), the table H and formula (6), the f-values in Section 1, rule 109, and the statement about the codes in Section 7.
usage: table73.py PATH_OF_PROOF_73.md"""
import re, sys
t = open(sys.argv[1], encoding="utf-8").read(); f = [(73 >> v) & 1 for v in range(8)]
assert [format(v, "03b") for v in range(8) if f[v]] == ["000", "011", "110"]
g = [1 - f[7 - v] for v in range(8)]; assert sum(b << v for v, b in enumerate(g)) == 109; print("rule 73 is 1 on 000, 011, 110; complement 109")
mir = [f[((v & 1) << 2) | (v & 2) | (v >> 2)] for v in range(8)]; assert mir == f; print("rule 73 is its own mirror image")
def G(z): return "0" + "".join(str(f[int(z[i-1:i+2], 2)]) for i in range(1, len(z)-1)) + "0"
def flip(z, j): return z[:j-1] + "10"[int(z[j-1])] + z[j:]
def wins(z):                                      # window lengths of a word between two walls
    assert z[0] == z[-1] == "0"; parts = re.split(r"(?<!1)11(?!1)", z); return tuple(len(p) for p in parts), parts
rows = re.findall(r"^\| *(\([a-e]\))? *\| *([01]+), (\d+) *\| *([01, ]+?) *\| *(.+?) *\|$", t, re.M); assert len(rows) == 11; name = ""
for r in rows:
    name = r[0] or name; z, j, orb, end = r[1], int(r[2]), [w.strip() for w in r[3].split(",")], r[4]
    x = flip(z, j); assert x == orb[0], (r, x)
    for w in orb[1:]: x = G(x); assert x == w, (r, x)
    if end.startswith("{"):
        c = [w.strip() for w in end.strip("{}").split(",")]; x = orb[-1]
        for _ in range(3): x = G(x)
        assert x in c; k = c.index(x); assert all(G(c[i]) == c[(i+1) % len(c)] for i in range(len(c))); what = "cycle of G with period %d" % len(c)
        assert orb[-1] in c or G(orb[-1]) in c
    else:
        L = tuple(map(int, re.search(r"\(([\d,]+)\)", end).group(1).split(","))); assert wins(orb[-1])[0] == L, r; assert all(p in ("0", "00", "000", "010") for p in wins(orb[-1])[1]); what = "windows %s" % (L,)
    print(f"{name} {z} {wins(z)[0]}, flip {j}: {' '.join(orb)} -> {what}: ok")
m = re.search(r"Then take a time with ([01]+) and flip the fourth cell: ([01, \n]+)\.", t); z, orb = m.group(1), [w.strip() for w in m.group(2).replace("\n", " ").split(",")]
x = flip(z, 4); assert x == orb[0]
for w in orb[1:]: x = G(x); assert x == w
assert wins(orb[-1]) == ((3, 3), ["000", "000"]); print(f"opposite phases {z} {wins(z)[0]}, flip 4: {' '.join(orb)}: ok")
def F(x): n = len(x); return "".join(str(f[4*int(x[i-1]) + 2*int(x[i]) + int(x[(i+1) % n])]) for i in range(n))
m = re.search(r"\*n = 12\.\* The orbit of e_0 is ([01, ]+), \.\.\.", t); orb = [w.strip() for w in m.group(1).split(",")]; assert orb[0] == "1" + "0"*11
for a, b in zip(orb, orb[1:]): assert F(a) == b
assert orb[-1] == orb[-3] and len(set(orb[-2:])) == 2; print("6.6, n = 12:", " ".join(orb), ": ok, period 2 from the time", orb.index(orb[-1]))
H = [[int(c) for c in r] for r in re.findall(r"^\| [0-3] \| ([01]) \| ([01]) \| ([01]) \|$", t, re.M)]; assert len(H) == 4; print("H =", H)
for a in range(4):
    for r in range(3): assert H[a][(r+1) % 3] == f[4*H[(a-1) % 4][(r+1) % 3] + 2*H[a][r] + H[(a+1) % 4][(r-1) % 3]]
for r in range(3): assert H[0][(r+1) % 3] == f[4*H[1][(r-1) % 3] + 2*H[0][r] + H[1][(r-1) % 3]]
print("(6): all 12 + 3 cases ok;  H_a(1) != 0 only for a =", [a for a in range(4) if H[a][1]], "; the first formula at a = 0 and the second agree:", all(H[3][(r+1) % 3] == H[1][(r-1) % 3] for r in range(3)))
# Section 7: the codes, from the words that the text names, in the ring
def codes(x): n = len(x); return {x[i-1] + x[i] + x[(i+1) % n] for i in range(n)}
def tight(L): return "".join("0"*l + "11" for l in L)
def orbit(x): o = [x]; y = F(x)
for n in range(10, 41):
    q, r = divmod(n, 3); own = set(); S = tight([r+1] + [1]*(q-1)) if r else tight([3, 2] + [1]*(q-3)); assert len(S) == n
    x = S
    for _ in range(6): own |= codes(x); x = F(x)
    assert x == S
    if r == 1: assert own == {"001", "100", "011", "110", "101"}; assert S[:3] == "001"; y = "01110" + S[5:]; S2 = "00" + "11" + "0" + S[5:]; assert S2 == S; y = S[:3] + "0" + S[4:]; z = "00100"; assert y[:5] == z
    if r == 2: assert own == {"000", "010", "011", "110", "101", "001", "100"}; y = S[:2] + "1" + S[3:]; assert y[:6] == "001110"
    if r == 0: assert own == {"000", "010", "001", "100", "011", "110", "101"}; k = S.index("1001101") + 1; assert S[k:k+5] == "00110"; y = S[:k+3] + "0" + S[k+4:]
    for _ in range(12): y = F(y)
    more = set(); 
    for _ in range(6): more |= codes(y); y = F(y)
    need = {1: {"000", "111", "010"}, 2: {"111", "001", "100"}, 0: {"111"}}[r]; assert need <= more and len(own | more) == 8
print("Section 7: the codes named there are on the cycles named there, n = 10..40: ok (for n = 3q + 2 the T-cycle itself has 001 and 100 as well, when its window reads 000)")
