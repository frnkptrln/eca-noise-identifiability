"""The steps of the proof of the addition, Theorem 1(c), own code: (1) the 2k moves of one cell of excess once around the ring, from 0^(T+4) 11 (0000 11)^(k-1), T = n - 6k >= 1: every state
on the way is quiet with k runs of ones, and the last one is the first one, rotated by one cell to the left; (2) T >= 7: one flip and two steps give k + 1 runs, for EVERY T >= 7 (not only
T = 0, 5 mod 6); (3) n = 6m: (0000 11)^m -> (one flip) a rotation of w -> (flip of its single one) a quiet state with m - 1 runs of ones; (4) fixed points and states with F F x = x."""
import itertools
f = [37 >> v & 1 for v in range(8)]
def F(s):
    n = len(s); return ''.join(str(f[4*int(s[i-1]) + 2*int(s[i]) + int(s[(i+1) % n])]) for i in range(n))
def runs(s):
    n = len(s); a = next(i for i in range(n) if s[i] != s[i-1]); t = s[a:] + s[:a]; return [(k, len(list(g))) for k, g in itertools.groupby(t)]
def quiet(s): return len(set(s)) == 1 or all(l >= (2 if k == '1' else 4) for k, l in runs(s))
def ones(s): return sum(k == '1' for k, _ in runs(s))
def flip(s, j): j %= len(s); return s[:j] + '10'[int(s[j])] + s[j+1:]
c = 0
for n in range(8, 121):
    for k in range(1, n // 6 + 1):
        T = n - 6*k
        if T == 0: continue
        L = [T + 4, 2] + [4, 2]*(k-1); s0 = s = ''.join('01'[i % 2]*l for i, l in enumerate(L)); end = 0
        for i in range(2*k):
            end += L[i]; s = flip(s, end - 1); assert quiet(s) and ones(s) == k and F(F(s)) == s, (n, k, i)
        assert s == s0[1:] + s0[:1], (n, k); c += 1
        if T >= 7:
            y = flip(s0, 5); assert y[:T+4] == '000001' + '0'*(T-2); z = F(F(y)); assert z == '0000' + '111' + '0'*(T-3) + s0[T+4:] and quiet(z) and ones(z) == k + 1
print("(1), (2): n = 8..120, every k with 1 <= k <= n/6, n - 6k >= 1 (%d pairs): right" % c)
for m in range(2, 21):
    x = '000011'*m; w = '0000' + '1' + '00000' + '11' + '000011'*(m-2); assert F(x) in (x + x) and flip(x, 5) in w + w and len(w) == 6*m
    y = flip(w, 4); assert quiet(y) and ones(y) == m - 1
print("(3): n = 6m, m = 2..20: right")
def allx(n): return (''.join(t) for t in itertools.product('01', repeat=n))
fix, two = {}, {}
for n in range(3, 18):
    for x in allx(n):
        y = F(x)
        if y == x: fix.setdefault(n, []).append(x)
        elif not quiet(x) and F(y) == x: two[n] = two.get(n, 0) + 1
assert all(set(v) == {('001'*n)[i:i+n] for i in range(3)} and n % 3 == 0 for n, v in fix.items()) and sorted(fix) == [3, 6, 9, 12, 15]
print("(4): fixed points for n = 3..17: the three rotations of (001)^(n/3), 3 | n, and no others; states that are not quiet and have the least period 2:", two or "none")
