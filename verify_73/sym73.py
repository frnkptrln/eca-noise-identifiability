"""sym73.py -- Section 6.6 of PROOF_73.md for EVERY k at once.  Cells: the even cells are the base class (p_j = 2j), cell 0 is the middle of the gap b_0 of z_6, so z_6 is 12-periodic with the gap word (2 4),
m_i = cell 12i+2, a_i = cells 12i+2 .. 12i+10 with the inner points g_1, g_2, g_3 = 12i+4, 12i+6, 12i+8, m'_i = cell 12i+10, b_(i+1) with the middle 12(i+1).
A chain z_9 -> z_8 -> z_7 -> z_6 is given by z_9 alone (z_8 = F z_9 and so on).  Local test for z_9 on 7 neighbouring cells: F^3 = z_6 there, and (7).  A symmetric chain is a z_9 that is symmetric at cell 0.
Part A: the set S_i of the words of six cells that z_9 can have at the cells 12i-3 .. 12i+2 of a chain that starts symmetrically at 0 and goes on to the right without any condition at its right end.
Part B: the statements of the claim, on all such chains that reach r cells beyond the gap a_i, for the least r for which they hold.
Part C: a second symmetric point at the middle of a gap a_k (the case of the proof), of a gap b_k, and the same for chains that start at the middle of a gap 4."""
import itertools
f = [(73 >> v) & 1 for v in range(8)]
def Fw(w): return tuple(f[4*w[i-1] + 2*w[i] + w[i+1]] for i in range(1, len(w)-1))
def z6(c, start=2):                              # cell c of z_6; start = 2: cell 0 is the middle of a gap 2, start = 4: of a gap 4
    c = (c if start == 2 else c + 6) % 12
    return 1 if c in (2, 10) else 0
assert all(f[4*0+2*0+0] == 1 for _ in [0])
def ok7(w, p): return all(not (w[i] and (p+i) % 2 and not (w[i-1] and w[i+1])) for i in range(1, len(w)-1))
def edge(W, p, start):                           # W = 7 cells from the cell p on
    y = W
    for _ in range(3): y = Fw(y)
    return ok7(W, p) and y[0] == z6(p+3, start)
def first(start): return [W for W in itertools.product((0, 1), repeat=7) if W == W[::-1] and edge(W, -3, start)]   # cells -3 .. 3, symmetric at 0
def extend(paths, p, steps, start):              # paths: words whose last six cells begin at the cell p
    for s in range(steps):
        paths = [w + (c,) for w in paths for c in (0, 1) if edge(w[-6:] + (c,), p+s, start)]
    return paths
def step(S, p, steps, start):
    for s in range(steps): S = {w[1:] + (c,) for w in S for c in (0, 1) if edge(w + (c,), p+s, start)}
    return S
def sets(start):                                 # S at the cells 6m-3 .. 6m+2, m = 1, 2, ..., until (m mod 2, S) repeats
    S = {W[1:] for W in first(start)}; p = -2; out = []; seen = {}
    S = step(S, p, 5, start); p += 5; m = 1
    while (m % 2, frozenset(S)) not in seen:
        seen[(m % 2, frozenset(S))] = m; out.append(S); S = step(S, p, 6, start); p += 6; m += 1
    return out, seen[(m % 2, frozenset(S))]
def ends(S, p, start):                           # can a word of S at the cells p .. p+5 be continued by one cell so that the seven are symmetric at p+3 ?
    return any(w + (w[0],) == (w + (w[0],))[::-1] and edge(w + (w[0],), p, start) for w in S)
for start in (2, 4):
    out, back = sets(start); per = len(out) + 1 - back
    print(f"start in the middle of a gap {start}: S_m at the cells 6m-3..6m+2 for m = 1..{len(out)}: sizes {[len(s) for s in out]}, then periodic (S_{len(out)+1} = S_{back})")
    for m in range(1, len(out)+1):
        gap = (2 if m % 2 == 0 else 4) if start == 2 else (4 if m % 2 == 0 else 2)
        print(f"   second symmetric point at cell {6*m} (middle of a gap {gap}), N = {6*m}, n = {12*m}: a symmetric chain z_6..z_9 {'EXISTS' if ends(out[m-1], 6*m-3, start) else 'does not exist'}")
    print(f"   by the period {per} this decides every m")
# Part B
def level(w, p, d):
    for _ in range(d): w = Fw(w); p += 1
    return w, p
