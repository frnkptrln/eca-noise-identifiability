"""cases30.py -- the inside of the six cases of the proof of Lemma 2 of PROOF_30.md.
Part 1 (all states with 3 <= n <= NMAX): for a code v and d = 0, ..., 4 let S_d be the set of the states x such that x, F x, ..., F^d x are not constant and do not contain v.  Tested: the statements of the text about the blocks 1^a 0^b of x, each at the d that it needs.
Part 2 (v = 101 from (5) on): cyclic sequences of 1 to MB blocks with a in {1, 3, 5, 7} and b in {2, 4, 6}, that is, states that satisfy (4); the statements (5), the three excluded neighbours, (6) and what follows, each under exactly the
    conditions on x, F x, ... that the text uses.  The number of times each statement was really put to the test is printed.       usage: cases30.py NMAX MB"""
import sys, collections, itertools
f = [(30 >> v) & 1 for v in range(8)]
def F(x, n):
    M = (1 << n) - 1; a = ((x << 1) | (x >> (n-1))) & M; c = ((x >> 1) | (x << (n-1))) & M; y = 0
    for v in range(8):
        if f[v]: y |= (a if v & 4 else ~a) & (x if v & 2 else ~x) & (c if v & 1 else ~c)
    return y & M
def codes(x, n): return {4*(x >> ((i-1) % n) & 1) + 2*(x >> i & 1) + (x >> ((i+1) % n) & 1) for i in range(n)}
def blocks(x, n, start=None):                    # cyclic list of (a, b), and the first cell of each block
    s = next(i for i in range(n) if x >> i & 1 and not x >> ((i-1) % n) & 1); out = []; pos = []; i = s
    while i < s+n:
        a = b = 0
        while x >> ((i+a) % n) & 1: a += 1
        while not x >> ((i+a+b) % n) & 1: b += 1
        out.append((a, b)); pos.append(i % n); i += a+b
    return out, pos
NMAX = int(sys.argv[1]); MB = int(sys.argv[2]); cnt = collections.Counter(); bad = collections.Counter(); tried = collections.Counter()
def q(name, c, w=1):
    tried[name] += w
    if not c: bad[name] += 1
