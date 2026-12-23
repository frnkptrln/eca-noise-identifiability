"""claim66.py -- Section 6.6 of PROOF_73.md in its own terms: all symmetric chains z_6 <- z_7 <- z_8 (<- z_9) on the ring of n = 2N cells, built with the functions s, s', s'' of Lemma 7 and checked with F.
Type "2-4": 0 is the middle of a gap 2 and N/2 that of a gap 4 (the case of the proof, N = 18, 30, 42, 54, 66): the statements that need z_8 only are tested on all chains up to z_8; then the number of z_9.
Type "2-2": both symmetric points are middles of gaps 2 (N = 12, 24, 36, 48): there chains up to z_9 exist, and all statements of the claim are tested on them, for every i up to the other end.
Control: the same statements on chains that are not symmetric (N = 12, 24), where some of them have to fail."""
import sys
from gaps73 import F, word, funcs, build
def sym_funcs(y):                                # all symmetric s with (R1)-(R3)
    w, m = word(y); K = len(w); N = len(y)//2; at = {a: i for i, a in enumerate(m)}
    mi = [at[(-m[(i+1) % K]) % N] for i in range(K)]; assert all(mi[mi[i]] == i and w[mi[i]] == w[i] for i in range(K))
    order = []; seen = set(); j = next(i for i in range(K) if (0 - m[i]) % N < (1 if w[i] == "J" else w[i]) or K == 1)
    for t in range(K):
        i = (j+t) % K
        if i not in seen: order.append(i); seen |= {i, mi[i]}
    s = [None]*K; out = []
    def ok(i):                                   # the conditions on the gap i, as far as decided
        a, b, c = s[i-1], s[i], s[(i+1) % K]
        if K == 1: return b == 0
        if (b and c) or (a and b): return False
        if w[i] == "J" and (a or b or c): return False
        if w[i] == 1 and None not in (a, b, c) and not (a or b or c): return False
        return True
    def rec(k):
        if k == len(order): out.append(tuple(s)); return
        i = order[k]
        for v in (0, 1):
            s[i] = s[mi[i]] = v
            if all(ok(q % K) for p in (i, mi[i]) for q in (p-1, p, p+1)): rec(k+1)
            s[i] = s[mi[i]] = None
    rec(0); assert all(q in funcs(w) for q in out) if K <= 14 else True; return out
def z6(N): return [1 if c % 12 in (2, 10) else 0 for c in range(2*N)]          # 0 = middle of a gap 2, marks at the indices 1, 5 mod 6
def v(z, j): N = len(z)//2; return z[(2*j+1) % (2*N)]
def u(z, j): N = len(z)//2; return z[(2*j) % (2*N)]
def statements(z7, z8, i):
    q = {"s(a_i)=0": all(v(z7, j) == 0 for j in range(6*i+1, 6*i+5))}
    for nm, m in (("s'(m_i)=0", 6*i+1), ("s'(m'_i)=0", 6*i+5)): q[nm] = u(z7, m) == 1 or (v(z8, m-1) == 0 and v(z8, m) == 0)
    m = 6*i+5
    if u(z7, m) == 0:
        h = m-1
        while u(z8, h) == 0: h -= 1
        q["J before m'_i"] = u(z8, m) == 1 and v(z8, m-1) == 0 and v(z8, h-1) == 1
    else: q["J before m'_i"] = True
    return q
NM = ["s(a_i)=0", "s'(m_i)=0", "s'(m'_i)=0", "J before m'_i"]
def apart(s):                                    # at least two zeros between two consecutive ones (cyclic)
    o = [i for i, a in enumerate(s) if a]; K = len(s); return all((o[(t+1) % len(o)]-o[t]-1) % K >= 2 for t in range(len(o))) if o else True
for N in (18, 30, 42, 54, 66):
    y = z6(N); k = (N//3-2)//4; assert N//2 == 6*k+3; c7 = c8 = c9 = 0; viol = {q: 0 for q in ("two zeros between ones", "s(a_0)=0", "s(b_k)=0", "s'(m_0)=0", "x_1=1 or x_2=1 in a_0")}
    for s in sym_funcs(y):
        z7 = build(y, s); assert F(z7) == y; c7 += 1; S1 = sym_funcs(z7)
        if S1:
            viol["two zeros between ones"] += not apart(s); viol["s(a_0)=0"] += any(v(z7, j) for j in (1, 2, 3, 4)); viol["s(b_k)=0"] += any(v(z7, j) for j in (6*k-1, 6*k))
        for s1 in S1:
            z8 = build(z7, s1); assert F(z8) == z7; c8 += 1; viol["s'(m_0)=0"] += not statements(z7, z8, 0)["s'(m_i)=0"]; viol["x_1=1 or x_2=1 in a_0"] += not (v(z8, 2) or v(z8, 3))
            for s2 in sym_funcs(z8): c9 += 1
    print(f"type 2-4, N={N} (n={2*N}, k={k}): z_7 {c7}, z_8 {c8}, z_9 {c9}; violations of the statements that need z_8 only:", viol, flush=True); assert c9 == 0 and c8 and not any(viol.values())
for N in (12, 24, 36, 48):
    y = z6(N); c7 = c8 = c9 = 0; bad = {q: 0 for q in NM}; tested = 0; em = 0; has = 0
    for s in sym_funcs(y):
        z7 = build(y, s); assert F(z7) == y; c7 += 1
        for s1 in sym_funcs(z7):
            z8 = build(z7, s1); assert F(z8) == z7; c8 += 1; S2 = sym_funcs(z8); c9 += len(S2)
            if S2:
                for s2 in S2[:1]: assert F(build(z8, s2)) == z8
                has += 1
                for i in range(N//12):
                    r = statements(z7, z8, i); tested += 1; em += u(z7, 6*i+5) == 0
                    for q in NM: bad[q] += not r[q]
    print(f"type 2-2, N={N} (n={2*N}): z_7 {c7}, z_8 {c8}, z_9 {c9}; z_8 with a symmetric z_9: {has}; the four statements tested at {tested} gaps a_i (m'_i empty in {em}): violations", bad, flush=True); assert has and not any(bad.values())
for N in (12, 24):                               # control: no symmetry
    y = z6(N); bad = {q: 0 for q in NM}; tested = 0
    for s in funcs(word(y)[0]):
        z7 = build(y, s)
        for s1 in funcs(word(z7)[0]):
            z8 = build(z7, s1); S2 = funcs(word(z8)[0])
            if S2:
                for i in range(N//6):
                    r = statements(z7, z8, i); tested += 1
                    for q in NM: bad[q] += not r[q]
    print(f"control without symmetry, N={N}: tested at {tested} gaps, violations", bad, flush=True); assert bad["s(a_i)=0"] and bad["s'(m_i)=0"]
