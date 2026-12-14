"""Rule 122: exhaustive tests of the lemmas and of Theorem C of PROOF_122.md. One process.

Usage: python 06_check_122.py [NMAX_ALL] [NMAX_PER]     (defaults 16 and 24)
Writes out/06_check_122.json.

Rule 122: f = 0 on 000, 010, 111 and f = 1 on the other five codes. I(x) = set of the cells i with
x_(i-1) x_i x_(i+1) = 010 (isolated ones). A chain is a maximal set {j, j+2, ..., j+2(m-1)} of isolated ones.

P1a  all states y of n = 3..NMAX_ALL, x = F y: j in I(y) => x_j = 0 and x_(j-1) = x_(j+1) = 1.
P1b  i in I(x) => y_(i-2) = y_i = y_(i+2) = 0 and (i-1 in I(y) or i+1 in I(y)).
P1c  j in I(y): (j+1 in I(x) iff y_(j+3) = 0) and (j-1 in I(x) iff y_(j-3) = 0).
P2   y, F y not checkerboards: number of chains of F y <= number of chains of y.
P2b  n = 3..14, all states with an isolated one (pure Python, chains computed from the definition): the child sets
     ch(A) have m - 1 + l(A) + r(A) cells, are pairwise disjoint, and their union is I(F y); the number of chains does
     not increase; if it stays the same, the chains of F y are exactly the child sets (Lemma C2(c)).
P3   y not a checkerboard, a chain with left end j0 and y_(j0-3) = 1 that has a child: the chain of F y that consists
     of its children has left end j0' with (F y)_(j0'-3) = 1; mirror statement for right ends.
P4   every state other than 1^n contains 010 or has a single flip that contains 010 (n = 3..NMAX_ALL).
     (First version of this test: "has a single flip that contains 010"; it failed for the three states e_j at
     n = 3, which contain 010 themselves. The statement was corrected; see PROOF_122.md, Lemma C4.)
TC   (Theorem C) n = 3..NMAX_PER, all 2^n states: every periodic state that contains 010 is a checkerboard state;
     numbers of periodic states, of periodic states with 010.
TD   comparison with the repository: for n = 5..min(NMAX_PER, 22), G1 of rule 122 by proofs_94_26/ring.py (repository
     code): codes carried by the closed class(es); "010 on a closed class" iff "n even and the checkerboard cycle is
     in a closed class"; and with data/ring_size/mechanisms.csv (rule 122): k_010 >= 1 at every odd n of the file,
     and k_010 = 0 iff the checkerboard cycle is in the closed class at the even n of the file.
"""
import csv
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
NMAX_ALL = int(sys.argv[1]) if len(sys.argv) > 1 else 16
NMAX_PER = int(sys.argv[2]) if len(sys.argv) > 2 else 24
RULE = 122
res = {}


def table(n):
    N = 1 << n
    x = np.arange(N, dtype=np.uint32)
    mask = np.uint32(N - 1)
    l = ((x << np.uint32(1)) | (x >> np.uint32(n - 1))) & mask      # bit i = x_(i-1)
    r = ((x >> np.uint32(1)) | (x << np.uint32(n - 1))) & mask      # bit i = x_(i+1)
    out = np.zeros(N, dtype=np.uint32)
    for code in range(8):
        if (RULE >> code) & 1:
            a, b, c = (code >> 2) & 1, (code >> 1) & 1, code & 1
            out |= (l if a else ~l) & (x if b else ~x) & (r if c else ~r)
    return out & mask


def rotl(a, k, n):
    """array of states: bit i of the result = bit i-k of a."""
    k %= n
    mask = np.uint32((1 << n) - 1)
    if k == 0:
        return a
    return ((a << np.uint32(k)) | (a >> np.uint32(n - k))) & mask


def cell(a, d, n):
    """bit i of the result = cell i+d of a."""
    return rotl(a, -d, n)


