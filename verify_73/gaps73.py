"""gaps73.py -- gap words, the functions s of Lemma 7 and the state built from s, for parts8.py and claim66.py.  Written from Section 6.3 of PROOF_73.md; F from the rule number 73.
A state is a list of n = 2N cells; the even cells are the base class."""
f = [(73 >> v) & 1 for v in range(8)]
def F(x): n = len(x); return [f[4*x[i-1] + 2*x[i] + x[(i+1) % n]] for i in range(n)]
def word(x):                                     # (gap word, marks), J = 'J', lengths as integers
    N = len(x)//2; m = [j for j in range(N) if x[2*j]]; w = []
    for i, j in enumerate(m):
        g = (m[(i+1) % len(m)] - j) % N or N; w.append("J" if g == 1 and x[2*j+1] and N > 1 else g)
    return w, m
def funcs(w):                                    # all s with (R1)-(R3)
    K = len(w)
    if K == 1: return [(0,)] if w[0] not in ("J", 1) else []
    out = []
    def rec(s):
        i = len(s)
        if i >= 2 and s[-1] and s[-2]: return
        if i >= 1 and w[i-1] == "J" and s[-1]: return
        if i >= 3:
            a, b, c = s[-3:]; q = w[i-2]
            if q == "J" and (a or b or c): return
            if q == 1 and not (a or b or c): return
        if i == K:
            for j in (K-1, 0):
                a, b, c = s[j-1], s[j], s[(j+1) % K]
                if (b and c) or (a and b) or (w[j] == "J" and (a or b or c)) or (w[j] == 1 and not (a or b or c)): return
            out.append(tuple(s)); return
        rec(s + [0]); rec(s + [1])
    rec([]); return out
def build(x, s):                                 # Lemma 7
    w, m = word(x); N = len(x)//2; K = len(w); u = [1]*N; v = [0]*N
    for i in range(K):
        if not s[i] and not s[i-1]: u[m[i]] = 0
        if s[i]:
            for t in range(1 if w[i] == "J" else w[i]): v[(m[i]+t) % N] = 1
    return [b for p in zip(u, v) for b in p]
def rot(w, i): return w[i:] + w[:i]
