"""remarks26.py -- the two remarks after Theorem 4: which cycles with a = 0 pass through a carrier word (cyclic word over 11100 and 100 with a
block 11100), and how many cycles with chi = 6 there are at n = 22.  All 2^n states."""
from waves_own import Ring
def carrier_words(n):
    out = set()
    def rec(w):
        if len(w) == n:
            if "11100" in w: out.add(w)
            return
        for b in ("11100", "100"):
            if len(w) + len(b) <= n: rec(w + b)
    rec(""); R = Ring(n)
    return {R.rot(sum(int(c) << i for i, c in enumerate(w)), k) for w in out for k in range(n)}
def cycles_with_p(n):
    """periodic states with p >= 1, from all states: a state with p >= 1 is followed until it repeats or p = 0"""
    R = Ring(n); per = {}; seen = set()
    for x in range(2**n):
        if x in seen or not x & (x >> 1 | x << (n-1)) & R.mask: continue
        path, y, pos = [], x, {}
        while y not in seen and y not in pos:
            pos[y] = len(path); path.append(y); y = R.F(y)
        seen.update(path)
        if y in pos:
            c = path[pos[y]:]
            if R.lengths(c[0]).count(1) >= 1: per[min(c)] = c
    return R, per
for n in (5, 8, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22):
    R, per = cycles_with_p(n); cw = carrier_words(n); a0 = [c for c in per.values() if max(R.lengths(c[0])) == 3]
    thr = [c for c in a0 if any(s in cw for s in c)]
    rest = sorted(min(min(R.rot(s, k) for k in range(n)) for s in c) for c in a0 if c not in thr)
    print(f"n={n}: cycles with p >= 1: {len(per)}, with a = 0: {len(a0)}, of these through a carrier word: {len(thr)}"
          + (f"; one that is not: {R.show(rest[0])} (cell 0 first), lengths {R.lengths(rest[0])}" if rest else ""), flush=True)
    if n == 22:
        six = [c for c in per.values() if len(R.lengths(c[0])) == 6]
        cl = [min(min(R.rot(s, k) for k in range(n)) for s in c) for c in six]
        print("n=22, cycles with chi = 6:", len(six), "; their classes under rotation:", {R.show(x): cl.count(x) for x in sorted(set(cl))},
              "; lengths of the domains:", sorted({tuple(sorted(R.lengths(s))) for c in six for s in c}), "; periods:", [len(c) for c in six])