def iso(a, n):
    """bit i set iff cell i is an isolated one."""
    mask = np.uint32((1 << n) - 1)
    return a & ~cell(a, -1, n) & ~cell(a, 1, n) & mask


def popcount(a):
    a = a.astype(np.uint64)
    c = np.zeros(a.shape, dtype=np.int64)
    while a.any():
        c += (a & np.uint64(1)).astype(np.int64)
        a >>= np.uint64(1)
    return c


def report(name, stmt, rng, cases, viol, extra=None):
    res[name] = dict(statement=stmt, range=rng, cases=int(cases), violations=int(viol))
    if extra:
        res[name].update(extra)
    print(f'{name}: {rng}: cases {cases}, violations {viol}' + (f' {extra}' if extra else ''), flush=True)


def lemmas():
    c = {k: 0 for k in ('P1a', 'P1b', 'P1c', 'P2', 'P3', 'P4')}
    v = dict(c)
    for n in range(3, NMAX_ALL + 1):
        N = 1 << n
        mask = np.uint32(N - 1)
        y = np.arange(N, dtype=np.uint32)
        F = table(n)
        x = F
        Iy = iso(y, n)
        Ix = iso(x, n)
        # P1a
        bad = Iy & (x | ~cell(x, -1, n) | ~cell(x, 1, n)) & mask
        c['P1a'] += int(popcount(Iy).sum()); v['P1a'] += int(popcount(bad).sum())
        # P1b
        bad = Ix & (cell(y, -2, n) | y | cell(y, 2, n) | ~(cell(Iy, -1, n) | cell(Iy, 1, n))) & mask
        c['P1b'] += int(popcount(Ix).sum()); v['P1b'] += int(popcount(bad).sum())
        # P1c
        right_child = cell(Ix, 1, n)             # bit j: j+1 in I(x)
        left_child = cell(Ix, -1, n)
        bad = Iy & ((right_child ^ ~cell(y, 3, n)) | (left_child ^ ~cell(y, -3, n))) & mask
        c['P1c'] += int(popcount(Iy).sum()); v['P1c'] += int(popcount(bad).sum())
        # chains: left ends = isolated ones j with j-2 not isolated
        cb = np.zeros(N, dtype=bool)
        if n % 2 == 0:
            e = sum(1 << i for i in range(0, n, 2))
            cb[e] = True
            cb[e << 1] = True
        Ly = Iy & ~cell(Iy, -2, n) & mask
        Lx = Ix & ~cell(Ix, -2, n) & mask
        Ry = Iy & ~cell(Iy, 2, n) & mask
        Rx = Ix & ~cell(Ix, 2, n) & mask
        ok = ~cb & ~cb[x]
        cy = popcount(Ly)
        cx = popcount(Lx)
        c['P2'] += int(ok.sum()); v['P2'] += int((ok & (cx > cy)).sum())
        # P3: shrinking left end j0 (y_(j0-3) = 1). Its chain has a child unless it is a single one whose right
        # child is not isolated. If j0+2 is isolated (m >= 2) the new left end is j0+1; if m = 1 and the right
        # child j0+1 is isolated, the new left end is j0+1. In both cases: j0+1 in I(x) => j0+1 is a left end of x
        # with x_(j0-2) = 1.
        shr = Ly & cell(y, -3, n) & mask                     # shrinking left ends j0
        has = shr & cell(Ix, 1, n)                           # j0+1 isolated in x
        good = cell(Lx, 1, n) & cell(x, -2, n)               # j0+1 is a left end of x and x_(j0-2) = 1
        bad = has & ~good & mask
        bad[cb | cb[x]] = 0
        hh = has.copy(); hh[cb | cb[x]] = 0
        c['P3'] += int(popcount(hh).sum()); v['P3'] += int(popcount(bad).sum())
        # a shrinking left end never has an isolated left child (definition) -- and the mirror statement
        shr = Ry & cell(y, 3, n) & mask
        has = shr & cell(Ix, -1, n)
        good = cell(Rx, -1, n) & cell(x, 2, n)
        bad = has & ~good & mask
        bad[cb | cb[x]] = 0
        hh = has.copy(); hh[cb | cb[x]] = 0
        c['P3'] += int(popcount(hh).sum()); v['P3'] += int(popcount(bad).sum())
        # P4
        anyflip = Iy != 0
        for j in range(n):
            anyflip |= iso(y ^ np.uint32(1 << j), n) != 0
        anyflip[N - 1] = True
        c['P4'] += N - 1; v['P4'] += int((~anyflip).sum())
    rng = f'n = 3..{NMAX_ALL}, all states'
    report('P1a', 'isolated one -> 1 0 1 one step later', rng, c['P1a'], v['P1a'])
    report('P1b', 'isolated one in F y has zeros at distance 0, 2 and an isolated parent at distance 1 in y', rng, c['P1b'], v['P1b'])
    report('P1c', 'child j+1 (j-1) of an isolated one j is isolated iff y_(j+3) = 0 (y_(j-3) = 0)', rng, c['P1c'], v['P1c'])
    report('P2', 'number of chains does not increase', rng, c['P2'], v['P2'])
    report('P3', 'a shrinking end stays shrinking', rng, c['P3'], v['P3'])
    report('P4', 'every state except 1^n contains 010 or has a flip containing 010', rng, c['P4'], v['P4'])