for n in range(3, NMAX+1):
    M = (1 << n) - 1; im = [F(x, n) for x in range(M+1)]; cd = [codes(x, n) for x in range(M+1)]
    for x in range(1, M):
        y = x; orb = []
        for d in range(5):
            if y in (0, M): break
            orb.append(y); y = im[y]
        bl, _ = blocks(x, n); K = set(bl); m = len(bl)
        for v in range(8):
            d = 0
            while d < len(orb) and v not in cd[orb[d]]: d += 1
            d -= 1                               # x lies in S_0, ..., S_d
            if d < 0: continue
            cnt[v, d] += 1
            q(f"{v:03b}, S_0: form of the blocks", {1: all(b == 1 for a, b in bl), 4: all(b == 1 for a, b in bl), 3: all(a == 1 for a, b in bl), 6: all(a == 1 for a, b in bl), 2: all(a >= 2 for a, b in bl), 5: all(b >= 2 for a, b in bl), 0: all(b <= 2 for a, b in bl), 7: all(a <= 2 for a, b in bl)}[v])
            if v in (1, 3, 4, 6) and d >= 1: q(f"{v:03b}, S_1: all blocks 10", K == {(1, 1)})
            if v == 2 and d >= 1: q("010, S_1: all b = 2", all(b == 2 for a, b in bl))
            if v == 2 and d >= 2: q("010, S_2: all blocks 11100", K == {(3, 2)})
            if v == 0:
                two = [i for i in range(m) if bl[i][1] == 2]
                if d >= 1: q("000, S_1: (3), five blocks", K <= {(1, 1), (2, 1), (1, 2), (2, 2), (3, 2)})
                if d >= 2 and two: q("000, S_2: no 100; after two zeros 110 or 11100", (1, 2) not in K and all(bl[(i+1) % m] in ((2, 1), (3, 2)) for i in two))
                if d >= 3: q("000, S_3: all 11100, or all b = 1", K == {(3, 2)} or all(b == 1 for a, b in bl))
                if d >= 4: q("000, S_4: all 11100, or all 10", K in ({(3, 2)}, {(1, 1)}))
            if v == 7:
                if d >= 1: q("111, S_1: no b = 2; b >= 3 is not followed by 1 0^c, c >= 3", all(b != 2 for a, b in bl) and not any(bl[i][1] >= 3 and bl[(i+1) % m][0] == 1 and bl[(i+1) % m][1] >= 3 for i in range(m)))
                if d >= 2: q("111, S_2: no 110", (2, 1) not in K)
                if d >= 3: q("111, S_3: all blocks 10", K == {(1, 1)})
            if v == 5:
                if d >= 1: q("101, S_1: no a = 2, no b = 3", all(a != 2 and b != 3 for a, b in bl))
                q("101, S_d: (4), an odd b needs (b-1)/2 > d, an even a needs a/2 > d", all((b % 2 == 0 or (b-1)//2 > d) and (a % 2 or a//2 > d) for a, b in bl))
print(f"part 1, all states, n = 3..{NMAX}; states whose largest d is 0, 1, 2, 3, 4:")
for v in range(8): print(f"  v = {v:03b}:", " ".join(str(cnt[v, d]) for d in range(5)))
kind = lambda a, b: "P" if (a, b) == (1, 2) else "U" if a == 1 else "R" if b == 2 else "S"
def st(bl):
    x = n = 0
    for a, b in bl: x |= ((1 << a) - 1) << n; n += a+b
    return x, n
four = lambda bl: bl is not None and all(a % 2 and b % 2 == 0 for a, b in bl)
def bl_of(x, n): return None if x in (0, (1 << n) - 1) else blocks(x, n)[0]
def five(bl): return all(kind(*bl[i-1]) in "RS" for i in range(len(bl)) if kind(*bl[i]) in "PU")
tot = 0
for m in range(1, MB+1):
    for bl in itertools.product([(a, b) for a in (1, 3, 5, 7) for b in (2, 4, 6)], repeat=m):
        x, n = st(bl); z = F(x, n); zb = bl_of(z, n); tot += 1; ks = [kind(*q_) for q_ in bl]
        if not four(zb): continue                 # x and F x satisfy (4)
        q("(5) for F x, x with (4)", five(zb), sum(kind(*p) in "PU" for p in zb))
        if not five(bl): continue                 # x satisfies (4) and (5), F x satisfies (4)
        q("no U", "U" not in ks)
        for i in range(m):
            nx, nn = ks[(i+1) % m], ks[(i+2) % m]
            if ks[i] == "R": q("after R comes R or S", nx in "RS")
            if ks[i] == "S": q("after S comes P, then R or S", nx == "P" and nn in "RS")
        # (6): the run of ones of F x that ends with the first cell of the image of an R or S
        s = 0
        for i in range(m):
            if ks[i] in "RS":
                r = 0
                while z >> ((s - r) % n) & 1: r += 1
                q("(6): length 3 after R, 5 after P", ks[i-1] in "RP" and r == {"R": 3, "P": 5}[ks[i-1]] and not z >> ((s+1) % n) & 1)
            s += sum(bl[i])
        if any(k == "S" and b >= 6 for k, (a, b) in zip(ks, bl)): q("S with b >= 6 gives a U in F x", any(kind(*p) == "U" for p in zb))
        # now also F x satisfies the statements for states of C: no U, an R is followed by R or S, an S by P and then R or S
        zk = [kind(*p) for p in zb]; mz = len(zb)
        okz = five(zb) and "U" not in zk and all((zk[(i+1) % mz] in "RS") if zk[i] == "R" else (zk[(i+1) % mz] == "P") if zk[i] == "S" else True for i in range(mz))
        if not okz: continue
        if "S" in ks: q("all S have b = 4 (F x has no U)", all(b == 4 for k, (a, b) in zip(ks, bl) if k == "S"), ks.count("S"))
        if any(k == "S" and b != 4 for k, (a, b) in zip(zk, zb)): continue      # b = 4 for the blocks S of F x, too
        if "S" in ks: q("all S are 111110000", all(p == (5, 4) for p, k in zip(bl, ks) if k == "S"), ks.count("S"))
        zs = all(p == (5, 4) for p, k in zip(zb, zk) if k == "S")
        if not zs: continue                       # S = 111110000 in F x, too
        for i in range(m):
            if ks[i] in "RS" and bl[i][0] >= 5: q("R or S with a >= 5: a = 5 and a P before it", bl[i][0] == 5 and ks[i-1] == "P")
            if ks[i] == "R": q("after R comes 11100", bl[(i+1) % m] == (3, 2))
        q("end: all 11100, or 111110000 and 100 in turn", set(bl) == {(3, 2)} or (m % 2 == 0 and all(bl[i] != bl[i-1] for i in range(m)) and set(bl) == {(5, 4), (1, 2)}))
print(f"part 2: {tot} sequences of blocks")
for k in tried: print(f"  {k}: put to the test {tried[k]} times, false {bad[k]}")
assert not bad; print("no statement false")
