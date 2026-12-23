"""make_table.py -- the table of Section 8 of PROOF_18_146.md from the outputs out/big18/big18_N.txt of big18.c, and the
comparison of these outputs with data that do not come from big18.c:

  * data/fw_sweep.csv (n = 4..20, rules 18 and 146): number of cycles, of rotation classes of cycles, of selected cycles,
    the codes on the selected cycles, the indices k_v and k*.  That file was computed from the definitions by the study
    (code/fw/run_sweep.py); its column k_c lists k_v for the codes v = 0..7 = 000..111, v = 4 x_(i-1) + 2 x_i + x_(i+1)
    (code/fw/fwlib.py, functions code_mask and classify; run_sweep.py joins res["k_c"] with "-").
  * out/g1ring/g1_RULE_N.txt, the output of proofs_open_c/scripts/g1ring.c, which labels all 2^n states: number of
    cycles and of periodic states, number of closed classes (must be 1), size and codes of the closed class.

Usage: python3 make_table.py            (prints the table and the comparison)
"""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'out')
REPO = os.path.join(HERE, '..', '..')


def read_big(n):
    """{'n':..., 'cycles_rule18':..., 18: {...}, 146: {...}}"""
    top, cur = {}, None
    with open(os.path.join(OUT, 'big18', f'big18_{n}.txt')) as fh:
        for line in fh:
            key, _, val = line.strip().partition('=')
            if key == 'rule':
                cur = top.setdefault(int(val), {})
            elif cur is None:
                top[key] = val
            else:
                cur[key] = val
    return top


def read_g1(rule, n):
    d = {}
    path = os.path.join(OUT, 'g1ring', f'g1_{rule}_{n}.txt')
    if not os.path.exists(path):
        return None
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if line.startswith('closed_class_0:'):
                for part in line.split()[1:]:
                    k, _, v = part.partition('=')
                    d['cc_' + k] = v
            elif '=' in line and ':' not in line:
                k, _, v = line.partition('=')
                d[k] = v
    return d


def read_sweep():
    rows = {}
    with open(os.path.join(REPO, 'data', 'fw_sweep.csv')) as fh:
        for row in csv.DictReader(fh):
            if row['rule'] in ('18', '146'):
                rows[(int(row['rule']), int(row['n']))] = row
    return rows


def special(n):
    return (n & (n - 1)) == 0 or ((n + 1) & n) == 0


