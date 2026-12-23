"""Section 5: every line of the table, the special case Z13 with a = 2, the classification ("m runs", Lemma 6, (S7), (S8)), on real rings of 6m + r cells, m = 2, 3, 4, r = 1..4:
every quiet state with m runs of ones (up to rotation) and every flip inside a run.  Own code from the text; the rule enters by its number.  The state F^s y of the text is built from
F^s x by writing the word of the table over the flipped run and its two neighbours, and is compared with F^s y cell by cell."""
import itertools, sys
from collections import Counter
f = [37 >> v & 1 for v in range(8)]
def F(x):
    n = len(x); return tuple(f[4*x[i-1] + 2*x[i] + x[(i+1) % n]] for i in range(n))
def it(x, s):
    for _ in range(s): x = F(x)
    return x
def runs(x):
    """cyclic list of (symbol, start, length); None for a constant state"""
    n = len(x)
    if len(set(x)) == 1: return None
    s = next(i for i in range(n) if x[i] != x[i-1]); out = []; i = 0
    while i < n:
        c = x[(s+i) % n]; l = 0
        while i < n and x[(s+i) % n] == c: l += 1; i += 1
        out.append((c, (s+i-l) % n, l))
    return out
def ones(x):
    r = runs(x); return None if r is None else sum(c for c, _, _ in r)
def quiet(x):
    r = runs(x); return r is None or all(l >= (2 if c else 4) for c, _, l in r)
def W(*parts): return tuple(c for w, k in parts for _ in range(k) for c in map(int, w))
# (kind, p, q): (s, word(a, a'))        the words are typed from the document
T = {
 ('Z',1,2): (1, lambda a,b: W(('0',a+1),('11',1),('0',b+3))),
 ('Z',1,3): (3, lambda a,b: W(('0',a+1),('1',1),('000',1),('1',1),('0',b+1))),                     # a >= 3
 ('Z',2,2): (1, lambda a,b: W(('0',a+3),('1',1),('0',b+3))),
 ('Z',1,4): (2, lambda a,b: W(('1',a-1),('000',1),('1',1),('000',1),('1',b))),
 ('Z',2,3): (3, lambda a,b: W(('0',a+2),('1',1),('000',1),('1',1),('0',b+1))),
 ('Z',1,5): (2, lambda a,b: W(('1',a-1),('000',1),('1',1),('0000',1),('1',b))),
 ('Z',2,4): (3, lambda a,b: W(('0',a+2),('1',1),('000',1),('1',1),('0',b+2))),
 ('Z',3,3): (0, None),
 ('Z',1,6): (2, lambda a,b: W(('1',a-1),('000',1),('1',1),('00000',1),('1',b))),
 ('Z',2,5): (3, lambda a,b: W(('0',a+2),('1',1),('000',1),('11',1),('0',b+2))),
 ('Z',3,4): (0, None),
 ('O',1,1): (2, lambda a,b: W(('0',a-1),('1',1),('000',1),('1',1),('0',b-1))),
 ('O',1,2): (2, lambda a,b: W(('0',a-1),('1',1),('000',1),('1',1),('0',b))),
 ('O',1,3): (2, lambda a,b: W(('0',a-1),('1',1),('000',1),('11',1),('0',b))),
 ('O',2,2): (1, lambda a,b: W(('1',a-2),('000',1),('1',1),('000',1),('1',b-2))),
 ('O',1,4): (2, lambda a,b: W(('0',a-1),('1',1),('000',1),('111',1),('0',b))),
 ('O',2,3): (1, lambda a,b: W(('1',a-2),('000',1),('1',1),('0000',1),('1',b-2))),
}
def last_column(k, a):
    """what the last column of the table says for this a"""
    if k in (('Z',1,2),('Z',2,2)): return 'm runs'
    if k in (('Z',1,3),('Z',2,3),('Z',2,4),('O',1,1),('O',1,2)): return 'Lemma 6'
    if k == ('Z',1,4): return 'Lemma 6' if a == 2 else 'S7'
    if k == ('Z',1,5): return {2:'Lemma 6',3:'S8'}[a]
    if k == ('Z',1,6): return {2:'Lemma 6'}[a]
    if k == ('Z',2,5): return {2:'S8'}[a]
    if k in (('Z',3,3),('O',2,2)): return 'S7'
    if k in (('Z',3,4),('O',2,3)): return 'S8'
    if k == ('O',1,3): return {4:'S7',5:'S8'}[a]
    if k == ('O',1,4): return {4:'S7'}[a]
