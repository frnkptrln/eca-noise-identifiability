#!/usr/bin/env python3
"""poor_walks.py -- verification session, own program (written before reading the author's poor_sft.py).

Theorem 5 on every ring, by a finite search of my own design.

For a code v let W_L be the set of words of length L that occur as windows (read cyclically, on the
periodic extension) of states of cycles of rule 22 that lack v, on rings of any size n >= 3.
The program computes sets A_L that contain W_L, for L = 3, 5, 7, ...:

  A_3     = all words of length 3 except v;
  A_(L+2) = the words w of length L+2 whose three subwords of length L are in A_L and whose image
            F(w) (length L) is in A_L;
  after each step A_L is reduced to the words that lie on a closed walk of the de Bruijn graph on A_L
  (edge w -> w' iff w' is w without its first symbol, extended by one symbol).

Why W_L stays inside: a state x of a cycle that lacks v, on a ring of n cells, gives the closed walk of
length n of its windows; every window of length L+2 has its subwords in W_L and its image is a window of
F(x), a state of the same cycle.

It stops when every strongly connected component of the graph is a simple cycle.  Then every closed walk
runs round one of these cycles, so every state of a cycle that lacks v is a repetition of the word of one
of them.  Each such word is then tested directly: is its repetition periodic, and which codes does its
cycle lack.
"""
import sys

def F_word(w, L):            # w has length L+2, result has length L
    a = w; b = w >> 1; c = w >> 2
    return ((a ^ b ^ c) & ~(a & b & c)) & ((1 << L) - 1)

def sccs(nodes, succ):
    """iterative Tarjan; returns list of components (lists)"""
    index = {}; low = {}; onst = set(); st = []; out = []; cnt = 0
    for r in nodes:
        if r in index: continue
        work = [(r, iter(succ(r)))]
        index[r] = low[r] = cnt; cnt += 1; st.append(r); onst.add(r)
        while work:
            v, it = work[-1]
            adv = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = cnt; cnt += 1; st.append(w); onst.add(w)
                    work.append((w, iter(succ(w)))); adv = True; break
                elif w in onst:
                    if index[w] < low[v]: low[v] = index[w]
            if adv: continue
            work.pop()
            if work:
                u = work[-1][0]
                if low[v] < low[u]: low[u] = low[v]
            if low[v] == index[v]:
                comp = []
                while True:
                    w = st.pop(); onst.discard(w); comp.append(w)
                    if w == v: break
                out.append(comp)
    return out

def prune(A, L):
    """keep the words of A that lie on a closed walk; return (set, list of components)"""
    mask = (1 << L) - 1
    def succ(w):
        r = []
        for b in (0, 1):
            s = (w >> 1) | (b << (L - 1))
            if s in A: r.append(s)
        return r
    comps = sccs(A, succ)
    keep = set(); good = []
    for c in comps:
        if len(c) > 1 or (c[0] in succ(c[0])):
            keep.update(c); good.append(c)
    return keep, good

def wstr(w, L): return ''.join('1' if (w >> i) & 1 else '0' for i in range(L))

def canon(s):
    return min(s[i:] + s[:i] for i in range(len(s)))

def cycle_of_word(u):
    """repetition of u on a ring of k|u| >= 3 cells: (periodic?, cycle length, codes lacking on the cycle of F^T(x))"""
    k = 1
    while k * len(u) < 3: k += 1
    x = u * k; n = len(x)
    def step(x):
        return ''.join('1' if (x[i-1] == '1') + (x[i] == '1') + (x[(i+1) % n] == '1') == 1 else '0' for i in range(n))
    seen = {}; y = x; t = 0
    while y not in seen:
        seen[y] = t; y = step(y); t += 1
    periodic = (seen[y] == 0)
    codes = set(); z = y; length = 0
    while True:
        for i in range(n): codes.add(z[i-1] + z[i] + z[(i+1) % n])
        z = step(z); length += 1
        if z == y: break
    allc = [format(i, '03b') for i in range(8)]
    return periodic, length, [c for c in allc if c not in codes]

def run(v, Lmax=41, verbose=True):
    vi = sum(int(ch) << i for i, ch in enumerate(v))
    L = 3
    A = set(range(8)) - {vi}
    while True:
        A, comps = prune(A, L)
        mask = (1 << L) - 1
        nedges = sum(1 for w in A for b in (0, 1) if ((w >> 1) | (b << (L - 1))) in A)
        simple = True
        for c in comps:
            cs = set(c)
            if sum(1 for w in c for b in (0, 1) if ((w >> 1) | (b << (L - 1))) in cs) != len(c):
                simple = False; break
        if verbose:
            print(f"code {v}: L={L:2d} words on closed walks={len(A):7d} edges={nedges:7d} components={len(comps):4d} all simple cycles={simple}", flush=True)
        if simple or L >= Lmax: break
        B = set()
        for u in A:
            for ext in range(4):
                w = u | (ext << L)
                if ((w >> 1) & mask) in A and ((w >> 2) & mask) in A and F_word(w, L) in A:
                    B.add(w)
        A = B; L += 2
    words = set()
    for c in comps:
        cs = set(c)
        # read the cycle
        w0 = c[0]; s = ''; w = w0
        while True:
            s += '1' if w & 1 else '0'
            nx = [(w >> 1) | (b << (L - 1)) for b in (0, 1) if ((w >> 1) | (b << (L - 1))) in cs]
            if len(nx) != 1: s = None; break
            w = nx[0]
            if w == w0: break
        words.add(canon(s) if s is not None else 'NOT-A-SIMPLE-CYCLE')
    return L, simple, sorted(words, key=lambda s: (len(s), s))

if __name__ == '__main__':
    codes = sys.argv[1:] or [format(i, '03b') for i in range(8)]
    for v in codes:
        L, simple, words = run(v)
        print(f"code {v}: stopped at L={L}, all components simple cycles: {simple}")
        for u in words:
            if u == 'NOT-A-SIMPLE-CYCLE': print("   component that is not a simple cycle"); continue
            per, length, lacks = cycle_of_word(u)
            tag = 'zero state' if set(u) == {'0'} else ('cycle lacks ' + v if (per and v in lacks) else 'NOT a cycle that lacks ' + v)
            print(f"   word {u:>14s} (length {len(u):2d}): repetition periodic={per}, cycle length={length}, codes lacking={','.join(lacks) or 'none'} -> {tag}")
        print(flush=True)
