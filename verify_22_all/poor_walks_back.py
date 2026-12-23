#!/usr/bin/env python3
"""poor_walks_back.py -- verification session, own program.

Theorem 5 (a), (b) for every ring, by a finite search (the document proves these two parts by hand).

W_L = the words of length L that occur as windows of states of cycles that lack the code v (any ring of n >= 3
cells, windows read on the periodic lift).  The program keeps sets A_L that contain W_L, for odd L = 3..LMAX, and
shrinks them with four rules, each of which keeps W_L inside:
  (F) a word of A_(L+2) has its three subwords of length L and its image in A_L;
  (B) a word of A_L is the image of a word of A_(L+2)         (a state of a cycle has a preimage on the cycle);
  (M) a word of A_L is the middle of a word of A_(L+2);
  (C) a word of A_L lies on a closed walk of the de Bruijn graph on A_L.
(B) and (M) are not applied at L = LMAX.  The rules are applied until nothing changes.  If at some L every strongly
connected component is a simple cycle, every state of a cycle that lacks v is a repetition of the word of one of
them (as in poor_walks.py); each word is then tested directly.
The forward rules alone, (F) and (C), do not end for the code 001 (out/poor_walks_first_attempt_000_001.txt).
usage: poor_walks_back.py LMAX CODE...
"""
import sys
from poor_walks import F_word, sccs, canon, cycle_of_word

def closed(A, L):
    def succ(w):
        return [s for s in ((w >> 1) | (b << (L - 1)) for b in (0, 1)) if s in A]
    comps = sccs(A, succ)
    keep = set(); good = []
    for c in comps:
        if len(c) > 1 or (c[0] in succ(c[0])):
            keep.update(c); good.append(c)
    return keep, good

def run(v, LMAX):
    vi = sum(int(ch) << i for i, ch in enumerate(v))
    Ls = list(range(3, LMAX + 1, 2))
    A = {3: set(range(8)) - {vi}}
    A[3], _ = closed(A[3], 3)
    for L in Ls[:-1]:
        mask = (1 << L) - 1
        B = set()
        for u in A[L]:
            for ext in range(4):
                w = u | (ext << L)
                if ((w >> 1) & mask) in A[L] and ((w >> 2) & mask) in A[L] and F_word(w, L) in A[L]:
                    B.add(w)
        A[L + 2], _ = closed(B, L + 2)
    sweeps = 0
    while True:
        sweeps += 1; changed = False
        for L in reversed(Ls[:-1]):                     # (B), (M), (C) from the top down
            mask = (1 << L) - 1
            img = {F_word(u, L) for u in A[L + 2]}
            mid = {(u >> 1) & mask for u in A[L + 2]}
            new = A[L] & img & mid
            new, _ = closed(new, L)
            if new != A[L]: A[L] = new; changed = True
        for L in Ls[:-1]:                               # (F), (C) from the bottom up
            mask = (1 << L) - 1
            new = {w for w in A[L + 2] if (w & mask) in A[L] and ((w >> 1) & mask) in A[L] and ((w >> 2) & mask) in A[L] and F_word(w, L) in A[L]}
            new, _ = closed(new, L + 2)
            if new != A[L + 2]: A[L + 2] = new; changed = True
        if not changed: break
    out = None
    for L in Ls:
        keep, comps = closed(A[L], L)
        simple = True
        for c in comps:
            cs = set(c)
            if sum(1 for w in c for b in (0, 1) if ((w >> 1) | (b << (L - 1))) in cs) != len(c): simple = False; break
        print(f"code {v}: L={L:2d} words={len(A[L]):6d} components={len(comps):3d} all simple cycles={simple}", flush=True)
        if simple and out is None and L < LMAX:
            words = set()
            for c in comps:
                cs = set(c); w0 = c[0]; s = ''; w = w0
                while True:
                    s += '1' if w & 1 else '0'
                    nx = [x for x in ((w >> 1) | (b << (L - 1)) for b in (0, 1)) if x in cs]
                    w = nx[0]
                    if w == w0: break
                words.add(canon(s))
            out = (L, sorted(words, key=lambda s: (len(s), s)))
    print(f"code {v}: sweeps={sweeps}")
    if out is None:
        print(f"code {v}: no window length below LMAX={LMAX} at which all components are simple cycles: no conclusion\n"); return
    L, words = out
    print(f"code {v}: at L={L} (below LMAX={LMAX}) all components are simple cycles; their words:")
    for u in words:
        per, length, lacks = cycle_of_word(u)
        tag = 'zero state' if set(u) == {'0'} else ('cycle lacks ' + v if (per and v in lacks) else 'NOT a cycle that lacks ' + v)
        print(f"   word {u:>12s}: repetition periodic={per}, cycle length={length}, codes lacking={','.join(lacks) or 'none'} -> {tag}")
    print(flush=True)

if __name__ == '__main__':
    LMAX = int(sys.argv[1])
    for v in sys.argv[2:]:
        run(v, LMAX)