def lemma6_assumptions(z):
    r = runs(z); k = len(r); single = False
    for i, (c, _, l) in enumerate(r):
        if c == 0:
            if l < 3: return False
            u, v = r[i-1][2], r[(i+1) % k][2]
            if l == 3 and u >= 2 and v >= 2: return False
            if l == 3 and u == 1 and v == 1 and k > 2: single = True
    return single
def S(z, m, r):
    """which of (S7), (S8) hold for z: is there a cell j such that z + e_j is quiet with m runs of ones and as the text says?"""
    out = set(); n = len(z)
    for j in range(n):
        if z[j] != 1: continue
        x = z[:j] + (0,) + z[j+1:]
        if len(set(x)) == 1 or not quiet(x) or ones(x) != m: continue
        for c, s, l in runs(x):
            if c == 0 and (j - s) % n < l:
                off = (j - s) % n + 1; exc = sorted((e - (2 if d else 4) for d, t, e in runs(x) if (d, t) != (c, s)), reverse=True)
                if l == 7 and off == 4 and (sum(exc) == 0 if r == 3 else (r == 4 and exc[0] == 1 and sum(exc) == 1)): out.add('S7')
                if l == 8 and off in (4, 5) and r == 4 and sum(exc) == 0: out.add('S8')
    return out
def compositions(total, k):
    if k == 1: yield (total,); return
    for i in range(total + 1):
        for rest in compositions(total - i, k - 1): yield (i,) + rest
count = Counter(); special = Counter(); lem8 = Counter(); aa = {}
for m in (2, 3, 4):
    for r in (1, 2, 3, 4):
        n = 6*m + r
        for ex in compositions(r, 2*m):
            L = [(4 if i % 2 == 0 else 2) + ex[i] for i in range(2*m)]                                      # runs: zeros first
            x = tuple(c for i, l in enumerate(L) for c in [i % 2]*l); assert len(x) == n and quiet(x) and ones(x) == m
            for i, l in enumerate(L):
                s0 = sum(L[:i]); kind = 'O' if i % 2 else 'Z'
                for o in range(1, l - 1):
                    p, q = o, l - 1 - o; j = (s0 + o) % n; y = x[:j] + (1 - x[j],) + x[j+1:]
                    a, b = L[i-1], L[(i+1) % (2*m)]; mir = p > q
                    if mir: X = tuple(x[(-t) % n] for t in range(n)); Y = tuple(y[(-t) % n] for t in range(n)); J = (-j) % n; p, q, a, b = q, p, b, a
                    else: X, Y, J = x, y, j
                    k = (kind, p, q); first = (J - p) % n                                                    # first cell of the flipped run
                    assert k in T, k
                    if k == ('Z',1,3) and a == 2:
                        # "the run of zeros to the left of 11 loses its last cell, and in place of 11 00000 1^a' there is, beginning with this cell, 1111 01010 1^(a'-1)"
                        word = W(('1111',1),('01010',1),('1',b-1)); start = (first - 3) % n; z = list(X)
                        for t, c in enumerate(word): z[(start + t) % n] = c
                        assert tuple(z) == it(Y, 4), (n, x, j); assert ones(it(Y, 5)) == m; count[k + ('a=2',)] += 1; special[m] += 1; continue
                    s, w = T[k]; z = it(Y, s)
                    if w:
                        word = w(a, b); extra = len(word) - (a + l + b); assert extra % 2 == 0
                        start = (first - a - extra // 2) % n; Z = list(it(X, s))
                        for t, c in enumerate(word): Z[(start + t) % n] = c
                        assert tuple(Z) == z, (k, a, b, n, x, j)
                    col = last_column(k, a); count[k + (col,)] += 1; aa.setdefault(k, set()).add((a, b))
                    if col == 'm runs': assert ones(z) == m
                    elif col == 'Lemma 6':
                        assert ones(z) == m + 1 and lemma6_assumptions(z), (k, a, b, x, j); zz = it(z, 2); assert ones(zz) is None or ones(zz) <= m
                    else: assert col in S(z, m, r), (k, a, b, x, j, col, S(z, m, r))
print("m = 2, 3, 4; r = 1..4; every quiet state with m runs of ones up to rotation, every flip inside a run: all words, all entries of the last column right")
for k in sorted(count): print("  %s%d%d %-8s %7d flips" % (k[0], k[1], k[2], k[3], count[k]), "" if k[:3] not in aa or k[3] == 'a=2' else " pairs (a, a'): " + ' '.join('%d,%d' % t for t in sorted(aa[k[:3]])))
print("kinds that occur:", len({k[:3] for k in count}), "of", len(T), "lines; flips:", sum(count.values()), "; Z13 with a = 2 by m:", dict(special))
