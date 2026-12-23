"""check_units.py -- the cycles of Theorem 5 of PROOF_22_all.md (the cycles other than {0} that lack a code).

For every word u of the list and the ring of n = k * len(u) cells (the least multiple with n >= 12): the cycle of
the repetition of u, its length, the rotation by which one step acts, the codes that its states lack, and the
facts used in the document:
  (i)   every code that the cycle lacks is contained in some single flip of some state of the cycle (Theorem 6);
  (ii)  in every state of the cycle two ones are at distance 1, 2 or 3 (the argument of Proposition 7(b)): the
        column lists the values that the least distance between two ones takes on the states of the cycle; and, on the least ring of at
        least 12 cells whose number of cells is a multiple of 4 and of the word length, no state of the cycle has
        all its ones in one residue class mod 4 (the statement of Proposition 7(b) itself; residue classes mod 4
        are defined on such rings only);
  (iii) the states of the cycles of 0001011, 0001101, 00001001111, 00001111001 are not invariant under any
        reflection (used in Lemma 4).
Usage: python3 check_units.py
"""
NAMES = ['000', '001', '010', '011', '100', '101', '110', '111']
UNITS = [('U2', '01'), ('U4', '0011'), ('U7', '0001011'), ("U7'", '0001101'), ('U8a', '00000011'), ('U8b', '00000101'),
         ('U10', '0000001001'), ('U11', '00001001111'), ("U11'", '00001111001')]


def step(x):
    n = len(x)
    return tuple(1 if x[i - 1] + x[i] + x[(i + 1) % n] == 1 else 0 for i in range(n))


def codes(x):
    n = len(x)
    return {NAMES[4 * x[i - 1] + 2 * x[i] + x[(i + 1) % n]] for i in range(n)}


def necklace(x):
    return min(x[i:] + x[:i] for i in range(len(x)))


def least_distance(y):
    """the least distance on the ring between two ones of the state y"""
    n = len(y)
    ones = [i for i in range(n) if y[i]]
    return min(min((a - b) % n, (b - a) % n) for a in ones for b in ones if a != b)


def main():
    allok = True
    print("type  word  n  cycle_length  one_step_is_rotation_by  different_states_up_to_rotation  codes_missing  (i)  (ii):least_distances_of_two_ones,ring_with_4|n,no_state_in_one_class_mod_4,both_hold  (iii)")
    for name, u in UNITS:
        k = 1
        while k * len(u) < 12:
            k += 1
        n = k * len(u)
        x0 = tuple(int(ch) for ch in u * k)
        cyc, x = [], x0
        while True:
            cyc.append(x); x = step(x)
            if x == x0:
                break
            if x in cyc:
                raise SystemExit("not periodic: " + u)
        have = set().union(*(codes(y) for y in cyc))
        missing = [v for v in NAMES if v not in have]
        flips = set()
        for y in cyc:
            for j in range(n):
                z = list(y); z[j] ^= 1
                flips |= codes(tuple(z))
        ok1 = all(v in flips for v in missing)
        dists = sorted({least_distance(y) for y in cyc})
        n4 = len(u)
        while n4 % 4 or n4 < 12:
            n4 += len(u)
        y4, cyc4 = tuple(int(ch) for ch in u * (n4 // len(u))), []
        while y4 not in cyc4:
            cyc4.append(y4); y4 = step(y4)
        mod4 = all(len({i % 4 for i in range(n4) if y[i]}) > 1 for y in cyc4)
        ok2 = all(d <= 3 for d in dists) and mod4
        sym = any(tuple(y[(a - i) % n] for i in range(n)) == y for y in cyc for a in range(n))
        ok3 = (not sym) if name.startswith(('U7', 'U11')) else None
        y1 = step(x0)
        shift = [r for r in range(n) if tuple(x0[(i - r) % n] for i in range(n)) == y1]
        pats = sorted({''.join(map(str, necklace(y)))[:] for y in cyc})
        pats = sorted({p[:len(u)] for p in pats})
        allok = allok and ok1 and ok2 and (ok3 is not False) and bool(missing)
        print(name, u, n, len(cyc), (shift[0] % len(u)) if shift else 'not a rotation', ' '.join(pats), ','.join(missing), ok1,
              '%s,%d,%s,%s' % ('/'.join(map(str, dists)), n4, mod4, ok2), ok3)
    print("all checks passed:", allok)


if __name__ == '__main__':
    main()
