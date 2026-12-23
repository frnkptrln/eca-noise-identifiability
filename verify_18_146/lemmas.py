#!/usr/bin/env python3
"""lemmas.py -- verification of proofs_18_146, written by the verifying session.
Tests every numbered statement of PROOF_18_146.md that is about single states, on all states of small rings
(or, for the statements about the orbits of e_0 and e_0 + e_1, on every ring size up to a bound).
Bit i of an integer is the cell i.  usage: lemmas.py NMAX   (exhaustive tests for n = 3..NMAX)"""
import sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 13
fails = []
def check(c, msg):
    if not c:
        if len(fails) < 40: print('FAIL', msg)
        fails.append(msg)
def step(rule, n, x):
    y = 0
    for i in range(n):
        a = (x >> ((i - 1) % n)) & 1; b = (x >> i) & 1; c = (x >> ((i + 1) % n)) & 1
        if (rule >> (4 * a + 2 * b + c)) & 1: y |= 1 << i
    return y
def codes(n, x):
    return {((x >> ((i - 1) % n)) & 1) * 4 + ((x >> i) & 1) * 2 + ((x >> ((i + 1) % n)) & 1) for i in range(n)}
def code_at(n, x, i):
    return ((x >> ((i - 1) % n)) & 1) * 4 + ((x >> (i % n)) & 1) * 2 + ((x >> ((i + 1) % n)) & 1)
def ones(n, x): return [i for i in range(n) if (x >> i) & 1]
def gaps(n, x):
    """gap lengths in cyclic order, gap i after the i-th one; [] for the zero state"""
    p = ones(n, x)
    return [(p[(i + 1) % len(p)] - p[i] - 1) % n for i in range(len(p))] if p else []
def kappa(n, x): return sum(1 for g in gaps(n, x) if g % 2 == 0)
def from_gaps(gs):
    """state with the gap sequence gs, first one at cell 0; returns (N, state)"""
    N = sum(g + 1 for g in gs); x = 0; pos = 0
    for g in gs: x |= 1 << pos; pos += g + 1
    return N, x
def canon_seq(seq):
    seq = list(seq)
    return min(tuple(seq[i:] + seq[:i]) for i in range(len(seq))) if seq else ()
def phi_gaps(gs): return [g + 1 if g % 2 == 0 else g for g in gs]
def pow2(N): return N >= 1 and (N & (N - 1)) == 0
def special(n): return pow2(n) or pow2(n + 1)
counts = {}
def count(k, d=1): counts[k] = counts.get(k, 0) + d

