"""gamma26.py -- two results of the paper that Theorem 6 uses at n = 2^k, from the definitions (matrix V and gamma of every cycle, printed by kv26):
Lemma B.5 (every domain cycle has gamma = m) and Theorem 5.7(d) (gamma({0}) = m - 1; for C other than {0}: gamma(C) >= m, with equality iff C is reachable,
along pairs with V = 1, from a cycle C_1 with V({0}, C_1) = 2).      usage: gamma26.py KV26_BINARY"""
import subprocess, sys
from waves_own import Ring
for n in (8, 16):
    out = subprocess.run([sys.argv[1], str(n), "dump"], capture_output=True, text=True).stdout
    lines = out[out.index("DUMP"):].split("\n"); m = int(lines[0].split()[1])
    rows = [list(map(int, l.split())) for l in lines[1:m+1]]; V = [w[:m] for w in rows]; rep = [w[m+8] for w in rows]; g = [w[m+9] for w in rows]
    R = Ring(n); zero = rep.index(0); L = [R.lengths(x) if x else [] for x in rep]
    dom = [i for i in range(m) if L[i] and min(L[i]) >= 3]; with111 = [i for i in range(m) if L[i] and min(L[i]) == 1]
    c1 = [i for i in range(m) if i != zero and V[zero][i] == 2]; reach, todo = set(c1), list(c1)
    while todo:
        i = todo.pop()
        for j in range(m):
            if j != i and V[i][j] == 1 and j not in reach: reach.add(j); todo.append(j)
    assert g[zero] == m-1 and all(V[zero][i] >= 2 for i in range(m) if i != zero)       # (a) and (b): no edge leaves {0}, so {0} in reach adds nothing
    assert all(g[i] == m for i in dom) and len(dom) + len(with111) + 1 == m
    assert all(g[i] >= m and (g[i] == m) == (i in reach) for i in range(m) if i != zero)
    print(f"n={n}: m = {m} cycles; gamma({{0}}) = m-1; all {len(dom)} domain cycles have gamma = m; {len(c1)} cycles C_1 with V({{0}}, C_1) = 2, none with 111: {not set(c1) & set(with111)}; "
          f"gamma = m iff reachable from a C_1: true for all; the {len(with111)} cycles with 111 have gamma - m = {sorted(g[i]-m for i in with111)}")
