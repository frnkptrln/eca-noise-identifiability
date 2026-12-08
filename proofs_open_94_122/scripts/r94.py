"""Rule 94 helpers for proofs_open_94_122 (own code; nothing imported from the rest of the repository).

Conventions: a state is a Python integer, bit i = cell i, cells 0..n-1, indices mod n; a word such as '01101'
lists cell 0 first. (F x)_i = f(x_(i-1), x_i, x_(i+1)); rule 94: f = 0 on 000, 101, 111 and f = 1 otherwise.
"""
import numpy as np

RULE = 94


def w2s(word):
    return sum(1 << i for i, ch in enumerate(word) if ch == '1')


def s2w(s, n):
    return ''.join('1' if (s >> i) & 1 else '0' for i in range(n))


def step(s, n):
    """one application of F. x' = (l xor r) if x = 0, not (l and r) if x = 1."""
    mask = (1 << n) - 1
    l = ((s << 1) | (s >> (n - 1))) & mask      # bit i = x_(i-1)
    r = ((s >> 1) | (s << (n - 1))) & mask      # bit i = x_(i+1)
    return ((~s & (l ^ r)) | (s & ~(l & r))) & mask


def step_slow(s, n):
    out = 0
    for i in range(n):
        code = 4 * ((s >> ((i - 1) % n)) & 1) + 2 * ((s >> i) & 1) + ((s >> ((i + 1) % n)) & 1)
        if (RULE >> code) & 1:
            out |= 1 << i
    return out


def occ_mask(s, n):
    """bit i set iff 101 is centred at cell i."""
    mask = (1 << n) - 1
    l = ((s << 1) | (s >> (n - 1))) & mask
    r = ((s >> 1) | (s << (n - 1))) & mask
    return l & r & ~s & mask


def occ(s, n):
    m = occ_mask(s, n)
    return [i for i in range(n) if (m >> i) & 1]


def rot(s, k, n):
    """state whose cell i is the cell i-k of s."""
    k %= n
    return ((s << k) | (s >> (n - k))) & ((1 << n) - 1) if k else s


def runs(s, n):
    """cyclic runs of a non-constant state: list of (first cell, length, symbol)."""
    bits = [(s >> i) & 1 for i in range(n)]
    start = next(i for i in range(n) if bits[i] != bits[i - 1])
    out = []
    i = start
    cnt = 0
    while cnt < n:
        L = 1
        while L < n and bits[(i + L) % n] == bits[i]:
            L += 1
        out.append((i, L, bits[i]))
        i = (i + L) % n
        cnt += L
    return out


def fate(s, n, limit=None):
    """follow the orbit of s. Returns ('zero', t) if F^t s = 0 (first such t), ('frozen', t) if F^t s is the first
    state of the orbit with a 101 (then the orbit ends on a cycle with non-empty frozen set, paper 94:lem:freeze),
    ('cycle', t, state) if the orbit never shows a 101 and enters a cycle other than {0} (state = a state of it)."""
    seen = {}
    t = 0
    while True:
        if s == 0:
            return ('zero', t)
        if occ_mask(s, n):
            return ('frozen', t)
        if s in seen:
            return ('cycle', seen[s], s)
        seen[s] = t
        s = step(s, n)
        t += 1
        if limit is not None and t > limit:
            raise RuntimeError('limit')


def fate_bounded(s, n, T):
    """('zero', t) if F^t s = 0 for some t <= T; ('frozen', t) if a 101 appears at a time t <= T (before 0);
    ('open', T) otherwise (no 101 and not 0 in the first T steps). Uses no memory; for large n, where the cycles
    of doubled words are too long to store."""
    for t in range(T + 1):
        if s == 0:
            return ('zero', t)
        if occ_mask(s, n):
            return ('frozen', t)
        s = step(s, n)
    return ('open', T)


def is_periodic(s, n, maxper=None):
    """True iff F^t s = s for some 1 <= t <= maxper (default: follow the orbit until it repeats)."""
    seen = set()
    u = s
    while u not in seen:
        seen.add(u)
        u = step(u, n)
        if u == s:
            return True
    return False


def cycle_of(s, n):
    """canonical representative (least state) of the cycle on which the orbit of s ends."""
    seen = set()
    while s not in seen:
        seen.add(s)
        s = step(s, n)
    best = s
    u = step(s, n)
    while u != s:
        best = min(best, u)
        u = step(u, n)
    return best


ALPHA = '111100'
BETA = '100111'


def alpha(i):
    return ALPHA[i % 6]


def beta(i):
    return BETA[i % 6]


def y_single(n, kind):
    """state with 101 centred at cell 0 and the cells 1..n-1 carrying alpha(0..n-2) resp. beta(0..n-2)
    (the padded word of the window {2..n-2}); meaningful when n - 2 = 0 mod 3."""
    f = alpha if kind == 'a' else beta
    return '0' + ''.join(f(i) for i in range(n - 1))


def doubled(v, p):
    """Delta_p(v): cells 2k+p and 2k+p+1 equal v_k (v a 0/1 string of length h, n = 2h)."""
    h = len(v)
    n = 2 * h
    cells = ['0'] * n
    for k in range(h):
        cells[(2 * k + p) % n] = v[k]
        cells[(2 * k + p + 1) % n] = v[k]
    return ''.join(cells)


# ---------------------------------------------------------------- all states of a small ring (numpy)
def F_table(n):
    N = 1 << n
    x = np.arange(N, dtype=np.uint32)
    mask = np.uint32(N - 1)
    l = ((x << np.uint32(1)) | (x >> np.uint32(n - 1))) & mask
    r = ((x >> np.uint32(1)) | (x << np.uint32(n - 1))) & mask
    return ((~x & (l ^ r)) | (x & ~(l & r))) & mask


def occ_table(n):
    N = 1 << n
    x = np.arange(N, dtype=np.uint32)
    mask = np.uint32(N - 1)
    l = ((x << np.uint32(1)) | (x >> np.uint32(n - 1))) & mask
    r = ((x >> np.uint32(1)) | (x << np.uint32(n - 1))) & mask
    return l & r & ~x & mask


def analyse(n):
    """F table; G = F^T with T = 2^(n+1) (beyond every transient); periodic mask; has101 mask of the limit state."""
    F = F_table(n)
    G = F.copy()
    for _ in range(n + 1):
        G = G[G]
    per = np.zeros(1 << n, dtype=bool)
    per[G] = True
    return F, G, per