for n in range(3, NMAX + 1):
    S = 1 << n; ONE = S - 1
    F18 = [step(18, n, x) for x in range(S)]; F146 = [step(146, n, x) for x in range(S)]
    C = [codes(n, x) for x in range(S)]
    KAP = [kappa(n, x) for x in range(S)]
    # periodic states and the cycle on which every orbit ends, per rule
    def periodic(F):
        per = [False] * S; state = [0] * S
        for s in range(S):
            if state[s]: continue
            path = []; x = s
            while state[x] == 0: state[x] = 1; path.append(x); x = F[x]
            if state[x] == 1:
                y = x
                while True:
                    per[y] = True; y = F[y]
                    if y == x: break
            for y in path: state[y] = 2
        return per
    P18 = periodic(F18); P146 = periodic(F146)
    reach0 = {}
    def reaches_zero(F, x):
        seen = []
        while x not in reach0 and x != 0:
            if P18[x] or (F is F146 and P146[x]): break
            seen.append(x); x = F[x]
        r = True if x == 0 else reach0.get(x, False)
        for y in seen: reach0[y] = r
        return r
    for x in range(S):
        # Lemma 1
        check(7 not in C[F18[x]], f'L1a n={n} x={x}'); count('Lemma 1(a)')
        for i in range(n):
            if code_at(n, F146[x], i) == 7:
                check(all((x >> ((i + d) % n)) & 1 for d in (-2, -1, 0, 1, 2)), f'L1b n={n} x={x}'); count('Lemma 1(b)')
        if F146[x] == ONE: check(x == ONE, f'L1c n={n} x={x}')
        if 7 not in C[x]: check(F146[x] == F18[x] and 7 not in C[F146[x]], f'L1c2 n={n} x={x}'); count('Lemma 1(c)')
        check(P146[x] == (P18[x] or x == ONE), f'L1d n={n} x={x}'); count('Lemma 1(d)')
        if P18[x]: check(7 not in C[x], f'L1d2 n={n} x={x}')
        # Lemma 2(a), n >= 4
        if n >= 4 and x != ONE:
            check(n - bin(F146[x]).count('1') >= 2, f'L2a n={n} x={x}'); count('Lemma 2(a)')
        # Lemma 3, n >= 4
        if n >= 4:
            fl = [x ^ (1 << j) for j in range(n)]
            allc = set(C[x]).union(*[C[z] for z in fl])
            if x not in (0, ONE):
                check({1, 2, 3, 4, 5, 6} <= allc, f'L3i n={n} x={x}'); count('Lemma 3(i)')
            if x != 0 and P18[x]:
                check(0 in allc, f'L3ii n={n} x={x}'); count('Lemma 3(ii)')
        # Lemma 6(a), n >= 4: every pair of ones with g >= 2 zeros between them
        if n >= 4 and x:
            p = ones(n, x); gs = gaps(n, x)
            for idx, g in enumerate(gs):
                if g >= 2 and len(p) >= 2:
                    c = p[idx]; d = p[(idx + 1) % len(p)]
                    for F in (F18, F146):
                        y = F[x]
                        ok = (y >> ((c + 1) % n)) & 1 and (y >> ((d - 1) % n)) & 1 and all(not (y >> ((c + 1 + t) % n)) & 1 for t in range(1, g - 1))
                        check(ok, f'L6a n={n} x={x}'); count('Lemma 6(a)')
        # Lemma 8 and Proposition 9 (rule 18; rule 146 on states without 111)
        if x:
            gs = gaps(n, x); y = F18[x]
            if all(g <= 1 for g in gs):
                check(y == 0, f'L8a n={n} x={x}'); count('Lemma 8(a)')
                check(KAP[y] == 0, f'L8c n={n} x={x}')
            else:
                p = ones(n, x); exp = 0
                for idx, g in enumerate(gs):
                    if g >= 2: exp |= (1 << ((p[idx] + 1) % n)) | (1 << ((p[(idx + 1) % len(p)] - 1) % n))
                check(y == exp, f'L8b ones n={n} x={x}')
                # the gaps of F x in cyclic order: start at a long gap
                r = len(gs); s0 = next(i for i in range(r) if gs[i] >= 2)
                pred = []; blocks = []; i = 0; longk = 0
                while i < r:
                    g = gs[(s0 + i) % r]; pred.append(g - 2); longk += (g % 2 == 0); i += 1
                    a = b = 0
                    while i < r and gs[(s0 + i) % r] <= 1:
                        if gs[(s0 + i) % r] == 0: a += 1
                        else: b += 1
                        i += 1
                    pred.append(1 + a + 2 * b); blocks.append((a, b))
                check(canon_seq(pred) == canon_seq(gaps(n, y)), f'L8b gaps n={n} x={x}'); count('Lemma 8(b)')
                kexp = longk + sum(1 for a, b in blocks if a % 2)
                check(KAP[y] == kexp and KAP[y] <= KAP[x] and (KAP[x] - KAP[y]) % 2 == 0 and ((KAP[y] == KAP[x]) == all(a <= 1 for a, b in blocks)), f'L8c n={n} x={x}'); count('Lemma 8(c)')
            if 7 not in C[x]: check(F146[x] == y, f'L8 146 n={n} x={x}')
            # Proposition 9
            pg = phi_gaps(gs); N, u = from_gaps(pg)
            check(N == n + KAP[x] and N % 2 == 0 and all(g % 2 for g in pg), f'P9 parity n={n} x={x}')
            if KAP[y] == KAP[x]:
                Gu = step(90, N, u)
                lhs = canon_seq(phi_gaps(gaps(n, y))) if y else ()
                rhs = canon_seq(gaps(N, Gu)) if Gu else ()
                check(lhs == rhs and (y == 0) == (Gu == 0), f'P9 n={n} x={x}'); count('Proposition 9')
            # Claim A: y = x without 111 and with kappa >= 1; every cell j of the parity of the ones of u
            if 7 not in C[x] and KAP[x] >= 1:
                target_base = u   # ones of u at even cells (first one at cell 0, all gaps odd)
                for j in range(0, N, 2):
                    w = u ^ (1 << j); tgt = canon_seq(gaps(N, w)) if w else ()
                    found = False
                    for m in range(n):
                        z = x ^ (1 << m)
                        if 7 in C[z]: continue
                        if KAP[z] < KAP[x]: found = True; break
                        if KAP[z] == KAP[x]:
                            pz = canon_seq(phi_gaps(gaps(n, z))) if z else ()
                            if pz == tgt and (z == 0) == (w == 0): found = True; break
                    check(found, f'Claim A n={n} y={x} j={j}'); count('Claim A (pairs y, j)')
    # Lemma 3(iii): every cycle of rule 18 other than {0} has a state with a flip that contains 111 (n >= 4)
    if n >= 4:
        seen = set()
        for x in range(1, S):
            if P18[x] and x not in seen:
                cyc = []; y = x
                while True:
                    cyc.append(y); seen.add(y); y = F18[y]
                    if y == x: break
                check(any(7 in C[z ^ (1 << j)] for z in cyc for j in range(n)), f'L3iii n={n} x={x}'); count('Lemma 3(iii) (cycles)')
                # Corollary 10: n + kappa is not a power of two
                check(not pow2(n + KAP[x]), f'C10 n={n} x={x}'); count('Corollary 10 (cycles)')
                check(len({KAP[z] for z in cyc}) == 1, f'kappa constant n={n} x={x}')
    # Corollary 10(a): n = 2^k - 1, every state with exactly one kink reaches 0, both rules
    if pow2(n + 1):
        for F in (F18, F146):
            reach0.clear()
            for x in range(1, S):
                if KAP[x] == 1:
                    y = x; t = 0
                    while y and t < 4 * S: y = F[y]; t += 1
                    check(y == 0, f'C10a n={n} x={x}'); count('Corollary 10(a) (states)')
    # Proposition 7(a): n even, x on one parity
    if n % 2 == 0:
        ev = sum(1 << i for i in range(0, n, 2)); od = ev << 1
        for x in range(S):
            if (x & ev) == 0 or (x & od) == 0:
                g = step(90, n, x)
                check(F18[x] == g and F146[x] == g and ((g & ev) == 0 or (g & od) == 0), f'P7a n={n} x={x}'); count('Proposition 7(a)')
        # Proposition 11, the step of its proof: n = 2^k - 2, a flip of a periodic state on one parity ends on one parity
        if pow2(n + 2) and n >= 6:
            for F, P in ((F18, P18), (F146, P146)):
                for x in range(S):
                    if P[x] and x != ONE and ((x & ev) == 0 or (x & od) == 0):
                        for j in range(n):
                            y = x ^ (1 << j); t = 0
                            while not P[y]: y = F[y]
                            check(y != ONE and ((y & ev) == 0 or (y & od) == 0), f'P11 n={n} x={x} j={j}'); count('Proposition 11 (flips)')
    print(f'n={n} done, failures so far {len(fails)}', flush=True)

