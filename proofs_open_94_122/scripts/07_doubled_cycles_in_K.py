"""Theorem D(b), numbers: for n = 6k + 2 (not a power of two) the cycles without 101 that lie in K are the cycles on
which the orbits of the n rotations of Z = 1^6 00 (1111 00)^(k-1) end. This script counts them (COMPUTED ONLY; no
formula is claimed). One process.

Usage: python 07_doubled_cycles_in_K.py [N ...]   (default: 14 20 26 38 44 56 62 68; n = 50 and n = 74 are not in
                                                    the default list: the cycle of Z has period 2046 and 174762
                                                    there, below the step cap)
Writes out/07_doubled_cycles_in_K.json.
For n <= 22 the same number is obtained from the full one-flip graph by 01_reproduce_repo.py (column
cycles_without_101_in_K) and agrees (n = 14: 7, n = 20: 10).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r94  # noqa: E402

NS = [int(a) for a in sys.argv[1:]] or [14, 20, 26, 38, 44, 56, 62, 68]
CAP = 200000


def cycle_rep(s, n):
    """(transient length, period, least state of the cycle), following doubled words (no 101 can appear)."""
    seen = {}
    t = 0
    while s not in seen:
        seen[s] = t
        s = r94.step(s, n)
        t += 1
        if t > CAP:
            return None
    return seen[s], t - seen[s], min(u for u, tt in seen.items() if tt >= seen[s])


def main():
    rows = []
    for n in NS:
        assert n % 6 == 2 and n >= 14
        k = (n - 2) // 6
        Z = r94.w2s('1' * 6 + '00' + '111100' * (k - 1))
        reps = set()
        info = None
        for i in range(n):
            c = cycle_rep(r94.rot(Z, i, n), n)
            if c is None:
                reps = None
                break
            info = info or c
            reps.add(c[2])
        h = n // 2
        e = (h & -h).bit_length() - 1
        doubled_cycles_total = None
        rec = dict(n=n, k=k, h=h, two_power_in_h=1 << e,
                   periodic_doubled_states=2 * (2 ** (h - (1 << e)) - 1),
                   cycles_without_101_in_K=None if reps is None else len(reps),
                   transient_of_Z=None if info is None else info[0], period_of_cycle_of_Z=None if info is None else info[1],
                   zero_in_K=None if reps is None else (0 in reps))
        rows.append(rec)
        print(json.dumps(rec), flush=True)
    with open(os.path.join(HERE, '..', 'out', '07_doubled_cycles_in_K.json'), 'w') as fh:
        json.dump(dict(script='07_doubled_cycles_in_K.py', rows=rows), fh, indent=1)


if __name__ == '__main__':
    main()
