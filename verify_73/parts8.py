"""parts8.py -- the inside of the proof of Lemma 8(b) of PROOF_73.md, for N = 3M.  All states of D_4 with the first mark at 0 are built from the functions c on the gaps 3; for each of them all functions s of Lemma 7;
the state x' of D_5; the number of odd preimages of x' (a transfer count over the gaps, conditions (R1)-(R3) only).  Every state is also checked by applying F.   usage: parts8.py MMAX"""
import itertools, sys, collections
from gaps73 import F, word, funcs, build, rot
MM = int(sys.argv[1]); tot = collections.Counter()
for M in range(1, MM+1):
    N = 3*M; y = [1 if i % 6 == 0 else 0 for i in range(2*N)]; cnt = collections.Counter(); words6 = set()
    assert word(y)[0] == [3]*M
    for c in funcs([3]*M):
        x = build(y, c); assert F(x) == y; w, m = word(x); cnt["D_4"] += 1
        first = not any(c); 
        if first: assert min(rot(w, i) for i in range(len(w)) if w[i] == 1) == [1, 2]*M
        else:                                    # the parts (11)
            i0 = c.index(1); cc = rot(list(c), i0); want = []; ks = []; j = 0
            while j < M:
                assert cc[j] == 1; k = 0
                while j+1+k < M and cc[j+1+k] == 0: k += 1
                assert k >= 1; ks.append(k); want += ["J"]*3 + [1, 1] + [2, 1]*(k-1) + [1]; j += 1+k
            pos = m.index(3*i0); w = rot(w, pos); assert w == want, (w, want); cnt["with a part k >= 2"] += any(k >= 2 for k in ks)
        w, m = word(x); allw = funcs(w)
        for s in allw:
            z = build(x, s); assert F(z) == x; wz, mz = word(z); pre = funcs(wz); cnt["D_5"] += 1; cnt["D_5 with odd preimage"] += bool(pre)
            if first:
                K = len(w); tr = [(s[i-1], s[i], s[(i+1) % K]) for i in range(K) if w[i] == 1]; assert set(tr) <= {(0,1,0), (1,0,0), (0,0,1), (1,0,1)}
                for q in set(tr): cnt["first case, triple %d%d%d occurs" % q] += 1
                if (1,0,1) in tr or (0,1,0) in tr: assert not pre
                if pre: assert M % 2 == 0 and all(tr[i] != tr[(i+1) % M] for i in range(M)) and any(rot(wz, i) == ["J", "J", 2, 2]*(M//2) for i in range(len(wz)))
            else:
                K = len(w)
                for i in range(K):               # i = first gap of a part (11)
                    if w[i-1] == "J" and w[i] == 1:
                        k = 1; j = i+2
                        while w[j % K] == 2: k += 1; j += 2
                        assert [w[(i+t) % K] for t in range(2*k+1)] == [1, 1] + [2, 1]*(k-1) + [1] and w[(i+2*k+1) % K] == "J"
                        S = [s[(i+t) % K] for t in range(2*k+1)]; assert S[0] == 0 and S[1] == 1 and S[2] == 0 and S[-1] == 0
                        # x' from the mark at the beginning of the second gap on
                        a = mz.index(m[(i+1) % K]); R = lambda q: [wz[(a+t) % len(wz)] for t in range(q)]
                        assert wz[a] == "J"
                        if k >= 2:
                            if S[3] == 1: assert R(4) == ["J", 1, 1, "J"]; cnt["k >= 2: x' reads J 1 r 1 J"] += 1
                            else: assert k >= 3 and S[4] == 1 and R(5) == ["J", 1, 2, "J", "J"]; cnt["k >= 2: x' reads J 1 r 2 J J"] += 1
                            assert not pre
                        else: assert S == [0, 1, 0]
                if pre: assert M % 2 == 0 and any(rot(wz, i) == ["J", 5]*(M//2) for i in range(len(wz)))
            for r in pre:
                q = build(z, r); assert F(q) == z; assert not any(r); wq = word(q)[0]; words6.add(tuple(min((rot(wq, i) for i in range(len(wq))))))
    exp = set() if M % 2 else {tuple([2, 4]*(M//2)), tuple([1, 1, 1, 3]*(M//2))}
    assert words6 == exp, (M, words6)
    tot.update(cnt); print(f"M={M} (N={N}):", dict(cnt), "D_6:", " ".join("("+" ".join(map(str, q))+")" for q in sorted(words6)) or "empty", flush=True)
print("all M together:", dict(tot))