# Lemma 4, Lemma 5, Lemma 6(b),(c): orbits of e_0 and e_0 + e_1, ring sizes up to 130 (steps by bit operations)
def bstep(rule, n, x):
    m = (1 << n) - 1
    L = ((x << 1) | (x >> (n - 1))) & m; R = ((x >> 1) | (x << (n - 1))) & m
    if rule == 90: return L ^ R
    y = (~x) & (L ^ R) & m
    if rule == 146: y |= x & L & R
    return y
for n in range(3, 11):   # the bit-operation step against the table step
    for x in range(1 << n):
        for rule in (18, 146, 90): check(bstep(rule, n, x) == step(rule, n, x), f'bstep {rule} {n} {x}')
CAP = 200000
def fate(rule, n, x):
    """'zero' if the orbit reaches 0, 'cycle' if it closes a cycle of states other than 0 (Brent), 'open' if neither within CAP steps"""
    saved = x; power = 1; lam = 0
    for t in range(CAP):
        if x == 0: return 'zero', None
        x = bstep(rule, n, x); lam += 1
        if x == saved and x != 0:
            cyc = []; y = x
            for _ in range(lam): cyc.append(y); y = bstep(rule, n, y)
            return 'cycle', cyc
        if lam == power: saved = x; power *= 2; lam = 0
    return 'open', None
