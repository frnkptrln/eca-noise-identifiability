"""Build out/tables_94.md and out/tables_122.md from the output files of the scripts 01 to 07 (no computation)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'out')


def load(name):
    with open(os.path.join(OUT, name)) as fh:
        return json.load(fh)


def t94():
    L = []
    d = load('02_check_lemmas.json')
    L.append('### Table 1. Exhaustive tests of the lemmas (`scripts/02_check_lemmas.py` -> `out/02_check_lemmas.json`)\n')
    L.append('| test | statement tested | range | cases | violations |')
    L.append('|---|---|---|---|---|')
    names = {'L1': 'Lemma 1', 'L2': 'Lemma 2', 'L3': 'Lemma 3', 'L4': 'Lemma 4 (brute force)', 'L0': 'Lemma 2 and the flips of 0 (brute force)',
             'L4w': 'Lemma 4 (the twelve words)', 'L5': 'Lemma 5', 'L6': 'Lemma 6'}
    # label of the row L4w written here (not taken from the output file): what the test checks and what it does not
    # (VERIFICATION_open_94_122.md, point V4)
    l4w = ('y has its single 101 at the cell 0 and F^2 y = y; y + e_j equals the stated word z and has no 101; rows that lead '
           'to a 101: an odd run exists (in z; in the rows (beta, 1), (beta, n-1) of n = 6k+5 none in z and a run of five '
           'ones in F z; in the rows (alpha, 1), (beta, n-1) of n = 6k+2 a run of exactly three ones) and a 101 appears '
           'within 4n steps; entry rows: all runs even and no 101 within 4n steps. NOT checked by the script: the cell '
           'positions of the witnesses (checked by hand by the verifier, VERIFICATION_open_94_122.md, Section 2.2)')
    for k in ('L1', 'L2', 'L3', 'L4', 'L4w', 'L0', 'L5', 'L6'):
        r = d[k]
        stmt = l4w if k == 'L4w' else r['statement']
        L.append(f"| {k} | {names[k]}: {stmt} | {r['range']} | {r['cases']} | {r['violations']} |")
    L.append('')
    L.append('L4, per ring size (pairs (y, j): y periodic with a 101, the orbit of y + e_j never shows a 101):\n')
    L.append('| n | periodic states | periodic states without 101 | entry pairs found | entry pairs of Lemma 4 |')
    L.append('|---|---|---|---|---|')
    for n, r in sorted(d['L4']['per_n'].items(), key=lambda kv: int(kv[0])):
        L.append(f"| {n} | {r['periodic_states']} | {r['periodic_without_101']} | {r['entry_pairs_found']} | {r['entry_pairs_predicted']} |")
    L.append('')
    L.append('L6: ring sizes n = 6k + 2 <= 4100 at which F^t Z = 0 for some t <= 4n, with t: '
             + ', '.join(f'n = {n} (t = {t})' for n, t in d['L6']['n_where_Z_ends_in_zero_and_steps']) + '.\n')

    d = load('01_reproduce_repo.json')
    L.append('### Table 2. The one-flip graph computed from all states with the repository code (`scripts/01_reproduce_repo.py`, uses `proofs_94_26/ring.py` -> `out/01_reproduce_repo.json`)\n')
    L.append('| n | cycles | closed classes | in-degree of {0} | {0} in a closed class | edge into {0} predicted (Theorem Z; n = 5, 7: known) | cycles without 101 | of these in K | predicted by Theorem D | agreement |')
    L.append('|---|---|---|---|---|---|---|---|---|---|')
    for r in d['rows']:
        agree = r['edge_prediction_ok'] and r.get('zero_in_K_prediction_ok', True) and r.get('theorem_D_ok', True)
        L.append(f"| {r['n']} | {r['cycles']} | {r['closed_classes']} | {r['zero_in_degree']} | {'yes' if r['zero_in_closed_class'] else 'no'} | "
                 f"{'yes' if r['predicted_edge_into_zero'] else 'no'} | {r['cycles_without_101']} | {r.get('cycles_without_101_in_K', '-')} | "
                 f"{r.get('predicted_cycles_without_101_in_K', '-')} | {'yes' if agree else 'NO'} |")
    L.append('')
    L.append('("of these in K" is given for 3 not dividing n only; "predicted by Theorem D" for even n >= 10 with 3 not dividing n only; the count of cycles without 101 includes {0}.)\n')

    rows = {}
    with open(os.path.join(OUT, '03_basin_backward.jsonl')) as fh:
        for line in fh:
            r = json.loads(line)
            rows[r['n']] = r
    L.append('### Table 3. The basin of 0 by backward search and all its single flips (`scripts/03_basin_backward.py` -> `out/03_basin_backward.jsonl`)\n')
    L.append('| n | states in the basin of 0 | levels of the backward search, including level 0 = {0} | pairs (y, j): y periodic, y != 0, orbit of y + e_j ends in 0 | distinct y | number of 101 in these y | Theorem Z predicts an edge | agreement |')
    L.append('|---|---|---|---|---|---|---|---|')
    for n in sorted(rows):
        r = rows[n]
        L.append(f"| {n} | {r['basin_size']} | {len(r['basin_levels'])} | {r['pairs_y_j_into_zero']} | {r['distinct_y']} | "
                 f"{', '.join(map(str, r['y_occurrences_of_101'])) or '-'} | {'yes' if r['predicted'] else 'no'} | {'yes' if r['ok'] else 'NO'} |")
    L.append('')

    d = load('04_structured_large_n.json')
    A = d['part_A']
    L.append('### Table 4. Structured test beyond brute force (`scripts/04_structured_large_n.py` -> `out/04_structured_large_n.json`)\n')
    L.append(f"Part A: {len(A)} ring sizes (n = {A[0]['n']}..{max(r['n'] for r in A if r['n'] <= 400)} and "
             f"{', '.join(str(r['n']) for r in A if r['n'] > 400)}); all periodic states with one 101, or with two 101 at distance 2, "
             f"every cell flipped. Ring sizes where the set of flips that do not lead to a 101 differs from Lemma 4: "
             f"{d['part_A_mismatches'] or 'none'}. Ring sizes with a flip that ends in 0: {d['n_with_edge_into_zero']}. "
             f"Ring sizes with flips that end on doubled words other than 0: {len(d['n_with_entry_into_doubled_words'])} "
             f"(all n = 2 mod 6 of the range that are not powers of two: "
             f"{d['n_with_entry_into_doubled_words'] == [r['n'] for r in A if r['n'] % 6 == 2 and r['n'] & (r['n'] - 1)]}).\n")
    L.append('Part B (flips of periodic doubled words; cells 0 and 1, both phases):\n')
    L.append('| n | half words | mode | cases | violations |')
    L.append('|---|---|---|---|---|')
    for r in d['part_B']:
        L.append(f"| {r['n']} | {r['half_words']} | {r['mode']} | {r['cases']} | {r['violations']} |")
    L.append('')

    d = load('05_chain_pow2.json')
    L.append('### Table 5. The chain of Theorem Z executed (`scripts/05_chain_pow2.py` -> `out/05_chain_pow2.json`)\n')
    L.append('| n | power of two | y_alpha: one 101, period 2 | z = y_alpha + e_c: all runs even | fate of z within 4n steps | steps to 0 | the other three pairs of Lemma 4 | flips between periodic states from y_alpha to a block word | block word (short, long) |')
    L.append('|---|---|---|---|---|---|---|---|---|')
    for r in d['rows']:
        oth = ', '.join(f"{v[0]}" + (f" ({v[1]})" if v[1] is not None else '') for v in r['other_pairs'].values())
        L.append(f"| {r['n']} | {'yes' if r['is_power_of_two'] else 'no'} | {'yes' if r['y_alpha_period_2'] and r['y_alpha_occurrences'] == [0] else 'NO'} | "
                 f"{'yes' if r['z_runs_all_even'] else 'NO'} | {r['z_fate_within_4n_steps']} | {r['z_steps_to_zero'] if r['z_steps_to_zero'] is not None else '-'} | "
                 f"{oth} | {r['refreeze_flips_to_block_word']} | {tuple(r['block_word_short_long'])} |")
    L.append('')
    L.append('("open" = no 101 and not 0 within 4n steps; z is a doubled word, so no 101 ever appears, and by Lemma 5 it never reaches 0 when n is not a power of two.)\n')

    d = load('07_doubled_cycles_in_K.json')
    L.append('### Table 6. Number of cycles without 101 in K for n = 6k + 2 (`scripts/07_doubled_cycles_in_K.py` -> `out/07_doubled_cycles_in_K.json`); COMPUTED ONLY\n')
    L.append('| n | n/2 | periodic doubled words | cycles on which the rotations of Z end (= cycles without 101 in K, Theorem D) | transient of Z | period of the cycle of Z |')
    L.append('|---|---|---|---|---|---|')
    for r in d['rows']:
        L.append(f"| {r['n']} | {r['h']} | {r['periodic_doubled_states']} | {r['cycles_without_101_in_K']} | {r['transient_of_Z']} | {r['period_of_cycle_of_Z']} |")
    L.append('')
    with open(os.path.join(OUT, 'tables_94.md'), 'w') as fh:
        fh.write('\n'.join(L))


def t122():
    d = load('06_check_122.json')
    L = []
    L.append('### Table 1. Exhaustive tests (`scripts/06_check_122.py` -> `out/06_check_122.json`)\n')
    L.append('| test | statement tested | range | cases | violations |')
    L.append('|---|---|---|---|---|')
    names = {'P1a': 'Lemma C1(a)', 'P1b': 'Lemma C1(b)', 'P1c': 'Lemma C1(c)', 'P2': 'Lemma C2', 'P2b': 'child sets and Lemma C2(c)', 'P3': 'Lemma C3', 'P4': 'Lemma C4',
             'TC': 'Theorem C', 'TD': 'Corollary C5 against the repository'}
    for k in ('P1a', 'P1b', 'P1c', 'P2', 'P2b', 'P3', 'P4', 'TC', 'TD'):
        r = d[k]
        L.append(f"| {k} | {names[k]}: {r['statement']} | {r['range']} | {r['cases']} | {r['violations']} |")
    L.append('')
    L.append('### Table 2. Periodic states of rule 122 that contain 010 (TC), all 2^n states\n')
    L.append('| n | periodic states | periodic states with 010 | of these not a checkerboard |')
    L.append('|---|---|---|---|')
    for n, r in sorted(d['TC']['per_n'].items(), key=lambda kv: int(kv[0])):
        L.append(f"| {n} | {r['periodic_states']} | {r['periodic_with_010']} | 0 |")
    L.append('')
    L.append('### Table 3. Closed classes of G1 for rule 122 by the repository code `proofs_94_26/ring.py` (TD)\n')
    L.append('| n | cycles | closed classes | codes missing on the closed class | checkerboard cycle in the closed class | {0} in the closed class |')
    L.append('|---|---|---|---|---|---|')
    for r in d['TD']['g1']:
        cb = '-' if r['checkerboard_in_closed'] is None else ('yes' if r['checkerboard_in_closed'] else 'no')
        L.append(f"| {r['n']} | {r['cycles']} | {r['closed_classes']} | {r['codes_missing_on_closed']} | {cb} | {'yes' if r['zero_in_closed'] else 'no'} |")
    L.append('')
    L.append('### Table 4. `data/ring_size/mechanisms.csv`, rule 122 (TD)\n')
    L.append('| n | k* | k_c for the codes 000..111 | k_010 |')
    L.append('|---|---|---|---|')
    for r in d['TD']['mechanisms_csv']:
        L.append(f"| {r['n']} | {r['kstar']} | {r['k_c']} | {r['k_010']} |")
    L.append('')
    d = load('09_seed_122_odd.json')
    L.append('### Table 5. The orbit of a single one on odd rings (`scripts/09_seed_122_odd.py` -> `out/09_seed_122_odd.json`)\n')
    L.append(f"Odd ring sizes tested: {d['odd_n_tested']} (all odd n = {d['n_min']}..{d['n_max_consecutive']} and {', '.join(map(str, d['extra']))}). "
             f"Ring sizes where the explicit form of Lemma S fails at some step: S1 {d['violations']['S1'] or 'none'}, S2 {d['violations']['S2'] or 'none'}. "
             f"Ring sizes with F^(n-1)(e_0) = 1^n: {', '.join(map(str, d['n_with_F_pow_n_minus_1_equal_all_ones']))} "
             f"(test S3, \"exactly the n = 2^k - 1, and then F^n(e_0) = 0\": violations {d['violations']['S3'] or 'none'}). "
             f"All single flips of 0 followed to their cycle at n = 3, 7, 15: all end in 0: {all(d['S4_all_single_flips_of_zero_end_in_zero'].values())}.\n")
    with open(os.path.join(OUT, 'tables_122.md'), 'w') as fh:
        fh.write('\n'.join(L))


if __name__ == '__main__':
    t94()
    t122()
    print('written: out/tables_94.md, out/tables_122.md')
