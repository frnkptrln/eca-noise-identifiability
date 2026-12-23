"""Lemma 7 for all short words E and for random long ones, with the exact place of the words on the ring; Lemma 8 for m = 2..MTOP, every place of the run with excess 1: the states at the times
2, 5, ..., 3m - 1, the three final states, and the first time at which there are at most m runs of ones.  Own code from the text; the words I, J, J* are typed from the document."""
import itertools, random, sys
f = [37 >> v & 1 for v in range(8)]
def F(s):
    n = len(s); return ''.join(str(f[4*int(s[i-1]) + 2*int(s[i]) + int(s[(i+1) % n])]) for i in range(n))
def it(s, k):
    for _ in range(k): s = F(s)
    return s
def I(i): return '0111110' if i == 0 else '0' + '1111' + '000' + '111000'*(i-1) + '1111' + '0'
def J(i): return '0' + '1111' + '000' + '111000'*i
def Js(i): return J(i)[::-1]
def word(L): return ''.join(str((k+1) % 2)*l for k, l in enumerate(L))                         # begins with ones
def minus(L): return [l - 2 if k % 2 == 0 else l + 2 for k, l in enumerate(L[1:-1])]            # 0^b -> 1^(b-2), 1^a -> 0^(a+2); begins with ones again
def ones(s):
    return None if len(set(s)) == 1 else sum(s[i] == '1' and s[i-1] == '0' for i in range(len(s)))
def rot(s, k): k %= len(s); return s[k:] + s[:k]                                               # the word read from the cell k on
def same(s, t): return len(s) == len(t) and t in s + s
cnt = 0
def check(L, G, H, i):
    """F^3 (E G_i) = E^- H_(i+1), where E^- begins at the second cell of the second run of E"""
    global cnt
    s = word(L) + G(i); t = it(s, 3); assert rot(t, L[0] + 1) == word(minus(L)) + H(i+1), (L, G.__name__, i); cnt += 1
for k in (3, 5, 7):
    for inner in itertools.product(range(3 if k < 7 else 2), repeat=k-2):
        mid = [(4 if j % 2 == 0 else 2) + e for j, e in enumerate(inner)]
        for i in range(0, 4):
            for G in (I, J, Js): check([2] + mid + [2], G, G, i)
            check([2] + mid + [3], I, Js, i); check([3] + mid + [2], I, J, i)
random.seed(37)
for _ in range(3000):
    k = 2*random.randint(1, 12) + 1; mid = [(4 if j % 2 == 0 else 2) + random.choice((0, 0, 0, 1, 2, 5)) for j in range(k-2)]; i = random.randint(0, 12)
    for G in (I, J, Js): check([2] + mid + [2], G, G, i)
    check([2] + mid + [3], I, Js, i); check([3] + mid + [2], I, J, i)
print("Lemma 7: %d equations, all right, with the place of the words (E^- begins at the second cell of the second run of E)" % cnt)
# would the equations fail for other first and last runs of E?
other = {}
for a in (2, 3, 4):
    for b in (2, 3, 4):
        s = word([a, 4, b]) + I(1); t = it(s, 3); w = word(minus([a, 4, b])); other[a, b] = [N for N, X in (('I2', I(2)), ('J2', J(2)), ('J2*', Js(2))) if same(t, w + X)]
print("   E = 1^a 0000 1^b with I_1: a,b -> the word after three steps (empty: none of the three):", other)
MTOP = int(sys.argv[1]) if len(sys.argv) > 1 else 40
hist = {}; tests = 0
def follow(L, G, m, name):
    """E_0 = word(L), F^2 y' = E_0 G_0; follow Lemma 8 in time"""
    global tests
    n = len(word(L)) + 7 + (G is not I)
    # y': the seven or eight zeros with the flipped cell, from the text
    z = {'I': '0001000', 'J': '00010000', 'Js': '00001000'}[G.__name__]
    y = z + word(L); assert len(y) == n; s = it(y, 2); assert same(s, word(L) + G(0)); E, X, i = L, G, 0; t = 2
    s = rot(it(y, 2), len(z)); assert s == word(L) + G(0), (L, name)
    while len(E) > 1:
        if E[0] == E[-1] == 2: Y = X
        elif (E[0], E[-1]) == (2, 3): assert X is I; Y = Js
        elif (E[0], E[-1]) == (3, 2): assert X is I; Y = J
        else: raise AssertionError((E, X.__name__))
        s = rot(it(s, 3), E[0] + 1); E = minus(E); X = Y; i += 1; t += 3; assert s == word(E) + X(i), (L, i)
    assert i == m - 1 and t == 3*m - 1
    final = {(2, 'I'): 1, (2, 'J'): 2, (2, 'Js'): 2, (3, 'I'): 3}[E[0], X.__name__]
    s = F(s); t += 1; o = [k for k in range(n) if s[k] == '1']; gaps = sorted((o[(k+1) % len(o)] - o[k] - 1) % n for k in range(len(o)))
    assert len(o) == m + 1 and ones(s) == m + 1 and gaps == [2 if final == 1 else 3] + [5]*m, (gaps, final)
    if final == 1:
        s1 = F(s); assert same(s1, '1' + '00' + '1' + '011101'*(m-1) + '01110')
        s2 = F(s1); assert same(s2, '11' + '00' + '11' + '000' + '111000'*(m-1)); s3 = F(s2); assert ones(s3) == m == s3.count('1'); late = 3
    else:
        s2 = it(s, 2); assert ones(s2) is None or ones(s2) <= m; late = 2
    # the first time with at most m runs of ones (or a constant state), counted from y'
    u, T = y, 0
    while not (ones(u) is None or ones(u) <= m): u = F(u); T += 1
    hist.setdefault((name, final), set()).add(T - 3*m); tests += 1
for m in range(2, MTOP + 1):
    base = [2 if k % 2 == 0 else 4 for k in range(2*m - 1)]
    follow(base, I, m, 'S7 r=3'); follow(base, J, m, 'S8 fourth'); follow(base, Js, m, 'S8 fifth')
    for k in range(2*m - 1):
        L = base[:]; L[k] += 1; follow(L, I, m, 'S7 r=4')
print("Lemma 8: m = 2..%d, every place of the run with excess 1: %d orbits; the states at the times 2, 5, ..., 3m-1, the single ones at the time 3m with their gaps, and the end are as stated" % (MTOP, tests))
print("   first time with at most m runs of ones, minus 3m, by case and by the final state (1, 2, 3 in the order of the text):", {k: sorted(v) for k, v in hist.items()})
