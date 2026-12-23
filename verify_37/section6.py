"""Section 6 and the codes in Section 7, own code from the text.
(1) w, its next two states as typed in the document, F^3 w = w moved by three cells to the left, the codes on the cycle, for every n = 0, 5 (mod 6) with 11 <= n <= 400.
(2) The path of Proposition 9 from every quiet state (up to rotation) for n = 11..30 and from random ones up to n = 120: every step is a flip of a state x of a quiet cycle, and the
    state that the text names is reached; the end is a rotation of w.
(3) From {0,1}.   (4) The six codes on every quiet cycle that is not constant, 6 not dividing n, and the flip that gives 101 and 010."""
import random, itertools
f = [37 >> v & 1 for v in range(8)]
def F(s):
    n = len(s); return ''.join(str(f[4*int(s[i-1]) + 2*int(s[i]) + int(s[(i+1) % n])]) for i in range(n))
def codes(s): n = len(s); return {s[i-1] + s[i] + s[(i+1) % n] for i in range(n)}
def orbitcodes(s):
    out, x = set(), s
    while True:
        out |= codes(x); x = F(x)
        if x == s: return out
def runs(s):
    n = len(s); a = next(i for i in range(n) if s[i] != s[i-1]); t = s[a:] + s[:a]; return [(k, len(list(g))) for k, g in itertools.groupby(t)], a
def quiet(s): return len(set(s)) == 1 or all(l >= (2 if k == '1' else 4) for k, l in runs(s)[0])
def flip(s, j): j %= len(s); return s[:j] + '10'[int(s[j])] + s[j+1:]
def isrot(s, t): return len(s) == len(t) and t in s + s
def w(n):
    k = n // 6
    return '0000' + '1' + '00000' + '11' + '000011'*(k-2) if n % 6 == 0 else '000' + '1' + '00000' + '11' + '000011'*(k-1)
for n in range(11, 401):
    if n % 6 not in (0, 5): continue
    k = n // 6; W = w(n); assert len(W) == n
    if n % 6 == 0: a, b = '0110' + '1' + '0' + '111' + '0' + '00' + '011000'*(k-2), '000' + '111' + '0000' + '11' + '000011'*(k-2)
    else:          a, b = '0' + '1' + '0' + '1' + '0' + '111' + '0' + '00' + '011000'*(k-1), '0' + '1111' + '0000' + '11' + '000011'*(k-1)
    assert F(W) == a and F(a) == b and F(b) == W[3:] + W[:3], n
    assert codes(W) >= {'000','001','010','100','011','110'} and codes(a) >= {'101','111'} and len(orbitcodes(W)) == 8
print("(1) w: n = 11..400, right")
def excess(R): return [l - (2 if k == '1' else 4) for k, l in R]
def path(s):
    """the steps of the proof from a quiet state that is not constant; returns the number of flips"""
    n = len(s); steps = 0
    while True:
        assert quiet(s) and F(F(s)) == s
        R, a = runs(s); ex = excess(R); m = len(R) // 2; T = n - 6*m; assert sum(ex) == T
        # collect all excess in one run of zeros: take a run with positive excess that is not the target and flip its last cell (it moves to the next run)
        target = next(i for i, (k, l) in enumerate(R) if k == '0')
        bad = [i for i, e in enumerate(ex) if e > 0 and i != target]
        if bad:
            i = bad[0]; end = a + sum(l for _, l in R[:i+1]) - 1; t = flip(s, end); assert quiet(t) and len(runs(t)[0]) == 2*m; s = t; steps += 1; continue
        start = a + sum(l for _, l in R[:target])                                                      # first cell of the run 0^(T+4)
        s = ''.join(s[(start + i) % n] for i in range(n)); assert s.startswith('0'*(T+4) + '1')
        if T >= 7:
            y = flip(s, 5); assert y.startswith('000001' + '0'*(T-2) + '1') and T - 2 >= 5; z = F(F(y)); assert z == '0000' + '111' + '0'*(T-3) + s[T+4:] and quiet(z) and len(runs(z)[0]) == 2*m + 2
            s = z; steps += 1; continue
        assert T in (0, 5, 6)
        y = flip(s, 3) if T == 5 else flip(s, 4) if T == 6 else flip(s, 5); assert (T != 0 or s == '000011'*m) and isrot(y, w(n)), (n, T, s, y)
        return steps + 1
def comps(total, k):
    if k == 1: yield (total,); return
    for i in range(total + 1):
        for r in comps(total - i, k - 1): yield (i,) + r
tot = 0; worst = {}
for n in range(11, 31):
    if n % 6 not in (0, 5): continue
    for m in range(1, n // 6 + 1):
        T = n - 6*m
        for ex in comps(T, 2*m):
            s = ''.join('01'[i % 2]*((4 if i % 2 == 0 else 2) + e) for i, e in enumerate(ex)); c = path(s); tot += 1; worst[n] = max(worst.get(n, 0), c)
random.seed(6)
for _ in range(200):
    n = random.choice([k for k in range(31, 121) if k % 6 in (0, 5)]); m = random.randint(1, n // 6); ex = [0]*(2*m)
    for _ in range(n - 6*m): ex[random.randrange(2*m)] += 1
    path(''.join('01'[i % 2]*((4 if i % 2 == 0 else 2) + e) for i, e in enumerate(ex)))
print("(2) the path: from every quiet state with a run of ones, n = 11..30 (%d states up to rotation, at most %s flips), and from 200 random ones, n = 31..120: right" % (tot, worst))
for n in range(7, 401):
    x = '1' + '0'*(n-1); a = F(x); b = F(a); r = lambda s: s[-1:] + s[:-1]                             # written from the cell -1 on
    assert r(a) == '010' + '1'*(n-3) and r(b) == '111' + '0'*(n-3) and quiet(b)
print("(3) from {0,1}: n = 7..400, right (the state is quiet for n >= 7)")
cnt = 0
for n in range(7, 30):
    if n % 6 == 0: continue
    for m in range(1, n // 6 + 1):
        for ex in comps(n - 6*m, 2*m):
            s = ''.join('01'[i % 2]*((4 if i % 2 == 0 else 2) + e) for i, e in enumerate(ex)); assert codes(s) | codes(F(s)) == {'000','001','100','011','110','111'} and F(F(s)) == s and codes(s) >= {'000','001','100','011','110'}
            R, a = runs(s); i = next(i for i, (k, l) in enumerate(R) if k == '0'); st = (a + sum(l for _, l in R[:i])) % n; y = flip(s, st + 1)
            assert ''.join(y[(st - 1 + t) % n] for t in range(5)) == '10100' and codes(y) >= {'101', '010'}; cnt += 1
print("(4) the six codes on every quiet cycle that is not constant, and the flip that gives 101 and 010: n = 7..29, 6 not dividing n, %d states up to rotation: right" % cnt)
