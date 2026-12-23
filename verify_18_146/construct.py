#!/usr/bin/env python3
"""construct.py -- verification of proofs_18_146, written by the verifying session.
The induction step of the proof of Theorem 12 of PROOF_18_146.md, carried out from every state of every cycle with
kinks.  Own code; Claim A is used as a statement of existence (the flip is searched among all n flips, the formula of
its proof is not used), and a flip that keeps the number of kinks is preferred to one that lowers it, so that the
chain x_0, x_1, ... of the proof is followed as far as it goes.

For a state y_0 of a cycle D of rule 18 with kappa >= 1 kinks: u_0 = the state on N = n + kappa cells with the gaps
of y_0, every even gap one longer, first one at the cell 0 (so its ones are on even cells).  Checked: u_0 is periodic
under rule 90 (pi(u_0) = u_0).  The cells j_1 < ... < j_r are the ones of u_0; x_0 = u_0, x_i = pi(x_(i-1) + e_(j_i)),
where pi is the projection onto the periodic part of the even states along the kernel of a power of H = G G.
Step i: a flip z of y_(i-1) without 111 with kappa(z) = kappa and Phi(z) = x_(i-1) + e_(j_i) up to rotation, or, if
there is none, one with kappa(z) < kappa (Claim A says that one of the two exists).  Then the orbit of z under the
rule: it ends on a cycle with fewer kinks (done), or on a cycle with a state y_i with Phi(y_i) = x_i up to rotation
(Claim B says that one of the two happens, and that x_i != 0 in the second case).
Fails if a claim fails or if the cells j_i are used up before a cycle with fewer kinks is reached.

usage: construct.py NMIN NMAX     one line per rule and ring size, last line: failures
       construct.py classes NMIN NMAX     the same from one state of one cycle of every rotation class with kinks,
                                          read from out/necklace/classes_N.txt (first column: the least state of the
                                          class); by rotation this covers one state of every cycle
"""
import os
import sys
def step(rule, n, x):
    m = (1 << n) - 1
    L = ((x << 1) | (x >> (n - 1))) & m; R = ((x >> 1) | (x << (n - 1))) & m
    if rule == 90: return L ^ R
    y = (~x) & (L ^ R) & m
    if rule == 146: y |= x & L & R
    return y
def has111(n, x):
    m = (1 << n) - 1
    return (x & (((x << 1) | (x >> (n - 1))) & m) & (((x >> 1) | (x << (n - 1))) & m)) != 0
def gaps(n, x):
    p = [i for i in range(n) if (x >> i) & 1]
    return [(p[(i + 1) % len(p)] - p[i] - 1) % n for i in range(len(p))]
def kappa(n, x): return sum(1 for g in gaps(n, x) if g % 2 == 0) if x else 0
def neck(seq):
    seq = list(seq)
    return min(tuple(seq[i:] + seq[:i]) for i in range(len(seq))) if seq else ()
def phi(g): return [h + 1 if h % 2 == 0 else h for h in g]
def image(n, x): return neck(phi(gaps(n, x))) if x else ()       # Phi(x) up to rotation, as a cyclic gap sequence
def pi(N, w):
    H = lambda v: step(90, N, step(90, N, v))
    M = N // 2; v = w
    for _ in range(M): v = H(v)                                   # v = H^M(w), a periodic state
    lam, t = 1, H(v)
    while t != v: t = H(t); lam += 1
    for _ in range((-M) % lam): v = H(v)                          # the periodic state p with H^M(p) = H^M(w)
    return v
def end_cycle(rule, n, x):
    seen = {}; path = []
    while x not in seen: seen[x] = len(path); path.append(x); x = step(rule, n, x)
    return path[seen[x]:]
class Fail(Exception): pass
def construct(rule, n, y0):
    k = kappa(n, y0); N = n + k
    g = phi(gaps(n, y0)); u = 0; pos = 0
    for h in g: u |= 1 << pos; pos += h + 1
    if pos != N or N % 2 or any(i % 2 for i in range(N) if (u >> i) & 1): raise Fail('u_0')
    if pi(N, u) != u: raise Fail('u_0 is not periodic under rule 90')
    x, y = u, y0; used = 0; lower_flip = False
    for j in [i for i in range(N) if (u >> i) & 1]:
        used += 1
        w = x ^ (1 << j); target = neck(gaps(N, w)) if w else ()
        z = None
        for m in range(n):
            c = y ^ (1 << m)
            if c and not has111(n, c) and kappa(n, c) == k and image(n, c) == target: z = c; break
        if z is None:
            for m in range(n):
                c = y ^ (1 << m)
                if not has111(n, c) and kappa(n, c) < k: z = c; lower_flip = True; break
        if z is None: raise Fail('Claim A')
        cyc = end_cycle(rule, n, z)
        if kappa(n, cyc[0]) < k: return used, lower_flip
        if lower_flip: raise Fail('a flip with fewer kinks ends on a cycle with as many')
        x = pi(N, w)
        if x == 0: raise Fail('Claim B: the orbit of w ends on {0} but the orbit of z keeps its kinks')
        want = neck(gaps(N, x))
        ys = [s for s in cyc if image(n, s) == want]
        if not ys: raise Fail('Claim B: no state of the cycle has the image x_i')
        y = ys[0]
    raise Fail('the cells j_i are used up')
def main_classes():
    nmin, nmax = int(sys.argv[2]), int(sys.argv[3]); fails = 0
    here = os.path.dirname(os.path.abspath(__file__))
    for n in range(nmin, nmax + 1):
        keys = [int(l.split()[0]) for l in open(os.path.join(here, 'out', 'necklace', f'classes_{n}.txt')) if int(l.split()[4]) > 0]
        for rule in (18, 146):
            good = most = byflip = 0
            for y in keys:
                if step(18, n, step(18, n, y)) != y and y not in end_cycle(18, n, y): raise SystemExit('a key is not periodic')
                try:
                    used, lf = construct(rule, n, y); good += 1; most = max(most, used); byflip += lf
                except Fail as e:
                    fails += 1
                    if fails <= 20: print('FAIL', rule, n, y, e)
            print(f'rule={rule} n={n} classes_with_kinks={len(keys)} reached_fewer_kinks={good} of_them_by_a_flip_that_lowers_kappa={byflip} most_flips_used={most}', flush=True)
    print('failures:', fails)
    sys.exit(1 if fails else 0)
def main():
    if sys.argv[1] == 'classes': return main_classes()
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2]); fails = 0
    for n in range(nmin, nmax + 1):
        s = set(range(1 << n))
        while True:
            t = {step(18, n, v) for v in s}
            if t == s: break
            s = t
        for rule in (18, 146):
            cycles = states = good = most = byflip = 0; seen = set()
            for y0 in sorted(s):
                if y0 == 0 or y0 in seen: continue
                c = end_cycle(18, n, y0); seen.update(c)
                if kappa(n, y0) == 0: continue
                cycles += 1
                for y in c:
                    states += 1
                    try:
                        used, lf = construct(rule, n, y); good += 1; most = max(most, used); byflip += lf
                    except Fail as e:
                        fails += 1
                        if fails <= 20: print('FAIL', rule, n, y, e)
            print(f'rule={rule} n={n} cycles_with_kinks={cycles} states_started_from={states} reached_fewer_kinks={good} of_them_by_a_flip_that_lowers_kappa={byflip} most_flips_used={most}', flush=True)
    print('failures:', fails)
    sys.exit(1 if fails else 0)
if __name__ == '__main__': main()