def count_no111(n):
    """number of states on the ring of n >= 3 cells that do not contain 111: closed walks of length n in the graph on
    the pairs (x_i, x_(i+1)) with the step (a, b) -> (b, c) allowed unless a = b = c = 1"""
    pairs = [(a, b) for a in (0, 1) for b in (0, 1)]
    A = [[int(p[1] == q[0] and not (p[0] and p[1] and q[1])) for q in pairs] for p in pairs]
    P = [[int(i == j) for j in range(4)] for i in range(4)]
    for _ in range(n):
        P = [[sum(P[i][k] * A[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    return sum(P[i][i] for i in range(4))


def table(nmin=4, nmax=32):
    lines = ['| n | cycles of rule 18 | rotation classes | every cycle has a path to {0} (18, 146) | edge leaves {0} | cycles reached from {0} (18, 146) | codes on them | k_000-...-k_111 | k* |',
             '|---|---|---|---|---|---|---|---|---|']
    for n in range(nmin, nmax + 1):
        b = read_big(n)
        r18, r146 = b[18], b[146]
        assert r18['k_by_theorem'] == r146['k_by_theorem'] and r18['codes_reached_from_zero'] == r146['codes_reached_from_zero']
        assert r18['edge_leaves_zero'] == r146['edge_leaves_zero']
        k = r18['k_by_theorem']
        lines.append(f"| {n} | {b['cycles_rule18']} | {b['rotation_classes_rule18']} | {'yes' if r18['every_cycle_has_path_to_zero'] == '1' else 'NO'}, "
                     f"{'yes' if r146['every_cycle_has_path_to_zero'] == '1' else 'NO'} | {'yes' if r18['edge_leaves_zero'] == '1' else 'no'} | "
                     f"{r18['cycles_reached_from_zero']}, {r146['cycles_reached_from_zero']} | {r18['codes_reached_from_zero']} | {k} | {max(map(int, k.split('-')))} |")
    return lines


def compare():
    out, ok = [], True
    sweep = read_sweep()
    nsweep = 0
    for (rule, n), row in sorted(sweep.items()):
        b = read_big(n); r = b[rule]
        same = (int(row['cycles']) == int(r['cycles'])
                and int(row['cycle_orbits']) == int(r['classes'])
                and int(row['n_stable']) == int(r['cycles_reached_from_zero'])
                and int(row['stable_cover']) == int(r['codes_reached_from_zero_mask'])
                and row['k_c'] == r['k_by_theorem']
                and int(row['kstar']) == max(map(int, r['k_by_theorem'].split('-')))
                and int(row['gamma_min']) == int(r['cycles']) - 1
                and (row['stable_min_states'] == '0') == (r['edge_leaves_zero'] == '0'))
        ok &= same; nsweep += 1
        if not same:
            out.append(f'DIFFERENT from fw_sweep.csv: rule {rule} n {n}')
    out.append(f'fw_sweep.csv: {nsweep} rows (rules 18 and 146, n = 4..20) compared: cycles, rotation classes, selected cycles, '
               f'codes on them, k_c, kstar, gamma_min = cycles - 1, zero selected alone iff no edge leaves it')
    ng = 0; nmaxg = 0
    for n in range(4, 33):
        for rule in (18, 146):
            g = read_g1(rule, n)
            if g is None:
                continue
            b = read_big(n); r = b[rule]
            per = int(b['periodic_states_rule18']) + (1 if rule == 146 else 0)
            codes = r['codes_reached_from_zero']
            same = (int(g['cycles']) == int(r['cycles']) and int(g['periodic_states']) == per
                    and int(g['closed_classes']) == 1 and r['every_cycle_has_path_to_zero'] == '1'
                    and int(g['cc_size']) == int(r['cycles_reached_from_zero']) and g['cc_codes'] == codes)
            ok &= same; ng += 1; nmaxg = max(nmaxg, n)
            if not same:
                out.append(f'DIFFERENT from g1ring: rule {rule} n {n}')
    out.append(f'g1ring.c: {ng} runs (rules 18 and 146, n = 4..{nmaxg}) compared: cycles, periodic states, one closed class, its size, its codes')
    # the pattern
    pat = True
    for n in range(4, 33):
        b = read_big(n)
        for rule in (18, 146):
            r = b[rule]
            alone = r['edge_leaves_zero'] == '0' and r['every_cycle_has_path_to_zero'] == '1'
            pat &= (alone == special(n)) and r['every_cycle_has_path_to_zero'] == '1'
            pat &= (r['k_by_theorem'] == '0-1-1-1-1-1-1-2') == special(n)
            if not special(n):
                want = '0-0-0-1-0-0-1-1' if ((n + 2) & (n + 1)) == 0 else '0-0-0-0-0-0-0-1'
                pat &= r['k_by_theorem'] == want
    ok &= pat
    out.append('n = 4..32, both rules: every cycle has a path to {0}; k = 0-1-1-1-1-1-1-2 iff n is 2^k or 2^k - 1; '
               'k = 0-0-0-1-0-0-1-1 iff n = 2^k - 2; k = 0-0-0-0-0-0-0-1 otherwise: ' + ('yes' if pat else 'NO'))
    walked = all(int(read_big(n)['states_walked']) == count_no111(n) for n in range(4, 33))
    ok &= walked
    out.append('states without 111 on the ring of n cells: n = 32: %d (the number of states that big18 walks, and so for '
               'every n from 4 to 32: %s); n = 63: %d; n = 64: %d' % (count_no111(32), 'yes' if walked else 'NO', count_no111(63), count_no111(64)))
    out.append('all_comparisons_agree ' + str(int(ok)))
    return out


if __name__ == '__main__':
    print('\n'.join(table()))
    print()
    print('\n'.join(compare()))
