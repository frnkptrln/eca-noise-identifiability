"""dist73.py -- the least number of flips for the moves of Lemma 3: distances in the graph whose nodes are the cycles of the word map G (cells between two walls, first and last letter 0) and whose edges are the flips
of one inner cell.  A path of G1 that keeps the two outer walls and touches only the cells between them is a path in this graph.  Then the same in the whole one-flip graph of the ring of 10 cells for (3,3)."""
import itertools, collections, re
f = [(73 >> v) & 1 for v in range(8)]
def G(z): return (0,) + tuple(f[4*z[i-1] + 2*z[i] + z[i+1]] for i in range(1, len(z)-1)) + (0,)
def F(x): return tuple(f[4*x[i-1] + 2*x[i] + x[(i+1) % len(x)]] for i in range(len(x)))
def cyc(z, S):
    seen = {}
    while z not in seen: seen[z] = len(seen); z = S(z)
    return frozenset(s for s, i in seen.items() if i >= seen[z])
def dist(start, goals, S, cells):
    d = {start: 0}; q = collections.deque([start])
    while q:
        c = q.popleft()
        if c in goals: return d[c]
        for z in c:
            for j in cells(z):
                e = cyc(z[:j] + (1-z[j],) + z[j+1:], S)
                if e not in d: d[e] = d[c]+1; q.append(e)
    return None
def word(L, ph=0):                               # windows L; ph: phases of the windows of length 3
    out = []; k = 0
    for i, l in enumerate(L):
        w = [0]*l
        if l == 3: w[1] = ph >> k & 1; k += 1
        out += ([1, 1] if i else []) + w
    return tuple(out)
inner = lambda z: range(1, len(z)-1)
for a, b in [((1,2),(2,1)), ((1,3),(3,1)), ((2,2),(3,1)), ((2,3),(1,1,1)), ((1,1,1),(2,3)), ((3,3),(1,1,2))]:
    res = {}
    for ph in range(1 << a.count(3)):
        z = word(a, ph); goals = {cyc(word(b, q), G) for q in range(1 << b.count(3))}; res["".join(map(str, z))] = dist(cyc(z, G), goals, G, inner)
    print(a, "->", b, ": least number of flips between the two walls, by the word at one time:", res)
n = 10
for ph in range(4):
    x = word((3, 3), ph) + (1, 1); goals = set()
    for r in range(n):
        for w in ((1,1,2), (1,2,1), (2,1,1)):
            y = word(w) + (1, 1); goals.add(cyc(y[r:] + y[:r], F))
    print("ring of 10 cells, (3,3) with the word", "".join(map(str, x)), ": least number of flips to any cycle with the windows 1, 1, 2:", dist(cyc(x, F), goals, F, lambda z: range(n)))
# rows for a shorter proof of Lemma 3 (proposal in finding S3), checked with the rule: word, cell, orbit after the flip, end
S = lambda z: "".join(map(str, z))
def W(s): return tuple(map(int, s))
for z, j, orb, end in [("00011010", 4, "00001010 01100000", "01100000 01101110 01101010"), ("01101110", 7, "01101100", "01101100"),
                       ("000110", 4, "000010 011000", "011000 011010"), ("0001100", 4, "0000100 0110000 0110110", "0110110")]:
    x = W(z); y = x[:j-1] + (1-x[j-1],) + x[j:]; o = [y]
    for _ in range(len(orb.split())-1): o.append(G(o[-1]))
    assert " ".join(map(S, o)) == orb and cyc(y, G) == frozenset(map(W, end.split())) and W(z) in cyc(W(z), G)
    print(f"{z}, {j}: {orb} -> cycle {{{', '.join(end.split())}}}: ok")
assert W("00011010") in cyc(W("01011000"), G); print("a window pair (3,3) with opposite phases reads 00011010 and 01011000 in turn")
