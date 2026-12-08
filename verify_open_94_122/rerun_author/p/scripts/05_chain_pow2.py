"""The chain of Theorem Z(a), "if" direction, executed: for n = 2^m, m odd, a cycle of K with an edge into {0}.

Usage: python 05_chain_pow2.py [N ...]      (default 8 32 128 512 2048; also accepts other n = 6k + 2, for which the
                                             flip must NOT reach 0)
Writes out/05_chain_pow2.json. One process.

For each n = 6k + 2:
 (1) y = 0 (111100)^k 1 (cell 0 first): exactly one 101 (centred at cell 0), F^2 y = y, F y != y.
 (2) z = y + e_0 = 1 (111100)^k 1: all runs even; the orbit of z is followed for at most 4n steps: reaches 0 after
     t steps (t is recorded) or not; no 101 on the way.
 (3) The cycle of y is joined to a block word by flips between periodic states (paper 94:lem:refreeze; each flip is
     an edge of G1 in both directions): the flips of that lemma are executed one after the other, every intermediate
     state is checked to be periodic (F^6 u = u) with a strictly larger frozen set, and the last state is checked
     to be a block word (no 00, no 111, at least one 0; a fixed point). Block words lie in K for 3 not dividing n
     (paper, Theorem 94:thm:main(ii)); hence the cycle of y lies in K.
 (4) The other three pairs of Lemma 4: (y_beta, 0), (y_beta, 1), (y_alpha, n-1): same test as (2).
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r94  # noqa: E402

NS = [int(a) for a in sys.argv[1:]] or [8, 32, 128, 512, 2048]


def frozen_cells(s, n):
    fz = set()
    for i in r94.occ(s, n):
        fz |= {(i - 1) % n, i, (i + 1) % n}
    return fz


def windows(s, n):
    fz = frozen_cells(s, n)
    if not fz or len(fz) == n:
        return []
    start = next(i for i in range(n) if i not in fz and (i - 1) % n in fz)
    out = []
    i = start
    for _ in range(n):
        if i not in fz and (i - 1) % n in fz:
            cur = []
            k = i
            while k not in fz:
                cur.append(k)
                k = (k + 1) % n
            out.append(cur)
        i = (i + 1) % n
    return out


def is_block_word(s, n):
    w = r94.s2w(s, n)
    ww = w + w[:2]
    return '0' in w and '00' not in ww and '111' not in ww and r94.step(s, n) == s


def power6(s, n):
    for _ in range(6):
        s = r94.step(s, n)
    return s


def refreeze_chain(y, n):
    """flips of 94:lem:refreeze until a block word is reached; returns (number of flips, number of F steps used to
    turn a window 1001 into 1111, final state)."""
    u = y
    flips = fsteps = 0
    while True:
        assert power6(u, n) == u, 'not periodic'
        ws = windows(u, n)
        if not ws:
            assert is_block_word(u, n)
            return flips, fsteps, u
        I = ws[0]
        content = ''.join(str((u >> c) & 1) for c in I)
        w = len(I)
        if w == 4 and content == '1001':
            u = r94.step(u, n)                   # same cycle; the window is now 1111
            fsteps += 1
            continue
        if w == 4 and content == '1111':
            j = I[0]
        elif w == 4 and content == '0000':
            j = I[1]
        elif content == ''.join(r94.alpha(i) for i in range(1, w + 1)):
            j = I[1]                             # window cell 2
        elif content == ''.join(r94.beta(i) for i in range(1, w + 1)):
            j = I[0]                             # window cell 1
        else:
            raise AssertionError('window content is not live: ' + content)
        before = frozen_cells(u, n)
        u2 = u ^ (1 << j)
        after = frozen_cells(u2, n)
        assert before < after, 'frozen set did not grow'
        assert power6(u2, n) == u2, 'flip is not periodic'
        u = u2
        flips += 1


def run(n):
    assert n % 6 == 2
    k = (n - 2) // 6
    t0 = time.perf_counter()
    rec = dict(n=n, k=k, is_power_of_two=n & (n - 1) == 0)
    ya = r94.w2s('0' + '111100' * k + '1')
    yb = r94.w2s('0' + '100111' * k + '1')
    rec['y_alpha_occurrences'] = r94.occ(ya, n)
    rec['y_alpha_period_2'] = r94.step(r94.step(ya, n), n) == ya and r94.step(ya, n) != ya
    rec['F_y_alpha_is_y_beta'] = r94.step(ya, n) == yb
    z = ya ^ 1
    rec['z_word_ok'] = r94.s2w(z, n) == '1' + '111100' * k + '1'
    rec['z_runs_all_even'] = all(L % 2 == 0 for (_, L, _) in r94.runs(z, n))
    f = r94.fate_bounded(z, n, 4 * n)
    rec['z_fate_within_4n_steps'] = f[0]
    rec['z_steps_to_zero'] = f[1] if f[0] == 'zero' else None
    others = {}
    for name, (y, j) in dict(beta_c=(yb, 0), beta_c_plus_1=(yb, 1), alpha_c_minus_1=(ya, n - 1)).items():
        ff = r94.fate_bounded(y ^ (1 << j), n, 4 * n)
        others[name] = [ff[0], ff[1] if ff[0] == 'zero' else None]
    rec['other_pairs'] = others
    flips, fsteps, bw = refreeze_chain(ya, n)
    w = r94.s2w(bw, n)
    zeros = w.count('0')
    rec['refreeze_flips_to_block_word'] = flips
    rec['block_word_short_long'] = [zeros - (n - 2 * zeros), n - 2 * zeros]
    rec['block_word_prefix'] = w[:40]
    rec['consistent_with_theorem_Z'] = (f[0] == 'zero') == rec['is_power_of_two'] and f[0] != 'frozen' \
        and all((v[0] == 'zero') == rec['is_power_of_two'] for v in others.values()) \
        and rec['y_alpha_period_2'] and rec['y_alpha_occurrences'] == [0] and rec['z_runs_all_even']
    rec['wall_s'] = round(time.perf_counter() - t0, 2)
    return rec


def main():
    rows = [run(n) for n in NS]
    for r in rows:
        print(json.dumps(r))
    with open(os.path.join(HERE, '..', 'out', '05_chain_pow2.json'), 'w') as fh:
        json.dump(dict(script='05_chain_pow2.py', rows=rows, all_ok=all(r['consistent_with_theorem_Z'] for r in rows)), fh, indent=1)
    print('ALL OK' if all(r['consistent_with_theorem_Z'] for r in rows) else 'MISMATCH')


if __name__ == '__main__':
    main()