undecided = []
for N in range(3, 131):
    u = 1
    for t in range((N + 1) // 2):
        if 2 * t < N: check((u >> (t % N)) & 1 and (u >> ((-t) % N)) & 1, f'L4a N={N} t={t}')
        u = bstep(90, N, u)
    f, _ = fate(90, N, 1)
    if f == 'open': undecided.append(('Lemma 4(b)', N))
    else: check((f == 'zero') == pow2(N), f'L4b N={N}')
    count('Lemma 4 (ring sizes)')
for n in range(3, 131):
    for rule in (18, 146):
        x = 1
        if n % 2 == 0:
            u = 1
            for t in range(4 * n):
                check(x == u, f'L5a n={n} t={t}'); x = bstep(rule, n, x); u = bstep(90, n, u)
        else:
            N = n + 1; a = N // 2; u = 1
            def phi(u):
                check(not (u >> a) & 1, f'L5b u_a n={n}')
                r = 0
                for i in range(-(a - 1), a):
                    if (u >> (i % N)) & 1: r |= 1 << (i % n)
                return r
            for t in range(4 * n):
                check(x == phi(u), f'L5b n={n} t={t}'); x = bstep(rule, n, x); u = bstep(90, N, u)
        f, _ = fate(rule, n, 1)
        if f == 'open': undecided.append(('Lemma 5(c)', n, rule))
        else: check((f == 'zero') == special(n), f'L5c n={n} rule={rule}')
        if pow2(n + 1) and n >= 7:
            x = 1
            for t in range((n - 1) // 2): x = bstep(rule, n, x)
            check({3, 6} <= codes(n, x), f'L5c codes n={n}')
        count('Lemma 5 (ring sizes, both rules)')
        if n % 2 == 0 and n >= 4:
            L = n // 2; N = n + 2
            def psi(u):
                r = 0
                for i in range(1, L + 1):
                    if (u >> i) & 1: r |= (1 << i) | (1 << ((1 - i) % n))
                return r
            x = 3; u = bstep(90, N, 1)
            for t in range(4 * n):
                check(x == psi(u) and not (u & 1) and not (u >> (L + 1)) & 1, f'L6b n={n} t={t}'); x = bstep(rule, n, x); u = bstep(90, N, u)
            f, cyc = fate(rule, n, 3)
            if f == 'open': undecided.append(('Lemma 6(c)', n, rule))
            else:
                check((f == 'zero') == pow2(n + 2), f'L6c n={n} rule={rule}')
                if f == 'cycle': check(any({3, 6} <= codes(n, y) for y in cyc), f'L6c codes n={n} rule={rule}')
            count('Lemma 6(b),(c) (ring sizes, both rules)')
print('orbits not decided within', CAP, 'steps (no zero state met, no cycle closed):', len(undecided))
print('  ring sizes decided for Lemma 4(b):', sorted(set(range(3, 131)) - {t[1] for t in undecided if t[0] == 'Lemma 4(b)'}))
print('  ring sizes decided for Lemma 5(c), rule 18:', sorted(set(range(3, 131)) - {t[1] for t in undecided if t[0] == 'Lemma 5(c)' and t[2] == 18}))
print('  ring sizes decided for Lemma 6(c), rule 18:', sorted(set(range(4, 131, 2)) - {t[1] for t in undecided if t[0] == 'Lemma 6(c)' and t[2] == 18}))
print('exhaustive part: n = 3 ..', NMAX, '; orbit part: ring sizes 3 .. 130')
for k in sorted(counts): print(f'{k}: {counts[k]} cases')
print('failures:', len(fails))
sys.exit(1 if fails else 0)