def chains_of(s, n):
    """chains of a non-checkerboard state: list of lists of cells (left end first)."""
    I = {i for i in range(n) if (s >> i) & 1 and not (s >> ((i - 1) % n)) & 1 and not (s >> ((i + 1) % n)) & 1}
    out = []
    for j in sorted(I):
        if (j - 2) % n in I:
            continue
        ch = [j]
        while (ch[-1] + 2) % n in I:
            ch.append((ch[-1] + 2) % n)
        out.append(ch)
    assert sum(len(c) for c in out) == len(I)
    return out, I


def successor_structure(nmax=14):
    """P2b: the statements between Lemma C1 and Lemma C2, and Lemma C2(c), on all states (pure Python):
    for y, x = F y both not checkerboards: I(x) is the disjoint union of the child sets ch(A); |ch(A)| =
    m - 1 + l(A) + r(A); and if c(x) = c(y) >= 1 the chains of x are exactly the sets ch(A)."""
    cases = viol = 0
    for n in range(3, nmax + 1):
        F = table(n)
        cb = set()
        if n % 2 == 0:
            e = sum(1 << i for i in range(0, n, 2))
            cb = {e, e << 1}
        for y in range(1 << n):
            x = int(F[y])
            if y in cb or x in cb:
                continue
            Cy, Iy = chains_of(y, n)
            if not Cy:
                continue
            Cx, Ix = chains_of(x, n)
            cases += 1
            ok = True
            union = set()
            childsets = []
            for A in Cy:
                cand = {(j + 1) % n for j in A} | {(j - 1) % n for j in A}
                ch = cand & Ix
                l = 1 - ((y >> ((A[0] - 3) % n)) & 1)
                r = 1 - ((y >> ((A[-1] + 3) % n)) & 1)
                ok &= len(ch) == len(A) - 1 + l + r
                ok &= not (union & ch)
                union |= ch
                childsets.append(frozenset(ch))
            ok &= union == Ix
            ok &= len(Cx) <= len(Cy)
            if len(Cx) == len(Cy):
                ok &= sorted(childsets, key=sorted) == sorted((frozenset(c) for c in Cx), key=sorted)
            viol += int(not ok)
    report('P2b', 'child sets: sizes m - 1 + l + r, disjoint, union = I(F y); equal chain numbers => chains of F y = child sets',
           f'n = 3..{nmax}, all states with an isolated one', cases, viol)


