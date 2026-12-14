"""Step 2: reproduce the computed facts with the repository's own code (proofs_94_26/ring.py), and compare them
with Conjectures Z and D (CONJECTURE_94_dated.md) / Theorems Z and D (PROOF_94_zero_8.md).

Usage: python 01_reproduce_repo.py [NMAX]     (default 22; all n = 5..NMAX; one process; n = 23: ~0.6 GB, n = 24: ~1.5 GB)
Writes out/01_reproduce_repo.json.

For every n the whole one-flip graph G1 is computed from all 2^n states by ring.g1 (independent of the proofs).
Reported per n: in-degree of {0} in G1; whether {0} lies in a closed class; the number of cycles without 101
(empty frozen set) and how many of them lie in the closed class K (3 not dividing n: K is unique); and the
predicted values:
  in-degree of {0} > 0   iff  n in {5, 7, 8} or n = 2^m with m odd            (Theorem Z; n < 10: known cases)
  for even n >= 10, 3 not | n: the cycles without 101 in K are exactly the cycles on which the orbits of the
  rotations of Z = 1^6 00 (1111 00)^(k-1) end if n = 6k + 2, and none if n = 4 mod 6.               (Theorem D)
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'proofs_94_26'))
sys.path.insert(0, HERE)
import ring  # noqa: E402  (repository code)
import r94   # noqa: E402  (own helpers)

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 22


def pow2_odd(n):
    m = n.bit_length() - 1
    return n == 1 << m and m % 2 == 1


def main():
    rows = []
    ok_all = True
    for n in range(5, NMAX + 1):
        t0 = time.perf_counter()
        r = ring.g1(94, n)
        cycles, lab, A, att = r['cycles'], r['lab'], r['A'], r['att']
        m = r['m']
        zero = int(att[0])
        assert cycles[zero] == [0]
        indeg = int(A[:, zero].sum())
        closed = set(r['closed'])
        zero_closed = int(lab[zero]) in closed
        no101 = [i for i in range(m) if not r94.occ_mask(cycles[i][0], n)]
        rec = dict(n=n, n_mod_3=n % 3, n_mod_6=n % 6, cycles=m, closed_classes=len(closed),
                   zero_in_degree=indeg, zero_in_closed_class=zero_closed, cycles_without_101=len(no101))
        pred_edge = n in (5, 7, 8) or pow2_odd(n)
        rec['predicted_edge_into_zero'] = pred_edge
        rec['edge_prediction_ok'] = (indeg > 0) == pred_edge
        if n % 3 != 0:
            assert len(closed) == 1
            K = closed.pop()
            inK = [i for i in no101 if int(lab[i]) == K]
            rec['cycles_without_101_in_K'] = len(inK)
            rec['zero_in_K'] = int(lab[zero]) == K
            rec['zero_in_K_prediction_ok'] = rec['zero_in_K'] == pred_edge
            if n >= 10 and n % 2 == 0:
                if n % 6 == 2:
                    k = (n - 2) // 6
                    Z = r94.w2s('1' * 6 + '00' + '111100' * (k - 1))
                    pred = {int(att[r94.rot(Z, i, n)]) for i in range(n)}
                else:
                    pred = set()
                rec['predicted_cycles_without_101_in_K'] = len(pred)
                rec['theorem_D_ok'] = pred == set(inK)
                ok_all &= rec['theorem_D_ok']
            ok_all &= rec['zero_in_K_prediction_ok']
        ok_all &= rec['edge_prediction_ok']
        rec['wall_s'] = round(time.perf_counter() - t0, 1)
        rows.append(rec)
        print(json.dumps(rec), flush=True)
        del r
    out = dict(script='01_reproduce_repo.py', nmax=NMAX, all_predictions_ok=bool(ok_all), rows=rows)
    with open(os.path.join(HERE, '..', 'out', '01_reproduce_repo.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    print('ALL PREDICTIONS OK' if ok_all else 'MISMATCH')


if __name__ == '__main__':
    main()
