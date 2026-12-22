"""cases45.py -- the inside of the six cases of the proof of Lemma 2 of PROOF_45.md.  For a code v and d = 0, 1, 2, 3 let S_d be the set of the states x such that x, F x, ..., F^d x are not constant and do not contain v (all states with 3 <= n <= NMAX).
The steps of the proof say which blocks 1^a 0^b a state of S_d can still have.  Printed: the kinds of blocks that occur in S_d; tested: the statements of the text, each at the d that it needs.
On the cycles themselves these statements are nearly empty (only A and B are left), so they are tested on all states.     usage: cases45.py NMAX"""
import sys, collections
f = [(45 >> v) & 1 for v in range(8)]
def F(x, n):
    M = (1 << n) - 1; a = ((x << 1) | (x >> (n-1))) & M; c = ((x >> 1) | (x << (n-1))) & M; y = 0
    for v in range(8):
        if f[v]: y |= (a if v & 4 else ~a) & (x if v & 2 else ~x) & (c if v & 1 else ~c)
    return y & M
def codes(x, n): return {4*(x >> ((i-1) % n) & 1) + 2*(x >> i & 1) + (x >> ((i+1) % n) & 1) for i in range(n)}
def blocks(x, n):                                # cyclic list of (a, b)
    s = next(i for i in range(n) if x >> i & 1 and not x >> ((i-1) % n) & 1); out = []; i = s
    while i < s+n:
        a = b = 0
        while x >> ((i+a) % n) & 1: a += 1
        while not x >> ((i+a+b) % n) & 1: b += 1
        out.append((a, b)); i += a+b
    return out
NMAX = int(sys.argv[1]); S = {v: [collections.Counter() for _ in range(5)] for v in range(8)}; only = {v: [set() for _ in range(5)] for v in range(8)}; cnt = collections.Counter(); bad = collections.Counter()
nm = lambda q: "1"*q[0] + "0"*q[1]
for n in range(3, NMAX+1):
    M = (1 << n) - 1; im = [F(x, n) for x in range(M+1)]; cd = [codes(x, n) for x in range(M+1)]
    for x in range(1, M):
        y = x; orb = []
        for d in range(5):
            if y in (0, M): break
            orb.append(y); y = im[y]
        bl = blocks(x, n); kinds = set(bl); K = len(bl)
        for v in range(8):
            d = 0
            while d < len(orb) and v not in cd[orb[d]]: d += 1
            for e in range(d): S[v][e].update(kinds); cnt[v, e] += 1
            for e in range(d):
                if e >= 0 and len(kinds) == 1: only[v][e] |= kinds
            q = lambda name, c: bad.update([name]) if not c else None
            if d >= 1: q("start: v absent, block form", {1: all(b == 1 for a, b in bl), 4: all(b == 1 for a, b in bl), 3: all(a == 1 for a, b in bl), 6: all(a == 1 for a, b in bl), 2: all(a >= 2 for a, b in bl), 5: all(b >= 2 for a, b in bl), 0: all(b <= 2 for a, b in bl), 7: all(a <= 2 for a, b in bl)}[v])
            if v in (1, 4):
                if d >= 2: q("001: a <= 2 and a block 110", all(a <= 2 for a, b in bl) and (2, 1) in kinds)
                if d >= 3: q("001: only 110", kinds == {(2, 1)})
            if v in (3, 6):
                if d >= 2: q("011: b in {2, 3}", kinds <= {(1, 2), (1, 3)})
                if d >= 3: q("011: only 100", kinds == {(1, 2)})
            if v == 2 and d >= 2: q("010: all b = 1", all(b == 1 for a, b in bl))
            if v == 5:
                if d >= 2: q("101: all b = 2", all(b == 2 for a, b in bl))
                if d >= 3: q("101: only 100", kinds == {(1, 2)})
            if v == 0:
                if d >= 2: q("000: blocks 100, 10, 110, 1110", kinds <= {(1, 2), (1, 1), (2, 1), (3, 1)})
                if d >= 3:
                    q("000: before 100 and 1110 stands 100", all(bl[i-1] == (1, 2) for i in range(K) if bl[i] in ((1, 2), (3, 1)))); q("000: all 100, or all b = 1", kinds == {(1, 2)} or all(b == 1 for a, b in bl))
            if v == 7:
                if d >= 2: q("111: (3), and b <= 4", (1, 1) not in kinds and all(b <= 4 for a, b in bl))
                if d >= 3:
                    q("111: no 1000, 11000", not kinds & {(1, 3), (2, 3)}); q("111: before 110 and 10000 stands 110", all(bl[i-1] == (2, 1) for i in range(K) if bl[i] in ((2, 1), (1, 4)))); q("111: no 10000; with 110 all 110", (1, 4) not in kinds and ((2, 1) not in kinds or kinds == {(2, 1)}))
                if d >= 4: q("111: no 110000; all 110, or only 100 and 1100", kinds == {(2, 1)} or kinds <= {(1, 2), (2, 2)}); q("111: 1100 excluded too", kinds == {(2, 1)} or kinds == {(1, 2)})
for v in range(8):
    print(f"v = {v:03b}:", "; ".join(f"d = {d}: {cnt[v, d]} states, blocks " + (" ".join(sorted((nm(b) for b in S[v][d]), key=lambda s: (len(s), s))[:12]) + (" ..." if len(S[v][d]) > 12 else "")) for d in range(5)))
print("violations of the statements of the text:", dict(bad) or "none", f"(all states, n = 3..{NMAX})"); assert not bad