def claims(w, p, i):                             # w = z_9 from the cell p on; returns the truth of the statements for a_i, m_i, m'_i
    z = {9: (w, p)}
    for d in (8, 7, 6): z[d] = level(w, p, 9-d)
    def at(d, c): v, q = z[d]; return v[c-q] if 0 <= c-q < len(v) else None
    m, g1, g2, g3, mm = 12*i+2, 12*i+4, 12*i+6, 12*i+8, 12*i+10
    r = {}
    r["s(a_i)=0"] = [at(7, c) for c in (m+1, m+3, m+5, m+7)] == [0]*4
    empty = lambda c: at(7, c) == 0              # an empty mark of z_6 is no mark of z_7
    r["s'(m_i)=0"] = (not empty(m)) or (at(8, m-1) == 0 and at(8, m+1) == 0)
    r["s'(m'_i)=0"] = (not empty(mm)) or (at(8, mm-1) == 0 and at(8, mm+1) == 0)
    if empty(mm):
        ism = at(8, mm) == 1; h = mm - 2
        while at(8, h) == 0: h -= 2
        r["J before m'_i"] = ism and at(8, h) == 1 and at(8, h-1) == 1 and at(8, h-2) == 1 and at(8, mm-1) == 0
    else: r["J before m'_i"] = True
    return r, empty(m), empty(mm)
names = ["s(a_i)=0", "s'(m_i)=0", "s'(m'_i)=0", "J before m'_i"]
start = 2; init = [W for W in first(2)]
print("Part B: chains that start symmetrically in the middle of b_0 and are free at the right end")
for i in range(0, 5):
    # words of z_9 from the cell -3 (mirror image added on the left) to the cell 12i+10+r+3 ; for i >= 2 from S on
    res = {}
    for r in range(0, 9):
        last = 12*i + 10 + r + 3                 # z_6 is prescribed up to the cell 12i+10+r
        if i == 0:
            P = extend([W for W in init], -2, last-3, 2); full = [tuple(reversed(w[4:])) + w[3:] for w in P]; p = -last
        else:
            S = {W[1:] for W in init}; S = step(S, -2, 12*i-9, 2)      # words at the cells 12i-11 .. 12i-6
            P = extend(sorted(S), 12*i-11, last-(12*i-6), 2); full = P; p = 12*i-11
        cnt = {q: 0 for q in names}; em = emm = 0
        for w in full:
            c, e1, e2 = claims(w, p, i); em += e1; emm += e2
            for q in names: cnt[q] += c[q]
        res[r] = (len(full), cnt, em, emm)
    good = [r for r in res if all(res[r][1][q] == res[r][0] for q in names)]
    r0 = min(good); assert all(r in good for r in range(r0, 9))
    print(f"   i = {i}: all four statements hold on all chains with z_6 prescribed up to r >= {r0} cells beyond m'_i; at r = {r0}: {res[r0][0]} chains, m_i empty in {res[r0][2]}, m'_i empty in {res[r0][3]};"
          f" at r = 8: {res[8][0]} chains, m_i empty in {res[8][2]}, m'_i empty in {res[8][3]};  at r = 0 they hold in {[res[0][1][q] for q in names]} of {res[0][0]}")
# Part D: the largest depth of a symmetric odd state for M = 2 (mod 4), every k: chains z_6 .. z_d for d = 7, 8 by the same method (d - 6 steps instead of three), n = 12 (mod 24)
def sym_chain(steps, mmax):                      # is there a state z_(6+steps), symmetric at cell 0 (middle of a gap 2) and at cell 6m (middle of a gap 4), m odd ?
    w = 2*steps
    def e(W, p):
        y = W
        for _ in range(steps): y = Fw(y)
        return ok7(W, p) and y[0] == z6(p+steps, 2)
    S = {W[1:] for W in itertools.product((0, 1), repeat=w+1) if W == W[::-1] and e(W, -steps)}; p = -steps+1; res = []; seen = {}
    for m in range(1, mmax+1):
        while p < 6*m-steps: S = {x[1:]+(c,) for x in S for c in (0, 1) if e(x+(c,), p)}; p += 1
        if m % 2:
            res.append(any(x+(x[0],) == (x+(x[0],))[::-1] and e(x+(x[0],), p) for x in S)); key = frozenset(S)
            if key in seen: return res, seen[key], m
            seen[key] = m
    return res, None, None
print("Part D: symmetric odd states over z_6 = (2 4 .. 2 4) on rings of n = 12m cells, m odd")
for d in (7, 8, 9):
    res, a, b = sym_chain(d-6, 15); print(f"   depth {d}: exists for m = 1, 3, 5, ...: {res}; the set at m = {b} is that at m = {a}, so this decides every odd m")
