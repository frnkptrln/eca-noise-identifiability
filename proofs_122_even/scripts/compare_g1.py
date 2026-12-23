"""compare_g1.py -- the program q122 (no array over all states) against the stored outputs of the enumeration of all
2^n states, proofs_open_c/out/g1/g1_122_N.txt, for N = 3..30, with both variants of the cycle search (D = 0, D = 32).

Compared: cycles, periodic_states, edges, sccs, closed_classes, and for every closed class its size and its codes.
Usage: python3 scripts/compare_g1.py PATH_TO_Q122 > out/compare_g1.txt
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(HERE)
KEYS = ('cycles', 'periodic_states', 'edges', 'sccs', 'closed_classes')


def parse(text):
    d = {'classes': []}
    for line in text.splitlines():
        m = re.match(r'closed_class_(\d+): (?:scc=\d+ )?size=(\d+) codes=(\d*)', line)
        if m:
            d['classes'].append((int(m.group(2)), m.group(3)))
        elif '=' in line and ':' not in line.split('=')[0]:
            k, v = line.split('=', 1)
            d[k] = v
    d['classes'].sort()
    return d


def main():
    exe = sys.argv[1]
    print('n D agrees ' + ' '.join(KEYS) + ' closed_classes(size,codes)')
    allok = True
    for n in range(3, 31):
        stored = parse(open(os.path.join(REPO, 'proofs_open_c', 'out', 'g1', 'g1_122_%d.txt' % n)).read())
        for depth in (0, 32):
            got = parse(subprocess.check_output([exe, str(n), '-', '-', str(depth)]).decode())
            ok = all(got[k] == stored[k] for k in KEYS) and got['classes'] == stored['classes']
            allok = allok and ok
            print(n, depth, 'yes' if ok else 'NO', ' '.join(got[k] for k in KEYS),
                  ';'.join('%d,%s' % c for c in got['classes']))
    print('all agree: ' + ('yes' if allok else 'NO'))


if __name__ == '__main__':
    main()