def theorem():
    cases = viol = 0
    per_n = {}
    for n in range(3, NMAX_PER + 1):
        F = table(n)
        G = F.copy()
        for _ in range(n + 1):
            G = G[G]
        per = np.zeros(1 << n, dtype=bool)
        per[G] = True
        ps = np.nonzero(per)[0].astype(np.uint32)
        has = iso(ps, n) != 0
        cbs = set()
        if n % 2 == 0:
            e = sum(1 << i for i in range(0, n, 2))
            cbs = {e, e << 1}
        with010 = [int(s) for s in ps[has]]
        bad = [s for s in with010 if s not in cbs]
        cases += len(ps)
        viol += len(bad)
        per_n[n] = dict(periodic_states=int(len(ps)), periodic_with_010=len(with010))
        print('  TC n', n, per_n[n], 'violations', len(bad), flush=True)
        del F, G, per
    report('TC', 'every periodic state with 010 is a checkerboard state', f'n = 3..{NMAX_PER}, all states', cases, viol,
           dict(per_n=per_n))


def repo_compare():
    sys.path.insert(0, os.path.join(ROOT, 'proofs_94_26'))
    import ring  # repository code
    rows = []
    viol = 0
    top = min(NMAX_PER, 22)
    for n in range(5, top + 1):
        r = ring.g1(RULE, n)
        cycles, lab = r['cycles'], r['lab']
        closed = set(r['closed'])
        codes = set()
        for i, cyc in enumerate(cycles):
            if int(lab[i]) in closed:
                for s in cyc:
                    codes |= ring.codes_of(s, n)
        cb_in = None
        if n % 2 == 0:
            e = sum(1 << i for i in range(0, n, 2))
            cb_in = int(lab[int(r['att'][e])]) in closed
        zero_in = int(lab[int(r['att'][0])]) in closed
        ok = (2 in codes) == bool(cb_in)
        viol += int(not ok)
        rows.append(dict(n=n, cycles=r['m'], closed_classes=len(closed), codes_missing_on_closed=sorted(set(range(8)) - codes),
                         checkerboard_in_closed=cb_in, zero_in_closed=zero_in, ok=ok))
        print('  TD', rows[-1], flush=True)
        del r
    # mechanisms.csv
    csv_rows = []
    path = os.path.join(ROOT, 'data', 'ring_size', 'mechanisms.csv')
    by_n = {r['n']: r for r in rows}
    with open(path) as fh:
        for rec in csv.DictReader(fh):
            if rec['rule'] != '122':
                continue
            n = int(rec['n'])
            kc = [int(t) for t in rec['k_c'].split('-')]
            k010 = kc[2]
            ok = (k010 >= 1) if n % 2 else True
            if n in by_n and by_n[n]['closed_classes'] == 1 and n % 2 == 0:
                ok &= (k010 == 0) == bool(by_n[n]['checkerboard_in_closed'])
            ok &= k010 <= 1
            viol += int(not ok)
            csv_rows.append(dict(n=n, kstar=int(rec['kstar']), k_c=rec['k_c'], k_010=k010, ok=ok))
    report('TD', '010 on the closed class iff n even and the checkerboard is in it; mechanisms.csv: k_010 = 1 at odd n',
           f'n = 5..{top} (ring.g1) and the rule-122 rows of mechanisms.csv (n = {csv_rows[0]["n"]}..{csv_rows[-1]["n"]})',
           len(rows) + len(csv_rows), viol, dict(g1=rows, mechanisms_csv=csv_rows))


def main():
    t0 = time.perf_counter()
    lemmas()
    successor_structure()
    theorem()
    repo_compare()
    res['_all_pass'] = all(v['violations'] == 0 for k, v in res.items() if not k.startswith('_'))
    res['_wall_s'] = round(time.perf_counter() - t0, 1)
    with open(os.path.join(HERE, '..', 'out', '06_check_122.json'), 'w') as fh:
        json.dump(res, fh, indent=1)
    print('ALL PASS' if res['_all_pass'] else 'SOME TEST FAILED', res['_wall_s'], 's')


if __name__ == '__main__':
    main()
