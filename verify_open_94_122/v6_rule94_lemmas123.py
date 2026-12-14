"""Rule 94: Lemmas 1, 2, 3 of PROOF_94_zero_8.md by brute force over all states (own code), n = 3..NMAX."""
import sys, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from eca import *


def runs(x, n):
    """list of (start, length, value) of the cyclic runs of a non-constant state"""
    w = int_to_word(x, n)
    k = next(i for i in range(n) if w[i] != w[i - 1])
    out = []; s = k; L = 1
    for t in range(1, n):
        i = (k + t) % n
        if w[i] == w[i - 1]:
            L += 1
        else:
            out.append((s, L, w[s])); s = i; L = 1
    out.append((s, L, w[s]))
    return out


def main(NMAX):
    res = {}
    v1 = c1 = v2 = c2 = v3 = c3 = 0
    for n in range(3, NMAX + 1):
        full = (1 << n) - 1
        for x in range(1, full):
            R = runs(x, n)
            # Lemma 1
            for (s, L, val) in R:
                if L % 2 == 1 and (val == '0' or L >= 3):
                    c1 += 1
                    mid = (s + (L - 1) // 2) % n
                    y = x
                    for _ in range((L - 1) // 2):
                        y = step_fast(y, n, 94)
                    if mid not in occ101(y, n):
                        v1 += 1
            # Lemma 2
            if n % 2 == 0 and all(L % 2 == 0 for (_, L, _) in R):
                for j in range(n):
                    c2 += 1
                    z = x ^ (1 << j)
                    if z in (0, full) or not any(L % 2 == 1 and val == '0' for (_, L, val) in runs(z, n)):
                        v2 += 1
        # Lemma 3 (also x = 0 and 1^n)
        for x in range(0, full + 1):
            O = set(occ101(x, n))
            for j in range(n):
                if not occ101(x ^ (1 << j), n):
                    c3 += 1
                    allowed = [set(), {j}, {(j - 1) % n}, {(j + 1) % n}, {(j - 1) % n, (j + 1) % n}]
                    if n >= 5 and O not in allowed:
                        v3 += 1
    res = dict(range=f'n = 3..{NMAX}', L1=dict(cases=c1, violations=v1), L2=dict(cases=c2, violations=v2),
               L3=dict(cases=c3, violations=v3))
    print(json.dumps(res))
    return res


if __name__ == '__main__':
    main(int(sys.argv[1]))
